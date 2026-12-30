"""Shared CPU/CUDA preferences and a reviewed CST GPU launch for saved projects."""
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLabel, QComboBox, QSpinBox, QCheckBox, QApplication,
    QPushButton, QDialogButtonBox, QMessageBox
)
from gui.shared_settings import prefs
from simulation import backend


MODES = [
    ("CPU • NumPy", "cpu"),
    ("Tự động • CUDA nếu dùng được, nếu không dùng CPU", "auto"),
    ("Chỉ GPU • lỗi nếu CUDA không khả dụng", "gpu"),
]


def load_preferences(root):
    cfg = prefs(root)
    try:
        backend.configure(cfg.value("compute_mode", "cpu", type=str),
                          cfg.value("compute_device", 0, type=int))
    except (ValueError, TypeError):
        backend.configure()


def last_text():
    p = backend.policy()
    status = backend.last_status()
    mode = {"cpu": "CPU", "auto": "Tự động", "gpu": "Chỉ GPU"}[p.mode]
    result = f"Chế độ tính số: {mode}"
    if status:
        actual = status.backend
        if actual == "CPU" and status.requested == "auto":
            actual = "CPU (CUDA không khả dụng)"
        result += f" | Lần tính gần nhất: {status.operation} → {actual}"
    return result


def add_indicator(dialog, layout):
    label = QLabel(last_text())
    label.setWordWrap(True)
    layout.insertWidget(0, label)
    timer = QTimer(label)
    def refresh():
        label.setText(last_text())
        status = backend.last_status()
        label.setToolTip(status.detail if status else "Chưa tính số trong phiên này.")
    timer.timeout.connect(refresh)
    timer.start(500)
    return label


class ComputeDialog(QDialog):
    def __init__(self, host):
        super().__init__(host)
        self.root = host.project_dir
        self.setWindowTitle("UAD 1.8.5 • Cấu hình GPU toàn hệ thống")
        self.resize(690, 440)
        layout = QVBoxLayout(self)
        info = QLabel("CUDA/CuPy tính đáp ứng LC, RLC, Monte Carlo, phối hợp trở kháng, vi dải và hệ số mảng. "
                      "CST GPU sử dụng solver riêng; không phụ thuộc vào CuPy.")
        info.setWordWrap(True)
        layout.addWidget(info)
        form = QFormLayout()
        layout.addLayout(form)
        self.mode = QComboBox()
        for label, key in MODES:
            self.mode.addItem(label, key)
        self.mode.setCurrentIndex([k for _, k in MODES].index(backend.policy().mode))
        form.addRow("Backend tính số", self.mode)
        self.device = QSpinBox()
        self.device.setRange(0, 15)
        self.device.setValue(backend.policy().device)
        form.addRow("Chỉ số GPU CUDA (0 = đầu tiên)", self.device)
        cfg = prefs(self.root)
        self.cst = QCheckBox("Yêu cầu GPU cho CST Time Domain")
        self.cst.setChecked(cfg.value("gpu", False, type=bool))
        form.addRow(self.cst)
        self.count = QSpinBox()
        self.count.setRange(1, 16)
        self.count.setValue(cfg.value("gpu_count", 1, type=int))
        self.count.setEnabled(self.cst.isChecked())
        self.cst.toggled.connect(self.count.setEnabled)
        form.addRow("Số GPU CST", self.count)
        self.gpu_mode = QComboBox()
        self.gpu_mode.addItem("Batch • giải phóng phiên trống an toàn", "batch")
        self.gpu_mode.addItem("API cùng phiên CST • thử nghiệm", "session")
        self.gpu_mode.setCurrentIndex(max(0,self.gpu_mode.findData(cfg.value("gpu_mode","batch",type=str))))
        self.gpu_mode.setEnabled(self.cst.isChecked())
        self.cst.toggled.connect(self.gpu_mode.setEnabled)
        form.addRow("Cách chạy GPU CST", self.gpu_mode)
        test = QPushButton("Kiểm tra CUDA bằng phép tính thực")
        test.clicked.connect(self.test)
        layout.addWidget(test)
        self.status = QLabel("Chưa kiểm tra. CST yêu cầu GPU, nhưng cần xác nhận bằng solver log và giấy phép. RTX 4050 Laptop không nằm trong danh sách GPU được CST 2024 xác minh; đọc docs/gpu160/README.md.")
        self.status.setWordWrap(True)
        layout.addWidget(self.status, 1)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.save)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def test(self):
        cp, detail = backend.probe(self.device.value(), refresh=True)
        self.status.setText(("CUDA PASS • " if cp is not None else "CUDA không khả dụng • ") + detail)
        return cp is not None

    def save(self):
        mode, device = self.mode.currentData(), self.device.value()
        if mode == "gpu" and not self.test():
            QMessageBox.warning(self, "GPU", "Không lưu chế độ chỉ GPU khi CUDA chưa hoạt động. Hãy sửa CUDA hoặc chọn Tự động.")
            return
        cfg = prefs(self.root)
        for k, v in dict(compute_mode=mode, compute_device=device,
                         gpu=self.cst.isChecked(), gpu_count=self.count.value(), gpu_mode=self.gpu_mode.currentData()).items():
            cfg.setValue(k, v)
        cfg.sync()
        backend.configure(mode, device)
        self.accept()


