"""CST optimization control panel. The solver runs in an isolated process."""
from core.vi import vi as _vi, labels as _labels

import sys, json, tempfile
from pathlib import Path
import numpy as np
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QDoubleSpinBox,
    QSpinBox,
    QCheckBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QWidget,
    QScrollArea,
    QFileDialog,
    QMessageBox,
    QProgressBar,
    QSplitter,
)
from PySide6.QtCore import QProcess, Qt, QUrl
from PySide6.QtGui import QDesktopServices
from gui.library_views import page
from PySide6.QtWidgets import QTabWidget
from simulation import filter_tune as ft, microstrip_io as io
from gui.shared_settings import SolverControls, root_of

LABELS = dict(
    scale="Hệ số dài",
    gap="Khe giữa (mm)",
    feed_gap="Khe cấp (mm)",
    fold="Khe U (mm)",
    line_z="Z đường (Ω)",
    high_z="Z cao (Ω)",
    low_z="Z thấp (Ω)",
)


def spin(v, a, b, n=3):
    w = QDoubleSpinBox()
    w.setDecimals(n)
    w.setRange(a, b)
    w.setValue(v)
    w.setSingleStep(0.01 if n == 5 else 1)
    return w


class TuneDialog(QDialog):
    def __init__(self, parent, d):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD 1.8.5    •    CST Filter Optimizer"))
        self.resize(1210, 760)
        self.chosen = self.root = self.best = None
        self.busy = False
        self.d = d
        j = ft.defaults(d)
        main = QVBoxLayout(self)
        head = QLabel(
            _vi(f"  {d['s'].kind}     /     {d['p']['n']} bậc     •     {d['f0']:.3f} MHz     •     {d['s'].material}     |     CST 2024")
        )
        head.setStyleSheet(
            "background:#164d68;color:white;font-weight:bold;padding:10px"
        )
        main.addWidget(head)
        row = QHBoxLayout()
        main.addLayout(row, 1)
        self.panel = QScrollArea()
        self.panel.setWidgetResizable(True)
        self.panel.setMinimumWidth(430)
        form = QWidget()
        self.panel.setWidget(form)
        row.addWidget(self.panel)
        grid = QGridLayout(form)

        def title(i, text):
            lab = QLabel(_vi(text))
            lab.setStyleSheet(
                "color:#155c74;font-weight:bold;padding:6px;background:#e5f2f4"
            )
            grid.addWidget(lab, i, 0, 1, 4)

        title(0, "01    Dải thông • MHz và dB")
        self.band = [spin(x, 0.00001, 200000, 5) for x in j["band"]]
        self.gates = [spin(x, -200, 0) for x in (-15, -2)]
        for i, (name, w) in enumerate(
            zip(("Từ MHz", "Đến MHz", "S11 ≤", "S21 ≥"), self.band + self.gates)
        ):
            grid.addWidget(QLabel(_vi(name)), 1 + i // 2, 2 * (i % 2))
            grid.addWidget(w, 1 + i // 2, 2 * (i % 2) + 1)
        title(3, "02    Dải chặn • Từ MHz / Đến MHz / S21 ≤ dB")
        self.stops = []
        a, b = j["band"]
        for i, t in enumerate([[0.7 * a, 0.9 * a, -20], [1.1 * b, 1.3 * b, -20]]):
            cb = QCheckBox(_vi("Chặn " + str(i + 1)))
            if i < len(j["stops"]):
                cb.setChecked(True)
                t = j["stops"][i]
            boxes = [
                spin(t[0], 0.00001, 200000, 5),
                spin(t[1], 0.00001, 200000, 5),
                spin(t[2], -200, -0.001),
            ]
            self.stops.append((cb, boxes))
            for c, w in enumerate([cb] + boxes):
                grid.addWidget(w, 4 + i, c)
        title(6, "03    Trọng số • S11 / S21 thông / S21 chặn")
        self.weights = [spin(1, 0.01, 100, 2) for _ in range(3)]
        for i, w in enumerate(self.weights):
            grid.addWidget(w, 7, i + 1)
        title(8, "04    Biến tối ưu • Gốc / Min / Max")
        self.variables = {}
        for i, (k, (lo, hi)) in enumerate(j["bounds"].items(), 9):
            v = getattr(ft.seed(d), k)
            cb = QCheckBox(_vi(LABELS[k]))
            cb.setChecked(
                k in ("scale", "gap", "feed_gap")
                or len(j["bounds"]) == 2
                or k in ("low_z", "high_z")
            )
            orig = parent.fields[k] if parent is not None else None
            limits = (orig.minimum(), orig.maximum()) if orig else (0, 1000)
            left, right = [spin(x, *limits, 5) for x in (lo, hi)]
            self.variables[k] = (cb, left, right)
            for c, w in enumerate((cb, QLabel(_vi(f"{v:.5g}")), left, right)):
                grid.addWidget(w, i, c)
        self.count = QSpinBox()
        self.count.setRange(1, 500)
        self.count.setValue(25)
        grid.addWidget(QLabel(_vi("Lượt tối đa")), 15, 0)
        grid.addWidget(self.count, 15, 1)
        info = QLabel(
            _vi("Mỗi lượt tạo một dự án .cst riêng. Đặt 1 lượt để thử kết nối và kiểm tra kết quả gốc. Khe cấp được tách riêng khỏi khe giữa khi tối ưu. Dừng sẽ chờ solver hiện tại kết thúc.")
        )
        info.setWordWrap(True)
        grid.addWidget(info, 16, 0, 1, 4)
        # Separate GPU count and mesh budget are shared with antenna simulation.
        project_root = root_of(parent)
        self.controls = SolverControls(project_root) if project_root is not None else None
        if self.controls is not None:
            solver_panel = self.controls
            # Full-width row below the parameter grid, not compressed to four cells.
            main.addWidget(solver_panel)
        else:
            self.local_gpu = QCheckBox("Yêu cầu GPU CST")
            self.local_count = QSpinBox()
            self.local_count.setRange(1, 16)
            self.local_count.setEnabled(False)
            self.local_gpu.toggled.connect(self.local_count.setEnabled)
            grid.addWidget(self.local_gpu, 17, 0, 1, 2)
            grid.addWidget(self.local_count, 17, 2, 1, 2)
        self.port1 = QCheckBox("Chỉ kích thích port 1 (S11/S21)")
        self.port1.setChecked(j["port1_only"])
        self.port1.setToolTip("Giữ cả hai cổng. Không tính kích thích port 2; bỏ chọn nếu cần đủ S12/S22.")
        grid.addWidget(self.port1, 18, 0, 1, 4)
        self.time_limit = QSpinBox()
        self.time_limit.setRange(0, 10080)
        self.time_limit.setSpecialValueText("Không giới hạn")
        self.time_limit.setSuffix(" phút")
        grid.addWidget(QLabel("Thời gian tối đa"), 19, 0, 1, 2)
        grid.addWidget(self.time_limit, 19, 2, 1, 2)
        grid.setRowStretch(20, 1)
        split = QSplitter(Qt.Vertical)
        row.addWidget(split, 1)
        tabs = QTabWidget()
        split.addWidget(tabs)
        self.canvas = page(tabs, "S11 và S21  /  dB")
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(
            _labels(["Lượt", "S11 max", "S21 min", "S21 chặn", "Điểm ↓", "Biến"])
        )
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        split.addWidget(self.table)
        split.setSizes([400, 210])
        self.status = QLabel(
            _vi("Chọn mục tiêu. Đường nét đứt là lượt đầu, nét liền là lượt tốt nhất.")
        )
        self.status.setWordWrap(True)
        main.addWidget(self.status)
        self.progress = QProgressBar()
        main.addWidget(self.progress)
        bar = QHBoxLayout()
        main.addLayout(bar)

        def button(label, fn):
            w = QPushButton(_vi(label))
            w.setAutoDefault(False)
            w.clicked.connect(lambda: fn())
            bar.addWidget(w)
            return w

        self.start_btn = button("Chạy tối ưu CST", self.start)
        self.start_btn.setStyleSheet(
            "background:#126c80;color:white;padding:8px;font-weight:bold"
        )
        self.stop_btn = button("Dừng sau lượt này", self.stop)
        self.open_btn = button(
            "Mở thư mục",
            lambda: QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.root))),
        )
        bar.addStretch()
        self.apply_btn = button("Áp dụng tốt nhất", self.apply_best)
        button("Đóng", self.reject)
        self.proc = QProcess(self)
        self.proc.setWorkingDirectory(str(Path(__file__).resolve().parents[1]))
        self.proc.readyReadStandardOutput.connect(self.read)
        self.proc.finished.connect(self.finish)
        self.proc.errorOccurred.connect(self.error)
        self.set_busy(False)
        for w in (
            self.band + self.gates + [w for cb, boxes in self.stops for w in boxes]
        ):
            w.setKeyboardTracking(False)
            w.valueChanged.connect(self.preview)
        for cb, boxes in self.stops:
            cb.toggled.connect(self.preview)
        self.draw()

    def preview(self, *_):
        if not self.best:
            self.draw()
        elif not self.busy:
            self.status.setText(
                _vi("Đã chỉnh mục tiêu. Đồ thị và lượt tốt nhất vẫn thuộc lần chạy trước.")
            )

    def set_busy(self, on):
        self.busy = on
        self.panel.setEnabled(not on)
        if self.controls is not None:
            self.controls.setEnabled(not on)
        self.start_btn.setEnabled(not on)
        self.stop_btn.setEnabled(on)
        self.apply_btn.setEnabled(not on and self.best is not None)
        self.open_btn.setEnabled(self.root is not None)

    def job(self):
        j = dict(
            band=[w.value() for w in self.band],
            s11=self.gates[0].value(),
            s21=self.gates[1].value(),
            weights=[w.value() for w in self.weights],
            stops=[
                [w.value() for w in boxes] for cb, boxes in self.stops if cb.isChecked()
            ],
            bounds={
                k: [a.value(), b.value()]
                for k, (cb, a, b) in self.variables.items()
                if cb.isChecked()
            },
            budget=self.count.value(),
            port1_only=self.port1.isChecked(),
            minutes=self.time_limit.value(),
            solver=self.controls.values() if self.controls is not None else dict(gpu=self.local_gpu.isChecked(), gpu_count=self.local_count.value()),
        )
        ft.check(self.d, j)
        return j

    def start(self):
        if self.busy:
            return
        try:
            job = self.job()
            path = QFileDialog.getExistingDirectory(self, _vi("Chọn nơi lưu các dự án CST"))
            if not path:
                return
            root = Path(tempfile.mkdtemp(prefix="RF_", dir=path)).resolve()
            io.save(root / "seed", self.d)
            ft.dump(root / "job.json", job)
        except Exception as e:
            QMessageBox.warning(self, _vi("Tối ưu CST"), _vi(str(e)))
            return
        self.root = root
        self.current = job
        self.best = None
        self.table.setRowCount(0)
        self.progress.setRange(0, job["budget"])
        self.progress.setValue(0)
        self.set_busy(True)
        self.draw()
        self.status.setText(_vi("Đang kết nối CST…  " + str(root)))
        self.proc.setStandardErrorFile(str(root / "worker.log"))
        from simulation.telemetry import configure_worker
        configure_worker(self.proc, root_of(self), "RF Filter Optimization")
        self.proc.start(
            sys.executable,
            ["-X", "utf8", "-u", "-m", "simulation.filter_tune", str(root)],
        )

    def read(self):
        while self.proc.canReadLine():
            line = bytes(self.proc.readLine()).decode("utf8", "replace").strip()
            if line.startswith("RUN "):
                self.status.setText(_vi("Đang mô phỏng CST • " + line))
            elif line.startswith(("GPU batch", "GPU API", "CST frontend")):
                self.status.setText(_vi(line + " • Chờ xác nhận trong solver log."))
            elif line.startswith("RESULT "):
                row = json.loads(line[7:])
                self.record(row)

    def record(self, r):
        i = self.table.rowCount()
        self.table.insertRow(i)
        values = [
            str(r["index"]),
            f'{r["s11"]:.3f}',
            f'{r["s21"]:.3f}',
            " / ".join(f"{x:.3f}" for x in r["stops"]) or "—",
            f'{r["loss"]:.5g}',
            "  ".join(f"{k}={v:g}" for k, v in r["values"].items()),
        ]
        for c, v in enumerate(values):
            self.table.setItem(i, c, QTableWidgetItem(v))
        self.progress.setValue(r["index"])
        if not self.best or r["loss"] < self.best["loss"]:
            self.best = r
            self.draw()
            self.table.selectRow(i)

    def draw(self):
        fig = self.canvas.figure
        fig.clear()
        ax = fig.add_subplot()
        fig.set_layout_engine("constrained")
        ax.set_xlabel(_vi("MHz"))
        ax.set_ylabel(_vi("dB"))
        ax.grid(alpha=0.2)
        if not self.best:
            lo, hi = [w.value() for w in self.band]
            s11, s21 = [w.value() for w in self.gates]
            ax.set_title(_vi("Mục tiêu trước mô phỏng"), fontsize=11, color="#164d68")
            ax.axvspan(lo, hi, color="#208b79", alpha=0.09)
            for gate, c, label in [
                (s11, "#096984", "S11 ≤"),
                (s21, "#d77911", "S21 ≥"),
            ]:
                ax.plot(
                    [lo, hi],
                    [gate, gate],
                    color=c,
                    lw=2.2,
                    label=_vi(f"{label} {gate:g} dB"),
                )
            for cb, boxes in self.stops:
                if cb.isChecked():
                    a, b, v = [w.value() for w in boxes]
                    ax.axvspan(a, b, color="#c13a4c", alpha=0.08)
                    ax.plot([a, b], [v, v], color="#c13a4c", label=_vi(f"S21 ≤ {v:g} dB"))
            ax.margins(x=0.15, y=0.4)
            ax.legend(fontsize=9, loc="lower center", ncol=2)
        if self.best:
            j = self.current
            ax.axvspan(*j["band"], alpha=0.1, color="green")
            for a, b, v in j["stops"]:
                ax.plot([a, b], [v, v], ":", color="#ce4257", lw=2)
            for name, color, gate in [
                ("S11", "#096984", j["s11"]),
                ("S21", "#d77911", j["s21"]),
            ]:
                ax.plot(j["band"], [gate, gate], ":", color=color)
                for folder, style, lab in [
                    ("run_001", "--", "gốc"),
                    (self.best["folder"], "-", "tốt nhất"),
                ]:
                    data = np.loadtxt(
                        self.root / folder / (name + ".csv"), delimiter=",", skiprows=1
                    )
                    ax.plot(
                        data[:, 0],
                        data[:, 3],
                        style,
                        color=color,
                        label=_vi(name + " " + lab),
                        alpha=0.6 if style == "--" else 1,
                    )
            ax.legend(fontsize=8, ncol=2)
        self.canvas.draw_idle()

    def error(self, err):
        if err == QProcess.FailedToStart:
            self.set_busy(False)
            self.status.setText(_vi(self.proc.errorString()))

    def finish(self, code, *args):
        self.read()
        self.set_busy(False)
        msg = "Lỗi CST. Xem worker.log."
        if (self.root / "error.json").exists():
            msg = json.loads((self.root / "error.json").read_text(encoding="utf8"))[
                "message"
            ]
        elif not code and (self.root / "status.json").exists():
            reason = json.loads((self.root / "status.json").read_text())["reason"]
            msg = dict(
                stopped="Đã dừng",
                passed="Đạt mục tiêu",
                budget="Hết lượt",
                converged="Đã tới giới hạn bước tìm kiếm",
                time="Đã tới giới hạn thời gian (sau lượt hiện tại)",
            )[reason]
        if getattr(self, "current", {}).get("solver", {}).get("gpu"):
            msg += " • Đã yêu cầu GPU CST; xem filter.gpu.jsonl và solver log để xác nhận."
        if self.best:
            msg += f' • Tốt nhất #{self.best["index"]}  |  S11 max {self.best["s11"]:.3f} dB  |  S21 min {self.best["s21"]:.3f} dB'
            if not self.best["passed"]:
                msg += " • Chưa đạt đủ mục tiêu"
        self.status.setText(_vi(msg))

    def stop(self):
        (self.root / "STOP").touch()
        self.stop_btn.setEnabled(False)
        self.status.setText(_vi("Đang chờ lượt hiện tại kết thúc…"))

    def apply_best(self):
        if self.best and not self.busy:
            self.chosen = self.root / self.best["folder"] / "microstrip.json"
            self.accept()

    def reject(self):
        if self.busy:
            self.status.setText(_vi("Hãy dừng và chờ solver hoàn tất trước khi đóng."))
        else:
            super().reject()
