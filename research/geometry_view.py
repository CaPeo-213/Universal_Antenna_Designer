"""Compare extracted figures, candidate boundaries and indexed region masks."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSplitter,
    QVBoxLayout,
    QWidget,
)
from .recognition_view import grid, populate


class GeometryView(QWidget):
    def __init__(self, jump):
        super().__init__()
        self.jump = jump
        self.records = []
        layout = QVBoxLayout(self)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.choice = _VN_QComboBox()
        self.choice.setMinimumContentsLength(24)
        self.choice.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.mode = _VN_QComboBox()
        self.mode.addItems(["Boundaries", "Original", "Region mask", "Vector"])
        self.open_button = QPushButton(_vi("Open PDF page"))
        bar.addWidget(self.choice, 1)
        bar.addWidget(self.mode)
        bar.addWidget(self.open_button)
        self.crop = QPushButton(_vi("Khoanh vùng PDF…"))
        self.crop.setEnabled(False)
        bar.addWidget(self.crop)
        split = QSplitter(Qt.Horizontal)
        layout.addWidget(split, 1)
        self.image = QLabel()
        self.image.setAlignment(Qt.AlignCenter)
        scroll = QScrollArea()
        scroll.setWidget(self.image)
        scroll.setWidgetResizable(True)
        split.addWidget(scroll)
        self.table = grid(["ID", "Part", "Shape", "W × H (px)", "Evidence"])
        self.table.setMinimumWidth(290)
        split.addWidget(self.table)
        split.setSizes([540, 420])
        self.info = QLabel()
        self.info.setWordWrap(True)
        self.info.setTextFormat(Qt.PlainText)
        self.info.setTextInteractionFlags(Qt.TextSelectableByMouse)
        layout.addWidget(self.info)
        self.choice.currentIndexChanged.connect(self.render)
        self.mode.currentIndexChanged.connect(self.render)
        self.open_button.clicked.connect(self.open_page)

    def load(self, report, out):
        self.out = out
        self.crop.setEnabled(True)
        self.records = report["figures"]
        self.choice.blockSignals(True)
        self.choice.clear()
        for f in self.records:
            self.choice.addItem(
                f'P{f["page"]}  •  #{f["figure"]}  •  {f["method"]}  •  {f["label"]}'
            )
        self.choice.setCurrentIndex(
            next((i for i, g in enumerate(self.records) if g.get("mask")), 0)
        )
        self.choice.blockSignals(False)
        self.render()

    def open_page(self, *_):
        i = self.choice.currentIndex()
        if 0 <= i < len(self.records):
            self.jump(self.records[i]["page"])

    def render(self, *_):
        i = self.choice.currentIndex()
        self.image.clear()
        self.table.setRowCount(0)
        self.open_button.setEnabled(i >= 0)
        if i < 0:
            self.mode.setEnabled(False)
            self.info.setText(_vi("No figures extracted. Check the source PDF."))
            return
        item = self.records[i]
        self.mode.setEnabled(bool(item["overlay"]))
        key = ("overlay", "source", "mask", "vector_image")[self.mode.currentIndex()]
        if key == "vector_image" and item.get("mask") and not item.get(key):
            from .vector_geometry import preview

            preview(item, self.out)
        pix = QPixmap(str(self.out / (item.get(key) or item["source"])))
        if key == "vector_image" and not item.get(key):
            pix = QPixmap()
        if pix.isNull():
            self.image.setText(_vi("Preview unavailable"))
        else:
            self.image.setPixmap(
                pix.scaled(520, 400, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )
        rows = []
        for part in item["parts"]:
            x, y, r, b = part["box"]
            rows.append(
                [
                    part["id"],
                    part["role"],
                    part["shape"],
                    f"{r-x} × {b-y}",
                    part["basis"],
                ]
            )
        populate(self.table, rows)
        self.info.setText(
            _vi("  •  ".join(
                x
                for x in [
                    item["status"],
                    (
                        ("Vector • " + str(item["vector_stats"]))
                        if key == "vector_image" and item.get(key)
                        else ""
                    ),
                    item["caption"],
                    *item["notes"],
                    "Boxes use analysis pixels, not mm. Check the source before designing.",
                ]
                if x
            ))
        )
