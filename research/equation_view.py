"""Review source, calculations and overrides before staging any scale."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QSplitter,
    QMessageBox,
    QComboBox,
    QPlainTextEdit,
)
from .recognition_view import grid, populate
from .equations import solve, UNITS, FORMS


class EquationView(QWidget):
    def __init__(self, host):
        super().__init__()
        self.host = host
        self.report = None
        self.applied = ""
        layout = QVBoxLayout(self)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        self.sources = _VN_QComboBox()
        self.sources.setMinimumContentsLength(26)
        self.sources.setSizeAdjustPolicy(
            QComboBox.AdjustToMinimumContentsLengthWithIcon
        )
        top = QHBoxLayout()
        layout.addLayout(top)
        top.addWidget(self.sources, 1)
        go = QPushButton(_vi("Mở trang gốc"))
        go.clicked.connect(self.jump)
        top.addWidget(go)
        split = QSplitter()
        layout.addWidget(split, 1)
        self.table = grid(
            ["Biến", "Đơn vị", "Bài báo", "Tính được", "Đang dùng", "Nguồn / Cảnh báo"]
        )
        for i, w in enumerate((85, 65, 89, 90, 95)):
            self.table.setColumnWidth(i, w)
        split.addWidget(self.table)
        panel = QWidget()
        side = QVBoxLayout(panel)
        self.image = QLabel()
        self.image.setMinimumSize(170, 85)
        self.image.setAlignment(Qt.AlignCenter)
        side.addWidget(self.image)
        self.details = QPlainTextEdit()
        self.details.setReadOnly(True)
        side.addWidget(self.details)
        split.addWidget(panel)
        split.setSizes([660, 330])
        self.edit = QLineEdit()
        self.edit.setPlaceholderText(
            _vi("Nhập bổ sung, ví dụ   Z0=50; Redge=250; W1=9.5   •   mm, GHz, Ω")
        )
        bar = QHBoxLayout()
        layout.addLayout(bar)
        bar.addWidget(self.edit, 1)
        btn = QPushButton(_vi("Tính lại"))
        btn.clicked.connect(self.recalc)
        bar.addWidget(btn)
        reset = QPushButton(_vi("Đặt lại"))
        reset.clicked.connect(self.reset)
        bar.addWidget(reset)
        self.stage = QPushButton(_vi("Đưa sang Dimension Mapping"))
        self.stage.clicked.connect(self.transfer)
        bar.addWidget(self.stage)
        self.edit.returnPressed.connect(self.recalc)
        self.edit.textChanged.connect(lambda *_: self.stage.setEnabled(False))
        self.sources.currentIndexChanged.connect(self.show_source)
        self.table.currentCellChanged.connect(self.pick)
        note = QLabel(
            _vi("Đối chiếu OCR và công thức mẫu với trang gốc. Khi chuyển kích thước, kiểm tra hình, chi tiết và trục trước khi bấm Apply scale.")
        )
        note.setWordWrap(True)
        layout.addWidget(note)

    def load(self, report, out):
        self.report = report
        self.out = out
        self.items = []
        self.sources.blockSignals(True)
        self.sources.clear()
        for f in report["formulas"]:
            formula = (
                FORMS["y0"]
                if f["key"] == "y0" and f["mode"] != "PDF"
                else f["key"] + " = " + f["rhs"]
            )
            self.add(
                f,
                f'{f["mode"]}  ({f["number"] or "–"})   {formula}',
                formula + "\n" + f["text"],
            )
        for t in report["ocr"]:
            self.add(
                t,
                "Bảng • " + t["caption"],
                "OCR đề xuất, cần xác nhận\n"
                + "\n".join(
                    t["rows"] or ["Không đọc được. Kiểm tra Tesseract hoặc nhập tay."]
                ),
            )
        for t in report["facts"]:
            self.add(
                t, f'{t["key"]} = {t["value"]:g}   •   {t["text"][:80]}', t["text"]
            )
        self.sources.blockSignals(False)
        self.refresh()
        self.show_source(self.sources.currentIndex())

    def add(self, t, label, detail):
        self.items.append((t, detail))
        self.sources.addItem(f'P{t["page"]}  •  ' + label)

    def jump(self):
        i = self.sources.currentIndex()
        if i >= 0:
            self.host.open_evidence(self.items[i][0]["page"])

    def show_source(self, i):
        self.image.clear()
        self.details.clear()
        if i < 0:
            return
        t, desc = self.items[i]
        if t.get("image"):
            pix = QPixmap(str(self.out / t["image"]))
            if not pix.isNull():
                self.image.setPixmap(
                    pix.scaled(325, 195, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                )
        k = t.get("key")
        if k:
            desc += "\n\n" + "\n".join(
                f'P{x["page"]} • {x["value"]:g} • {x["text"]}'
                for x in self.report["facts"]
                if x["key"] == k
            )
        self.details.setPlainText(_vi(desc))

    def reset(self):
        self.edit.clear()
        self.recalc()

    def recalc(self):
        try:
            changes = {}
            for raw in self.edit.text().split(";"):
                if raw.strip():
                    k, v = raw.split("=")
                    changes[k.strip()] = float(v.strip().replace(",", "."))
            self.report["solution"] = solve(self.report, changes)
            self.applied = self.edit.text()
            self.refresh()
        except (ValueError, ArithmeticError) as exc:
            QMessageBox.warning(self, _vi("Kiểm tra biến"), _vi(str(exc)))

    def refresh(self):
        report = self.report
        r = report["solution"]
        self.summary.setText(
            _vi(f'{len(report["formulas"])} công thức hỗ trợ   •   {len(r["calculated"])} kết quả   •   {len(r["conflicts"])} biến có nhiều giá trị. Dữ liệu nhập tay được ưu tiên, sau đó đến số liệu bài báo.')
        )
        self.keys = sorted(set(r["selected"]) | set(r["errors"]) | set(r["conflicts"]))
        rows = []
        for k in self.keys:
            found = [f for f in report["facts"] if f["key"] == k]
            given = ", ".join(dict.fromkeys(f'{f["value"]:g}' for f in found))
            info = r["notes"].get(k, "")
            if any(f["text"].startswith("OCR") for f in found):
                info = "OCR • kiểm tra  " + info
            if k in r["errors"]:
                info = r["errors"][k]
            if k in r["conflicts"]:
                info = "Xung đột • nhập tay"
            if k in r["overrides"]:
                info = "Đã nhập tay"
            rows.append(
                [
                    k,
                    UNITS.get(k, "mm"),
                    given or "—",
                    *[
                        f"{d[k]:.7g}" if k in d else "—"
                        for d in (r["calculated"], r["selected"])
                    ],
                    info,
                ]
            )
        populate(self.table, rows)
        self.pick(self.table.currentRow())

    def pick(self, i, *_):
        self.stage.setEnabled(False)
        if i < 0 or i >= len(self.keys):
            return
        k = self.keys[i]
        index = next(
            (j for j, (t, _) in enumerate(self.items) if t.get("key") == k), None
        )
        if index is not None:
            self.sources.setCurrentIndex(index)
        else:
            self.sources.setCurrentIndex(-1)
            self.details.setPlainText(_vi(self.report["solution"]["notes"].get(k, "")))
        self.stage.setEnabled(
            self.edit.text() == self.applied
            and UNITS.get(k, "mm") == "mm"
            and k in self.report["solution"]["selected"]
        )

    def transfer(self):
        panel = self.host.dimension_panel
        if not panel.item or not panel.item["parts"]:
            QMessageBox.information(
                self,
                _vi("Dimension Mapping"),
                _vi("Chọn một hình đã phân vùng ở Geometry trước."),
            )
            return
        k = self.keys[self.table.currentRow()]
        panel.reference.setCurrentIndex(0)
        panel.mm.setText(_vi(f'{self.report["solution"]["selected"][k]:.12g}'))
        self.host.tabs.setCurrentWidget(panel)
