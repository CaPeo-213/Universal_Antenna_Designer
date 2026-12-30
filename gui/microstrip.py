"""Planar filter workbench linked to the current RF filter."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
from dataclasses import asdict
import numpy as np
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QLabel,
    QPushButton,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QFileDialog,
    QScrollArea,
    QWidget,
    QMessageBox,
)
from matplotlib.patches import Rectangle, Circle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from gui.library_views import page
from simulation import microstrip as ms, microstrip_io as io, filters as rf


def top_view(canvas, d):
    fig = canvas.figure
    fig.clear()
    ax = fig.add_subplot()
    fig.set_layout_engine("constrained")
    a, b, c, e = d["board"]
    ax.set_facecolor("#f4f8fb")
    ax.add_patch(
        Rectangle((a, c), b - a, e - c, facecolor="#207b71", edgecolor="#164e47")
    )
    for _, x, X, y, Y in d["rects"]:
        ax.add_patch(Rectangle((x, y), X - x, Y - y, color="#ffba54", lw=0))
    for x, y in d["vias"]:
        ax.add_patch(
            Circle(
                (x, y), d["s"].via / 2, facecolor="#26354b", edgecolor="#fff1c6", lw=0.8
            )
        )
    for i, (x, y) in enumerate(d["ports"], 1):
        ax.plot(x, y, "o", color="#ab2252", ms=5)
        ax.annotate(
            _vi(f"P{i}"),
            (x, y),
            xytext=(-22 if i == 1 else 6, 6),
            textcoords="offset points",
            color="#80254b",
            weight="bold",
        )
    ax.set_aspect("equal")
    ax.margins(0.09)
    ax.set(
        xlabel="X (mm)",
        ylabel="Y (mm)",
        title=f"{d['s'].kind}    /    TOP    •    {d['f0']:.3f} MHz",
    )
    canvas.draw_idle()


def view3d(canvas, d):
    fig = canvas.figure
    fig.clear()
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    a, b, c, e = d["board"]
    h, t = d["s"].h, d["s"].t
    layers = []

    def block(x, X, y, Y, z, Z, color, alpha=1):
        vs = [(i, j, k) for k in [z, Z] for j in [y, Y] for i in [x, X]]
        faces = [
            [vs[n] for n in face]
            for face in [
                (0, 1, 3, 2),
                (4, 5, 7, 6),
                (0, 1, 5, 4),
                (2, 3, 7, 6),
                (0, 2, 6, 4),
                (1, 3, 7, 5),
            ]
        ]
        obj = Poly3DCollection(
            faces,
            facecolors=color,
            alpha=alpha,
            edgecolors="#293d4b55",
            linewidths=0.32,
        )
        ax.add_collection3d(obj)
        layers.append((obj, (z + Z) / 2))

    block(a, b, c, e, -t, 0, "#be7e34")
    block(a, b, c, e, 0, h, "#268879", 0.43)
    for _, x, X, y, Y in d["rects"]:
        block(x, X, y, Y, h, h + t, "#ffb64a")
    for x, y in d["vias"]:
        ang = np.linspace(0, 2 * np.pi, 28)
        xx, yy = np.meshgrid(ang, [0, h])
        obj = ax.plot_surface(
            x + np.cos(xx) * d["s"].via / 2,
            y + np.sin(xx) * d["s"].via / 2,
            yy,
            color="#8a4c28",
        )
        layers.append((obj, 0.6 * h))
    for x, y in d["ports"]:
        ax.plot([x, x], [y, y], [0, h], color="#b92b57", lw=2, zorder=100)

    def order(*_):
        for i, (artist, _) in enumerate(
            sorted(layers, key=lambda q: q[1], reverse=ax.elev < 0)
        ):
            artist.set_zorder(i + 1)

    if hasattr(canvas, "_order"):
        canvas.mpl_disconnect(canvas._order)
    canvas._order = canvas.mpl_connect("motion_notify_event", order)
    zmax = max(h + t * 2, 0.12 * max(b - a, e - c))
    ax.set(
        xlim=(a, b),
        ylim=(c, e),
        zlim=(-t, zmax - t),
        xlabel="X (mm)",
        ylabel="Y (mm)",
        zlabel="Z (mm)",
    )
    ax.set_box_aspect((b - a, e - c, zmax))
    ax.view_init(39, -61)
    ax.set_title(_vi("PCB    /    " + d["s"].material + f"    •    h = {h:g} mm"))
    order()
    canvas.draw_idle()


def chart(canvas, d):
    fig = canvas.figure
    fig.clear()
    fig.set_layout_engine("constrained")
    ax = fig.add_subplot()
    values = ms.transmission(d)
    if values is None:
        ax.axis("off")
        ax.text(
            0.06,
            0.93,
            _vi("Mục tiêu ghép băng hẹp"),
            transform=ax.transAxes,
            weight="bold",
            fontsize=14,
            color="#175975",
        )
        ax.text(
            0.06,
            0.84,
            _vi("\n".join(f"{k}   =   {v:.6g}" for k, v in d["coupling"])),
            transform=ax.transAxes,
            va="top",
            linespacing=1.55,
        )
        ax.text(
            0.06,
            0.06,
            _vi("Khe ghép nhập tay. Dùng CST để trích hệ số ghép và S-parameters."),
            transform=ax.transAxes,
            fontsize=9,
        )
    else:
        f, a, t, _ = values
        ax.plot(f, rf.db(t), color="#047e78", lw=2, label=_vi("S21 TL"))
        ax.plot(f, rf.db(a), color="#b66823", label=_vi("S11 TL"))
        if d["s"].kind in ms.LP:
            lc = d["lc"] or rf.design(**d["p"])
            ax.plot(
                f,
                rf.db(rf.response(f, lc, d["p"]["z0"])[1]),
                "--",
                color="#684799",
                label=_vi("S21 LC"),
            )
        ax.set(
            xlabel="MHz",
            ylabel="dB",
            ylim=(-65, 3),
            title="Ước tính đường truyền không tổn hao",
        )
        ax.axvline(d["f0"], color="#506578", ls=":")
        ax.grid(alpha=0.2)
        ax.legend()
    canvas.draw_idle()


def from_rlc(p, branches):
    if p["kind"] != "LP" or len(branches) != p["n"]:
        raise ValueError("Cần nguồn LP và số nhánh đúng bằng bậc ban đầu.")
    lc = []
    for i, item in enumerate(branches):
        if i % 2 == 0 and item.mode == "S" and item.kind in ("L", "RL_CP"):
            lc.append(("S", item.l, 0))
        elif i % 2 and item.mode == "P" and item.kind in ("C", "RC_LS"):
            lc.append(("P", 0, item.c))
        else:
            raise ValueError(
                "Cần L nối tiếp xen kẽ C xuống mass. R rời chưa có quy đổi."
            )
    return lc


def launch(parent, p, stages):
    d = MicrostripDialog(parent, p, stages)
    try:
        d.exec()
    finally:
        d.deleteLater()


class MicrostripDialog(QDialog):
    def __init__(self, parent, p, stages):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD 1.8.5    •    Microstrip Filter Designer"))
        self.resize(1190, 756)
        self.base = dict(p)
        self.lc = stages if p["kind"] == "LP" else None
        self.d = None
        main = QVBoxLayout(self)
        from gui.compute import add_indicator
        self.compute_label = add_indicator(self, main)
        self.header = QLabel()
        self.header.setStyleSheet(
            "background:#164d68;color:white;font-weight:bold;padding:10px"
        )
        self.header.setWordWrap(True)
        main.addWidget(self.header)
        row = QHBoxLayout()
        main.addLayout(row, 1)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setMinimumWidth(344)
        panel = QWidget()
        scroll.setWidget(panel)
        row.addWidget(scroll)
        form = QFormLayout(panel)
        self.fields = {}
        self.lock = True
        self.source = QLabel()
        self.source.setWordWrap(True)
        form.addRow(_vi(self.source))
        defaults = asdict(ms.Spec())
        for key, label, names in [
            ("kind", "Cấu trúc", ms.NAMES),
            ("material", "Vật liệu", (*ms.MATERIALS, "Custom")),
        ]:
            box = _VN_QComboBox()
            box.addItems(names)
            box.setCurrentText(defaults[key])
            form.addRow(_vi(label), box)
            self.fields[key] = box
            box.currentTextChanged.connect(lambda _, k=key: self.change(k))
        self.fields["kind"].setCurrentText(
            {"LP": ms.LP[0], "BP": ms.BP[0], "HP": "Short Stub"}[p["kind"]]
        )
        for key, label, lo, hi, step in [
            ("er", "εr", 1.01, 25, 0.01),
            ("loss", "tan δ", 0, 0.2, 0.0001),
            ("h", "Điện môi (mm)", 0.02, 10, 0.01),
            ("t", "Đồng (mm)", 0.001, 1, 0.005),
            ("line_z", "Z cộng hưởng (Ω)", 10, 180, 1),
            ("high_z", "Z cao (Ω)", 15, 200, 5),
            ("low_z", "Z thấp (Ω)", 5, 100, 1),
            ("gap", "Khe ghép (mm)", 0.001, 30, 0.05),
            ("feed_gap", "Khe cấp (0 = theo khe ghép)", 0, 30, 0.05),
            ("fold", "Khe trong U (mm)", 0.001, 50, 0.1),
            ("via", "Ø via (mm)", 0.01, 5, 0.05),
            ("feed", "Dài feed (mm)", 0.05, 100, 0.5),
            ("margin", "Lề Y (mm)", 0.05, 100, 0.5),
            ("scale", "Hệ số dài", 0.2, 3, 0.01),
            ("minimum", "Giới hạn DFM (mm)", 0.01, 3, 0.01),
        ]:
            w = QDoubleSpinBox()
            w.setDecimals(5)
            w.setRange(lo, hi)
            w.setSingleStep(step)
            w.setValue(defaults[key])
            w.setKeyboardTracking(False)
            form.addRow(_vi(label), w)
            self.fields[key] = w
            w.valueChanged.connect(lambda _, k=key: self.change(k))
        self.tabs = QTabWidget()
        row.addWidget(self.tabs, 1)
        self.views = [
            page(self.tabs, k) for k in ["PCB 2D", "PCB 3D", "Đáp tuyến / ghép"]
        ]
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(
            _labels(["Đoạn", "Z (Ω)", "W (mm)", "L (mm)", "Góc (°)"])
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabs.addTab(self.table, _vi("Kích thước"))
        self.note = QLabel()
        self.note.setWordWrap(True)
        main.addWidget(self.note)
        bar = QHBoxLayout()
        main.addLayout(bar)

        def btn(text, fn):
            w = QPushButton(_vi(text))
            w.setAutoDefault(False)
            w.clicked.connect(lambda *_: fn())
            bar.addWidget(w)
            return w

        btn("Mở microstrip.json…", self.restore)
        btn("Dựng lại", self.rebuild)
        bar.addStretch()
        self.tune = btn("Tối ưu CST • S11 / S21…", self.optimize)
        self.save = btn("Xuất PCB / DXF / VBA…", self.export)
        self.save.setStyleSheet(
            "background:#126c80;color:white;padding:8px;font-weight:bold"
        )
        btn("Đóng", self.reject)
        self.lock = False
        self.rebuild()

    def change(self, k):
        if self.lock:
            return
        self.lock = True
        name = self.fields["material"].currentText()
        if k == "material" and name in ms.MATERIALS:
            for i, v in zip(("er", "loss", "h"), ms.MATERIALS[name]):
                self.fields[i].setValue(v)
        elif k in ("er", "loss", "h"):
            self.fields["material"].setCurrentText("Custom")
        self.lock = False
        self.rebuild()

    def rebuild(self):
        kind = self.fields["kind"].currentText()
        for k, ok in [
            ("gap", kind in ms.BP),
            ("feed_gap", kind in ms.BP),
            ("fold", kind == "Hairpin"),
            ("via", kind in ("Interdigital", "Short Stub")),
            ("line_z", kind not in ms.LP),
            ("high_z", kind in ms.LP),
            ("low_z", kind in ms.LP),
        ]:
            self.fields[k].setEnabled(ok)
        p = dict(self.base)
        self.source.setText(
            _vi(f"Nguồn {p['kind']}   •   n = {p['n']}   •   {p['z0']:g} Ω\n{p['low']:g} – {p['high']:g} MHz   |   {p['family']}")
        )
        self.d = None
        self.save.setEnabled(False)
        self.tune.setEnabled(False)
        self.table.setRowCount(0)
        try:
            if kind in ms.BP and p["kind"] != "BP":
                raise ValueError(
                    "Đổi loại lọc sang BP ở cửa sổ RF Filters để tạo mạch ghép."
                )
            if kind in ms.LP and p["kind"] != "LP":
                raise ValueError("Chọn LP ở RF Filters để chuyển giá trị LC.")
            s = ms.Spec(
                **{
                    k: w.currentText() if isinstance(w, QComboBox) else w.value()
                    for k, w in self.fields.items()
                }
            )
            d = ms.build(p, s, self.lc)
            for canvas, fn in zip(self.views, [top_view, view3d, chart]):
                fn(canvas, d)
            self.table.setRowCount(len(d["rows"]))
            for i, r in enumerate(d["rows"]):
                for j, value in enumerate(r):
                    self.table.setItem(
                        i,
                        j,
                        QTableWidgetItem(
                            value if isinstance(value, str) else f"{value:.6g}"
                        ),
                    )
            x, X, y, Y = d["board"]
            self.header.setText(
                _vi(f"{kind}   •   PCB {X-x:.3f} × {Y-y:.3f} mm   •   W feed {d['rows'][-1][2]:.4f} mm   •   εeff {d['ef0']:.4f}   •   λg {d['wave0']:.3f} mm")
            )
            self.note.setText(_vi("   •   ".join(d["notes"])))
            self.d = d
            self.save.setEnabled(True)
            self.tune.setEnabled(True)
        except Exception as ex:
            self.header.setText(_vi("Kiểm tra thông số"))
            self.note.setText(_vi(str(ex)))
            for canvas in self.views:
                canvas.figure.clear()
                canvas.draw_idle()

    def optimize(self):
        from gui.filter_tune import TuneDialog

        if self.d:
            dlg = TuneDialog(self, self.d)
            if dlg.exec() and dlg.chosen:
                self.load_design(dlg.chosen)
            dlg.deleteLater()

    def restore(self):
        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Mở thiết kế PCB"), "", _vi("JSON (*.json)")
        )
        if not path:
            return
        self.load_design(path)

    def load_design(self, path):
        try:
            d = io.load(path)
            self.lock = True
            self.base = d["p"]
            self.lc = d["lc"]
            for k, v in asdict(d["s"]).items():
                w = self.fields[k]
                if isinstance(w, QComboBox):
                    w.setCurrentText(v)
                else:
                    w.setValue(v)
            self.rebuild()
        except Exception as ex:
            QMessageBox.warning(self, _vi("Microstrip"), _vi(str(ex)))
        finally:
            self.lock = False

    def export(self):
        if not self.d:
            return
        directory = QFileDialog.getExistingDirectory(self, _vi("Chọn nơi tạo thư mục PCB"))
        if not directory:
            return
        try:
            base = Path(directory) / ("PCB_" + self.d["s"].kind.replace(" ", "_"))
            root = base
            n = 1
            while root.exists():
                n += 1
                root = base.with_name(base.name + "_" + str(n))
            io.save(root, self.d)
            for name, canvas in zip(("layout", "pcb3d", "estimate"), self.views):
                canvas.figure.savefig(root / (name + ".png"), dpi=160)
            self.note.setText(_vi("Đã lưu " + str(root)))
        except Exception as ex:
            QMessageBox.warning(self, _vi("Export"), _vi(str(ex)))
