from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QDialog,
    QFileDialog,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
)

from core.config import VERSION

from .report import DEMO, generate


class ReportDialog(QDialog):
    def __init__(self, parent=None, folder=None):
        super().__init__(parent)
        self.setWindowTitle(_vi(f"UAD {VERSION}  |  Automatic Report Generator"))
        self.setMinimumWidth(730)
        grid = QGridLayout(self)
        grid.setSpacing(12)
        grid.setColumnStretch(1, 1)
        grid.addWidget(
            QLabel(
                _vi("Chọn các tệp cùng thiết kế, lần chạy và cổng. Chỉ cần một nguồn để xuất.")
            ),
            0,
            0,
            1,
            3,
        )
        self.inputs = []
        for i, label in enumerate(
            [
                "Tiêu đề",
                "Người lập",
                "Design / Setup JSON",
                "S11 CSV / CST",
                "Farfield FFS",
                "Thư mục xuất",
            ]
        ):
            field = QLineEdit()
            self.inputs.append(field)
            grid.addWidget(QLabel(_vi(label)), i + 1, 0)
            grid.addWidget(field, i + 1, 1)
            if i >= 2:
                button = QPushButton(_vi("Chọn…"))
                button.clicked.connect(
                    lambda checked=False, index=i: self.browse(index)
                )
                grid.addWidget(button, i + 1, 2)
        self.inputs[4].setPlaceholderText(_vi("Có thể chọn nhiều tệp, phân cách bằng |"))
        self.inputs[5].setText(str((Path(folder or Path.cwd()) / "reports").resolve()))
        self.unit = _VN_QComboBox()
        self.unit.addItems(["GHz", "MHz", "kHz", "Hz"])
        grid.addWidget(QLabel(_vi("Đơn vị trục f của CST")), 7, 0)
        grid.addWidget(self.unit, 7, 1)
        self.checks = {}
        line = QHBoxLayout()
        for ext, label in [("docx", "Word"), ("pdf", "PDF"), ("xlsx", "Excel")]:
            box = QCheckBox(_vi(label))
            box.setChecked(True)
            line.addWidget(box)
            self.checks[ext] = box
        grid.addLayout(line, 8, 1)
        self.status = QLabel(_vi("Có thể thử Load Demo trước khi kết nối CST."))
        self.status.setWordWrap(True)
        grid.addWidget(self.status, 9, 0, 1, 3)
        demo = QPushButton(_vi("Load Demo"))
        demo.clicked.connect(self.demo)
        grid.addWidget(demo, 10, 0)
        self.go = QPushButton(_vi("Generate Report"))
        self.go.clicked.connect(self.run)
        grid.addWidget(self.go, 10, 1)
        self.open_button = QPushButton(_vi("Open Folder"))
        self.open_button.setEnabled(False)
        self.open_button.clicked.connect(
            lambda: QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.result)))
        )
        grid.addWidget(self.open_button, 10, 2)
        reset = QPushButton(_vi("Clear Inputs"))
        reset.clicked.connect(self.clear)
        grid.addWidget(reset, 1, 2)
        self.result = None

    def clear(self):
        for f in self.inputs[:5]:
            f.clear()
        self.status.setText(_vi("Chọn tệp dữ liệu."))
        self.open_button.setEnabled(False)

    def demo(self):
        self.clear()
        for field, path in zip(self.inputs[2:5], DEMO):
            field.setText(str(path.resolve()))
        self.status.setText(_vi("Dữ liệu mẫu tổng hợp, chỉ dùng kiểm thử."))

    def browse(self, i):
        base = str(Path(self.inputs[5].text()).parent)
        if i == 5:
            value = QFileDialog.getExistingDirectory(self, _vi("Output"), base)
        elif i == 4:
            value = "|".join(
                QFileDialog.getOpenFileNames(
                    self, _vi("Farfield"), base, _vi("Farfield (*.ffs)")
                )[0]
            )
        else:
            value = QFileDialog.getOpenFileName(
                self,
                _vi("Input"),
                base,
                _vi("Design (*.json)" if i == 2 else "S11 (*.csv *.cst)"),
            )[0]
        if value:
            self.inputs[i].setText(value)

    def run(self):
        title, author, design, s11, files, folder = [
            f.text().strip() for f in self.inputs
        ]
        self.open_button.setEnabled(False)
        self.result = None
        self.go.setEnabled(False)
        self.status.setText(_vi("Đang tạo báo cáo…"))
        QApplication.processEvents()
        try:
            if not folder:
                raise ValueError("Chọn thư mục xuất.")
            self.result = generate(
                folder,
                [k for k, b in self.checks.items() if b.isChecked()],
                title=title,
                author=author,
                design=design,
                s11=s11,
                unit=self.unit.currentText(),
                ffs=[v.strip() for v in files.split("|") if v.strip()],
            )
            self.status.setText(_vi("Đã lưu tại " + str(self.result)))
            self.open_button.setEnabled(True)
        except Exception as exc:
            self.status.setText(_vi("Xuất báo cáo thất bại."))
            QMessageBox.warning(self, _vi("UAD Report"), _vi(str(exc)))
        finally:
            self.go.setEnabled(True)
