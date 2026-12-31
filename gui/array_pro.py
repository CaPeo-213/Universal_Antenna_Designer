"""Array Designer with an explicit calculate / edit weights / export lifecycle."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLabel,
    QComboBox,
    QDoubleSpinBox,
    QSpinBox,
    QPushButton,
    QScrollArea,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QFileDialog,
)
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from gui.qt_canvas import PreviewCanvas
from antennas import library
from antennas.arrays.station import Station, KEY, sweep
from antennas.arrays import model, output
from antennas.arrays.element import element, from_file
from cst_engine.pdf_generation import submit, new_path


def draw_layout(fig, arr, e):
    fig.clear()
    ax = fig.add_subplot(111, projection="3d")
    ax.set_facecolor("#f4f8fb")
    fig.subplots_adjust(left=0.02, right=0.96, top=0.96, bottom=0.07)
    for name in ("x", "y", "z"):
        getattr(ax, "set_" + name + "label")(name.upper() + " (mm)", fontsize=9)
    ax.tick_params(labelsize=8)
    verts = []

    count = len(arr.xyz) * sum(
        len(s.profile.exterior.coords) + sum(len(h.coords) for h in s.profile.interiors)
        for s in e.parts
    )
    simplified = count > 16000
    if not simplified:
        groups = [
            (list(s.faces()), "#22847b" if s.dielectric else "#eb992c") for s in e.parts
        ]
    else:
        from research.reconstruction_export import vertices, FACES

        lo, hi = e.bounds
        corners = np.array(vertices([lo[0], hi[0], lo[1], hi[1], lo[2], hi[2]]))
        groups = [([corners[list(indices)] for indices in FACES], "#42958f")]
    if e.key==KEY:
        try:
            ground=Station(**e.snapshot).ground(arr,e)
        except ValueError:
            ground=[]  # Keep controls available to resize invalid reflectors.
        for part in ground:
            faces=list(part.faces())
            verts.extend(faces)
            ax.add_collection3d(Poly3DCollection(faces,facecolors="#719c88",alpha=.43,zorder=1))
    ax.computed_zorder = False
    actors = []
    for i, (center, R) in enumerate(zip(arr.xyz, arr.frames)):
        for faces, color in groups:
            polygons = [face @ R.T + center for face in faces]
            verts.extend(polygons)
            collection = Poly3DCollection(
                polygons, facecolors=color, linewidths=0.07, edgecolors="#64402445"
            )
            if e.key==KEY and color=="#22847b":
                collection.set_alpha(.27)
            ax.add_collection3d(collection)
            mid = np.vstack(polygons).mean(axis=0)
            if any(s.dielectric for s in e.parts) and "monopole" not in e.key:
                normal = R[:, 2]
                mid = center + normal * ((mid - center) @ normal)
            actors.append((collection, center, mid))
        if len(arr.xyz) <= 16:
            ax.text(*center, f" E{i+1}", color="#113956", fontsize=8, zorder=10000)

    def order(event=None):
        view = model.direction(90 - ax.elev, ax.azim)
        for rank, (artist, _, _) in enumerate(
            sorted(actors, key=lambda obj: (obj[1] @ view, obj[2] @ view))
        ):
            artist.set_zorder(rank + 2)

    if hasattr(fig, "_arraymotion"):
        fig.canvas.mpl_disconnect(fig._arraymotion)
    fig._arraymotion = fig.canvas.mpl_connect("motion_notify_event", order)
    for _, _, c, ends in output.ports(arr, e):
        ax.plot(*ends.T, marker=".", zorder=9999, color=["#cb2251", "#315dd3"][c], lw=1)
    v = np.concatenate(verts)
    extent = np.ptp(v, axis=0)
    extent = np.maximum(extent, extent.max() * 0.15)
    for setter, a, d in zip(
        [ax.set_xlim, ax.set_ylim, ax.set_zlim], (v.max(0) + v.min(0)) / 2, extent
    ):
        setter(a - 0.54 * d, a + 0.54 * d)
    ax.set_box_aspect(extent)
    ax.view_init(36, -65)
    order()
    ax.set_title(
        _vi(e.key + ("   •   Bao kích thước" if simplified else "   •   mm")), fontsize=11
    )


def draw_af(fig, fig3, arr, c):
    x, y, stats, u, z = model.analyze(arr, c)
    fig.clear()
    ax = fig.add_subplot()
    fig.subplots_adjust(left=0.13, bottom=0.16, top=0.89, right=0.965)
    ax.plot(x, y, color="#16699b", lw=2)
    ax.fill_between(x, -60, y, color="#97d4df", alpha=0.3)
    ax.axhline(-3.0103, color="#ec9031", ls="--")
    if stats[0] is not None:
        ax.axvline(stats[0], color="#138573", lw=1)
    ax.set(
        xlim=(-90, 90),
        ylim=(-60, 2),
        xlabel="θ (°)",
        ylabel="AF (dB)",
        title=f"Array Factor   /   φ = {arr.settings['cut']:g}°",
    )
    ax.grid(alpha=0.22)
    fig3.clear()
    ax = fig3.add_subplot(projection="3d")
    fig3.subplots_adjust(left=0.03, right=0.97, top=0.97, bottom=0.08)
    r = np.clip(1 + z / 40, 0, 1)
    from matplotlib import colormaps

    ax.plot_surface(
        *np.moveaxis(u * r[:, :, None], -1, 0),
        facecolors=colormaps["turbo"](r),
        rstride=1,
        cstride=1,
        shade=False,
        linewidth=0,
    )
    ax.set(
        xlabel="X",
        ylabel="Y",
        zlabel="Z",
        xlim=(-1, 1),
        ylim=(-1, 1),
        zlim=(-1, 1),
        title="AF 3D   /   −40 … 0 dB",
    )
    ax.set_box_aspect((1, 1, 1))
    return stats


class ArrayPro(QDialog):
    def __init__(self, host, key="rectangular", snapshot=None):
        super().__init__(host)
        self.host = host
        self.setWindowTitle(_vi("UAD 1.9.4   •   Array Antenna Designer Pro"))
        self.resize(1220, 765)
        self.arr = None
        self.busy = True
        if key==KEY and snapshot is None:
            snapshot=vars(Station(reflector_x=436,auto_cut=True))
        self.e = element(key, snapshot)
        self.sources = {key: self.e}
        root = QVBoxLayout(self)
        from gui.compute import add_indicator
        self.compute_label = add_indicator(self, root)
        body = QHBoxLayout()
        root.addLayout(body, 1)
        pane = QWidget()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(385)
        scroll.setWidget(pane)
        body.addWidget(scroll)
        form = QFormLayout(pane)
        form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        form.setVerticalSpacing(5)

        def title(name):
            w = QLabel(_vi(name))
            w.setStyleSheet(
                "background:#174872;color:white;padding:6px;font-weight:bold"
            )
            form.addRow(_vi(w))

        title("01    Phần tử thư viện")
        self.choose = _VN_QComboBox()
        self.choose.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.choose.setMinimumContentsLength(18)
        for spec in library.ENTRIES.values():
            self.choose.addItem(spec.name, spec.key)
        self.choose.addItem("Trạm gốc ±45° • PCB balun",KEY)
        self.choose.setCurrentIndex(self.choose.findData(key))
        form.addRow(_vi(self.choose))
        load_element = QPushButton(_vi("Nạp phần tử từ design.json…"))
        load_element.setAutoDefault(False)
        load_element.clicked.connect(self.import_element)
        form.addRow(_vi(load_element))
        self.station_box=QWidget()
        presets=QHBoxLayout(self.station_box)
        presets.setContentsMargins(0,0,0,0)
        for label,n in [("Đơn",1),("1 × 8",8),("Kích thước / Vật liệu…",0)]:
            button=QPushButton(label)
            button.setAutoDefault(False)
            button.clicked.connect(lambda _,n=n:self.station(n))
            presets.addWidget(button)
        form.addRow(self.station_box)
        self.feed_btn=QPushButton("Mạng cấp vật lý 1×8 • 2 đầu vào…")
        self.feed_btn.setAutoDefault(False)
        self.feed_btn.clicked.connect(self.open_feed)
        form.addRow(self.feed_btn)
        from gui.rf_materials import select
        self.rf_form=form
        self.sub=select(form,"Đế PCB")
        self.metal=select(form,"Kim loại",True)
        self.sub.currentIndexChanged.connect(self.change_rf)
        self.metal.currentIndexChanged.connect(self.change_rf)
        self.info = QLabel()
        self.info.setWordWrap(True)
        form.addRow(_vi(self.info))
        self.fields = {}

        def field(k, name, lo, hi=0, step=0.05):
            if isinstance(lo, tuple):
                w = _VN_QComboBox()
                w.addItems(lo)
                w.setCurrentText(model.DEFAULTS[k])
                w.currentTextChanged.connect(self.dirty)
            else:
                w = QSpinBox() if k in ("nx", "ny") else QDoubleSpinBox()
                if isinstance(w, QDoubleSpinBox):
                    w.setDecimals(5)
                    w.setSingleStep(step)
                w.setRange(lo, hi)
                w.setKeyboardTracking(False)
                w.setValue(model.DEFAULTS[k])
                w.valueChanged.connect(self.dirty)
            self.fields[k] = w
            form.addRow(_vi(name), w)

        field("frequency", "f (GHz)", 0.1, 60)
        field("ohms", "Port (Ω)", 1, 1000, 1)
        title("02    Bố trí")
        field("layout", "Mảng", model.LAYOUTS)
        field("nx", "Cột / Số vị trí", 1, 128)
        field("ny", "Hàng", 1, 128)
        field("unit", "Đơn vị", ("λ", "mm"))
        field("dx", "dx / Bước cung", 0.001, 1e4)
        field("dy", "dy", 0.001, 1e4)
        field("radius", "Bán kính", 0.001, 1e4)
        title("03    Điều khiển búp sóng")
        field("theta", "θ từ +Z (°)", -90, 90, 1)
        field("phi", "φ từ +X (°)", -360, 360, 1)
        field("cut", "Mặt cắt φ (°)", -360, 360, 1)
        field("taper", "Phân bố", model.TAPERS)
        field("attenuation", "Suy giảm (dB)", 15, 100, 1)
        self.channel = _VN_QComboBox()
        form.addRow(_vi("Kênh AF"), self.channel)
        self.channel.currentIndexChanged.connect(self.pattern)
        self.choose.currentIndexChanged.connect(self.switch)
        self.tabs = QTabWidget()
        body.addWidget(self.tabs, 1)
        self.views = []
        for name in ("Mô hình 3D", "AF 2D", "AF 3D"):
            canvas = PreviewCanvas(Figure(figsize=(6, 5)))
            canvas.enable_pointer_zoom()
            self.views.append(canvas)
            self.tabs.addTab(canvas, _vi(name))
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(
            QLabel(
                _vi("Sửa biên độ tuyến tính và pha tuyệt đối. Nhấn Áp dụng bảng để tính lại AF.")
            )
        )
        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels(
            _labels(["Port", "Vị trí", "Kênh", "X mm", "Y mm", "Z mm", "Biên độ", "Pha °"])
        )
        self.table.itemChanged.connect(self.edited)
        layout.addWidget(self.table)
        self.tabs.addTab(page, _vi("Cổng và trọng số"))
        self.scan=PreviewCanvas(Figure(layout="constrained"))
        self.tabs.addTab(self.scan,"Quét 3 dải")
        self.summary = QLabel()
        self.summary.setStyleSheet("background:#143c5d;color:white;padding:7px")
        self.summary.setWordWrap(True)
        root.addWidget(self.summary)
        self.status = QLabel()
        self.status.setWordWrap(True)
        root.addWidget(self.status)
        buttons = QHBoxLayout()
        root.addLayout(buttons)

        def btn(name, fn):
            w = QPushButton(_vi(name))
            w.setAutoDefault(False)
            w.clicked.connect(lambda checked=False: fn())
            buttons.addWidget(w)
            return w

        btn("Mở array.json…", self.open_file)
        self.calculate = btn("Tính từ thông số", self.rebuild)
        self.calculate.setStyleSheet(
            "background:#136682;color:white;padding:7px;font-weight:bold"
        )
        self.apply = btn("Áp dụng bảng", self.use_table)
        self.save = btn("Export…", self.export)
        self.send = btn("Generate in CST…", self.generate)
        btn("Đóng", self.reject)
        self.last_unit = self.fields["unit"].currentText()
        self.fields["unit"].currentTextChanged.connect(self.convert_unit)
        self.defaults()
        self.busy = False
        self.rebuild()

    def open_feed(self):
        if self.arr is None or self.arr.settings["layout"]!="Linear" or len(self.arr.xyz)!=8:
            QMessageBox.warning(self,"Mạng cấp","Chọn 1 × 8 tuyến tính và tính lại trước khi mở mạng cấp.")
            return
        from gui.feed import Designer
        dialog=Designer(self.host,self.arr,self.e)
        dialog.exec()
        dialog.deleteLater()

    def station(self,n):
        from dataclasses import replace
        from gui.station import Editor
        if n:
            settings=self.settings()
        elif self.arr is None:
            self.rebuild()
            if self.arr is None:
                return
        if n:
            d=replace(Station(**self.e.snapshot),reflector_x=100+48*(n-1))
            settings=dict(settings,layout="Linear",nx=n,ny=1,unit="mm",dx=48.,dy=48.)
            self.restore(model.build(settings,2),d.element())
        else:
            editor=Editor(self)
            if editor.exec():
                self.restore(self.arr,editor.design.element())
            editor.deleteLater()

    def convert_unit(self, new):
        if not self.busy and new != self.last_unit:
            wave = 299.792458 / self.fields["frequency"].value()
            ratio = wave if new == "mm" else 1 / wave
            for k in ("dx", "dy", "radius"):
                self.fields[k].setValue(self.fields[k].value() * ratio)
        self.last_unit = new

    def import_element(self):
        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Nạp phần tử thư viện"), "", _vi("JSON (*.json)")
        )
        if path:
            try:
                e = from_file(path)
                self.sources[e.key] = e
                if self.choose.currentData() == e.key:
                    self.switch()
                else:
                    self.choose.setCurrentIndex(self.choose.findData(e.key))
            except Exception as exc:
                QMessageBox.warning(self, _vi("Array"), _vi(str(exc)))

    def defaults(self):
        if self.e.key==KEY:
            for k,v in [("layout","Linear"),("unit","mm")]:
                self.fields[k].setCurrentText(v)
            self.fields["nx"].setValue(8 if self.e.snapshot["reflector_x"]>=380 else 1)
        self.fields["frequency"].setValue(self.e.frequency)
        self.fields["ohms"].setValue(
            self.e.data.get("fractal_recipe", {}).get("ohms", 50)
        )
        dims = self.e.bounds[1] - self.e.bounds[0]
        wave = 299.792458 / self.e.frequency
        for axis, k in enumerate(["dx", "dy"]):
            self.fields[k].setValue(
                max(0.5, dims[axis] * 1.07 / wave)
                * (wave if self.fields["unit"].currentText() == "mm" else 1)
            )
        if self.e.key==KEY:
            self.fields["dx"].setValue(48)
        self.describe()

    def change_rf(self,*_):
        if self.busy or self.e.key==KEY:
            return
        from materials.rf import apply
        self.e=apply(self.e,self.sub.currentData(),self.metal.currentData())
        self.sources[self.e.key]=self.e
        self.dirty()

    def describe(self):
        from gui.rf_materials import choose
        selection=getattr(self.e,'rf_choice',{})
        for combo,k in [(self.sub,'substrate'),(self.metal,'metal')]:
            combo.setVisible(self.e.key!=KEY)
            self.rf_form.labelForField(combo).setVisible(self.e.key!=KEY)
            choose(combo,selection.get(k,''))
        self.sub.setEnabled(any(p.dielectric for p in self.e.parts))
        self.station_box.setVisible(self.e.key==KEY)
        self.feed_btn.setVisible(self.e.key==KEY and self.host is not None)
        self.tabs.setTabVisible(4,self.e.key==KEY)
        dims = self.e.bounds[1] - self.e.bounds[0]
        self.info.setText(
            _vi(f"{self.e.key}   •   {self.e.frequency:g} GHz\n{dims[0]:.2f} × {dims[1]:.2f} × {dims[2]:.2f} mm. Đổi f giữ nguyên hình học.")
        )
        if self.e.key==KEY:
            self.info.setText(self.info.text()+" • "+self.e.snapshot['shape']+"\nCST 3,2–5,2 GHz • f bên dưới dùng cho pha AF.")
        self.channel.clear()
        self.channel.addItems(["+45°", "−45°"] if len(self.e.ports) == 2 else ["A"])

    def switch(self, *_):
        if self.busy:
            return
        self.busy = True
        try:
            k = self.choose.currentData()
            self.e = self.sources.get(k) or (Station(reflector_x=436,auto_cut=True).element() if k==KEY else element(k))
            self.arr = None
            self.defaults()
        except Exception as ex:
            self.choose.setCurrentIndex(self.choose.findData(self.e.key))
            self.status.setText(_vi(str(ex)))
            return
        finally:
            self.busy = False
        self.rebuild()

    def state(self, valid, table):
        self.apply.setEnabled(table)
        self.table.setEnabled(table)
        self.save.setEnabled(valid)
        self.send.setEnabled(valid and self.host is not None)

    def dirty(self, *_):
        if self.busy:
            return
        k = self.fields["layout"].currentText()
        self.fields["ny"].setEnabled(k in ("Rectangular", "Conformal"))
        self.fields["dy"].setEnabled(self.fields["ny"].isEnabled())
        self.fields["dx"].setEnabled(k != "Circular")
        self.fields["radius"].setEnabled(k in ("Circular", "Conformal"))
        self.fields["attenuation"].setEnabled(
            self.fields["taper"].currentText() != "Uniform"
        )
        self.state(False, False)
        self.arr = None
        self.summary.setText(_vi("Hình và bảng chưa cập nhật"))
        self.status.setText(
            _vi("Tính từ thông số sẽ thay các trọng số nhập tay bằng phân bố đã chọn.")
        )

    def edited(self, *_):
        if not self.busy and self.apply.isEnabled():
            self.state(False, True)
            self.summary.setText(_vi("Đã sửa trọng số. Nhấn Áp dụng bảng trước khi xuất."))
            self.arr = None

    def settings(self):
        return {
            k: w.currentText() if isinstance(w, QComboBox) else w.value()
            for k, w in self.fields.items()
        }

    def use_table(self):
        try:
            v = np.array(
                [
                    [
                        float(self.table.item(i, j).text().replace(",", "."))
                        for j in (6, 7)
                    ]
                    for i in range(self.table.rowCount())
                ]
            )
            self.rebuild(v.reshape(-1, len(self.e.ports), 2))
        except ValueError:
            self.status.setText(_vi("Nhập số vào hai cột biên độ và pha."))

    def rebuild(self, weights=None):
        self.dirty()
        self.busy = True
        try:
            self.arr = model.build(self.settings(), len(self.e.ports), weights)
            self.table.setRowCount(len(self.arr.xyz) * len(self.e.ports))
            for num, i, c, _ in output.ports(self.arr, self.e):
                amp, phase = self.arr.weights[i, c]
                row = [
                    num,
                    i + 1,
                    self.channel.itemText(c),
                    *[f"{v:.6g}" for v in self.arr.xyz[i]],
                    f"{amp:.12g}",
                    f"{phase:.12g}",
                ]
                for j, v in enumerate(row):
                    item = QTableWidgetItem(str(v))
                    if j < 6:
                        item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.table.setItem(num - 1, j, item)
            self.table.resizeColumnsToContents()
            draw_layout(self.views[0].figure, self.arr, self.e)
            self.views[0].draw_idle()
            self.pattern()
            self.state(True, True)
            try:
                output.guard(self.arr, self.e)
            except ValueError as ex:
                self.send.setEnabled(False)
                self.status.setText(_vi(f"{ex} Vẫn xuất được JSON, CSV và hình AF."))
            else:
                self.status.setText(
                    _vi("AF đẳng hướng, chưa tính ghép tương hỗ. CST tạo cổng độc lập. Áp trọng số ports.csv riêng trong CST.")
                )
        except Exception as ex:
            self.arr = None
            self.state(False, weights is not None)
            self.status.setText(_vi(str(ex)))
        finally:
            self.busy = False

    def pattern(self, *_):
        if self.arr is None or self.channel.currentIndex() < 0:
            return
        stats = draw_af(
            self.views[1].figure,
            self.views[2].figure,
            self.arr,
            self.channel.currentIndex(),
        )
        if self.e.key==KEY:
            fig=self.scan.figure
            fig.clear()
            ax=fig.add_subplot()
            angles,rows=sweep(self.arr,self.channel.currentIndex())
            for i,(f,peak,hpbw,sll,y) in enumerate(rows):
                ax.plot(angles,y,['--','-',':'][i%3],color=['#107979','#c77820','#5454a7'][i//3],label=f"{f:g} GHz")
            ax.set(xlabel="θ (°)",ylabel="AF (dB)",ylim=(-45,2),title="Pha cố định • Không tính ghép tương hỗ")
            ax.legend(ncol=3,fontsize=8)
            ax.grid(alpha=.2)
            self.scan.draw_idle()
        for v in self.views[1:]:
            v.draw_idle()

        def fmt(x, unit):
            return "—" if x is None else f"{x:.2f}{unit}"

        self.summary.setText(
            _vi(f"{len(self.arr.xyz)} vị trí   •   {self.table.rowCount()} cổng   •   λ {self.arr.wavelength:.3f} mm   |   Đỉnh lát cắt {fmt(stats[0],'°')}   •   HPBW {fmt(stats[1],'°')}   •   SLL {fmt(stats[2],' dB')}")
        )

    def restore(self, arr, e):
        self.arr = None
        self.busy = True
        try:
            self.e = e
            self.sources[e.key] = e
            self.choose.setCurrentIndex(self.choose.findData(e.key))
            self.describe()
            for k, v in arr.settings.items():
                w = self.fields[k]
                if isinstance(w, QComboBox):
                    w.setCurrentText(v)
                else:
                    w.setValue(v)
        finally:
            self.busy = False
        self.rebuild(arr.weights)

    def open_file(self):
        name, _ = QFileDialog.getOpenFileName(
            self, _vi("Mở cấu hình mảng"), "", _vi("JSON (*.json)")
        )
        if name:
            try:
                self.restore(*output.load(name))
            except Exception as exc:
                QMessageBox.warning(self, _vi("Array"), _vi(str(exc)))

    def export(self):
        if self.arr is None:
            return
        directory = QFileDialog.getExistingDirectory(self, _vi("Chọn nơi tạo thư mục mới"))
        if not directory:
            return
        try:
            base = Path(directory) / ("Array_" + self.e.key)
            dest = base
            i = 1
            while dest.exists():
                i += 1
                dest = base.with_name(base.name + f"_{i}")
            note = output.export(dest, self.arr, self.e)
            if self.e.key==KEY:
                self.scan.figure.savefig(dest/"sweep.png",dpi=140)
            for v, name in zip(self.views, ["geometry", "af2d", "af3d"]):
                v.figure.savefig(dest / (name + ".png"), dpi=140)
            self.status.setText(_vi(str(dest) + " • " + note))
        except Exception as ex:
            QMessageBox.warning(self, _vi("Export"), _vi(str(ex)))

    def generate(self):
        if not self.send.isEnabled() or self.arr is None:
            return
        file, _ = QFileDialog.getSaveFileName(
            self,
            _vi("Tạo project CST mới"),
            str(Path(self.host.project_dir) / "Array.cst"),
            _vi("CST (*.cst)"),
        )
        if not file:
            return
        try:
            target = new_path(file)
            if (
                QMessageBox.question(
                    self,
                    _vi("CST"),
                    _vi(f"Tạo {target} với {self.table.rowCount()} cổng độc lập? Chưa áp trọng số và chưa chạy solver."),
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No,
                )
                != QMessageBox.Yes
            ):
                return
            self.setEnabled(False)
            self.setCursor(Qt.WaitCursor)
            try:
                result = submit(
                    self.host.vba_engine,
                    output.project(self.arr, self.e),
                    target,
                    Path(self.host.project_dir) / "antenna_designs",
                    self.status.setText,
                    save_record=output.save_record,
                )
            finally:
                self.unsetCursor()
                self.setEnabled(True)
                self.host.sync()
            self.status.setText(_vi(result["warning"] or str(result["project"])))
        except Exception as ex:
            QMessageBox.warning(self, _vi("CST"), _vi(str(ex)))


def show_cross(preview):
    e = element(library.CROSS)
    a = model.build(dict(nx=1), 2)
    preview.exaggerate_z.hide()
    preview.solids = []
    preview.tabs.setTabText(0, _vi("TOP"))
    preview.figure2d.clear()
    ax = preview.figure2d.add_subplot()
    for j, (u, v) in enumerate(e.ports):
        for i in range(2):
            points = e.parts[2 * j + i].vertices
            ax.plot(
                *np.array([points[0, :2], points[len(points) // 2, :2]]).T,
                lw=6,
                color=["#e49b38", "#338db3"][j],
            )
        ax.text(9, 10 if j == 0 else -10, _vi(["+45°", "−45°"][j]))
    ax.set_aspect("equal")
    ax.set(xlabel="X (mm)", ylabel="Y (mm)")
    preview.figure2d.set_facecolor("#f4f8fb")
    preview.figure3d.set_facecolor("#f4f8fb")
    preview.figure3d.set_layout_engine(None)
    draw_layout(preview.figure3d, a, e)
    preview.canvas2d.draw_idle()
    preview.canvas3d.draw_idle()
    return dict(
        frequency_ghz=e.frequency, ports=2, span_mm=float(e.bounds[1][0] * 2)
    ), output.macro(output.project(a, e))
