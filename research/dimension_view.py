"""Review proposed links and override a single figure's calibration."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPixmap, QPainter, QPen, QColor
from PySide6.QtWidgets import (
    QComboBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton,
    QScrollArea, QSplitter, QVBoxLayout, QWidget, QTabWidget,
)

from .dimension_mapping import extents, manual_scale, reset
from .recognition_view import grid, populate


def choice():
    widget = _VN_QComboBox()
    widget.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
    widget.setMinimumContentsLength(14)
    return widget


def note():
    widget = QLabel()
    widget.setWordWrap(True)
    widget.setTextFormat(Qt.PlainText)
    widget.setTextInteractionFlags(Qt.TextSelectableByMouse)
    return widget


class DimensionView(QWidget):
    def __init__(self, jump):
        super().__init__()
        self.jump = jump
        self.item = None
        self.hits = {}
        layout = QVBoxLayout(self)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.figure = choice()
        bar.addWidget(self.figure, 1)
        self.open = QPushButton(_vi("Open drawing"))
        bar.addWidget(self.open)
        self.reconstruct = QPushButton(_vi("Reconstruct 2D / 3D…"))
        bar.addWidget(self.reconstruct)
        self.status = note()
        layout.addWidget(self.status)
        split = QSplitter(Qt.Horizontal)
        layout.addWidget(split, 1)
        self.preview = QLabel()
        self.preview.setAlignment(Qt.AlignCenter)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.preview)
        split.addWidget(scroll)
        tabs = QTabWidget()
        self.links = grid(["Symbol", "Part", "Axis", "PDF mm", "Pixels", "Error px"])
        self.sizes = grid(["ID", "Part", "X px", "Y px", "X mm", "Y mm"])
        tabs.addTab(self.links, _vi("Paper references"))
        tabs.addTab(self.sizes, _vi("Estimated sizes"))
        split.addWidget(tabs)
        split.setSizes([410, 495])
        self.source = note()
        layout.addWidget(self.source)
        source_bar = QHBoxLayout()
        layout.addLayout(source_bar)
        source_bar.addWidget(QLabel(_vi("Reference")))
        self.reference = choice()
        source_bar.addWidget(self.reference, 1)
        self.open_source = QPushButton(_vi("Open reference"))
        source_bar.addWidget(self.open_source)
        manual = QHBoxLayout()
        layout.addLayout(manual)
        self.part = choice()
        self.axis = _VN_QComboBox()
        self.axis.addItems(["X", "Y", "Radius", "Diameter"])
        self.mm = QLineEdit()
        self.mm.setPlaceholderText(_vi("Known mm"))
        self.mm.setMaximumWidth(110)
        self.use = QPushButton(_vi("Apply scale"))
        self.undo = QPushButton(_vi("Reset to auto"))
        manual.addWidget(self.part, 1)
        for widget in self.axis, self.mm, self.use, self.undo:
            manual.addWidget(widget)
        self.hint = note()
        layout.addWidget(self.hint)
        self.figure.currentIndexChanged.connect(self.select)
        self.links.currentCellChanged.connect(self.pick_link)
        self.sizes.currentCellChanged.connect(self.pick_part)
        self.reference.currentIndexChanged.connect(self.show_source)
        self.part.currentIndexChanged.connect(self.draw)
        self.axis.currentIndexChanged.connect(self.draw)
        self.open.clicked.connect(lambda: self.jump(self.item["page"]))
        self.open_source.clicked.connect(lambda: self.jump(self.hits[self.reference.currentData()]["page"]))
        self.use.clicked.connect(self.apply)
        self.undo.clicked.connect(self.revert)

    def load(self, report, out):
        self.out = out
        self.items = report["figures"]
        self.hits = {h["id"]: h for h in report["candidates"]}
        self.figure.blockSignals(True)
        self.figure.clear()
        for f in self.items:
            self.figure.addItem(f'P{f["page"]} • #{f["figure"]} • {f["label"]}')
        self.figure.blockSignals(False)
        self.select(self.figure.currentIndex())

    def select(self, i):
        self.item = self.items[i] if i >= 0 else None
        self.open.setEnabled(bool(self.item))
        self.preview.clear()
        self.reference.clear()
        self.part.clear()
        if not self.item:
            self.status.setText(_vi("No extracted drawing."))
            self.setEnabled(False)
            return
        self.setEnabled(True)
        self.reference.addItem("Manual value in mm", None)
        for h in self.hits.values():
            self.reference.addItem(f'P{h["page"]} • {h["symbol"]} = {h["mm"]:g} mm • {h["location"]}', h["id"])
        for p in self.item["parts"]:
            self.part.addItem(f'#{p["id"]} {p["role"]}', p["id"])
        self.use.setEnabled(self.part.count() > 0)
        self.refresh()

    def refresh(self):
        f = self.item
        scale = f["px_per_mm"]
        caption = f["status"]
        if scale:
            caption += f"   •   {scale:.5f} px/mm   •   {1/scale:.6f} mm/px"
        if f["width_axis"]:
            caption += "   •   W → " + f["width_axis"] + (" (proposed)" if not scale else "")
        self.status.setText(_vi(caption))
        self.undo.setEnabled(bool(f["manual"]))
        self.reconstruct.setEnabled(bool(scale and f["parts"]))
        self.reconstruct.setToolTip(_vi("Calibrate the figure first" if not scale else "Review and export a planar model"))
        rows = []
        for p in f["parts"]:
            sizes = [f"{n:.3f}" for n in p["size_mm"]] if scale else ["—", "—"]
            rows.append([p["id"], p["role"], *extents(p), *sizes])
        populate(self.sizes, rows)
        rows = []
        for a in f["links"]:
            err = "—" if a["residual_px"] is None else f'{a["residual_px"]:+.2f}'
            rows.append([a["symbol"], f'#{a["part_id"]} {a["role"]}', a["axis"],
                         f'{a["mm"]:g}', f'{a["pixels"]:g}', err])
        populate(self.links, rows)
        if f["manual"]:
            self.fill(f["manual"])
        self.hint.setText(_vi(" ".join(f["notes"] + [
            "Verify part, axis and units. Apply scale overrides this figure only. Export all… saves the result."])))
        self.draw()

    def pick_part(self, row, *_):
        if self.item and 0 <= row < len(self.item["parts"]):
            self.part.setCurrentIndex(row)

    def pick_link(self, row, *_):
        if self.item and 0 <= row < len(self.item["links"]):
            self.fill(self.item["links"][row])

    def fill(self, link):
        self.reference.setCurrentIndex(max(0, self.reference.findData(link["candidate_id"])))
        self.part.setCurrentIndex(self.part.findData(link["part_id"]))
        self.axis.setCurrentText(link["axis"])
        self.mm.setText(f'{link["mm"]:.12g}')

    def show_source(self, *_):
        h = self.hits.get(self.reference.currentData())
        self.open_source.setEnabled(bool(h))
        self.mm.setText(f'{h["mm"]:.12g}' if h else "")
        self.source.setText(_vi((f'P{h["page"]} • {h["location"]} • ' + h["evidence"][:210])
                            if h else "Choose a PDF value or enter a known dimension in mm."))

    def draw(self, *_):
        if not self.item:
            return
        pix = QPixmap(str(self.out / (self.item["overlay"] or self.item["source"])))
        idx = self.part.currentIndex()
        if idx >= 0 and not pix.isNull():
            l, t, r, b = self.item["parts"][idx]["box"]
            painter = QPainter(pix)
            try:
                painter.setPen(QPen(QColor("#dc224e"), 3, Qt.DashLine))
                painter.drawRect(QRectF(l, t, r-l, b-t))
                painter.setPen(QPen(QColor("#dc224e"), 4))
                x, y = (l+r)//2, (t+b)//2
                axis = self.axis.currentText()
                if axis == "Y":
                    painter.drawLine(x, t, x, b)
                else:
                    painter.drawLine(x if axis == "Radius" else l, y, r, y)
            finally:
                painter.end()
        self.preview.setPixmap(pix.scaled(390, 310, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def apply(self):
        try:
            mm = float(self.mm.text().strip().replace(",", "."))
            manual_scale(self.item, self.part.currentData(), self.axis.currentText(),
                         mm, self.hits.get(self.reference.currentData()))
        except ValueError as exc:
            QMessageBox.warning(self, _vi("Check reference"), _vi(str(exc)))
            return
        self.refresh()

    def revert(self):
        reset(self.item)
        self.reference.setCurrentIndex(0)
        self.mm.clear()
        self.refresh()
