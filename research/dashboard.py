from core.vi import vi as _vi, labels as _labels
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from core.config import ROOT_DIR

DEMO = ROOT_DIR / "assets" / "demo" / "demo_research.pdf"


class ResearchHome(QWidget):
    def __init__(self, host):
        super().__init__()
        self.host = host
        self.setObjectName("research")
        self.setStyleSheet("""
        QWidget#research{background:#eff4f8}
        QLabel{color:#203c53} QPushButton{background:white;color:#144368;border:1px solid #b8cbd9;padding:8px 14px;border-radius:5px}
        QPushButton:hover{background:#ddf0f6} QPushButton#primary{background:#0b716f;color:white;font-weight:bold}
        QTableWidget{background:white;border:1px solid #cbdce6;color:#183950;selection-background-color:#cceceb;selection-color:#113753}
        QHeaderView::section{background:#dce8ef;color:#21435d;border:none;padding:8px}
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 20)
        title = QLabel(_vi("RESEARCH    /    PDF WORKSPACE"))
        title.setStyleSheet("font-size:12px;color:#08736e;font-weight:bold")
        layout.addWidget(title)
        head = QLabel(_vi("Read antenna papers"))
        head.setStyleSheet("font-size:26px;font-weight:bold")
        layout.addWidget(head)
        sub = QLabel(
            _vi("Open a local PDF or drop one here. Your original file stays in place.")
        )
        sub.setWordWrap(True)
        layout.addWidget(sub)
        row = QHBoxLayout()
        layout.addLayout(row)
        for name, fn in [
            ("Open PDF…", host.choose_pdf),
            ("Paper Library", host.show_papers),
            ("Sample paper", lambda: host.open_file(DEMO)),
            ("Clear history", self.clear),
        ]:
            button = QPushButton(_vi(name))
            if name.startswith("Open"):
                button.setObjectName("primary")
            button.clicked.connect(fn)
            row.addWidget(button)
        row.addStretch()
        self.summary = QLabel()
        layout.addSpacing(12)
        layout.addWidget(self.summary)
        self.list = QTableWidget(0, 3)
        self.list.setHorizontalHeaderLabels(_labels(["Document", "Page", "Folder"]))
        self.list.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.list.setSelectionMode(QAbstractItemView.SingleSelection)
        self.list.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.list.verticalHeader().hide()
        self.list.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.list.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeToContents
        )
        self.list.cellDoubleClicked.connect(self.resume)
        layout.addWidget(self.list)
        self.status = QLabel()
        self.status.setWordWrap(True)
        self.status.setTextFormat(Qt.PlainText)
        layout.addWidget(self.status)
        self.refresh()
        self.setAcceptDrops(True)

    def refresh(self):
        history = self.host.history
        self.list.setRowCount(len(history.items))
        for i, r in enumerate(history.items):
            p = Path(r["path"])
            for j, value in enumerate(
                (p.name, f"{r['page']} / {r['pages']}", str(p.parent))
            ):
                self.list.setItem(i, j, QTableWidgetItem(value))
        self.summary.setText(
            _vi(f"Recent papers   /   {len(history.items)}     •     Double-click to resume"
            if history.items
            else "No recent papers. Open the sample to try the reader.")
        )
        self.status.setText(
            _vi(history.warning
            or "Offline   •   Last 20 file paths and page positions saved in this workspace.")
        )

    def resume(self, row, *_):
        self.host.open_file(Path(self.host.history.items[row]["path"]))

    def clear(self):
        if (
            QMessageBox.question(
                self,
                _vi("Clear history"),
                _vi("Remove all recent paths and reading positions? PDF files will stay in place."),
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            == QMessageBox.Yes
        ):
            self.host.history.clear()
            self.host.refresh_research()
            self.refresh()

    def dragEnterEvent(self, e):
        if any(
            u.isLocalFile() and u.toLocalFile().lower().endswith(".pdf")
            for u in e.mimeData().urls()
        ):
            e.acceptProposedAction()

    def dropEvent(self, e):
        for u in e.mimeData().urls():
            if u.isLocalFile() and u.toLocalFile().lower().endswith(".pdf"):
                self.host.open_file(Path(u.toLocalFile()))
                e.acceptProposedAction()
                break
