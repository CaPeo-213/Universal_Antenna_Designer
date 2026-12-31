"""LC filter workbench. Edits only replace numeric component values."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
import json
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLabel,
    QDoubleSpinBox,
    QComboBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFileDialog,
    QTabWidget,
)
from gui.library_views import page
from simulation import filters as rf


def diagram(c, stages):
    fig = c.figure
    fig.clear()
    ax = fig.add_subplot()
    ax.axis("off")
    ax.set_aspect("equal")

    def line(x, y, col="#234760"):
        ax.plot(x, y, c=col, lw=1.7)

    def draw(x, y, vert, k, i):
        def stroke(u, v):
            u, v = np.array(u), np.array(v)
            line(x + v if vert else x + u, y - u if vert else y + v, "#007e82")

        if k == "C":
            stroke([-0.5, -0.06], [0, 0])
            stroke([0.06, 0.5], [0, 0])
            for h in (-0.06, 0.06):
                stroke([h, h], [-0.23, 0.23])
        else:
            u = np.linspace(-0.5, 0.5, 160)
            stroke(u, 0.19 * abs(np.sin(4 * np.pi * u)))
        ax.text(
            x + (0.29 if vert else 0),
            y + (0.75 if vert else 0.4),
            _vi(k + str(i)),
            ha="center",
            fontsize=9,
        )

    x = 0
    ax.text(-0.25, 0, "Vào", ha="right", va="center")
    for i, (mode, l, cap) in enumerate(stages, 1):
        ks = [k for k, val in [("L", l), ("C", cap)] if val]
        if mode == "S":
            for k in ks:
                line([x, x + 0.4], [0, 0])
                draw(x + 0.9, 0, False, k, i)
                line([x + 1.4, x + 1.8], [0, 0])
                x += 1.8
        else:
            line([x, x + 2.4], [0, 0])
            for j, k in enumerate(ks):
                u = x + 1.2 + (j - (len(ks) - 1) / 2) * 1.25
                ax.scatter(u, 0, color="#234760", s=16)
                line([u, u], [0, -1.1])
                draw(u, -1.6, True, k, i)
                line([u, u], [-2.1, -2.7])
                for r in range(3):
                    h = 0.3 - r * 0.1
                    line([u - h, u + h], [-2.7 - r * 0.12] * 2)
            x += 2.4
    ax.text(x + 0.25, 0, "Ra", va="center")
    ax.set(xlim=(-1.5, x + 1.8), ylim=(-3.5, 1.2))
    c.draw_idle()


class FilterDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD 1.9.4   •   RF Filter Designer Pro"))
        self.resize(1150, 680)
        main = QVBoxLayout(self)
        from gui.compute import add_indicator
        self.compute_label = add_indicator(self, main)
        body = QHBoxLayout()
        main.addLayout(body, 1)
        left = QVBoxLayout()
        body.addLayout(left)
        form = QFormLayout()
        left.addLayout(form)
        self.w = {}

        def combo(k, label, names, values):
            box = _VN_QComboBox()
            for name, value in zip(names, values):
                box.addItem(name, value)
            form.addRow(_vi(label), box)
            self.w[k] = box
            return box

        self.band = combo(
            "band",
            "Thư viện (MHz)",
            ["Tùy chỉnh"] + [f"{a} – {b}" for a, b in rf.BANDS],
            [None, *rf.BANDS],
        )
        self.band.setCurrentIndex(1)
        combo(
            "kind",
            "Loại",
            ["Thông dải • BP", "Thông thấp • LP", "Thông cao • HP"],
            rf.KINDS,
        )
        combo("family", "Họ lọc", rf.FAMILIES, rf.FAMILIES)
        combo(
            "n", "Bậc prototype", map(str, range(1, 10)), range(1, 10)
        ).setCurrentIndex(2)
        for k, label, val, lo, hi in [
            ("low", "Biên dưới / HP (MHz)", 758, 0.001, 1e6),
            ("high", "Biên trên / LP (MHz)", 788, 0.001, 1e6),
            ("z0", "Z₀ (Ω)", 50, 1, 1000),
            ("ripple", "Ripple (dB)", 0.5, 0.01, 3),
        ]:
            w = QDoubleSpinBox()
            w.setDecimals(4)
            w.setRange(lo, hi)
            w.setValue(val)
            w.setKeyboardTracking(False)
            self.w[k] = w
            form.addRow(_vi(label), w)
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(_labels(["Nhánh", "L (nH)", "C (pF)"]))
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setMinimumWidth(345)
        self.table.setMaximumWidth(395)

        def btn(l, name, fn):
            b = QPushButton(_vi(name))
            b.setAutoDefault(False)
            b.clicked.connect(lambda *_: fn())
            l.addWidget(b)
            return b

        btn(left, "Tổng hợp lại LC", self.calculate)
        left.addWidget(self.table)
        btn(left, "Áp dụng giá trị đã sửa", self.manual)
        right = QVBoxLayout()
        body.addLayout(right, 1)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        self.summary.setStyleSheet(
            "background:#e6f2f4;color:#15495d;font-weight:bold;padding:9px"
        )
        right.addWidget(self.summary)
        tabs = QTabWidget()
        right.addWidget(tabs, 1)
        self.graph = page(tabs, "S21 / S11")
        self.circuit = page(tabs, "Sơ đồ LC")
        foot = QHBoxLayout()
        main.addLayout(foot)
        self.status = QLabel()
        self.status.setWordWrap(True)
        foot.addWidget(self.status, 1)
        btn(foot, "Mở filter.json…", self.restore)
        self.save = btn(foot, "Xuất S2P / SPICE / BOM…", self.export)
        self.ms_button = btn(foot, "Microstrip…", self.open_ms)
        self.pro_button = btn(foot, "Linh kiện Pro…", self.open_pro)
        self.pro_button.setStyleSheet(
            "background:#15647a;color:white;padding:7px 12px;font-weight:bold"
        )
        self.table.itemChanged.connect(self.dirty)
        self.band.currentIndexChanged.connect(self.preset)
        for k, w in self.w.items():
            if k == "band":
                continue
            signal = (
                w.currentIndexChanged if isinstance(w, QComboBox) else w.valueChanged
            )
            signal.connect(lambda _, key=k: self.change(key))
        self.calculate()

    def preset(self, *_):
        if self.band.currentData():
            for k, v in zip(("low", "high"), self.band.currentData()):
                self.w[k].blockSignals(True)
                self.w[k].setValue(v)
                self.w[k].blockSignals(False)
            self.calculate()

    def change(self, key):
        if key in ("low", "high"):
            self.band.setCurrentIndex(0)
        self.calculate()

    def dirty(self, *_):
        self.save.setEnabled(False)
        self.pro_button.setEnabled(False)
        self.ms_button.setEnabled(False)
        self.status.setText(
            _vi("Áp dụng bảng trước khi xuất. Đổi thông số sẽ tính lại linh kiện.")
        )
        self.summary.setText(_vi("Chưa cập nhật"))
        for c in [self.graph, self.circuit]:
            c.figure.clear()
            c.draw_idle()

    def calculate(self, custom=None):
        self.dirty()
        self.table.setRowCount(0)
        self.p = {
            k: (w.currentData() if isinstance(w, QComboBox) else w.value())
            for k, w in self.w.items()
            if k != "band"
        }
        self.w["low"].setEnabled(self.p["kind"] != "LP")
        self.w["high"].setEnabled(self.p["kind"] != "HP")
        self.w["ripple"].setEnabled(self.p["family"] != "Butterworth")
        try:
            ideal = rf.design(**self.p)
            self.table.blockSignals(True)
            self.table.setRowCount(len(ideal))
            for i, (mode, l, c) in enumerate(ideal):
                for j, v in enumerate((mode, l, c)):
                    item = QTableWidgetItem(
                        ("Nối tiếp" if mode == "S" else "Song song")
                        if not j
                        else (f"{(custom[i][j] if custom else v):.9g}" if v else "—")
                    )
                    if not j or not v:
                        item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.table.setItem(i, j, item)
            self.manual()
        except Exception as ex:
            self.status.setText(_vi(str(ex)))
        finally:
            self.table.blockSignals(False)

    def manual(self):
        self.dirty()
        try:
            p = self.p

            def val(i, j):
                t = self.table.item(i, j).text().replace(",", ".")
                if t == "—" and not (self.table.item(i, j).flags() & Qt.ItemIsEditable):
                    return 0.0
                if not 0 < float(t) < 1e14:
                    raise ValueError("Cần giá trị linh kiện dương.")
                return float(t)

            self.stages = [
                (m, val(i, 1), val(i, 2)) for i, (m, _, _) in enumerate(rf.design(**p))
            ]
            f = rf.grid(**p)
            a, t, _ = rf.response(f, self.stages, p["z0"])
            fig = self.graph.figure
            ax = fig.add_subplot()
            fig.subplots_adjust(0.13, 0.16, 0.96, 0.92)
            ax.grid(alpha=0.2)
            ax.plot(f, rf.db(t), label=_vi("S21"), color="#117878", lw=2)
            ax.plot(f, rf.db(a), label=_vi("S11"), color="#c27620")
            lo, hi = p["low"], p["high"]
            edges = [lo, hi] if p["kind"] == "BP" else [hi if p["kind"] == "LP" else lo]
            if len(edges) == 2:
                ax.axvspan(lo, hi, color="#36a498", alpha=0.09)
            else:
                ax.set_xscale("log")
            for e in edges:
                ax.axvline(e, ls=":", color="#476279")
            ax.legend(loc="lower right")
            ax.set(xlabel="MHz", ylabel="dB", ylim=(-85, 3), xlim=(f.min(), f.max()))
            self.graph.draw_idle()
            diagram(self.circuit, self.stages)
            self.summary.setText(
                _vi(p["family"]
                + "   •   "
                + p["kind"]
                + "   •   "
                + str(len(list(rf.parts(self.stages))))
                + " linh kiện\nS21   "
                + "    |    ".join(
                    f"{e:g} MHz   {rf.db(t[np.searchsorted(f,e)]):.3f} dB"
                    for e in edges
                ))
            )
            self.status.setText(
                _vi("Mô hình LC lý tưởng. Đổi thông số sẽ thay bảng sửa tay. Cần kiểm tra Q, SRF và ký sinh PCB trước khi chế tạo.")
            )
            self.save.setEnabled(True)
            self.pro_button.setEnabled(True)
            self.ms_button.setEnabled(True)
        except Exception as ex:
            self.status.setText(_vi(str(ex)))

    def open_ms(self):
        from gui.microstrip import launch

        launch(self, self.p, self.stages)

    def open_pro(self):
        from gui.filter_pro import ProDialog

        d = ProDialog(self, self.p, self.stages)
        try:
            d.exec()
        finally:
            d.deleteLater()

    def restore(self):
        f, _ = QFileDialog.getOpenFileName(self, _vi("Filter"), "", _vi("JSON (*.json)"))
        if not f:
            return
        try:
            d = json.loads(Path(f).read_text(encoding="utf8"))
            p = d["parameters"]
            ideal = rf.design(**p)
            if len(ideal) != len(d["stages"]) or set(p) != set(self.p):
                raise ValueError("Sai cấu hình lọc")
            self.band.setCurrentIndex(0)
            for k, v in p.items():
                w = self.w[k]
                w.blockSignals(True)
                try:
                    if isinstance(w, QComboBox):
                        w.setCurrentIndex(w.findData(v))
                    else:
                        w.setValue(v)
                finally:
                    w.blockSignals(False)
            self.calculate(d["stages"])
        except Exception as ex:
            self.status.setText(_vi(str(ex)))

    def export(self):
        directory = QFileDialog.getExistingDirectory(self, _vi("Tạo thư mục lọc"))
        if not directory:
            return
        try:
            base = Path(directory) / ("Filter_" + self.p["kind"])
            path = base
            i = 1
            while path.exists():
                i += 1
                path = base.with_name(base.name + "_" + str(i))
            rf.save(path, self.p, self.stages)
            for c, k in [(self.graph, "response"), (self.circuit, "schematic")]:
                c.figure.savefig(path / (k + ".png"), dpi=150)
            self.status.setText(_vi(str(path)))
        except Exception as ex:
            self.status.setText(_vi(str(ex)))
