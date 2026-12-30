"""Review document-level predictions without changing the user's library record."""
from core.vi import vi as _vi, labels as _labels

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


def grid(headers):
    table = QTableWidget(0, len(headers))
    table.setHorizontalHeaderLabels(_labels(headers))
    table.verticalHeader().hide()
    table.setSelectionMode(QAbstractItemView.SingleSelection)
    table.setSelectionBehavior(QAbstractItemView.SelectRows)
    table.setEditTriggers(QAbstractItemView.NoEditTriggers)
    table.setAlternatingRowColors(True)
    table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
    table.horizontalHeader().setSectionResizeMode(len(headers) - 1, QHeaderView.Stretch)
    return table


def populate(table, rows):
    table.setRowCount(0)
    for row, values in enumerate(rows):
        table.insertRow(row)
        for col, value in enumerate(values):
            table.setItem(row, col, QTableWidgetItem(str(value)))
    if table.rowCount():
        table.setCurrentCell(0, 0)


class RecognitionView(QWidget):
    def __init__(self, jump):
        super().__init__()
        self.jump = jump
        self.ranked = []
        self.hits = []
        layout = QVBoxLayout(self)
        self.summary = QLabel()
        self.summary.setTextFormat(Qt.PlainText)
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        self.types = grid(["Antenna family", "Score", "Excerpts", "Features"])
        layout.addWidget(self.types, 2)
        self.sources = grid(["Page", "Context", "Excerpt"])
        layout.addWidget(self.sources, 3)
        self.detail = QPlainTextEdit()
        self.detail.setReadOnly(True)
        self.detail.setMaximumHeight(105)
        layout.addWidget(self.detail)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        note = QLabel(
            _vi("Scores are rule weights, not percentages. Export all… saves antenna_type.json.")
        )
        note.setWordWrap(True)
        bar.addWidget(note, 1)
        self.open_button = QPushButton(_vi("Open PDF page"))
        self.open_button.setEnabled(False)
        bar.addWidget(self.open_button)
        self.types.currentCellChanged.connect(self.select_family)
        self.sources.currentCellChanged.connect(self.select_hit)
        self.open_button.clicked.connect(self.open_hit)
        self.sources.cellDoubleClicked.connect(self.open_hit)

    def load(self, result):
        self.ranked = result["candidates"]
        message = {
            "Suggested": "Suggested family • "
            + result["family"]
            + "   |   Check the excerpts before choosing a designer.",
            "Ambiguous": "Several families have similar scores. Compare the excerpts before choosing.",
            "No match": "No matching antenna terms. Check the source PDF.",
            "No text": "No extractable text. Use a PDF with a searchable text layer.",
            "Weak evidence": "Insufficient evidence for a primary family. Check the source PDF.",
        }
        self.summary.setText((_vi(result.get("focus") or message[result["status"]])))
        populate(
            self.types,
            [
                (_vi(c["family"]), c["score"], len(c["evidence"]), ", ".join(c["tags"]))
                for c in self.ranked
            ],
        )

    def select_family(self, row, *_):
        self.hits = self.ranked[row]["evidence"] if 0 <= row < len(self.ranked) else []
        populate(
            self.sources,
            [(h["page"] or "—", _vi(h["source"]), h["text"]) for h in self.hits],
        )

    def select_hit(self, row, *_):
        hit = self.hits[row] if 0 <= row < len(self.hits) else {}
        self.detail.setPlainText(hit.get("text", ""))
        self.open_button.setEnabled(bool(hit.get("page")))

    def open_hit(self, *_):
        i = self.sources.currentRow()
        if 0 <= i < len(self.hits) and self.hits[i]["page"]:
            self.jump(self.hits[i]["page"])
