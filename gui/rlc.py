"""Convert selected components to an editable ladder and render its explicit nets."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
from PySide6.QtCore import Qt, QByteArray
from PySide6.QtSvgWidgets import QSvgWidget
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
    QHeaderView,
    QScrollArea,
)
from simulation import rlc, filters as rf
from gui.library_views import page


def schematic(p, branches):
    """Every block starts at node x and ends at y, consistent with rlc.cir."""
    items = list(rlc.connections(branches))
    widths = [
        (330 if b.kind in rlc.TYPES[:2] else 155) if b.mode == "S" else 234
        for _, b, _, _ in items
    ]
    width = sum(widths) + 210
    height = 550
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<rect width="{width}" height="{height}" fill="#f5f9fb"/>',
    ]

    def text(x, y, t, col="#153b53", size=13):
        out.append(
            f'<text x="{x}" y="{y}" font-family="DejaVu Sans, Arial" font-size="{size}" text-anchor="middle" fill="{col}">{t}</text>'
        )

    def path(d, c="#24465a"):
        out.append(f'<path d="{d}" stroke="{c}" stroke-width="2" fill="none"/>')

    def wire(a, b, c, d):
        path(f"M{a} {b} L{c} {d}")

    def dot(x, y):
        out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#153b53"/>')

    def symbol(x, y, k, v, i, vertical=False):
        out.append(
            f'<g transform="translate({x} {y}) rotate({90 if vertical else 0})">'
        )
        d = {
            "R": "M-32 0 H-23 L-18 -8 L-10 8 L-2 -8 L6 8 L14 -8 L22 0 H32",
            "L": "M-32 0 H-24 q6 -24 12 0 q6 -24 12 0 q6 -24 12 0 q6 -24 12 0 H32",
            "C": "M-32 0 H-5 M-5 -15 V15 M5 -15 V15 M5 0 H32",
        }[k]
        path(d, "#087b78" if k != "R" else "#bf6a24")
        out.append("</g>")
        xx = x + (-44 if k == "C" and b.kind == "RL_CP" else 55) if vertical else x
        yy = y - 4 if vertical else y + 33
        text(xx, yy, _vi(k + str(i)))
        text(xx, yy + 17, _vi(f"{v:.5g} " + dict(R="Ω", L="nH", C="pF")[k]), "#395d70", 12)

    text(
        width / 2,
        27,
        _vi(f"UAD   /   RLC     •     {p['z0']:g} Ω     •     {len(items)} nhánh"),
        size=16,
    )
    y = 177
    x = 105
    text(44, y + 5, _vi("IN"))
    wire(65, y, x, y)
    for (i, b, n, end), span in zip(items, widths):
        v = dict(R=b.r, L=b.l, C=b.c)
        vert = b.mode == "P"
        mid = x + span / 2
        text(mid, 57, _vi(f"{i}   /   {b.name}    •    {n} → {end}"), size=13)
        if vert:
            wire(x, y, x + span, y)
            start = mid
            dot(mid, y)

            def pt(u, h=0):
                return (start + h, y + u)

        else:

            def pt(u, h=0):
                return (x + u, y + h)

        sequence = {"RL_CP": "RL", "RC_LS": "RCL"}.get(b.kind, b.kind)
        length = 300 if vert else span
        last = 0
        for j, k in enumerate(sequence):
            u = length * (j + 0.5) / len(sequence)
            wire(*pt(last), *pt(u - 32))
            symbol(*pt(u), k, v[k], i, vert)
            last = u + 32
        wire(*pt(last), *pt(length))
        if b.kind == "RL_CP":
            shift = -62 if vert else -86
            for u in (9, length - 9):
                dot(*pt(u))
                wire(*pt(u), *pt(u, shift))
            wire(*pt(9, shift), *pt(length / 2 - 32, shift))
            wire(*pt(length / 2 + 32, shift), *pt(length - 9, shift))
            symbol(*pt(length / 2, shift), "C", v["C"], i, vert)
        if vert:
            for j in range(3):
                h = 18 - 6 * j
                wire(mid - h, y + length + 6 * j, mid + h, y + length + 6 * j)
            text(mid, y + length + 32, _vi("GND"))
        x += span
    wire(x, y, x + 44, y)
    text(x + 72, y + 5, _vi("OUT"))
    text(
        width / 2,
        height - 14,
        _vi("Mạch tương đương   •   R là ESR trong nhánh mô hình   •   0 = GND"),
        "#486b7a",
        12,
    )
    return "".join(out) + "</svg>"


class RLCDialog(QDialog):
    def __init__(self, parent, p, stages, parts):
        super().__init__(parent)
        self.resize(1160, 850)
        self.setWindowTitle(_vi("UAD 1.8.5   •   Mạch lọc RLC"))
        self.p = p
        self.source = rlc.convert(stages, parts)
        self.original = p
        main = QVBoxLayout(self)
        from gui.compute import add_indicator
        self.compute_label = add_indicator(self, main)
        bar = QHBoxLayout()
        main.addLayout(bar)

        def btn(layout, label, fn):
            b = QPushButton(_vi(label))
            b.setAutoDefault(False)
            b.clicked.connect(lambda *_: fn())
            layout.addWidget(b)
            return b

        btn(bar, "Khôi phục từ Pro", lambda: self.fill(self.original, self.source))
        btn(bar, "Mạch trống", lambda: self.fill(self.p, []))
        self.kind = _VN_QComboBox()
        self.kind.addItems(["R", "L", "C", "RL_CP", "RC_LS"])
        bar.addWidget(self.kind)
        btn(bar, "+ Nối tiếp", lambda: self.add("S"))
        btn(bar, "+ Xuống mass", lambda: self.add("P"))
        btn(bar, "Xóa hàng", self.remove)
        bar.addStretch()
        btn(bar, "Mở rlc.json…", self.restore)
        self.ms_button = btn(bar, "Microstrip…", self.open_ms)
        self.export_button = btn(bar, "Xuất mạch…", self.export)
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(
            _labels(["Mã nhánh", "Cách mắc", "Mô hình", "R (Ω)", "L (nH)", "C (pF)", "Nút"])
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setMaximumHeight(215)
        self.table.itemChanged.connect(self.dirty)
        main.addWidget(self.table)
        row = QHBoxLayout()
        main.addLayout(row)
        helptext = QLabel(
            _vi("RL_CP = (R + L) song song Cp   •   RC_LS = R + C + ESL   •   Thứ tự từ IN đến OUT")
        )
        row.addWidget(helptext)
        row.addStretch()
        btn(row, "−", lambda: self.zoom(0.8))
        btn(row, "+", lambda: self.zoom(1.25))
        btn(row, "Vừa khung", lambda: self.zoom(0))
        btn(row, "Dựng mạch và tính lại", self.update_circuit).setStyleSheet(
            "background:#106a78;color:white;font-weight:bold;padding:7px"
        )
        self.tabs = QTabWidget()
        main.addWidget(self.tabs, 1)
        self.scroll = QScrollArea()
        self.scroll.setAlignment(Qt.AlignCenter)
        self.svg = QSvgWidget()
        self.scroll.setWidget(self.svg)
        self.tabs.addTab(self.scroll, _vi("Mạch RLC"))
        self.canvas = page(self.tabs, "Đáp tuyến RLC")
        self.status = QLabel()
        self.status.setWordWrap(True)
        main.addWidget(self.status)
        self.fill(p, self.source)

    def zoom(self, factor):
        size = self.svg.renderer().defaultSize()
        if size.width() < 1:
            return
        self.scale = (
            min(3, max(0.04, self.scale * factor))
            if factor
            else min(
                (self.scroll.viewport().width() - 10) / size.width(),
                (self.scroll.viewport().height() - 10) / size.height(),
            )
        )
        self.svg.resize(size * max(0.04, self.scale))

    def dirty(self, *_):
        self.export_button.setEnabled(False)
        self.ms_button.setEnabled(False)
        self.svg.hide()
        self.canvas.figure.clear()
        self.canvas.draw_idle()
        self.status.setText(
            _vi("Dựng lại sau khi sửa. Các giá trị ký sinh không phải linh kiện cần mua.")
        )
        self.table.blockSignals(True)
        for i in range(self.table.rowCount()):
            if self.table.item(i, 6):
                self.table.item(i, 6).setText("—")
        self.table.blockSignals(False)

    def append(self, b):
        t = self.table
        t.blockSignals(True)
        i = t.rowCount()
        t.insertRow(i)
        for j, v in enumerate([b.name, None, b.kind, b.r, b.l, b.c, "—"]):
            if j == 1:
                mode = _VN_QComboBox()
                mode.addItems(["Nối tiếp", "Xuống mass"])
                mode.setCurrentIndex(int(b.mode == "P"))
                mode.currentIndexChanged.connect(self.dirty)
                t.setCellWidget(i, j, mode)
                continue
            cell = QTableWidgetItem(
                v if isinstance(v, str) else (f"{v:.12g}" if v else "—")
            )
            if j in (2, 6) or not v:
                cell.setFlags(cell.flags() & ~Qt.ItemIsEditable)
            t.setItem(i, j, cell)
        t.blockSignals(False)
        t.setCurrentCell(i, 0)

    def add(self, mode):
        if self.table.rowCount() >= 36:
            return
        kind = self.kind.currentText()
        existing = {
            self.table.item(i, 0).text().upper() for i in range(self.table.rowCount())
        }
        name = next("X" + str(i) for i in range(1, 38) if "X" + str(i) not in existing)
        self.append(
            rlc.Branch(
                name,
                mode,
                kind,
                *{
                    "R": (50, 0, 0),
                    "L": (0, 3.3, 0),
                    "C": (0, 0, 2.2),
                    "RL_CP": (0.2, 3.3, 0.05),
                    "RC_LS": (0.1, 0.4, 2.2),
                }[kind],
            )
        )
        self.dirty()

    def remove(self):
        if self.table.currentRow() >= 0:
            self.table.removeRow(self.table.currentRow())
            self.dirty()

    def fill(self, p, items):
        self.p = p
        self.table.setRowCount(0)
        for b in items:
            self.append(b)
        if items:
            self.update_circuit()
        else:
            self.dirty()

    def update_circuit(self):
        self.dirty()
        t = self.table
        try:
            branches = []
            for i in range(t.rowCount()):

                def value(j):
                    c = t.item(i, j)
                    return (
                        float(c.text().replace(",", "."))
                        if c.flags() & Qt.ItemIsEditable
                        else 0.0
                    )

                branches.append(
                    rlc.Branch(
                        t.item(i, 0).text(),
                        "SP"[t.cellWidget(i, 1).currentIndex()],
                        t.item(i, 2).text(),
                        *[value(j) for j in (3, 4, 5)],
                    )
                )
            f, s, h, _ = rlc.response(self.p, branches)
            self.branches = branches
            self.art = schematic(self.p, branches)
            self.svg.load(QByteArray(self.art.encode("utf8")))
            self.svg.show()
            self.scale = 1.0
            self.zoom(0.78)
            t.blockSignals(True)
            for i, b, x, y in rlc.connections(branches):
                t.item(i - 1, 6).setText(f"{x} → {y}")
            t.blockSignals(False)
            ax = self.canvas.figure.add_subplot()
            self.canvas.figure.set_layout_engine("constrained")
            ax.plot(f, rf.db(h), label=_vi("S21"), color="#047e78")
            ax.plot(f, rf.db(s), label=_vi("S11"), color="#b66924")
            ax.legend()
            ax.grid(alpha=0.2)
            ax.set(xlabel="MHz", ylabel="dB", ylim=(-95, 3), xlim=(min(f), max(f)))
            if self.p["kind"] != "BP":
                ax.set_xscale("log")
            self.canvas.draw_idle()
            self.status.setText(
                _vi(f"{len(branches)} nhánh   •   {min(f):g} – {max(f):g} MHz   •   Z₀ = {self.p['z0']:g} Ω   •   Mạch độc lập, không sửa mẫu Pro. Mã R/L/C theo số dòng.")
            )
            self.export_button.setEnabled(True)
            self.ms_button.setEnabled(True)
        except Exception as exc:
            self.status.setText(_vi(str(exc)))

    def open_ms(self):
        from gui.microstrip import launch, from_rlc

        try:
            lc = from_rlc(self.p, self.branches)
            launch(self, self.p, lc)
        except ValueError as exc:
            self.status.setText(_vi(str(exc)))

    def restore(self):
        path, _ = QFileDialog.getOpenFileName(self, _vi("Chọn mạch"), "", _vi("JSON (*.json)"))
        if path:
            try:
                self.fill(*rlc.load(path))
            except Exception as exc:
                self.status.setText(_vi(str(exc)))

    def export(self):
        directory = QFileDialog.getExistingDirectory(self, _vi("Chọn nơi lưu mạch RLC"))
        if not directory:
            return
        try:
            root = Path(directory) / "RLC"
            n = 1
            while root.exists():
                n += 1
                root = root.with_name(f"RLC_{n}")
            rlc.save(root, self.p, self.branches)
            (root / "schematic.svg").write_text(self.art, encoding="utf8")
            self.canvas.figure.savefig(root / "response.png", dpi=150)
            self.status.setText(_vi(str(root)))
        except Exception as exc:
            self.status.setText(_vi(str(exc)))
