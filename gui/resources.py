"""Compute Resource Monitor — asynchronous telemetry, reviewed CST job queue."""
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from pathlib import Path
import sys
import time

from PySide6.QtCore import QLockFile, QProcess, QTimer, Qt, QPointF, QUrl
from PySide6.QtGui import QColor, QPainter, QPen, QDesktopServices
from PySide6.QtWidgets import (
    QAbstractItemView, QCheckBox, QComboBox, QDialog, QDoubleSpinBox,
    QFileDialog, QFormLayout, QGridLayout, QHBoxLayout, QLabel, QHeaderView,
    QMessageBox, QProgressBar, QPushButton, QSpinBox, QTableWidget,
    QTableWidgetItem, QTabWidget, QVBoxLayout, QWidget
)
from core.config import ROOT_DIR, VERSION
from simulation import backend, resources
from simulation.job_queue import Queue
from simulation.telemetry import Ledger, resource_dir
from gui.shared_settings import prefs


def fnum(n, unit="", digits=1):
    return "—" if n is None else f"{n:.{digits}f}{unit}"


def table(headers, stretch=None):
    w = QTableWidget(0, len(headers))
    w.setHorizontalHeaderLabels(headers)
    w.verticalHeader().hide()
    w.setEditTriggers(QAbstractItemView.NoEditTriggers)
    w.setSelectionBehavior(QAbstractItemView.SelectRows)
    w.setSelectionMode(QAbstractItemView.SingleSelection)
    w.setAlternatingRowColors(True)
    header = w.horizontalHeader()
    header.setSectionResizeMode(QHeaderView.ResizeToContents)
    if stretch is not None:
        header.setSectionResizeMode(stretch, QHeaderView.Stretch)
    return w


def fill(w, rows, keys=None):
    old = w.currentItem().data(Qt.UserRole) if w.currentItem() else None
    w.setRowCount(len(rows))
    selected = -1
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            item = QTableWidgetItem(str(v))
            if keys:
                item.setData(Qt.UserRole, keys[i])
            w.setItem(i, j, item)
        if keys and old == keys[i]:
            selected = i
    if selected >= 0:
        w.selectRow(selected)


def note(text):
    lab = QLabel(text)
    lab.setWordWrap(True)
    lab.setTextFormat(Qt.PlainText)
    return lab


def button(text, call):
    b = QPushButton(text)
    b.clicked.connect(call)
    return b


class Trend(QWidget):
    """Time series of measured percentages. Gaps remain gaps."""
    series = (("CPU", "#1868a9"), ("RAM", "#297b66"),
              ("GPU đầu tiên", "#b67524"), ("VRAM GPU đầu tiên", "#8055a0"))

    def __init__(self, parent=None):
        super().__init__(parent)
        self.data = []
        self.setMinimumHeight(160)

    def append(self, sample):
        g = sample.gpus[0] if sample.gpus else None
        memory = 100 * g.used_mib / g.total_mib if g and g.used_mib is not None and g.total_mib else None
        self.data.append((sample.timestamp, sample.cpu_pct, sample.ram_pct, g.utilization if g else None, memory))
        self.data = self.data[-60:]
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.fillRect(self.rect(), QColor("#f8fafc"))
        left, top, width, height = 42, 29, max(self.width()-57, 1), max(self.height()-55, 1)
        p.setPen(QColor("#536171"))
        p.drawText(left, 17, "60 mẫu gần nhất • % • khoảng cách theo thời gian")
        for y in (0, 25, 50, 75, 100):
            yy = top + height * (1 - y/100)
            p.setPen(QColor("#dce4ec"))
            p.drawLine(QPointF(left, yy), QPointF(left+width, yy))
            p.setPen(QColor("#697786"))
            p.drawText(3, int(yy)+4, str(y))
        if len(self.data) < 2:
            p.setPen(QColor("#697786"))
            p.drawText(left+12, int(top+height/2), "Đang thu thập dữ liệu…")
        else:
            start, end = self.data[0][0], self.data[-1][0]
            delta = max(end-start, .001)
            for j, (_, color) in enumerate(self.series, 1):
                p.setPen(QPen(QColor(color), 2))
                previous = None
                for row in self.data:
                    value = row[j]
                    if value is None:
                        previous = None
                        continue
                    xy = QPointF(left+width*(row[0]-start)/delta, top+height*(1-value/100))
                    if previous is not None:
                        p.drawLine(previous, xy)
                    previous = xy
        x = left
        for title, color in self.series:
            p.setPen(QColor(color))
            p.drawText(x, self.height()-5, title)
            x += p.fontMetrics().horizontalAdvance(title) + 18
        p.end()


