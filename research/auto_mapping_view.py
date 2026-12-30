"""Review extracted table cells and geometric evidence on the same screen."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter, QPen, QColor
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QTabWidget,
    QSplitter,
)
from .recognition_view import grid, populate
from .automatic_mapping import build
from PySide6.QtWidgets import QInputDialog, QMessageBox
from .dimension_tables import read_table


def mm(row):
    return f'{row["mm"]:g}' if row["mm"] else "—"


class AutoMappingView(QWidget):
    def __init__(self, host):
        super().__init__()
        self.host = host
        self.rows = [[], []]
        layout = QVBoxLayout(self)
        self.summary = QLabel()
        layout.addWidget(self.summary)
        split = QSplitter()
        layout.addWidget(split, 1)
        self.tabs = QTabWidget()
        split.addWidget(self.tabs)
        self.cells = grid(
            ["Trang", "Bảng", "Nguồn", "Ký hiệu", "Giá trị", "Đơn vị", "mm", "Liên kết"]
        )
        self.links = grid(
            ["Trang", "Hình", "Nguồn", "Chi tiết", "Trục", "Phạm vi", "mm", "Đánh giá"]
        )
        for table, title in [
            (self.cells, "Bảng và chú thích"),
            (self.links, "Liên kết hình học"),
        ]:
            self.tabs.addTab(table, _vi(title))
            table.currentCellChanged.connect(self.show_row)
        self.preview = QLabel()
        self.preview.setAlignment(Qt.AlignCenter)
        self.preview.setMinimumWidth(180)
        split.addWidget(self.preview)
        split.setSizes([700, 330])
        self.note = QLabel()
        self.note.setWordWrap(True)
        self.note.setTextFormat(Qt.PlainText)
        layout.addWidget(self.note)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.units = _VN_QComboBox()
        self.units.addItems(["mm", "cm", "mil", "μm"])
        bar.addWidget(self.units)
        self.apply = QPushButton(_vi("Bổ sung đơn vị cho bảng / hình"))
        self.apply.clicked.connect(self.assign)
        self.open = QPushButton(_vi("Xem trang PDF"))
        self.open.clicked.connect(
            lambda: self.host.open_evidence(self.selected()["page"])
        )
        self.go = QPushButton(_vi("Dimension Mapping →"))
        self.go.clicked.connect(self.transfer)
        self.edit = QPushButton(_vi("Sửa ô OCR"))
        self.edit.clicked.connect(self.correct)
        for w in self.apply, self.edit, self.open, self.go:
            bar.addWidget(w)
        self.tabs.currentChanged.connect(self.show_row)
        self.show_row()

    def load(self):
        report = self.host.data["dimensions"]
        cells = report["tables"]
        links = [r for item in report["figures"] for r in item["auto_links"]]
        self.rows = [cells, links]
        self.summary.setText(
            _vi(f'{len(cells)} số đo từ bảng và văn bản   •   {len(links)} liên kết   •   {len(report["unmapped_ocr"])} số OCR chưa ghép   •   Kiểm tra trước khi dựng CST')
        )
        populate(
            self.cells,
            [
                [
                    r["page"],
                    r["table"],
                    r["source"] + ("*" if r.get("corrected") else ""),
                    r["symbol"],
                    r["value"],
                    r["unit"] or "?",
                    mm(r),
                    ", ".join(
                        f'P{l["page"]} H{l["figure"]} #{l["part_id"]}'
                        for l in links
                        if l.get("table_id") == r["id"]
                    )
                    or "—",
                ]
                for r in cells
            ],
        )
        populate(
            self.links,
            [
                [
                    r["page"],
                    r["figure"],
                    r["symbol"],
                    f'{r["role"]} #{r["part_id"]}',
                    r["axis"],
                    "Toàn bộ" if r["whole"] else "Đoạn",
                    mm(r),
                    r["status"],
                ]
                for r in links
            ],
        )
        self.tabs.setCurrentIndex(0 if cells else 1)
        self.show_row()

    def selected(self):
        rows = self.rows[self.tabs.currentIndex()]
        n = self.tabs.currentWidget().currentRow()
        return rows[n] if 0 <= n < len(rows) else None

    def show_row(self, *args):
        r = self.selected()
        self.preview.clear()
        self.edit.setEnabled(bool(r and r.get("source") == "OCR"))
        self.open.setEnabled(bool(r))
        self.go.setEnabled(bool(r and "index" in r))
        self.apply.setEnabled(bool(r and not r["mm"]))
        if not r:
            self.note.setText(_vi("Chưa có dữ liệu phù hợp. Kiểm tra Geometry và Math OCR."))
            return
        if "index" not in r:
            self.note.setText(
                _vi(f'{r["caption"]} • Hàng {r["row"]}, cột {r["column"]} • {r["evidence"]}')
            )
            if not r.get("image"):
                self.preview.setText(_vi("Xem trang PDF để đối chiếu"))
                return
            pix = QPixmap(str(self.host.out / r["image"]))
        else:
            g = self.host.data["geometry"]["figures"][r["index"]]
            src = (
                f'Bảng #{r["table_id"]}' if "table_id" in r else "OCR " + str(r["raw"])
            )
            unit = r["unit"] or "?"
            if r.get("inferred"):
                unit += " (suy luận)"
            self.note.setText(
                _vi(f'{src} • {r["symbol"]} = {r["value"]:g} {unit} • {r["pixels"]:g} px • {r["status"]}'
                + (
                    " • Chỉ đo một đoạn, không dùng làm kích thước toàn chi tiết."
                    if not r["whole"]
                    else ""
                ))
            )
            pix = QPixmap(str(self.host.out / (g.get("overlay") or g["source"])))
            if not pix.isNull():
                p = QPainter(pix)
                w, h = g["analysis_size_px"]
                p.scale(pix.width() / w, pix.height() / h)
                a, c, b = map(round, r["segment"])
                xy = (a, c, b, c) if r["axis"] == "X" else (c, a, c, b)
                for color, width in [("white", 9), ("#c40063", 5)]:
                    p.setPen(QPen(QColor(color), width))
                    p.drawLine(*xy)
                p.end()
        if not pix.isNull():
            self.preview.setPixmap(
                pix.scaled(320, 320, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )

    def correct(self):
        r = self.selected()
        text, ok = QInputDialog.getText(
            self,
            _vi("Đối chiếu bảng gốc"),
            _vi("Ký hiệu = giá trị có đơn vị"),
            text=f'{r["symbol"]} = {r["value"]:g} {r["unit"]}',
        )
        if not ok:
            return
        values = read_table([text.split("=", 1)]) if "=" in text else []
        if len(values) != 1 or not values[0]["mm"]:
            QMessageBox.warning(self, _vi("Kiểm tra"), _vi("Nhập dạng Ws = 24 mm"))
            return
        self.host.data["dimensions"].setdefault("corrections", {})[str(r["id"])] = {
            k: values[0][k] for k in ["symbol", "value", "mm", "unit"]
        }
        self.refresh()

    def assign(self):
        r = self.selected()
        if "table_id" in r:
            r = self.rows[0][r["table_id"] - 1]
        key = (
            str(r["index"])
            if "index" in r
            else f'{r["source"]}-{r["page"]}-{r["table"]}'
        )
        self.refresh({key: self.units.currentText()})

    def refresh(self, updates=None):
        d = self.host.data
        i = self.tabs.currentIndex()
        n = self.tabs.currentWidget().currentRow()
        build(
            d,
            self.host.out,
            {**d["dimensions"].get("unit_choices", {}), **(updates or {})},
        )
        panel = self.host.dimension_panel
        panel.select(panel.figure.currentIndex())
        if hasattr(self.host, "stage_panel"):
            self.host.stage_panel.load()
        self.load()
        if n >= 0:
            self.tabs.setCurrentIndex(i)
            self.tabs.currentWidget().setCurrentCell(n, 0)

    def transfer(self):
        r = self.selected()
        panel = self.host.dimension_panel
        panel.figure.setCurrentIndex(r["index"])
        panel.reference.setCurrentIndex(0)
        panel.part.setCurrentIndex(panel.part.findData(r["part_id"]))
        panel.axis.setCurrentText(r["axis"])
        panel.mm.setText(_vi(mm(r) if r["whole"] and r["mm"] else ""))
        self.host.tabs.setCurrentWidget(panel)
