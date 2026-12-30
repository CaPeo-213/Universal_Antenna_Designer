"""Single-page raster reader. No web engine, embedded actions or external links."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

import math
from pathlib import Path

from PySide6.QtCore import QEvent, QModelIndex, QSize, Qt, QTimer
from PySide6.QtGui import QColor, QKeySequence, QPainter, QPixmap, QShortcut
from PySide6.QtPdf import QPdfBookmarkModel, QPdfDocument, QPdfSearchModel
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTreeView,
    QVBoxLayout,
    QWidget,
)


def load_document(path):
    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError(f"PDF not found: {p}")
    doc = QPdfDocument(None)
    error = doc.load(str(p))
    if error != QPdfDocument.Error.None_ or doc.pageCount() < 1:
        doc.close()
        if error in (
            QPdfDocument.Error.IncorrectPassword,
            QPdfDocument.Error.UnsupportedSecurityScheme,
        ):
            raise ValueError("Protected PDF. Open an authorized unlocked copy.")
        raise ValueError(
            f"Cannot read PDF ({error.name}). Check the file or download it again."
        )
    return doc


class Reader(QWidget):
    def __init__(self, path, history):
        super().__init__()
        self.path = Path(path).resolve()
        self.history = history
        self.doc = load_document(self.path)
        self.doc.setParent(self)
        self.pages = self.doc.pageCount()
        self.closed = False
        self.index = -1
        self.current_hit = -1
        self.setStyleSheet("""
        QPushButton,QLineEdit{padding:4px 7px;border:1px solid #b4c9d7;border-radius:4px;background:white;color:#1a3952}
        QPushButton:hover{background:#d8edef} QPushButton:disabled{color:#9baeba}
        QScrollArea#canvas{background:#344756;border:0px}
        """)
        main = QVBoxLayout(self)
        main.setContentsMargins(6, 6, 6, 5)
        tools = QHBoxLayout()
        main.addLayout(tools)

        def button(row, text, fn):
            b = QPushButton(_vi(text))
            b.clicked.connect(fn)
            row.addWidget(b)
            return b

        self.panel_button = button(tools, "Contents", self.toggle)
        self.prev = button(tools, "‹", lambda: self.go(self.index - 1))
        self.page = QSpinBox()
        self.page.setRange(1, self.pages)
        self.page.setKeyboardTracking(False)
        self.page.valueChanged.connect(lambda n: self.go(n - 1))
        tools.addWidget(self.page)
        tools.addWidget(QLabel(_vi(f"/ {self.pages}")))
        self.next = button(tools, "›", lambda: self.go(self.index + 1))
        tools.addStretch()
        self.zoom = _VN_QComboBox()
        self.zoom.addItems(
            [
                "Fit width",
                "Fit page",
                "50%",
                "75%",
                "100%",
                "125%",
                "150%",
                "200%",
                "300%",
                "400%",
            ]
        )
        self.zoom.currentIndexChanged.connect(self.render)
        tools.addWidget(self.zoom)
        button(tools, "−", lambda: self.magnify(-1))
        button(tools, "+", lambda: self.magnify(1))
        search = QHBoxLayout()
        main.addLayout(search)
        self.query = QLineEdit()
        self.query.setClearButtonEnabled(True)
        self.query.setPlaceholderText(_vi("Find text in this PDF   •   Ctrl+F"))
        self.query.setMaxLength(256)
        search.addWidget(self.query, 1)
        self.counter = QLabel()
        search.addWidget(self.counter)
        button(search, "Previous", lambda: self.hit(-1))
        button(search, "Next", lambda: self.hit(1))
        split = QSplitter()
        main.addWidget(split, 1)
        self.panel = QTabWidget()
        self.panel.setMinimumWidth(155)
        split.addWidget(self.panel)
        self.outline = QTreeView()
        self.bookmarks = QPdfBookmarkModel(self)
        self.bookmarks.setDocument(self.doc)
        self.outline.setModel(self.bookmarks)
        self.outline.setHeaderHidden(True)
        self.outline.clicked.connect(
            lambda ix: self.go(ix.data(int(QPdfBookmarkModel.Role.Page)))
        )
        self.panel.addTab(self.outline, _vi("Outline"))
        self.text = QPlainTextEdit()
        self.text.setReadOnly(True)
        self.panel.addTab(self.text, _vi("Page text"))
        if not self.bookmarks.rowCount(QModelIndex()):
            self.panel.setTabEnabled(0, False)
            self.panel.setCurrentIndex(1)
        self.canvas = QScrollArea()
        self.canvas.setObjectName("canvas")
        self.canvas.setAlignment(Qt.AlignCenter)
        self.paper = QLabel()
        self.paper.setStyleSheet("background:white")
        self.canvas.setWidget(self.paper)
        split.addWidget(self.canvas)
        split.setStretchFactor(1, 1)
        split.setSizes([200, 740])
        self.status = QLabel()
        self.status.setTextFormat(Qt.PlainText)
        main.addWidget(self.status)
        self.source = QLabel(_vi(str(self.path)), self)
        self.source.setTextFormat(Qt.PlainText)
        self.source.hide()
        fields = QPdfDocument.MetaDataField
        self.summary = QLabel(self)
        self.summary.setTextFormat(Qt.PlainText)
        self.summary.setText(
            "\n".join(
                f"{_vi(f.name)}: {v}"
                for f in (fields.Title, fields.Author, fields.Subject, fields.Keywords)
                if (v := self.doc.metaData(f))
            )
        )
        self.summary.hide()
        self.finder = QPdfSearchModel(self)
        self.finder.setDocument(self.doc)
        self.finder.rowsInserted.connect(self.results)
        self.delay = QTimer(self)
        self.delay.setSingleShot(True)
        self.delay.timeout.connect(self.find)
        self.query.textChanged.connect(self.changed)
        self.query.returnPressed.connect(self.enter)
        self.resize_timer = QTimer(self)
        self.resize_timer.setSingleShot(True)
        self.resize_timer.timeout.connect(self.render)
        self.canvas.viewport().installEventFilter(self)
        for key, fn in [
            ("Ctrl+F", self.focus_search),
            ("F3", lambda: self.hit(1)),
            ("Shift+F3", lambda: self.hit(-1)),
            ("PgDown", lambda: self.go(self.index + 1)),
            ("PgUp", lambda: self.go(self.index - 1)),
            ("Ctrl+G", self.focus_page),
        ]:
            s = QShortcut(QKeySequence(key), self)
            s.setContext(Qt.WidgetWithChildrenShortcut)
            s.activated.connect(fn)
        self.go(min(history.position(self.path), self.pages) - 1)

    def focus_page(self):
        self.page.setFocus()
        self.page.selectAll()

    def focus_search(self):
        self.query.setFocus()
        self.query.selectAll()

    def toggle(self):
        self.panel.setVisible(self.panel.isHidden())

    def eventFilter(self, obj, event):
        if (
            event.type() == QEvent.Resize
            and not self.closed
            and self.zoom.currentIndex() < 2
        ):
            self.resize_timer.start(90)
        return False

    def go(self, index):
        if self.closed or type(index) != int or not 0 <= index < self.pages:
            return
        if self.index != index:
            self.index = index
            self.page.blockSignals(True)
            self.page.setValue(index + 1)
            self.page.blockSignals(False)
            self.prev.setEnabled(index > 0)
            self.next.setEnabled(index + 1 < self.pages)
            content = self.doc.getAllText(index).text().strip()
            self.text.setPlainText(content)
            self.text.setPlaceholderText(
                _vi("No text layer detected. Scanned pages require OCR.")
            )
            self.history.remember(self.path, index + 1, self.pages)
            self.canvas.verticalScrollBar().setValue(0)
        self.render()

    def magnify(self, direction):
        values = [50, 75, 100, 125, 150, 200, 300, 400]
        choices = [n for n in values if (n - self.percent) * direction > 0.1]
        if choices:
            self.zoom.setCurrentText(
                f"{min(choices) if direction > 0 else max(choices)}%"
            )

    def render(self, *_):
        if self.closed or self.index < 0:
            return
        sz = self.doc.pagePointSize(self.index)
        w, h = sz.width(), sz.height()
        self.percent = 100
        if not (0 < w < 1e7 and 0 < h < 1e7):
            self.paper.clear()
            self.status.setText(_vi("Invalid PDF page size"))
            return
        area = self.canvas
        scale = max(80, area.width() - 27) / w
        if self.zoom.currentIndex() == 1:
            scale = min(scale, max(80, area.height() - 16) / h)
        if self.zoom.currentIndex() >= 2:
            scale = float(self.zoom.currentText()[:-1]) / 75
        scale = min(scale, 5500 / max(w, h), math.sqrt(10500000 / (w * h)))
        self.percent = scale * 75
        size = QSize(max(1, round(w * scale)), max(1, round(h * scale)))
        image = self.doc.render(self.index, size)
        if image.isNull():
            self.status.setText(_vi("Page could not be rendered"))
            self.paper.clear()
            return
        focus = None
        if self.finder.searchString():
            painter = QPainter(image)
            painter.scale(image.width() / w, image.height() / h)
            try:
                current = (
                    self.finder.resultAtIndex(self.current_hit)
                    if 0 <= self.current_hit < self.count()
                    else None
                )
                for link in self.finder.resultsOnPage(self.index):
                    for rect in link.rectangles():
                        painter.fillRect(rect, QColor(255, 205, 35, 105))
                if current and current.page() == self.index:
                    for rect in current.rectangles():
                        painter.fillRect(rect, QColor(245, 120, 30, 125))
                        focus = rect.center()
            finally:
                painter.end()
        self.paper.setPixmap(QPixmap.fromImage(image))
        self.paper.resize(size)
        if focus:
            self.canvas.ensureVisible(
                int(focus.x() * scale), int(focus.y() * scale), 70, 65
            )
        self.status.setText(
            _vi(f"Trang {self.index + 1} / {self.pages}   •   {self.percent:.0f}%   •   "
            + (
                "Text available"
                if self.text.toPlainText()
                else "Image only / no text detected"
            )
            + ("   •   History not saved" if self.history.warning else ""))
        )

    def count(self):
        return self.finder.rowCount(QModelIndex())

    def changed(self, *_):
        self.current_hit = -1
        self.counter.setText(_vi("…" if self.query.text().strip() else ""))
        self.delay.start(260)

    def enter(self):
        if self.delay.isActive():
            self.find()
        else:
            self.hit(1)

    def find(self):
        if self.closed:
            return
        self.delay.stop()
        self.current_hit = -1
        self.finder.setSearchString(self.query.text().strip())
        self.results()
        if not self.count():
            self.render()

    def results(self, *_):
        if self.closed or self.delay.isActive():
            return
        total = self.count()
        if total and self.current_hit < 0:
            self.hit(1)
            return
        self.counter.setText(
            _vi(f"{self.current_hit + 1} / {total}" if self.finder.searchString() else "")
        )

    def hit(self, delta):
        if self.delay.isActive():
            self.find()
            return
        if self.closed or not self.count():
            return
        self.current_hit = (self.current_hit + delta) % self.count()
        self.counter.setText(_vi(f"{self.current_hit + 1} / {self.count()}"))
        self.go(self.finder.resultAtIndex(self.current_hit).page())

    def release(self):
        if self.closed:
            return
        self.closed = True
        self.delay.stop()
        self.resize_timer.stop()
        self.finder.setSearchString("")
        self.doc.close()