class ResourceDialog(QDialog):
    def __init__(self, host, sampler=resources.collect):
        super().__init__(host)
        self.host = host
        self.sampler = sampler
        self.directory = resource_dir(host.project_dir)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.lock = QLockFile(str(self.directory / "queue.lock"))
        self.lock.setStaleLockTime(0)
        if not self.lock.tryLock(0):
            raise RuntimeError("Hàng đợi đang được mở ở một cửa sổ/phiên UAD khác.")
        try:
            self.queue = Queue(self.directory, host.controller.connection.install_dir)
            self.ledger = Ledger(self.directory)
        except Exception:
            self.lock.unlock()
            raise
        self.pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix="uad-resource")
        self.future = None
        self.snapshot = None
        self.next_sample = 0.0
        self.closed = False
        self.signature = None
        self.setWindowTitle(f"UAD {VERSION} • Compute Resource Monitor")
        self.resize(1160, 760)
        self.setMinimumSize(850, 550)
        outer = QVBoxLayout(self)
        heading = self.heading = QLabel("TRUNG TÂM TÀI NGUYÊN TÍNH TOÁN")
        heading.setStyleSheet("font-size:18px;font-weight:600;color:#185b84;")
        outer.addWidget(heading)
        self.status = note("Đang lấy mẫu tài nguyên…")
        outer.addWidget(self.status)
        self.tabs = QTabWidget()
        outer.addWidget(self.tabs, 1)
        self.make_overview()
        self.make_processes()
        self.make_queue()
        self.make_estimate()
        self.make_bench()
        bar = QHBoxLayout()
        bar.addWidget(note("CST: mã thoát 0 không chứng minh hội tụ hoặc GPU đã chạy."))
        bar.addStretch(1)
        self.close_button = button("Đóng", self.reject)
        bar.addWidget(self.close_button)
        outer.addLayout(bar)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(500)
        self.refresh_queue()
        self.refresh_history()
        self.tick()

    def tab(self, title):
        w = QWidget()
        layout = QVBoxLayout(w)
        self.tabs.addTab(w, title)
        return layout

    def make_overview(self):
        layout = self.tab("Tổng quan")
        grid = QGridLayout()
        self.bars, self.labels = {}, {}
        for i, name in enumerate(("CPU", "RAM", "GPU đầu tiên", "VRAM GPU đầu tiên")):
            label = note(name + ": —")
            label.setStyleSheet("font-weight:600;color:#164e73;")
            progress = QProgressBar()
            progress.setRange(0, 100)
            progress.setValue(0)
            progress.setFormat("—")
            self.bars[name], self.labels[name] = progress, label
            grid.addWidget(label, 2*(i//2), i % 2)
            grid.addWidget(progress, 2*(i//2)+1, i % 2)
        layout.addLayout(grid)
        self.trend = Trend()
        layout.addWidget(self.trend, 1)
        self.gpus = table(["GPU", "Tên", "Tải", "VRAM dùng", "VRAM tổng", "VRAM trống", "Nhiệt độ"], 1)
        self.gpus.setMinimumHeight(100)
        layout.addWidget(self.gpus)
        self.warning = note("")
        self.warning.setStyleSheet("color:#945716;")
        layout.addWidget(self.warning)
        layout.addWidget(note("CPU/RAM: psutil; GPU: nvidia-smi. Nhiệt độ CPU trên Windows có thể không có dữ liệu."))
        layout.addWidget(button("Xuất mẫu hiện tại (JSON)…", self.export_sample))

    def make_processes(self):
        layout = self.tab("Tiến trình CST")
        layout.addWidget(note("Danh sách chỉ đọc các tiến trình CST nhận dạng được và worker UAD. Không kết thúc tiến trình bên ngoài."))
        self.processes = table(["PID", "Tiến trình", "Nhận dạng", "RAM RSS (GiB)", "Trạng thái hệ điều hành"], 1)
        layout.addWidget(self.processes, 1)
        self.process_summary = note("—")
        layout.addWidget(self.process_summary)

    def make_queue(self):
        layout = self.tab("Hàng đợi CST")
        layout.addWidget(note("Mỗi lượt dùng một dự án .cst đã lưu và đã đóng, đã kiểm tra HF Time Domain, cổng và mesh. "
                              "Hàng đợi sẽ ghi kết quả lên file bạn chọn; nên chọn bản sao. Chỉ chạy một lượt tại một thời điểm."))
        row = QHBoxLayout()
        self.mode = QComboBox()
        self.mode.addItem("CST mặc định • không yêu cầu GPU", False)
        self.mode.addItem("CST Time Domain • yêu cầu GPU", True)
        self.mode.setCurrentIndex(1 if prefs(self.host.project_dir).value("gpu", False, type=bool) else 0)
        self.count = QSpinBox()
        self.count.setRange(1, 16)
        self.count.setValue(prefs(self.host.project_dir).value("gpu_count", 1, type=int))
        self.mode.currentIndexChanged.connect(lambda _: self.count.setEnabled(bool(self.mode.currentData())))
        self.count.setEnabled(bool(self.mode.currentData()))
        row.addWidget(self.mode, 3)
        row.addWidget(QLabel("Số GPU"))
        row.addWidget(self.count)
        self.add_button = button("Thêm .cst…", self.add_jobs)
        self.pair_button = button("Thêm cặp so sánh…", self.add_pair)
        row.addWidget(self.add_button)
        row.addWidget(self.pair_button)
        layout.addLayout(row)
        self.jobs = table(["Dự án", "Chế độ", "Trạng thái", "PID", "Giây", "Mã thoát", "Cặp","Ưu tiên"], 0)
        layout.addWidget(self.jobs, 1)
        row = QHBoxLayout()
        self.guard_box = QCheckBox("Chờ đủ RAM/VRAM trước lượt mới")
        self.guard_box.setChecked(True)
        self.ram_min = QDoubleSpinBox()
        self.ram_min.setRange(0, 1024); self.ram_min.setValue(2); self.ram_min.setSuffix(" GiB")
        self.vram_min = QDoubleSpinBox()
        self.vram_min.setRange(0, 1024); self.vram_min.setValue(4); self.vram_min.setSuffix(" GiB")
        row.addWidget(self.guard_box); row.addStretch(1)
        row.addWidget(QLabel("RAM trống")); row.addWidget(self.ram_min)
        row.addWidget(QLabel("VRAM trống/GPU")); row.addWidget(self.vram_min)
        layout.addLayout(row)
        self.queue_status = note("Tạm dừng • không tự chạy khi mở lại.")
        layout.addWidget(self.queue_status)
        row = QHBoxLayout()
        self.start_button = button("Bắt đầu / tiếp tục", self.start_queue)
        self.pause_button = button("Tạm dừng sau lượt này", self.pause_queue)
        row.addWidget(self.start_button)
        row.addWidget(self.pause_button)
        row.addStretch(1)
        self.priority=QComboBox()
        self.priority.addItems(["Thấp","Thường","Cao"])
        self.priority.setCurrentIndex(1)
        row.addWidget(self.priority)
        row.addWidget(button("Đặt ưu tiên",lambda:self.modify_job("prioritize")))
        row.addWidget(button("Đưa lên", lambda: self.modify_job("move_up")))
        row.addWidget(button("Hủy lượt chờ", lambda: self.modify_job("cancel")))
        row.addWidget(button("Xác nhận lượt gián đoạn", lambda: self.modify_job("acknowledge")))
        layout.addLayout(row)

    def make_estimate(self):
        layout = self.tab("Ước lượng mesh")
        layout.addWidget(note("Ước lượng sơ bộ từ số mesh cells và giả định byte/ô. Không phải dự báo chính thức của CST; không tự thay đổi mesh hoặc solver."))
        f = QFormLayout()
        self.cells = QSpinBox(); self.cells.setRange(1, 2_000_000_000); self.cells.setValue(1_000_000)
        self.cells.setGroupSeparatorShown(True)
        self.low = QSpinBox(); self.low.setRange(1,65536); self.low.setValue(96)
        self.high = QSpinBox(); self.high.setRange(1,65536); self.high.setValue(256)
        self.overhead = QDoubleSpinBox(); self.overhead.setRange(0, 1024); self.overhead.setValue(.5); self.overhead.setSuffix(" GiB")
        f.addRow("Mesh cells", self.cells)
        f.addRow("Kịch bản thấp (byte/ô)", self.low)
        f.addRow("Kịch bản cao (byte/ô)", self.high)
        f.addRow("Overhead giả định", self.overhead)
        layout.addLayout(f)
        layout.addWidget(button("Đọc mesh.json đã chấp nhận…", self.import_mesh))
        self.estimate_label = note("")
        self.estimate_label.setStyleSheet("font-size:17px;color:#175b84;font-weight:600;")
        layout.addWidget(self.estimate_label)
        self.capacity = note("")
        layout.addWidget(self.capacity)
        layout.addWidget(note("VRAM/RAM thực tế phụ thuộc trường, độ chính xác, cổng, ma trận, monitors, kiểu lưới và solver. GPU có thể dùng RAM hệ thống; mỗi card có giới hạn riêng. Không cộng VRAM nhiều GPU để kết luận dự án vừa bộ nhớ."))
        layout.addStretch()
        for w in (self.cells, self.low, self.high, self.overhead):
            w.valueChanged.connect(self.update_estimate)
        self.update_estimate()

    def make_bench(self):
        layout = self.tab("Benchmark / lịch sử")
        note1 = note("Đo LC-ABCD thực tế: median của các lượt sau warm-up, bao gồm truyền dữ liệu GPU. "
                     "Cặp CST: so sánh thời gian wall-clock của hai bản sao .cst giống byte; không chứng minh CPU/GPU thực tế.")
        layout.addWidget(note1)
        row = QHBoxLayout()
        self.points = QSpinBox(); self.points.setRange(1001,1000001); self.points.setValue(100001)
        self.repeats = QSpinBox(); self.repeats.setRange(1,30); self.repeats.setValue(7)
        self.device = QSpinBox(); self.device.setRange(0,15); self.device.setValue(backend.policy().device)
        for lbl,w in (("Điểm tần số", self.points),("Lặp", self.repeats),("CUDA device", self.device)):
            row.addWidget(QLabel(lbl)); row.addWidget(w)
        self.bench_button = button("Benchmark LC CPU/CUDA", self.start_bench)
        row.addWidget(self.bench_button)
        layout.addLayout(row)
        self.bench_status = note("Chưa chạy benchmark LC.")
        layout.addWidget(self.bench_status)
        self.comparisons = table(["Cặp CST", "Mặc định (s)", "Yêu cầu GPU (s)", "Tỉ số thời gian"], 0)
        self.comparisons.setMaximumHeight(125)
        layout.addWidget(self.comparisons)
        layout.addWidget(QLabel("Lịch sử lượt solver do UAD điều phối (mới nhất trước)"))
        self.history = table(["Dự án", "Nguồn", "Phương thức", "GPU yêu cầu", "Trạng thái", "Giây", "PID", "Mã thoát"], 0)
        layout.addWidget(self.history, 1)
        row = QHBoxLayout()
        row.addWidget(button("Làm mới lịch sử", self.refresh_history))
        row.addWidget(button("Xuất CSV lịch sử…", self.export_history))
        row.addWidget(button("Mở thư mục nhật ký…", lambda: QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.directory)))))
        row.addStretch(1)
        layout.addLayout(row)
        self.bench_proc = QProcess(self)
        self.bench_proc.setWorkingDirectory(str(ROOT_DIR))
        self.bench_proc.finished.connect(self.finish_bench)
        self.bench_proc.errorOccurred.connect(self.bench_error)

    def tick(self):
        if self.closed:
            return
        if self.future is not None and self.future.done():
            try:
                self.snapshot = self.future.result()
                self.render_snapshot()
            except Exception as exc:
                self.status.setText("Lỗi lấy mẫu: " + str(exc))
                self.snapshot = None
            self.future = None
        if self.future is None and time.monotonic() >= self.next_sample:
            self.future = self.pool.submit(self.sampler, self.queue.install_dir)
            self.next_sample = time.monotonic() + 2
        if self.queue.active is not None or self.queue.enabled:
            try:
                self.queue_status.setText(self.queue.tick(self.gate))
            except Exception as exc:
                self.queue.pause()
                self.queue_status.setText("Tạm dừng • lỗi lưu/poll: " + str(exc))
        self.refresh_queue()

    def render_snapshot(self):
        s = self.snapshot
        self.status.setText("Mẫu lúc " + datetime.fromtimestamp(s.timestamp).strftime("%H:%M:%S"))
        g = s.gpus[0] if s.gpus else None
        mem = 100*g.used_mib/g.total_mib if g and g.used_mib is not None and g.total_mib else None
        details = [
            ("CPU", s.cpu_pct, fnum(s.cpu_pct, "%") + "   |   Nhiệt độ " + fnum(s.cpu_temp_c, " °C")),
            ("RAM", s.ram_pct, fnum(s.ram_pct,"%") + "   |   Trống " + fnum(s.ram_available_gib," GiB",2) + " / " + fnum(s.ram_total_gib," GiB",2)),
            ("GPU đầu tiên", g.utilization if g else None, fnum(g.utilization,"%") + "   |   " + g.name if g else "Không có dữ liệu"),
            ("VRAM GPU đầu tiên", mem, fnum(mem,"%") + "   |   Trống " + fnum(g.free_gib," GiB",2) if g else "Không có dữ liệu")
        ]
        for k,v,label in details:
            self.labels[k].setText(k + ": " + label)
            self.bars[k].setValue(int(round(v)) if v is not None else 0)
            self.bars[k].setFormat(fnum(v,"%") if v is not None else "Không có dữ liệu")
        self.trend.append(s)
        fill(self.gpus, [(g.index,g.name,fnum(g.utilization,"%"),fnum(g.used_mib," MiB",0),
                          fnum(g.total_mib," MiB",0),fnum(g.free_gib," GiB",2),fnum(g.temp_c," °C",0)) for g in s.gpus])
        fill(self.processes, [(p.pid,p.name,p.kind,fnum(p.rss_gib,"",3),p.status) for p in s.processes])
        self.process_summary.setText(f"{len(s.processes)} tiến trình nhận dạng được. RSS không phải VRAM.")
        self.warning.setText("  |  ".join(resources.warnings(s,self.ram_min.value(),self.vram_min.value())) or "Không có cảnh báo theo các ngưỡng đã chọn.")
        self.update_estimate()

    def gate(self, job):
        current = getattr(self.host.controller,"project_path",None)
        if current and Path(current).resolve() == Path(job.path):
            return "File vẫn đang mở trong UAD. Tạm dừng, đóng hộp thoại và đóng dự án trước."
        if self.guard_box.isChecked():
            return resources.guard(self.snapshot,job.gpu_count,self.ram_min.value(),self.vram_min.value())
        return ""

    def warn(self, exc):
        QMessageBox.warning(self, "UAD Resource Monitor", str(exc))

    def add_jobs(self):
        paths, _ = QFileDialog.getOpenFileNames(self, "Chọn các bản sao CST đã đóng", str(self.host.project_dir), "CST (*.cst)")
        for p in paths:
            try:
                self.queue.add(p,self.count.value() if self.mode.currentData() else 0)
            except Exception as exc:
                self.warn(exc)
                break
        self.refresh_queue()

    def add_pair(self):
        a,_ = QFileDialog.getOpenFileName(self,"Bản mặc định (đã tắt hardware acceleration trước khi sao chép)",str(self.host.project_dir),"CST (*.cst)")
        if not a: return
        b,_ = QFileDialog.getOpenFileName(self,"Bản sao giống byte để yêu cầu GPU",str(Path(a).parent),"CST (*.cst)")
        if not b: return
        try:
            self.queue.add_pair(a,b,self.count.value())
        except Exception as exc:
            self.warn(exc)
        self.refresh_queue()

    def start_queue(self):
        if self.bench_proc.state() != QProcess.NotRunning:
            self.warn("Chờ benchmark kết thúc.")
            return
        if self.queue.next() is None:
            self.queue_status.setText("Không có lượt đang chờ.")
            return
        if QMessageBox.question(self,"Xác nhận trước khi chạy",
             "Tôi đã đóng các dự án trong hàng đợi, kiểm tra HF Time Domain, port/mesh, giấy phép và chấp nhận CST ghi kết quả vào các file đã chọn. Không có solver ngoài UAD đang sử dụng những file này.",
             QMessageBox.Yes | QMessageBox.No,QMessageBox.No) != QMessageBox.Yes:
            return
        try:
            self.queue.start()
            self.queue_status.setText("Đã bật hàng đợi; chờ kiểm tra tài nguyên.")
        except Exception as exc:
            self.warn(exc)
        self.refresh_queue()

    def pause_queue(self):
        self.queue.pause()
        self.queue_status.setText("Đã tạm dừng khởi chạy lượt mới; lượt hiện tại tiếp tục đến khi CST thoát.")
        self.refresh_queue()

    def modify_job(self, command):
        item = self.jobs.currentItem()
        if item is None:
            return
        key = item.data(Qt.UserRole)
        if command == "acknowledge":
            if QMessageBox.question(self,"Xác nhận",
                 "Bạn đã kiểm tra dự án và chắc chắn CST từ phiên trước không còn chạy? Lượt này không được tự chạy lại.",
                 QMessageBox.Yes | QMessageBox.No,QMessageBox.No) != QMessageBox.Yes: return
        try:
            if command=="prioritize":
                self.queue.prioritize(key,self.priority.currentIndex()-1)
            else:
                getattr(self.queue,command)(key)
        except Exception as exc:
            self.warn(exc)
        self.refresh_queue()

    def refresh_queue(self):
        rows = self.queue.jobs
        signature = [(j.id,j.status,j.pid,j.elapsed,j.exit_code,j.note,j.priority) for j in rows]
        if signature != self.signature:
            self.signature = signature
            names = dict(queued="Đang chờ", launching="Đang khởi chạy", running="Đang chạy",
                         returned="CST đã thoát", failed="Lỗi", cancelled="Đã hủy",
                         unresolved="Chưa xác nhận sau gián đoạn", acknowledged="Đã xác nhận")
            fill(self.jobs, [(Path(j.path).name, f"GPU ×{j.gpu_count} yêu cầu" if j.gpu_count else "CST mặc định",
                               names[j.status],j.pid or "—",fnum(j.elapsed,"",2),
                               "—" if j.exit_code is None else j.exit_code,j.pair or "—",{-1:"Thấp",0:"Thường",1:"Cao"}[j.priority]) for j in rows],
                 [j.id for j in rows])
            for i,j in enumerate(rows):
                self.jobs.item(i,0).setToolTip(j.path + "\n" + j.note)
                self.jobs.item(i,2).setToolTip(j.note)
            fill(self.comparisons, [(p,fnum(a,"",3),fnum(b,"",3),fnum(r,"×",2))
                                    for p,a,b,r in self.queue.comparisons()])
            self.refresh_history()
        running = self.queue.active is not None
        bench = self.bench_proc.state() != QProcess.NotRunning
        self.start_button.setEnabled(not self.queue.enabled and not bench)
        self.pause_button.setEnabled(self.queue.enabled)
        self.bench_button.setEnabled(not running and not self.queue.enabled and not bench)
        # Keep the reviewed queue fixed while execution is enabled. Edit only after pause.
        self.add_button.setEnabled(not self.queue.enabled and not running)
        self.pair_button.setEnabled(not self.queue.enabled and not running)
        self.close_button.setEnabled(not running and not bench)

    def import_mesh(self):
        p,_=QFileDialog.getOpenFileName(self,"Chọn mesh.json",str(self.host.project_dir),"JSON (*.json)")
        if p:
            try:
                n=resources.read_mesh_cells(p)
                if n>self.cells.maximum(): raise ValueError("Số ô vượt phạm vi nhập của giao diện.")
                self.cells.setValue(n)
            except Exception as exc:
                self.warn(exc)

    def update_estimate(self):
        try:
            lo,hi=resources.estimate(self.cells.value(),self.low.value(),self.high.value(),self.overhead.value())
        except ValueError as exc:
            self.estimate_label.setText(str(exc));self.capacity.clear();return
        self.estimate_label.setText(f"Kịch bản bộ nhớ: {lo:.2f} – {hi:.2f} GiB")
        if not self.snapshot:
            self.capacity.setText("Chưa có số liệu RAM/VRAM hiện tại.")
            return
        s=self.snapshot
        def compare(name,available):
            if available is None: return name + ": chưa biết"
            status = "vượt dung lượng trống" if lo>available else "kịch bản cao vượt dung lượng trống" if hi>available else "trong kịch bản ƯỚC LƯỢNG"
            return f"{name}: trống {available:.2f} GiB • {status}"
        self.capacity.setText("\n".join([compare("RAM",s.ram_available_gib)] + [compare(f"GPU {g.index}",g.free_gib) for g in s.gpus]))

    def start_bench(self):
        if self.queue.active or self.queue.enabled: return
        self.bench_status.setText("Đang đo LC CPU/CUDA…")
        self.bench_proc.start(sys.executable,["-X","utf8","-m","tools.benchmark_compute",
                             "--points",str(self.points.value()),"--repeats",str(self.repeats.value()),
                             "--device",str(self.device.value())])
        self.refresh_queue()

    def finish_bench(self,code,*_):
        try:
            raw=bytes(self.bench_proc.readAllStandardOutput()).decode("utf8")
            report=json.loads(raw.strip().splitlines()[-1])
            name="benchmark_"+datetime.now().strftime("%Y%m%d_%H%M%S_%f")+".json"
            (self.directory/name).write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf8")
            self.bench_status.setText(f"LC {report['points']:,} điểm • CPU {fnum(report['cpu_s'],' s',5)} | CUDA {fnum(report['gpu_s'],' s',5)} | "
                    f"Tỉ số {fnum(report['speedup'],'×',2)} | Sai số {fnum(report['max_abs_error'],'',9)} | {report['status']}\n{report['gpu_detail']}")
        except Exception as exc:
            self.bench_status.setText(f"Benchmark lỗi ({code}): {exc}")
        self.refresh_queue()

    def bench_error(self,*_):
        if self.bench_proc.state()==QProcess.NotRunning:
            self.bench_status.setText(self.bench_proc.errorString())
            self.refresh_queue()

    def refresh_history(self):
        try:
            rows=self.ledger.rows()
            fill(self.history,[(Path(r["project"]).name,r["source"],r["method"],r["gpu_count"],
                   r["status"],fnum(r["elapsed"],"",2),r["pid"] or "—",
                   "—" if r["exit_code"] is None else r["exit_code"]) for r in rows])
            for i,r in enumerate(rows):
                self.history.item(i,0).setToolTip(r["project"]+"\n"+r["detail"])
        except Exception as exc:
            self.bench_status.setText("Lịch sử: " + str(exc))

    def export_history(self):
        path,_=QFileDialog.getSaveFileName(self,"Xuất lịch sử",str(self.directory/"cst_runs.csv"),"CSV (*.csv)")
        if path:
            try:
                rows=self.ledger.rows(100000)
                if not rows: raise ValueError("Chưa có lịch sử.")
                with Path(path).open("w",newline="",encoding="utf-8-sig") as f:
                    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
            except Exception as exc: self.warn(exc)

    def export_sample(self):
        if not self.snapshot:
            self.warn("Chưa có dữ liệu tài nguyên.")
            return
        path,_=QFileDialog.getSaveFileName(self,"Xuất mẫu tài nguyên",str(self.directory/"resource_sample.json"),"JSON (*.json)")
        if path:
            try: Path(path).write_text(json.dumps(self.snapshot.to_dict(),indent=2,ensure_ascii=False,allow_nan=False),encoding="utf8")
            except Exception as exc: self.warn(exc)

    def can_close(self):
        return self.queue.active is None and self.bench_proc.state()==QProcess.NotRunning

    def shutdown(self):
        if self.closed: return
        if not self.can_close(): raise RuntimeError("Chờ tiến trình kết thúc.")
        self.closed=True
        self.queue.pause()
        self.timer.stop()
        self.pool.shutdown(wait=False,cancel_futures=True)
        self.lock.unlock()

    def reject(self):
        if not self.can_close():
            self.queue_status.setText("Hãy tạm dừng và chờ lượt hiện tại hoặc benchmark kết thúc.")
            return
        self.shutdown()
        super().reject()

    def closeEvent(self,event):
        if not self.can_close():
            event.ignore()
        else:
            self.shutdown()
            super().closeEvent(event)
