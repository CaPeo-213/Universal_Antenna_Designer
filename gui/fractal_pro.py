"""Standalone fractal designer. Preview, export and CST use the same validated snapshot."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QGridLayout,
    QLabel,
    QComboBox,
    QDoubleSpinBox,
    QSpinBox,
    QCheckBox,
    QPushButton,
    QScrollArea,
    QTabWidget,
    QPlainTextEdit,
    QMessageBox,
    QFileDialog,
)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from materials.material_database import MaterialDatabase
from antennas.fractal import pro
from research.reconstruction_export import render
from research.pdf_port import endpoints
from cst_engine.pdf_generation import new_path, submit


class FractalPro(QDialog):
    def __init__(self, host):
        super().__init__(host)
        self.host = host
        self.setWindowTitle(_vi("UAD 1.9.4   •   Fractal Antenna Designer Pro"))
        self.resize(1170, 740)
        self.snapshot = None
        self.loading = True
        root = QVBoxLayout(self)
        body = QHBoxLayout()
        root.addLayout(body, 1)
        pane = QWidget()
        pane.setObjectName("options")
        pane.setStyleSheet(
            "QLabel#title{background:#16466d;color:white;padding:6px;font-weight:bold} QDoubleSpinBox,QComboBox,QSpinBox{min-height:21px}"
        )
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(pane)
        scroll.setFixedWidth(334)
        body.addWidget(scroll)
        form = QFormLayout(pane)
        form.setVerticalSpacing(5)
        form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        def title(text):
            h = QLabel(_vi(text))
            h.setObjectName("title")
            form.addRow(_vi(h))

        self.values = {}

        def field(key, label, lo, hi, step, dec=4):
            w = QDoubleSpinBox()
            w.setDecimals(dec)
            w.setRange(lo, hi)
            w.setSingleStep(step)
            w.setValue(pro.DEFAULTS.get(key, 0))
            w.valueChanged.connect(self.dirty)
            self.values[key] = w
            form.addRow(_vi(label), w)

        def button(text, fn):
            b = QPushButton(_vi(text))
            b.setAutoDefault(False)
            b.clicked.connect(lambda checked=False: fn())
            return b

        title("01    Cấu trúc fractal")
        self.kind = _VN_QComboBox()
        self.kind.addItems(list(pro.LIMITS))
        form.addRow(_vi("Họ"), self.kind)
        self.order = QSpinBox()
        self.order.setRange(1, 5)
        self.order.setValue(2)
        self.order.valueChanged.connect(self.dirty)
        form.addRow(_vi("Cấp lặp"), self.order)
        field("ratio", "Hệ số thu nhỏ", 0.7, 1, 0.05)
        field("span", "Kích thước (mm)", 1, 500, 1)
        field("width", "Rộng nét (mm)", 0.01, 10, 0.01)
        field("margin", "Lề bo (mm)", 0.1, 100, 0.5)
        self.mask = QWidget()
        cells = QGridLayout(self.mask)
        cells.setContentsMargins(0, 0, 0, 0)
        cells.setSpacing(2)
        self.cells = []
        for i in range(9):
            b = QPushButton()
            b.setAutoDefault(False)
            b.setCheckable(True)
            b.setChecked(i == 4)
            b.setStyleSheet(
                "QPushButton{background:#efb259;min-height:22px;border:1px solid #916c41} QPushButton:checked{background:#226487;color:white;}"
            )
            b.toggled.connect(self.dirty)
            cells.addWidget(b, i // 3, i % 3)
            self.cells.append(b)
        self.mask_label = QLabel(_vi("Xanh = khoét"))
        form.addRow(_vi(self.mask_label), self.mask)
        self.hint = QLabel()
        self.hint.setWordWrap(True)
        form.addRow(_vi(self.hint))
        title("02    Vật liệu và tần số")
        self.material = _VN_QComboBox()
        for m in MaterialDatabase().list_materials("dielectric"):
            if 1 <= m["epsilon_r"] <= 25:
                self.material.addItem(m["name"], m)
        self.material.setCurrentText("FR4")
        form.addRow(_vi("Điện môi"), self.material)
        field("epsilon_r", "εr", 1, 25, 0.05)
        field("tan_delta", "tan δ", 0, 1, 0.001, 7)
        field("substrate_height_mm", "h (mm)", 0.01, 10, 0.1)
        field("copper_thickness_mm", "Đồng (mm)", 0.001, 1, 0.001)
        field("frequency_ghz", "f₀ (GHz)", 0.1, 60, 0.05)
        title("03    Cổng rời giữa ground và TOP")
        field("ohms", "Trở kháng (Ω)", 1, 1000, 5)
        self.auto = QCheckBox(_vi("Tự chọn điểm trên đồng"))
        self.auto.setChecked(True)
        form.addRow(_vi(self.auto))
        field("x", "X (mm)", -500, 500, 0.1, 7)
        field("y", "Y (mm)", -500, 500, 0.1, 7)
        self.auto.toggled.connect(self.feed_mode)
        self.material.currentIndexChanged.connect(self.medium)
        self.kind.currentIndexChanged.connect(self.changed)
        self.tabs = QTabWidget()
        body.addWidget(self.tabs, 1)
        self.two = PreviewCanvas(Figure(figsize=(6, 5)))
        self.three = PreviewCanvas(Figure(figsize=(6, 5)))
        self.code = QPlainTextEdit()
        self.code.setReadOnly(True)
        self.code.setLineWrapMode(QPlainTextEdit.NoWrap)
        for canvas, label in [
            (self.two, "2D   /   Chọn điểm cấp"),
            (self.three, "3D   /   Cấu trúc"),
        ]:
            canvas.enable_pointer_zoom()
            self.tabs.addTab(canvas, _vi(label))
        self.tabs.addTab(self.code, _vi("VBA   /   CST Setup"))
        self.two.mpl_connect("button_press_event", self.pick)
        self.summary = QLabel()
        self.summary.setStyleSheet("background:#143c5d;color:white;padding:7px")
        self.summary.setWordWrap(True)
        root.addWidget(self.summary)
        self.status = QLabel()
        self.status.setWordWrap(True)
        root.addWidget(self.status)
        actions = QHBoxLayout()
        root.addLayout(actions)
        self.draw = button("Dựng lại", self.rebuild)
        self.draw.setStyleSheet(
            "background:#146581;color:white;font-weight:bold;padding:7px 16px"
        )
        self.array_button = button("Array Pro…", self.open_array)
        self.save = button("Export model…", self.export)
        self.send = button("Generate in CST…", self.generate)
        for b in [
            button("Mở cấu hình…", self.open_file),
            self.draw,
            self.save,
            self.send,
            button("Đóng", self.reject),
        ]:
            actions.addWidget(b)
        self.changed()
        self.feed_mode()
        self.loading = False
        self.rebuild()

    def medium(self, *_):
        m = self.material.currentData()
        if m:
            for key in ("epsilon_r", "tan_delta"):
                self.values[key].setValue(m[key])
        self.dirty()

    def feed_mode(self, *_):
        for key in ("x", "y"):
            self.values[key].setEnabled(not self.auto.isChecked())
        self.dirty()

    def changed(self, *_):
        k = self.kind.currentText()
        self.order.setMaximum(pro.LIMITS[k])
        self.values["width"].setEnabled(k in pro.TRACES)
        self.mask.setVisible(k == "Custom")
        self.mask_label.setVisible(k == "Custom")
        self.hint.setText(
            _vi({
                "Koch": "Hệ số điều chỉnh độ cao của các đỉnh trên biên.",
                "Minkowski": "Hệ số điều chỉnh độ sâu của từng bậc gấp.",
                "Cantor": "Các khe nhỏ lặp lại ở hai dải bên.",
                "Vicsek": "Khoét bốn góc, lặp trên năm ô chữ thập.",
                "Custom": "Bấm ô để đổi trạng thái. Lặp trên các ô màu đồng.",
                "Sierpinski": "Các khe tam giác có cầu đồng ở đỉnh.",
            }.get(k, "Hệ số thu nhỏ lưới con. Cấp 1 chưa có lưới con."))
        )
        if not self.loading:
            self.auto.setChecked(True)
            self.rebuild()

    def dirty(self, *_):
        if self.loading:
            return
        self.snapshot = None
        self.array_button.setEnabled(False)
        self.save.setEnabled(False)
        self.send.setEnabled(False)
        self.code.clear()
        self.summary.setText(_vi("Chưa cập nhật • Hình trước chỉ để tham khảo"))
        self.status.setText(_vi("Nhấn Dựng lại để áp dụng thông số."))

    def settings(self):
        d = {k: w.value() for k, w in self.values.items() if k not in ("x", "y")}
        return dict(
            d,
            kind=self.kind.currentText(),
            order=self.order.value(),
            substrate=self.material.currentText(),
            mask=(
                "".join("1" if b.isChecked() else "0" for b in self.cells)
                if self.kind.currentText() == "Custom"
                else pro.DEFAULTS["mask"]
            ),
            feed=(
                None
                if self.auto.isChecked()
                else [self.values[k].value() for k in ("x", "y")]
            ),
        )

    def pick(self, e):
        if e.button != 1 or not e.inaxes or e.dblclick:
            return
        self.auto.setChecked(False)
        self.values["x"].setValue(e.xdata)
        self.values["y"].setValue(e.ydata)
        self.rebuild()

    def rebuild(self):
        self.dirty()
        try:
            p = pro.build(self.settings())
            code = pro.setup_macro(p)
            a, b = endpoints(p)
            x, y, _ = b
            render(p, False, self.two.figure)
            ax = self.two.figure.axes[0]
            ax.plot(x, y, "o", ms=8, mec="white", mfc="#db2839", zorder=8)
            ax.annotate(
                _vi("P1"),
                (x, y),
                xytext=(7, 7),
                textcoords="offset points",
                color="#a81627",
                weight="bold",
            )
            self.two.draw_idle()
            render(p, True, self.three.figure)
            self.three.figure.axes[0].plot(
                *zip(a, b), color="#db2839", marker="o", zorder=10
            )
            self.three.draw_idle()
            self.code.setPlainText(code)
            self.summary.setText(
                _vi(f'{p["fractal_recipe"]["kind"]}   •   Cấp {self.order.value()}   |   {p["slot_count"]} khe   |   P1 ({x:.5f}, {y:.5f}) mm   |   {p["fractal_recipe"]["ohms"]:g} Ω')
            )
            self.status.setText(
                _vi("Nhấp trên đồng ở 2D để đổi P1. Tần số đặt dải quét ±20%, không tự chỉnh kích thước cộng hưởng.")
            )
            self.snapshot = p
            self.array_button.setEnabled(True)
            self.save.setEnabled(True)
            self.send.setEnabled(self.host is not None)
            return True
        except Exception as exc:
            self.status.setText(_vi(str(exc)))
            return False

    def restore(self, s):
        s = pro.options(s)
        self.loading = True
        try:
            self.kind.setCurrentText(s["kind"])
            self.order.setValue(s["order"])
            if self.material.findText(s["substrate"]) < 0:
                self.material.addItem(s["substrate"])
            self.material.setCurrentText(s["substrate"])
            for key, w in self.values.items():
                if key in s:
                    w.setValue(s[key])
            for b, v in zip(self.cells, s["mask"]):
                b.setChecked(v == "1")
            self.auto.setChecked(s["feed"] is None)
            if s["feed"] is not None:
                for key, v in zip(("x", "y"), s["feed"]):
                    self.values[key].setValue(v)
        finally:
            self.loading = False
        return self.rebuild()

    def open_file(self):
        name, _ = QFileDialog.getOpenFileName(
            self,
            _vi("Mở công thức gốc • fractal.json hoặc design.json"),
            "",
            _vi("JSON (*.json)"),
        )
        if name:
            try:
                self.restore(pro.load_recipe(name))
            except Exception as exc:
                QMessageBox.warning(self, _vi("Fractal Pro"), _vi(str(exc)))

    def open_array(self):
        if self.snapshot is None:
            return
        from gui.array_pro import ArrayPro

        dlg = ArrayPro(
            self.host, "fp_" + self.kind.currentText().lower(), self.snapshot
        )
        try:
            dlg.exec()
        finally:
            dlg.deleteLater()

    def export(self):
        if self.snapshot is None:
            return
        folder = QFileDialog.getExistingDirectory(self, _vi("Chọn nơi tạo thư mục mới"))
        if not folder:
            return
        base = Path(folder) / f"{self.kind.currentText()}_L{self.order.value()}"
        dest = base
        i = 1
        while dest.exists():
            i += 1
            dest = base.with_name(base.name + f"_{i}")
        try:
            pro.export(self.snapshot, dest)
            self.status.setText(_vi(f"Đã xuất {dest}"))
        except Exception as exc:
            QMessageBox.warning(self, _vi("Export"), _vi(str(exc)))

    def generate(self):
        if self.snapshot is None or self.host is None:
            return
        file, _ = QFileDialog.getSaveFileName(
            self,
            _vi("Tạo project mới"),
            str(Path(self.host.project_dir) / f"{self.kind.currentText()}.cst"),
            _vi("CST (*.cst)"),
        )
        if not file:
            return
        try:
            target = new_path(file)
            job = pro.project(self.snapshot)
            if (
                QMessageBox.question(
                    self,
                    _vi("Fractal Pro"),
                    _vi(f"Tạo {target} với vật liệu, cấu trúc, cổng P1, biên mở và dải tần? Solver chưa chạy."),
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
                    job,
                    target,
                    Path(self.host.project_dir) / "antenna_designs",
                    self.status.setText,
                )
            finally:
                self.unsetCursor()
                self.setEnabled(True)
                self.host.sync()
            self.status.setText(_vi(result["warning"] or str(result["project"])))
        except Exception as exc:
            QMessageBox.warning(self, _vi("CST"), _vi(str(exc)))
