"""Document-level evidence for substrate properties."""
from core.vi import vi as _vi
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget,
)
from .recognition_view import grid, populate
from .dielectrics import KEYS, patch_inputs


class DielectricView(QWidget):
    def __init__(self, jump, transfer):
        super().__init__()
        self.records = []
        self.jump, self.transfer = jump, transfer
        layout = QVBoxLayout(self)
        self.summary = QLabel()
        self.summary.setTextFormat(Qt.PlainText)
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        self.table = grid(["Material", "εr", "tan δ", "h (mm)", "Page", "Status", "Source"])
        self.table.setColumnWidth(0, 185)
        self.table.horizontalHeader().setMaximumSectionSize(260)
        layout.addWidget(self.table, 1)
        self.detail = QPlainTextEdit()
        self.detail.setReadOnly(True)
        self.detail.setMaximumHeight(125)
        layout.addWidget(self.detail)
        note = QLabel(_vi("Select one row and verify its source. Missing or conflicting values stay blank in Patch. "
                      "Export all… includes materials.json."))
        note.setWordWrap(True)
        layout.addWidget(note)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.open_button = QPushButton(_vi("Open PDF page"))
        self.use = QPushButton(_vi("Use in rectangular Patch…"))
        bar.addStretch()
        for button in self.open_button, self.use:
            bar.addWidget(button)
            button.setEnabled(False)
        self.table.currentCellChanged.connect(self.select)
        self.table.cellDoubleClicked.connect(self.open_page)
        self.open_button.clicked.connect(self.open_page)
        self.use.clicked.connect(self.apply_selection)

    def load(self, report):
        self.records = report["records"]
        if not self.records:
            msg = ("No matching material or dielectric parameter." if report["has_text"]
                   else "No searchable text. Try a PDF with a text layer.")
        else:
            msg = (f'{len(report["materials"])} materials   •   {len(self.records)} source records'
                   '   •   h is substrate thickness. Values come from the PDF.')
        self.summary.setText(_vi(msg))
        rows = []
        for hit in self.records:
            cells = [" / ".join(f"{n:.12g}" for n in hit["values"].get(k, [])) or "—"
                     for k in KEYS]
            rows.append([" / ".join(hit["materials"]) or "Unassigned", *cells,
                         hit["page"], hit["status"], hit["location"]])
        populate(self.table, rows)
        self.select(self.table.currentRow())

    def select(self, row, *_):
        item = self.records[row] if 0 <= row < len(self.records) else None
        self.open_button.setEnabled(bool(item))
        self.use.setEnabled(bool(item and len(item["materials"]) == 1 and patch_inputs(item)))
        self.detail.setPlainText(
            f'Page {item["page"]}  •  {item["location"]}\n{item["text"]}' if item else "")

    def open_page(self, *_):
        row = self.table.currentRow()
        if 0 <= row < len(self.records):
            self.jump(self.records[row]["page"])

    def apply_selection(self, *_):
        row = self.table.currentRow()
        if 0 <= row < len(self.records) and self.use.isEnabled():
            self.transfer(self.records[row])
