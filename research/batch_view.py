"""Local PDF batch dialog with isolated, cancellable extraction workers."""
from core.vi import vi as _vi

import csv, json, sys
from pathlib import Path
from PySide6.QtCore import QProcess, QTimer, QUrl, Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QProgressBar,
)
from .recognition_view import grid
from tools.batch_pdf import summarize, FIELDS, safe_name
from PySide6.QtWidgets import QTableWidgetItem


class BatchDialog(QDialog):
    def __init__(self, parent, files, folder):
        super().__init__(parent)
        self.queue = list(map(Path, files))
        self.output = Path(folder)
        self.setWindowTitle(_vi("UAD • Batch PDF"))
        self.resize(930, 465)
        layout = QVBoxLayout(self)
        self.label = QLabel()
        self.label.setTextFormat(Qt.PlainText)
        layout.addWidget(self.label)
        self.progress = QProgressBar()
        self.progress.setRange(0, len(files))
        layout.addWidget(self.progress)
        self.table = grid(
            ["PDF", "Trang", "Bảng", "Chữ", "Nhãn", "Có tỷ lệ", "Trạng thái"]
        )
        layout.addWidget(self.table)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        reveal = QPushButton(_vi("Mở thư mục kết quả"))
        reveal.clicked.connect(
            lambda: QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.output)))
        )
        bar.addWidget(reveal)
        self.stop = QPushButton(_vi("Dừng"))
        self.stop.clicked.connect(self.reject)
        bar.addWidget(self.stop)
        self.worker = QProcess(self)
        self.worker.setWorkingDirectory(str(Path(__file__).resolve().parents[1]))
        self.worker.finished.connect(self.finished_pdf)
        self.worker.errorOccurred.connect(self.failed)
        self.cancelled = False
        with (self.output / "summary.csv").open(
            "w", encoding="utf-8-sig", newline=""
        ) as fp:
            csv.writer(fp).writerow(FIELDS)
        QTimer.singleShot(0, self.start_next)

    def failed(self, error):
        if error == QProcess.FailedToStart:
            self.finished_pdf(-1)

    def start_next(self):
        if self.cancelled:
            return
        if not self.queue:
            self.label.setText(
                _vi("Đã xử lý xong. Xem summary.csv và thư mục theo số thứ tự. Kiểm tra kích thước trước khi dựng.")
            )
            self.stop.setText(_vi("Đóng"))
            return
        self.current = self.queue.pop(0)
        self.index = self.table.rowCount() + 1
        self.target = self.output / f"{self.index:03}"
        self.label.setText(
            _vi(f"{self.index}/{self.progress.maximum()} • {self.current.name}")
        )
        self.worker.setStandardOutputFile(str(self.target) + ".log")
        self.worker.setProcessChannelMode(QProcess.MergedChannels)
        self.worker.start(
            sys.executable,
            [
                "-m",
                "research.extract",
                str(self.current.resolve()),
                str(self.target.resolve()),
            ],
        )

    def finished_pdf(self, code, *_):
        if self.cancelled:
            return
        try:
            if code:
                raise ValueError("Failed")
            row = summarize(
                json.loads((self.target / "extraction.json").read_text(encoding="utf8"))
            )
        except (ValueError, KeyError, OSError):
            row = dict(status="ERROR")
        row.update(id=self.index, file=safe_name(self.current.name))
        try:
            with (self.output / "summary.csv").open(
                "a", encoding="utf8", newline=""
            ) as fp:
                csv.DictWriter(fp, fieldnames=FIELDS).writerow(row)
        except OSError as exc:
            self.label.setText(_vi(str(exc)))
            self.stop.setText(_vi("Đóng"))
            return
        i = self.table.rowCount()
        self.table.insertRow(i)
        for j, k in enumerate(
            (
                "file",
                "pages",
                "table_values",
                "caption_text",
                "number_labels",
                "scaled_views",
                "status",
            )
        ):
            self.table.setItem(i, j, QTableWidgetItem(str(row.get(k, "—"))))
        self.progress.setValue(i + 1)
        QTimer.singleShot(0, self.start_next)

    def reject(self):
        self.cancelled = True
        if self.worker.state() != QProcess.NotRunning:
            self.worker.kill()
            self.worker.waitForFinished(3000)
        super().reject()