class ExistingGPUDialog(QDialog):
    """For generated array/CAD/external projects after manual solver review."""
    def __init__(self, host):
        super().__init__(host)
        self.setWindowTitle("Chạy GPU • dự án CST đang mở")
        self.resize(590, 230)
        self.host = host
        self.job = None
        self.running_api = False
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.poll)
        layout = QVBoxLayout(self)
        current = str(host.controller.project_path or "Chưa mở dự án")
        self.info = QLabel(current + "\n"
            "Chỉ dùng khi CST đã chọn HF Time Domain với thiết lập tương thích GPU. "
            "Kiểm tra cổng, kích thích, mesh và monitors trong CST trước. "
            "UAD có thể chạy batch hoặc yêu cầu GPU trên cùng phiên qua VBA; không đổi loại solver hoặc áp trọng số mảng.")
        self.info.setWordWrap(True)
        layout.addWidget(self.info)
        self.confirm = QCheckBox("Tôi đã kiểm tra dự án và solver Time Domain.")
        layout.addWidget(self.confirm)
        self.count = QSpinBox()
        self.count.setRange(1, 16)
        self.count.setValue(prefs(host.project_dir).value("gpu_count", 1, type=int))
        form = QFormLayout()
        form.addRow("Số GPU yêu cầu", self.count)
        self.gpu_mode = QComboBox()
        self.gpu_mode.addItem("GPU batch (tương thích)", "batch")
        self.gpu_mode.addItem("GPU API cùng phiên (thử nghiệm)", "session")
        self.gpu_mode.setCurrentIndex(max(0,self.gpu_mode.findData(prefs(host.project_dir).value("gpu_mode","batch",type=str))))
        form.addRow("Cách chạy", self.gpu_mode)
        layout.addLayout(form)
        self.status = QLabel("Chưa chạy.")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.start = QPushButton("Lưu và chạy GPU")
        self.start.setEnabled(False)
        self.confirm.toggled.connect(self.start.setEnabled)
        self.start.clicked.connect(self.launch)
        layout.addWidget(self.start)
        self.close_button = QPushButton("Đóng")
        self.close_button.clicked.connect(self.reject)
        layout.addWidget(self.close_button)

    def launch(self):
        from simulation.setup import Run
        from simulation.acceleration import Batch
        if self.gpu_mode.currentData() == "session":
            self.running_api = True
            for w in (self.start, self.confirm, self.count, self.gpu_mode, self.close_button):
                w.setEnabled(False)
            self.status.setText("Đang yêu cầu GPU trên phiên CST hiện tại. Chờ API trả về; xem solver log.")
            QApplication.processEvents()
            try:
                Run.adopt(self.host.controller).solve(gpu_count=self.count.value())
                self.status.setText("API đã trả về. Kiểm tra hội tụ và GPU trong CST Messages; không có batch mới.")
            except Exception as exc:
                self.status.setText("GPU API: "+str(exc)+" • Không tự chạy lại CPU/batch.")
            finally:
                self.running_api = False
                self.close_button.setEnabled(True)
            return
        try:
            self.job = Batch(Run.adopt(self.host.controller), self.count.value())
            pid = self.job.launch()
        except Exception as exc:
            self.status.setText(str(exc))
            return
        self.start.setEnabled(False)
        self.confirm.setEnabled(False)
        self.count.setEnabled(False)
        self.close_button.setEnabled(False)
        self.gpu_mode.setEnabled(False)
        self.status.setText(f"PID {pid} • đã yêu cầu {self.job.count} GPU. Chờ CST kết thúc.")
        self.host.sync()
        self.timer.start(1000)

    def poll(self):
        rc = self.job.process.poll()
        if rc is None:
            return
        self.timer.stop()
        self.job.complete_telemetry(rc)
        try:
            self.job.event("exited", returncode=rc, gpu_verified=False)
        except OSError as exc:
            self.host.log(str(exc))
        self.status.setText(f"CST thoát với mã {rc}. " + (
            "Mở lại dự án, kiểm tra hội tụ, 1D Results và solver log để xác nhận GPU."
            if rc == 0 else "Solver thất bại. Không tự động chuyển sang CPU; kiểm tra license/log."))
        self.close_button.setEnabled(True)

    def reject(self):
        if self.timer.isActive() or self.running_api:
            self.status.setText("Chờ solver kết thúc để tránh mở lại file đang chạy.")
            return
        super().reject()

    def closeEvent(self, event):
        if self.timer.isActive() or self.running_api:
            event.ignore()
        else:
            super().closeEvent(event)
