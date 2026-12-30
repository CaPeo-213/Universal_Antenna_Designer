"""Paper catalog UI. All PDF and CST links are local references."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from .database import RULES, PaperStore, digest, matches


def button(row, label, action):
    b = QPushButton(_vi(label))
    b.clicked.connect(action)
    row.addWidget(b)
    return b


def table(labels):
    t = QTableWidget(0, len(labels))
    t.setHorizontalHeaderLabels(_labels(labels))
    t.setEditTriggers(QAbstractItemView.NoEditTriggers)
    t.setSelectionBehavior(QAbstractItemView.SelectRows)
    t.verticalHeader().hide()
    t.verticalHeader().setDefaultSectionSize(35)
    t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
    t.setAlternatingRowColors(True)
    t.setShowGrid(False)
    return t


class PaperEditor(QDialog):
    def __init__(self, parent, record):
        super().__init__(parent)
        self.store = parent.store
        self.record = record
        self.setWindowTitle(_vi("Paper details • review imported metadata"))
        self.resize(620, 570)
        layout = QVBoxLayout(self)
        hint = QLabel(
            _vi("Check the suggested DOI and antenna family against the paper. Changes stay in SQLite.")
        )
        hint.setWordWrap(True)
        layout.addWidget(hint)
        form = QFormLayout()
        layout.addLayout(form)
        self.fields = {}
        for key, label in [
            ("title", "Title"),
            ("authors", "Authors"),
            ("year", "Year"),
            ("doi", "DOI"),
            ("family", "Antenna family"),
            ("collection", "Collection"),
            ("tags", "Tags"),
        ]:
            if key in ("family", "collection"):
                f = _VN_QComboBox()
                f.setEditable(True)
                f.addItems(
                    ["Unclassified", *RULES]
                    if key == "family"
                    else sorted(
                        {r["collection"] for r in parent.rows if r["collection"]}
                    )
                )
                f.setCurrentText(record[key])
            else:
                f = QLineEdit(record[key])
            self.fields[key] = f
            form.addRow(_vi(label), f)
        self.cst = QLineEdit(record["cst"])
        self.cst.setPlaceholderText(_vi("Optional local .cst path"))
        self.cst.setClearButtonEnabled(True)
        row = QHBoxLayout()
        row.addWidget(self.cst)
        button(row, "Browse…", self.link)
        form.addRow(_vi("CST project"), row)
        self.favorite = QCheckBox(_vi("Favorite"))
        self.favorite.setChecked(bool(record["favorite"]))
        form.addRow(_vi(""), self.favorite)
        layout.addWidget(QLabel(_vi("Research notes")))
        self.notes = QPlainTextEdit()
        self.notes.setPlainText(record["notes"])
        layout.addWidget(self.notes)
        box = QDialogButtonBox(QDialogButtonBox.Save | QDialogButtonBox.Cancel)
        box.accepted.connect(self.save)
        box.rejected.connect(self.reject)
        layout.addWidget(box)

    def link(self):
        name, _ = QFileDialog.getOpenFileName(
            self,
            _vi("Link CST project"),
            str(self.parent().host.root),
            _vi("CST Project (*.cst)"),
        )
        if name:
            self.cst.setText(name)

    def save(self):
        data = {
            k: (v.currentText() if isinstance(v, QComboBox) else v.text())
            for k, v in self.fields.items()
        }
        try:
            self.store.edit(
                self.record,
                **data,
                cst=self.cst.text(),
                notes=self.notes.toPlainText(),
                favorite=self.favorite.isChecked(),
            )
        except Exception as exc:
            QMessageBox.warning(self, _vi("Could not save"), _vi(str(exc)))
            return
        self.accept()


class PaperLibrary(QWidget):
    def __init__(self, host):
        super().__init__()
        self.host = host
        self.store = PaperStore(host.root)
        self.rows = []
        self.visible_rows = []
        self.queue = []
        self.results = []
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.step)
        self.setAcceptDrops(True)
        self.setObjectName("paperLibrary")
        self.setStyleSheet("""
        QWidget#paperLibrary{background:#f2f6fa}
        QLabel{color:#234057} QPushButton,QComboBox,QLineEdit{background:white;color:#143b58;border:1px solid #bdd0de;padding:6px;border-radius:4px}
        QPushButton:hover{background:#d8efed} QPushButton:disabled{color:#8da1af}
        QPushButton#primary{background:#096e69;color:white;font-weight:bold;padding:7px 15px}
        QTableWidget{background:white;alternate-background-color:#f7fafc;border:1px solid #d7e4ec;color:#19354c;selection-background-color:#ccebe8;selection-color:#09374a}
        QHeaderView::section{background:#dfebf3;color:#183c58;border:none;padding:7px}
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 10)
        head = QHBoxLayout()
        layout.addLayout(head)
        title = QLabel(_vi("Paper Library"))
        title.setStyleSheet("font-weight:bold;font-size:23px")
        head.addWidget(title)
        head.addStretch()
        self.add = button(head, "Import PDFs…", self.choose)
        self.add.setObjectName("primary")
        button(head, "Refresh", lambda: self.refresh())
        button(head, "Backup…", self.backup)
        self.summary = QLabel()
        layout.addWidget(self.summary)
        filters = QHBoxLayout()
        layout.addLayout(filters)
        self.search = QLineEdit()
        self.search.setPlaceholderText(_vi("Search title, DOI, authors, tags, notes…"))
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.filter)
        filters.addWidget(self.search, 1)
        self.family = _VN_QComboBox()
        self.collection = _VN_QComboBox()
        for field in self.family, self.collection:
            field.setMaximumWidth(175)
            filters.addWidget(field)
            field.currentIndexChanged.connect(self.filter)
        self.fav = QCheckBox(_vi("Favorites"))
        self.fav.toggled.connect(self.filter)
        filters.addWidget(self.fav)
        button(filters, "Reset", self.reset)
        self.grid = table(["Star", "Title", "Family", "Year", "Collection", "Pages"])
        self.grid.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.grid.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.grid.itemSelectionChanged.connect(self.selected)
        self.grid.cellDoubleClicked.connect(lambda r, c: self.read())
        layout.addWidget(self.grid, 1)
        actions = QHBoxLayout()
        layout.addLayout(actions)
        self.single = []
        for label, slot in [
            ("Read PDF", self.read),
            ("Edit / Notes", self.edit),
            ("Favorite", self.star),
            ("Extract PDF", self.extract),
            ("Relink PDF…", self.relink),
            ("Remove", self.remove),
        ]:
            self.single.append(button(actions, label, slot))
        actions.addStretch()
        self.compare_btn = button(actions, "Compare", self.compare)
        self.progress = QProgressBar()
        self.progress.hide()
        layout.addWidget(self.progress)
        foot = QHBoxLayout()
        layout.addLayout(foot)
        self.status = QLabel(
            _vi("Drop PDF files here or use Import PDFs. Double-click to read.")
        )
        self.status.setTextFormat(Qt.PlainText)
        self.status.setWordWrap(True)
        foot.addWidget(self.status, 1)
        self.cancel = button(foot, "Stop import", self.stop)
        self.cancel.hide()
        self.details = button(foot, "Import log", self.log)
        self.details.setEnabled(False)
        self.source = QLabel(self)
        self.source.setTextFormat(Qt.PlainText)
        self.source.hide()
        self.refresh()

    def warn(self, exc):
        QMessageBox.warning(self, _vi("Paper Library"), _vi(str(exc)))

    def selection(self):
        return [
            self.visible_rows[ix.row()]
            for ix in self.grid.selectionModel().selectedRows()
        ]

    def selected(self):
        rows = self.selection()
        for b in self.single:
            b.setEnabled(len(rows) == 1)
        self.compare_btn.setEnabled(2 <= len(rows) <= 4)
        self.single[2].setText(
            "Unstar" if len(rows) == 1 and rows[0]["favorite"] else "Favorite"
        )
        if len(rows) == 1:
            r = rows[0]
            info = "\n\n".join(
                [
                    r["title"],
                    r["authors"],
                    "DOI  " + (r["doi"] or "—"),
                    "Tags  " + r["tags"],
                    r["notes"][:1200],
                    "PDF  " + r["path"],
                    "CST  " + (r["cst"] or "—"),
                ]
            )
        else:
            info = "Select 2–4 papers with Ctrl or Shift to compare their metadata."
        self.source.setText(_vi(info))

    def refresh(self, pk=None):
        try:
            self.rows = self.store.all()
        except Exception as exc:
            self.warn(exc)
            return
        for key, field, label in [
            ("family", self.family, "All families"),
            ("collection", self.collection, "All collections"),
        ]:
            old = field.currentData()
            field.blockSignals(True)
            field.clear()
            field.addItem(label, None)
            for s in sorted({r[key] for r in self.rows if r[key]}, key=str.casefold):
                field.addItem(s, s)
            field.setCurrentIndex(max(0, field.findData(old)))
            field.blockSignals(False)
        self.filter()
        if pk is not None:
            for i, r in enumerate(self.visible_rows):
                if r["id"] == pk:
                    self.grid.selectRow(i)
                    break

    def reset(self):
        self.search.clear()
        self.family.setCurrentIndex(0)
        self.collection.setCurrentIndex(0)
        self.fav.setChecked(False)

    def filter(self, *_):
        self.grid.blockSignals(True)
        self.grid.clearSelection()
        self.visible_rows = [
            r
            for r in self.rows
            if (not self.fav.isChecked() or r["favorite"])
            and (
                not self.family.currentData()
                or self.family.currentData() == r["family"]
            )
            and (
                not self.collection.currentData()
                or self.collection.currentData() == r["collection"]
            )
            and matches(r, self.search.text())
        ]
        self.grid.setRowCount(len(self.visible_rows))
        for i, r in enumerate(self.visible_rows):
            for j, value in enumerate(
                (
                    "★" if r["favorite"] else "",
                    r["title"],
                    r["family"],
                    r["year"],
                    r["collection"],
                    str(r["pages"]),
                )
            ):
                item = QTableWidgetItem(value)
                self.grid.setItem(i, j, item)
        self.grid.blockSignals(False)
        self.summary.setText(
            _vi(f"{len(self.visible_rows)} of {len(self.rows)} papers    •    {sum(r['favorite'] for r in self.rows)} favorites    •    Local SQLite")
        )
        if self.visible_rows:
            self.grid.selectRow(0)
        self.selected()

    def choose(self):
        paths, _ = QFileDialog.getOpenFileNames(
            self, _vi("Import papers"), str(self.host.root), _vi("PDF documents (*.pdf *.PDF)")
        )
        if paths:
            self.begin(paths)

    def begin(self, paths):
        if self.queue:
            self.warn("An import is already in progress.")
            return
        self.queue = list(paths)
        if not self.queue:
            return
        self.results = []
        self.last = None
        self.progress.setRange(0, len(self.queue))
        self.progress.setValue(0)
        self.progress.show()
        self.cancel.show()
        self.add.setEnabled(False)
        self.details.setEnabled(False)
        self.status.setText(_vi("Reading local PDFs…"))
        self.timer.start(1)

    def step(self):
        if not self.queue:
            return
        path = Path(self.queue.pop(0))
        try:
            state, self.last = self.store.add(path)
            self.results.append((state, str(path)))
        except Exception as exc:
            self.results.append(("Error", f"{path} — {exc}"))
        self.progress.setValue(len(self.results))
        if self.queue:
            self.status.setText(_vi(f"Imported or checked {len(self.results)} files…"))
            self.timer.start(1)
        else:
            self.stop()

    def stop(self):
        self.timer.stop()
        remaining = len(self.queue)
        self.queue = []
        self.progress.hide()
        self.cancel.hide()
        self.add.setEnabled(True)
        self.details.setEnabled(True)
        self.reset()
        self.refresh(self.last)
        totals = [
            f"{k}  {sum(state == k for state, _ in self.results)}"
            for k in ("Added", "Added • same DOI", "Duplicate", "Error")
            if any(state == k for state, _ in self.results)
        ]
        if remaining:
            totals.append(f"Skipped  {remaining}")
        self.status.setText(
            _vi("    |    ".join(totals) + "    •    Check DOI and family in Edit / Notes.")
        )

    def log(self):
        dialog = QDialog(self)
        dialog.setWindowTitle(_vi("Last import"))
        dialog.resize(690, 370)
        layout = QVBoxLayout(dialog)
        view = QPlainTextEdit()
        view.setReadOnly(True)
        view.setPlainText(
            "\n".join(f"{state}   {name}" for state, name in self.results)
        )
        layout.addWidget(view)
        dialog.exec()
        dialog.deleteLater()

    def one(self, fn):
        items = self.selection()
        if len(items) == 1:
            try:
                fn(items[0])
            except Exception as exc:
                self.warn(exc)

    def read(self):
        self.open_selected(False)

    def extract(self):
        self.open_selected(True)

    def open_selected(self, extract):
        def open_row(r):
            p = Path(r["path"])
            if not p.is_file():
                raise ValueError(
                    "PDF unavailable. Use Relink PDF to locate the original."
                )
            if digest(p) != r["digest"]:
                raise ValueError(
                    "The PDF has changed. Locate the original or import the revised PDF under a new name."
                )
            if extract:
                self.host.open_tab("extract", p)
            else:
                self.host.open_file(p)

        self.one(open_row)

    def edit(self):
        def update(r):
            dialog = PaperEditor(self, r)
            if dialog.exec():
                self.refresh(r["id"])
            dialog.deleteLater()

        self.one(update)

    def star(self):
        def update(r):
            self.store.edit(r, favorite=not r["favorite"])
            self.refresh(r["id"])

        self.one(update)

    def remove(self):
        def forget(r):
            if (
                QMessageBox.question(
                    self,
                    _vi("Remove paper"),
                    _vi("Delete this catalog record, notes and links? PDF and CST files will stay in place."),
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No,
                )
                == QMessageBox.Yes
            ):
                self.store.remove(r)
                self.refresh()

        self.one(forget)

    def relink(self):
        def locate(r):
            p, _ = QFileDialog.getOpenFileName(
                self, _vi("Locate identical PDF"), str(self.host.root), _vi("PDF (*.pdf *.PDF)")
            )
            if p:
                self.store.relink(r, p)
                self.refresh(r["id"])

        self.one(locate)

    def compare(self):
        rows = self.selection()
        if not 2 <= len(rows) <= 4:
            return
        dialog = QDialog(self)
        dialog.resize(960, 540)
        dialog.setWindowTitle(_vi("Compare paper records"))
        layout = QVBoxLayout(dialog)
        grid = table(["Field"] + [f"Paper {i + 1}" for i in range(len(rows))])
        for j in range(len(rows)):
            grid.horizontalHeader().setSectionResizeMode(j + 1, QHeaderView.Stretch)
        keys = (
            "title",
            "authors",
            "year",
            "doi",
            "family",
            "collection",
            "tags",
            "pages",
            "notes",
            "cst",
        )
        grid.setRowCount(len(keys))
        for i, k in enumerate(keys):
            for j, v in enumerate([k.upper()] + [str(r[k]) for r in rows]):
                grid.setItem(i, j, QTableWidgetItem(v))
        layout.addWidget(grid)
        grid.resizeRowsToContents()
        QTimer.singleShot(0, grid.resizeRowsToContents)
        dialog.exec()
        dialog.deleteLater()

    def backup(self):
        name, _ = QFileDialog.getSaveFileName(
            self,
            _vi("Save new database backup"),
            str(self.host.root / "papers-backup.sqlite3"),
            _vi("SQLite (*.sqlite3)"),
        )
        if name:
            try:
                self.store.backup(name)
                self.status.setText(
                    _vi("Catalog backup saved. Original PDF and CST files remain separate.")
                )
            except Exception as exc:
                self.warn(exc)

    def dragEnterEvent(self, event):
        if any(
            u.isLocalFile() and u.toLocalFile().lower().endswith(".pdf")
            for u in event.mimeData().urls()
        ):
            event.acceptProposedAction()

    def dropEvent(self, event):
        self.begin(
            [
                u.toLocalFile()
                for u in event.mimeData().urls()
                if u.isLocalFile() and u.toLocalFile().lower().endswith(".pdf")
            ]
        )
        event.acceptProposedAction()
