"""Offline lumped matching workbench."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
import json
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QDoubleSpinBox,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QComboBox,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QFileDialog,
    QHeaderView,
    QWidget,
    QScrollArea,
)
from gui.library_views import page, BG
from simulation import matching as rf


def plot(canvas, smith, f, g, h, i):
    fig = canvas.figure
    fig.clear()
    ax = fig.add_subplot()
    fig.subplots_adjust(0.14, 0.16, 0.95, 0.9)
    ax.set_facecolor(BG)
    if smith:
        ax.set_aspect("equal")
        u = np.linspace(-1.57, 1.57, 700)
        for r in [0, 0.2, 0.5, 1, 2, 5]:
            arc = rf.gamma(r + 1j * np.tan(u), 1)
            ax.plot(arc.real, arc.imag, color="#ccdae1", lw=0.9)
            ax.text((r - 1) / (r + 1), 0.025, _vi(str(r)), fontsize=8, color="#527283")
        for x in [0.2, 0.5, 1, 2, 5]:
            for sign in [-1, 1]:
                arc = rf.gamma(np.r_[0, np.logspace(-4, 4, 400)] + 1j * x * sign, 1)
                ax.plot(arc.real, arc.imag, color="#ccdae1", lw=0.9)
                ax.text(
                    1.08 * arc.real[0],
                    1.08 * arc.imag[0],
                    _vi(f"{x*sign:g}j"),
                    ha="center",
                    va="center",
                    fontsize=8,
                )
        ax.axhline(0, color="#abbcc6", lw=0.8)
        ax.set(xlim=(-1.18, 1.18), ylim=(-1.18, 1.18))
        ax.axis("off")
    else:
        ax.set(xlabel="GHz", ylabel="S11 (dB)", ylim=(-65, 2))
        ax.grid(color="#dce6eb")
        ax.axhline(-10, ls="--", c="#aa5662")
        ax.axvline(f[i], c="#536c7c", ls=":")
    for v, color, name in [(g, "#c27620", "Tải"), (h, "#007e82", "Sau phối hợp")]:
        x, y = (v.real, v.imag) if smith else (f, np.maximum(-65, rf.db(v)))
        ax.plot(x, y, color=color, lw=2, label=_vi(name))
        ax.scatter(x[i], y[i], s=46, color=color, zorder=4)
    ax.legend(loc="lower center" if smith else "lower right", ncol=2, fontsize=8)
    ax.set_title(
        _vi("Smith  •  z = Z / Z₀" if smith else "S11   /   giới hạn hiển thị −65 dB"),
        color="#1e4658",
    )
    canvas.draw_idle()


class MatchingDialog(QDialog):
    def __init__(self, host=None, frequency=3.8):
        super().__init__(host)
        self.setWindowTitle(_vi("UAD 1.9.4   •   Matching Network Designer"))
        self.resize(1080, 685)
        self.source = None
        self.record = None
        main = QVBoxLayout(self)
        from gui.compute import add_indicator
        self.compute_label = add_indicator(self, main)
        row = QHBoxLayout()
        main.addLayout(row)

        def btn(l, name, fn):
            b = QPushButton(_vi(name))
            b.setAutoDefault(False)
            b.clicked.connect(lambda *_: fn())
            l.addWidget(b)
            return b

        btn(row, "Nạp S1P / CSV…", self.read)
        btn(row, "Tải nhập tay", lambda: self.source_mode(None))
        btn(row, "Mở matching.json…", self.restore)
        row.addStretch()
        self.save = btn(row, "Xuất kết quả…", self.export)
        body = QHBoxLayout()
        main.addLayout(body, 1)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setMinimumWidth(324)
        panel = QWidget()
        scroll.setWidget(panel)
        body.addWidget(scroll)
        left = QVBoxLayout(panel)
        self.origin = QLabel()
        self.origin.setWordWrap(True)
        left.addWidget(self.origin)
        form = QFormLayout()
        left.addLayout(form)
        self.fields = {}
        for k, title, val, lo in [
            ("f0", "f₀ (GHz)", frequency, 0.000001),
            ("ref", "Z₀ (Ω)", 50, 0.000001),
            ("r", "R tải (Ω)", 25, 0.000001),
            ("x", "X tải (Ω)", -15, -1e6),
            ("span", "Quét ± (%)", 30, 0.01),
            ("q", "Q thiết kế π / T", 2, 0.01),
        ]:
            w = QDoubleSpinBox()
            w.setDecimals(7 if k == "f0" else 5)
            w.setRange(lo, {"span": 95, "q": 100, "f0": 10000}.get(k, 1e6))
            w.setValue(val)
            w.setSingleStep(0.05 if k == "f0" else 1.0)
            w.valueChanged.connect(self.dirty)
            form.addRow(_vi(title), w)
            self.fields[k] = w
        self.kind = _VN_QComboBox()
        self.kind.addItems(["L", "π", "T"])
        form.addRow(_vi("Kiểu mạng"), self.kind)
        self.kind.currentIndexChanged.connect(self.dirty)
        b = btn(left, "Tính mạng phối hợp", self.calculate)
        b.setStyleSheet("background:#126883;color:white;padding:8px;font-weight:bold")
        self.options = _VN_QComboBox()
        self.options.currentIndexChanged.connect(self.choose)
        left.addWidget(self.options)
        left.addWidget(QLabel(_vi("Thứ tự từ nguồn đến anten")))
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(_labels(["Cách mắc", "Phần tử", "Giá trị"]))
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setMinimumHeight(125)
        self.table.setMaximumHeight(150)
        self.table.itemChanged.connect(self.edited)
        left.addWidget(self.table)
        self.apply = btn(left, "Áp dụng giá trị linh kiện", self.manual)
        left.addStretch()
        right = QVBoxLayout()
        body.addLayout(right, 1)
        self.result = QLabel()
        self.result.setStyleSheet(
            "background:#e6f2f4;color:#13465c;font-weight:bold;padding:10px"
        )
        self.result.setWordWrap(True)
        right.addWidget(self.result)
        self.tabs = QTabWidget()
        right.addWidget(self.tabs, 1)
        self.plots = [page(self.tabs, x) for x in ["S11", "Smith Chart"]]
        self.diagram = page(self.tabs, "Sơ đồ mạch")
        self.status = QLabel()
        self.status.setWordWrap(True)
        main.addWidget(self.status)
        self.source_mode(None)
        self.calculate()

    def dirty(self, *_):
        self.fields["q"].setEnabled(self.kind.currentText() != "L")
        self.options.clear()
        self.table.setRowCount(0)
        self.apply.setEnabled(False)
        self.edited()

    def edited(self, *_):
        self.record = None
        self.save.setEnabled(False)
        self.result.setText(_vi("Dữ liệu đã thay đổi"))
        for c in [*self.plots, self.diagram]:
            c.figure.clear()
            c.draw_idle()
        self.status.setText(_vi("Áp dụng linh kiện hoặc tính lại trước khi xuất."))

    def source_mode(self, data):
        self.source = data
        for k in ["r", "x", "span"]:
            self.fields[k].setEnabled(data is None)
        self.origin.setText(
            _vi("Tải Z cố định theo tần số"
            if data is None
            else f"Tải từ file  •  {len(data)} điểm\n{data[0,0]:g} – {data[-1,0]:g} GHz")
        )
        self.dirty()

    def calculate(self, custom=None):
        self.dirty()
        try:
            s = {k: w.value() for k, w in self.fields.items()}
            s["kind"] = self.kind.currentText()
            data = self.source
            s["manual"] = data is None
            if data is None:
                f = s["f0"] * (1 + np.linspace(-1, 1, 601) * s["span"] / 100)
                data = np.c_[f, np.full(len(f), s["r"]), np.full(len(f), s["x"])]
            f, z, i = rf.sweep(data, s["f0"])
            self.nets = rf.synthesize(z[i], s["ref"], s["f0"], s["kind"], s["q"])
            self.state = (s, data, f, z, i)
            labels = [
                f"Nghiệm {j+1}   •   "
                + (" – ".join(k for m, k, v in net) or "Nối thẳng")
                for j, net in enumerate(self.nets)
            ]
            if custom is not None:
                if len(custom) > 3:
                    raise ValueError("Mạng tối đa 3 phần tử")
                rf.transform(f, z, custom)
                labels.insert(0, "Giá trị đã lưu")
                self.nets.insert(0, custom)
            self.options.addItems(labels)
        except Exception as ex:
            self.status.setText(_vi(str(ex)))

    def choose(self, j):
        if j < 0:
            return
        net = self.nets[j]
        self.table.blockSignals(True)
        self.table.setRowCount(len(net))
        for i, (mode, k, v) in enumerate(net):
            for col, value in enumerate(
                [
                    "Nối tiếp" if mode == "S" else "Song song",
                    "L (nH)" if k == "L" else "C (pF)",
                    f"{v:.12g}",
                ]
            ):
                item = QTableWidgetItem(value)
                if col != 2:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(i, col, item)
        self.table.blockSignals(False)
        self.apply.setEnabled(bool(net))
        self.manual()

    def manual(self):
        try:
            s, data, f, z, i = self.state
            net = [
                (m, k, float(self.table.item(r, 2).text().replace(",", ".")))
                for r, (m, k, _) in enumerate(self.nets[self.options.currentIndex()])
            ]
            v = rf.transform(f, z, net)
            g, h = [rf.gamma(a, s["ref"]) for a in [z, v]]
            schematic(self.diagram, net, s["ref"], z[i])
            for j, c in enumerate(self.plots):
                plot(c, j, f, g, h, i)
            b = rf.band(f, rf.db(h), i)
            bw = f"{b[0]:.5g} – {b[1]:.5g} GHz" if b else "Chưa đạt"
            vs = (1 + abs(h[i])) / max(1e-15, 1 - abs(h[i]))
            self.result.setText(
                _vi(f"{f[i]:g} GHz   •   Z tải {z[i]:.3f} Ω   →   Zin {v[i]:.3f} Ω\nS11  {rf.db(g[i]):.2f} → {rf.db(h[i]):.2f} dB    |    VSWR {vs:.3f}    |    Dải −10 dB trong miền quét   {bw}")
            )
            self.record = (data, s, net)
            self.save.setEnabled(True)
            self.status.setText(
                _vi("L/C lý tưởng   •   S11 tối thiểu hiển thị số −160 dB   •   Dùng dữ liệu phức từ CST hoặc VNA để xét tải theo tần số.")
            )
        except Exception as ex:
            self.edited()
            self.status.setText(_vi(str(ex)))

    def read(self):
        path, _ = QFileDialog.getOpenFileName(
            self, _vi("S11 phức hoặc GHz,R,X"), "", _vi("Data (*.s1p *.S1P *.csv)")
        )
        if not path:
            return
        try:
            data = rf.read_load(path)
            self.source_mode(data)
            if not data[0, 0] <= self.fields["f0"].value() <= data[-1, 0]:
                self.fields["f0"].setValue(data[len(data) // 2, 0])
            self.calculate()
        except Exception as ex:
            self.status.setText(_vi("Không nạp được file. " + str(ex)))

    def restore(self):
        path, _ = QFileDialog.getOpenFileName(self, _vi("Mở mạng"), "", _vi("JSON (*.json)"))
        if not path:
            return
        try:
            d = json.loads(Path(path).read_text(encoding="utf8"))
            if d["format"] != "uad-match-1":
                raise ValueError("Sai định dạng")
            s = d["settings"]
            data = rf.validate(d["data"])
            rf.transform(data[:, 0], data[:, 1] + 1j * data[:, 2], d["network"])
            if s["kind"] not in ("L", "π", "T") or not all(
                w.minimum() <= s[k] <= w.maximum() for k, w in self.fields.items()
            ):
                raise ValueError("Sai thông số")
            self.source_mode(None if s["manual"] else data)
            for k, w in self.fields.items():
                w.setValue(s[k])
            self.kind.setCurrentText(s["kind"])
            self.calculate(d["network"])
        except Exception as ex:
            self.status.setText(_vi("Không mở được mạng. " + str(ex)))

    def export(self):
        if self.record is None:
            return
        path = QFileDialog.getExistingDirectory(self, _vi("Chọn nơi tạo thư mục Matching"))
        if not path:
            return
        try:
            folder = Path(path) / "Matching"
            j = 1
            while folder.exists():
                j += 1
                folder = Path(path) / f"Matching_{j}"
            rf.export(folder, *self.record)
            self.diagram.figure.savefig(folder / "circuit.png", dpi=150)
            for c, name in zip(self.plots, ["S11", "Smith"]):
                c.figure.savefig(folder / (name + ".png"), dpi=150)
            self.status.setText(_vi("Đã lưu " + str(folder)))
        except Exception as ex:
            self.status.setText(_vi(str(ex)))


def schematic(c, net, ref, z):
    fig = c.figure
    fig.clear()
    ax = fig.add_subplot()
    ax.set_facecolor(BG)
    ax.set_aspect("equal")
    ax.axis("off")

    def line(x, y, color="#173e58"):
        ax.plot(x, y, color=color, lw=2)

    def part(x, y, vertical, k):
        def draw(u, v):
            u, v = np.asarray(u), np.asarray(v)
            line(x + v if vertical else x + u, y - u if vertical else y + v, "#067f81")

        if k == "L":
            u = np.linspace(-0.5, 0.5, 150)
            draw(u, 0.21 * np.abs(np.sin(4 * np.pi * (u + 0.5))))
        else:
            draw([-0.5, -0.08], [0, 0])
            draw([0.08, 0.5], [0, 0])
            for d in [-0.08, 0.08]:
                draw([d, d], [-0.32, 0.32])

    x = 0
    ax.text(0, 0.55, _vi(f"Z₀\n{ref:g} Ω"), ha="center", weight="bold")
    ax.scatter(0, 0, color="#123952")
    for j, (mode, k, n) in enumerate(net, 1):
        label = f"{k}{j}  {n:.5g} " + ("nH" if k == "L" else "pF")
        if mode == "S":
            line([x, x + 0.9], [0, 0])
            part(x + 1.4, 0, False, k)
            line([x + 1.9, x + 2.8], [0, 0])
            ax.text(x + 1.4, 0.55, _vi(label), ha="center", fontsize=9)
            x += 2.8
        else:
            line([x, x + 1.3], [0, 0])
            x += 1.3
            ax.scatter(x, 0, color="#123952", zorder=5)
            line([x, x], [0, -0.6])
            part(x, -1.1, True, k)
            line([x, x], [-1.6, -2.2])
            for i in range(3):
                w = 0.38 - 0.12 * i
                line([x - w, x + w], [-2.2 - 0.12 * i] * 2)
            ax.text(x, -2.95, _vi(label), ha="center", fontsize=9)
            line([x, x + 1.3], [0, 0])
            x += 1.3
    line([x, x + 1.6], [0, 0])
    ax.scatter(x + 1.6, 0, color="#c27620", zorder=5)
    ax.text(x + 1.6, 0.55, _vi(f"Anten\n{z:.2f} Ω"), ha="center", weight="bold")
    ax.set(xlim=(-0.9, x + 3), ylim=(-3.5, 1.8))
    c.draw_idle()
