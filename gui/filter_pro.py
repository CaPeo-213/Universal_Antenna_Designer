"""Nonideal RF filter editor, working on an independent copy of the nominal filter."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
from dataclasses import replace
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QDialog,
    QPushButton,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QComboBox,
    QTabWidget,
    QFileDialog,
    QDoubleSpinBox,
    QSpinBox,
    QHeaderView,
)
from gui.library_views import page
from simulation import filter_pro as pro, filters as rf


def graph(canvas, p, data):
    f = data["f"]
    fig = canvas.figure
    fig.clear()
    fig.set_layout_engine("constrained")
    ax = fig.add_subplot()
    ax.set_facecolor("#f5f9fc")
    ax.grid(alpha=0.18)
    for key, name, col, style in [
        ("t0", "S21 gốc", "#657c90", "--"),
        ("t1", "S21 chọn LC", "#cb8523", "-."),
        ("t", "S21 có tổn hao", "#007a76", "-"),
        ("a", "S11 có tổn hao", "#915ba5", ":"),
    ]:
        ax.plot(
            f,
            rf.db(data[key]),
            style,
            color=col,
            lw=2.2 if key == "t" else 1.45,
            label=_vi(name),
        )
    if data["mc"] is not None:
        ax.fill_between(f, *data["mc"], color="#11857e", alpha=0.18, label=_vi("P05–P95"))
    if p["kind"] == "BP":
        ax.axvspan(p["low"], p["high"], alpha=0.06, color="#007a76")
    else:
        ax.set_xscale("log")
        ax.axvline(
            p["low"] if p["kind"] == "HP" else p["high"], color="#4c6681", ls=":"
        )
    ax.set(xlim=(f[0], f[-1]), ylim=(-85, 3), xlabel="MHz", ylabel="dB")
    ax.legend(loc="lower center", ncol=3, fontsize=8)
    canvas.draw_idle()


class ProDialog(QDialog):
    def __init__(self, parent, p, stages):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD 1.8.5   •   RF Filter Designer Pro"))
        self.resize(1190, 770)
        self.p, self.stages = dict(p), list(stages)
        self.library = pro.catalog()
        self.data = None
        main = QVBoxLayout(self)
        from gui.compute import add_indicator
        self.compute_label = add_indicator(self, main)
        self.title = QLabel()
        self.title.setWordWrap(True)
        self.title.setStyleSheet(
            "background:#154d69;color:white;padding:9px;font-weight:bold"
        )
        main.addWidget(self.title)
        bar = QHBoxLayout()
        main.addLayout(bar)

        def button(row, label, fn):
            b = QPushButton(_vi(label))
            b.setAutoDefault(False)
            b.clicked.connect(lambda *_: fn())
            row.addWidget(b)
            return b

        self.series = _VN_QComboBox()
        self.series.addItems(["LC", *pro.SERIES])
        self.series.setCurrentText("E24")
        bar.addWidget(self.series)
        button(
            bar,
            "Làm tròn từ gốc",
            lambda: self.set_parts(
                pro.defaults(self.stages, self.series.currentText())
            ),
        )
        self.limit = QDoubleSpinBox()
        self.limit.setRange(0, 100)
        self.limit.setValue(10)
        self.limit.setSuffix(" %")
        bar.addWidget(QLabel(_vi("Lệch tối đa")))
        bar.addWidget(self.limit)
        button(
            bar,
            "Ghép thư viện",
            lambda: self.set_parts(
                pro.select(self.stages, self.library, self.limit.value())
            ),
        )
        button(bar, "Nạp CSV…", self.import_csv)
        bar.addStretch()
        button(bar, "Mở filter_pro.json…", self.restore)
        self.rlc_button = button(bar, "Tạo mạch RLC…", self.open_rlc)
        self.save = button(bar, "Xuất Pro…", self.export)
        self.table = QTableWidget(0, 11)
        self.table.setHorizontalHeaderLabels(
            _labels([
                "Vị trí",
                "Mẫu / mã tham chiếu",
                "Gốc",
                "Chọn",
                "Δ %",
                "Nhập",
                "Q",
                "ESR (Ω)",
                "f ref MHz",
                "SRF MHz",
                "Ký sinh",
            ])
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Interactive)
        self.table.setColumnWidth(1, 204)
        self.table.verticalHeader().hide()
        self.table.setMinimumHeight(148)
        self.table.setMaximumHeight(260)
        self.table.horizontalHeader().setMinimumSectionSize(86)
        self.table.itemChanged.connect(self.edit)
        main.addWidget(self.table, 2)
        tools = QHBoxLayout()
        main.addLayout(tools)
        tools.addWidget(QLabel(_vi("L theo nH  •  C theo pF  |  Q hoặc ESR tại f ref")))
        tools.addStretch()
        self.tol = QDoubleSpinBox()
        self.tol.setRange(0, 50)
        self.tol.setSuffix(" %")
        self.tol.setValue(5)
        self.runs = QSpinBox()
        self.runs.setRange(0, 300)
        self.runs.setSpecialValueText("Tắt")
        for w, name in [(self.tol, "Dung sai ±"), (self.runs, "Monte Carlo")]:
            tools.addWidget(QLabel(_vi(name)))
            tools.addWidget(w)
            w.valueChanged.connect(self.dirty)
        self.apply = button(tools, "Tính đáp tuyến", self.calculate)
        self.apply.setStyleSheet(
            "background:#126c80;color:white;padding:7px 14px;font-weight:bold"
        )
        tabs = QTabWidget()
        main.addWidget(tabs, 3)
        self.canvas = page(tabs, "So sánh S21 / S11")
        self.details = QTableWidget(0, 7)
        self.details.setHorizontalHeaderLabels(
            _labels([
                "MHz",
                "S21 gốc dB",
                "S21 chọn dB",
                "S21 mô hình dB",
                "S11 mô hình dB",
                "P05 dB",
                "P95 dB",
            ])
        )
        self.details.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.details.setEditTriggers(QTableWidget.NoEditTriggers)
        tabs.addTab(self.details, _vi("Điểm kiểm tra"))
        self.status = QLabel()
        self.status.setWordWrap(True)
        self.status.setTextFormat(Qt.PlainText)
        main.addWidget(self.status)
        self.set_parts(pro.defaults(stages))

    def dirty(self, *_):
        if self.data is not None:
            self.canvas.figure.clear()
            self.canvas.draw_idle()
            self.details.setRowCount(0)
        self.title.setText(_vi("Đã thay đổi  •  Nhấn Tính đáp tuyến để cập nhật"))
        self.data = None
        self.save.setEnabled(False)
        self.rlc_button.setEnabled(False)
        self.status.setText(
            _vi("Sửa thông số sẽ tạo mẫu Custom. Làm tròn hoặc ghép thư viện sẽ thay toàn bộ bảng.")
        )

    def cell(self, i, j, value, editable=False):
        item = QTableWidgetItem(value if isinstance(value, str) else f"{value:.7g}")
        if not isinstance(value, str):
            item.setData(Qt.UserRole, (item.text(), float(value)))
        item.setToolTip(_vi(str(value)))
        if not editable:
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            item.setBackground(QColor("#eef4f7"))
        self.table.setItem(i, j, item)

    def set_parts(self, parts):
        self.dirty()
        self.nodes = pro.validate(self.stages, parts)
        self.table.setRowCount(0)
        self.table.setRowCount(len(parts))
        for i, part in enumerate(parts):
            model = _VN_QComboBox()
            model.addItem("Custom", None)
            model.addItem(part.model, part)
            for x in self.library:
                if x.kind == part.kind and x != part:
                    model.addItem(x.model, x)
            model.setCurrentIndex(1)
            self.table.setCellWidget(i, 1, model)
            mode = _VN_QComboBox()
            mode.addItems(["Q", "ESR"])
            self.table.setCellWidget(i, 5, mode)
            model.currentIndexChanged.connect(lambda _, r=i: self.pick(r))
            mode.currentIndexChanged.connect(lambda _, r=i: self.toggle(r))
            self.row(i, part)
        self.calculate()

    def row(self, i, part):
        t = self.table
        t.blockSignals(True)
        mode = t.cellWidget(i, 5)
        mode.blockSignals(True)
        try:
            name, _, orig, *_ = self.nodes[i]
            mode.setCurrentText(part.loss_mode)
            val, r, par, q = part.equivalent()
            self.cell(i, 0, name + ("  nH" if part.kind == "L" else "  pF"))
            self.cell(i, 2, orig)
            self.cell(i, 3, part.value, True)
            diff = 100 * (part.value / orig - 1)
            self.cell(i, 4, f"{diff:+.2f}")
            self.cell(i, 6, q, part.loss_mode == "Q")
            self.cell(i, 7, r, part.loss_mode == "ESR")
            self.cell(i, 8, part.ref_mhz, True)
            self.cell(i, 9, part.srf_mhz, True)
            self.cell(
                i, 10, f"{par*1e12:.5g} pF" if part.kind == "L" else f"{par*1e9:.5g} nH"
            )
            if abs(diff) > 10.0000001:
                t.item(i, 4).setBackground(QColor("#ffe3c4"))
            stop = rf.grid(**self.p)[-1]
            band_end = stop if self.p["kind"] == "HP" else self.p["high"]
            if part.srf_mhz <= stop:
                risky = part.srf_mhz <= band_end
                t.item(i, 9).setBackground(QColor("#ffbcb4" if risky else "#fff0c2"))
                t.item(i, 9).setToolTip(
                    _vi("SRF trong hoặc dưới dải làm việc"
                    if risky
                    else "SRF chỉ nằm trong miền quét mở rộng")
                )
        finally:
            t.blockSignals(False)
            mode.blockSignals(False)

    def edit(self, item):
        i = item.row()
        model = self.table.cellWidget(i, 1)
        model.blockSignals(True)
        model.setCurrentIndex(0)
        model.blockSignals(False)
        self.dirty()
        self.table.blockSignals(True)
        try:
            for col in [
                4,
                10,
                7 if self.table.cellWidget(i, 5).currentText() == "Q" else 6,
            ]:
                self.table.item(i, col).setText("—")
        finally:
            self.table.blockSignals(False)

    def pick(self, i):
        self.dirty()
        part = self.table.cellWidget(i, 1).currentData()
        if part:
            self.row(i, part)

    def toggle(self, i):
        box = self.table.cellWidget(i, 5)
        mode = box.currentText()
        old = "Q" if mode == "ESR" else "ESR"
        try:
            x = self.read(i, old)
            _, r, _, q = x.equivalent()
            self.table.cellWidget(i, 1).setCurrentIndex(0)
            self.row(i, replace(x, loss_mode=mode, loss=q if mode == "Q" else r))
            self.dirty()
        except Exception as ex:
            box.blockSignals(True)
            box.setCurrentText(old)
            box.blockSignals(False)
            self.status.setText(_vi(str(ex)))

    def read(self, i, mode=None):
        t = self.table

        def val(j):
            cell = t.item(i, j)
            original = cell.data(Qt.UserRole)
            if original and cell.text() == original[0]:
                return original[1]
            return float(cell.text().replace(",", "."))

        mode = mode or t.cellWidget(i, 5).currentText()
        x = pro.Part(
            self.nodes[i][0][0],
            t.cellWidget(i, 1).currentText(),
            val(3),
            mode,
            val(6 if mode == "Q" else 7),
            val(8),
            val(9),
        )
        x.equivalent()
        return x

    def calculate(self):
        self.dirty()
        try:
            parts = []
            for i in range(len(self.nodes)):
                try:
                    parts.append(self.read(i))
                except Exception as ex:
                    raise ValueError(f"{self.nodes[i][0]} • {ex}") from ex
            d = pro.analyze(
                self.p, self.stages, parts, self.tol.value(), self.runs.value()
            )
            for i, part in enumerate(parts):
                self.row(i, part)
            graph(self.canvas, self.p, d)
            p = self.p
            f = d["f"]
            edges = {
                "BP": [p["low"], np.sqrt(p["low"] * p["high"]), p["high"]],
                "LP": [p["high"]],
                "HP": [p["low"]],
            }[p["kind"]]
            self.details.setRowCount(len(edges))
            labels = []
            for r, e in enumerate(edges):
                k = np.argmin(abs(f - e))
                values = [e, *[rf.db(d[key][k]) for key in ["t0", "t1", "t", "a"]]]
                labels.append(f"{e:g} MHz   {values[3]:.2f} dB")
                if d["mc"] is not None:
                    values.extend(d["mc"][:, k])
                else:
                    values.extend([None, None])
                for j, val in enumerate(values):
                    self.details.setItem(
                        r, j, QTableWidgetItem("—" if val is None else f"{val:.5f}")
                    )
            self.title.setText(
                _vi(f"{p['family']}  •  {p['kind']}  •  {p['z0']:g} Ω     |     S21    "
                + "   /   ".join(labels))
            )
            generic = [
                node[0]
                for node, x in zip(self.nodes, parts)
                if x.model in ("LC", *pro.SERIES)
            ]
            message = (
                "Giả định Q/SRF cho " + ", ".join(generic) + ". " if generic else ""
            ) + "ESR cố định theo f ref. Kiểm tra datasheet và ký sinh PCB."
            if d["warnings"]:
                message += (
                    "  •  "
                    + "  |  ".join(d["warnings"][:3])
                    + (" …" if len(d["warnings"]) > 3 else "")
                )
            self.status.setToolTip(_vi("\n".join(d["warnings"])))
            self.status.setText(_vi(message))
            self.data = d
            self.parts = parts
            self.save.setEnabled(True)
            self.rlc_button.setEnabled(True)
        except Exception as ex:
            self.status.setText(_vi(str(ex)))

    def import_csv(self):
        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Nạp thư viện linh kiện"), "", _vi("CSV (*.csv)")
        )
        if not path:
            return
        try:
            parts = [self.read(i) for i in range(len(self.nodes))]
            items = pro.catalog(path)
            self.library = items
            self.set_parts(parts)
            self.status.setText(
                _vi(f"Đã nạp {len(items)} mẫu. Chọn từng mã hoặc nhấn Ghép thư viện.")
            )
        except Exception as ex:
            self.status.setText(_vi(str(ex)))

    def restore(self):
        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Mở bộ lọc Pro"), "", _vi("JSON (*.json)")
        )
        if not path:
            return
        try:
            p, stages, parts, tol, runs = pro.load(path)
            self.p, self.stages = p, stages
            self.tol.setValue(tol)
            self.runs.setValue(runs)
            self.set_parts(parts)
        except Exception as ex:
            self.status.setText(_vi(str(ex)))

    def open_rlc(self):
        from gui.rlc import RLCDialog

        d = RLCDialog(self, self.p, self.stages, self.parts)
        try:
            d.exec()
        finally:
            d.deleteLater()

    def export(self):
        if not self.data:
            return
        directory = QFileDialog.getExistingDirectory(self, _vi("Chọn thư mục chứa kết quả"))
        if not directory:
            return
        try:
            name = "FilterPro_" + self.p["kind"]
            root = Path(directory) / name
            i = 1
            while root.exists():
                i += 1
                root = root.with_name(f"{name}_{i}")
            pro.save(
                root,
                self.p,
                self.stages,
                self.parts,
                self.tol.value(),
                self.runs.value(),
            )
            self.canvas.figure.savefig(root / "comparison.png", dpi=160)
            self.status.setText(_vi("Đã lưu " + str(root)))
        except Exception as ex:
            self.status.setText(_vi(str(ex)))
