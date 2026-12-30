"""Run one CST project per combination. Offline mode validates geometry only."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

import json, sys
from dataclasses import replace, asdict
from pathlib import Path
from tempfile import mkdtemp
from PySide6.QtWidgets import (
    QDialog,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QCheckBox,
    QPushButton,
    QLabel,
    QDoubleSpinBox,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QFileDialog,
    QMessageBox,
    QProgressBar,
)
from PySide6.QtCore import QProcess, QUrl, Qt
from PySide6.QtGui import QDesktopServices
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from gui.shared_settings import SolverControls
from gui.library_opt import targets, FeedPicker
from simulation.sweep import AXES, grid, Settings, write_json, DM
from core.config import ROOT_DIR


def launch(parent, seed, root):
    if (
        seed["antenna_type"] == "pdf_planar"
        and "pdf_port" not in seed["calculated_dimensions"]
    ):
        picker = FeedPicker(parent, seed["parameters"])
        picker.setWindowTitle(_vi("Chọn cổng cho Parameter Sweep"))
        picker.ok.setText(_vi("Xác nhận và mở Sweep"))
        try:
            if not picker.exec():
                return
            seed = picker.record
        finally:
            picker.deleteLater()
    d = SweepDialog(parent, seed, root)
    try:
        d.exec()
    finally:
        d.deleteLater()


def choose(host):
    path, _ = QFileDialog.getOpenFileName(
        host,
        _vi("Chọn design.json • Hoặc mở Sweep từ Antenna Library"),
        str(host.project_dir),
        _vi("Design (*.json)"),
    )
    if path:
        try:
            launch(host, DM.load_design(path), host.project_dir)
        except Exception as ex:
            QMessageBox.warning(host, _vi("Sweep"), _vi(str(ex)))


class SweepDialog(QDialog):
    def __init__(self, parent, seed, root):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD 1.8.5   •   Automatic Parameter Sweep"))
        self.resize(1140, 790)
        self.seed = seed
        self.root = Path(root).resolve() / "sweeps"
        self.req = targets(seed)
        self.folder = None
        self.rows = []
        self.keys = []
        main = QVBoxLayout(self)
        self.panel = QWidget()
        main.addWidget(self.panel)
        top = QVBoxLayout(self.panel)
        top.setContentsMargins(0, 0, 0, 0)
        self.title = QLabel(
            _vi(f"{seed['name']}   •   {self.req.frequency_ghz:g} GHz    |    Chọn biến và nhập đầu, cuối, bước theo đơn vị của biến")
        )
        self.title.setStyleSheet(
            "background:#e5f0f4;color:#164861;padding:8px;font-weight:bold"
        )
        top.addWidget(self.title)
        axes = AXES[seed["antenna_type"]]
        self.grid = QTableWidget(len(axes), 5)
        self.grid.setHorizontalHeaderLabels(_labels(["Biến", "Gốc", "Đầu", "Cuối", "Bước"]))
        self.grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.grid.horizontalHeader().setSectionResizeMode(
            0, QHeaderView.ResizeToContents
        )
        self.grid.setFixedHeight(42 + min(len(axes), 4) * 32)
        self.grid.verticalHeader().hide()
        self.grid.setEditTriggers(QAbstractItemView.NoEditTriggers)
        top.addWidget(self.grid)
        self.params = {}
        for i, k in enumerate(axes):
            base = seed["calculated_dimensions"][k]
            check = QCheckBox(_vi(k.replace("_"," ")))
            check.setChecked(i == 0)
            self.grid.setCellWidget(i, 0, check)
            self.grid.setItem(i, 1, QTableWidgetItem(f"{base:.8g}"))
            group = [check]
            h = max(0.000001, round(0.02 * base, 6))
            middle = round(base, 6)
            for j, value in enumerate([max(0, middle - h), middle + h, h], 2):
                w = QDoubleSpinBox()
                w.setDecimals(6)
                w.setRange(0.000001 if j == 4 else 0, 1000000)
                w.setValue(value)
                w.setSingleStep(h)
                self.grid.setCellWidget(i, j, w)
                group.append(w)
                w.valueChanged.connect(self.count)
            self.params[k] = group
            check.toggled.connect(self.count)
        goals = QHBoxLayout()
        top.addLayout(goals)
        self.inputs = {}
        for k, title, lo, hi, v in [
            ("bandwidth_mhz", "BW MHz", 0.002, 1e6, self.req.bandwidth_mhz),
            ("s11_db", "S11 dB", -120, -0.01, -10),
            ("gain_dbi", "Gain dBi", -100, 100, 5),
            ("vswr", "VSWR", 1.01, 20, 2),
            ("port_ohm", "Port Ω", 0.001, 10000, 50),
            ("minutes", "Phút", 0, 10080, 0),
        ]:
            w = QSpinBox() if k == "minutes" else QDoubleSpinBox()
            if k != "minutes":
                w.setDecimals(3)
            else:
                w.setSpecialValueText("∞")
            w.setRange(lo, hi)
            w.setValue(v)
            self.inputs[k] = w
            goals.addWidget(QLabel(_vi(title)))
            goals.addWidget(w)
        self.controls = SolverControls(root)
        top.addWidget(self.controls)
        options = QHBoxLayout()
        top.addLayout(options)
        self.objective = _VN_QComboBox()
        for label, key in [
            ("Sai lệch S11 / VSWR / Gain", "targets"),
            ("S11 xấu nhất thấp nhất", "s11"),
            ("Gain cao nhất", "gain"),
            ("Hiệu suất bức xạ cao nhất", "efficiency"),
        ]:
            self.objective.addItem(label, key)
        options.addWidget(QLabel(_vi("Xếp hạng")))
        options.addWidget(self.objective)
        self.total = QLabel()
        options.addWidget(self.total, 1)
        self.progress = QProgressBar()
        main.addWidget(self.progress)
        self.plot = PreviewCanvas(Figure(figsize=(8, 1.9), layout="constrained"))
        main.addWidget(self.plot, 1)
        self.table = QTableWidget()
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.table.verticalHeader().hide()
        self.table.cellDoubleClicked.connect(self.case)
        main.addWidget(self.table, 1)
        self.status = QLabel(
            _vi("Kiểm tra ngoại tuyến tạo từng design.json. Chạy CST sẽ tạo và giải một dự án riêng cho mỗi tổ hợp.")
        )
        self.status.setWordWrap(True)
        main.addWidget(self.status)
        buttons = QHBoxLayout()
        main.addLayout(buttons)

        def btn(name, fn):
            b = QPushButton(_vi(name))
            b.setAutoDefault(False)
            b.clicked.connect(lambda *_: fn())
            buttons.addWidget(b)
            return b

        self.preview = btn("Kiểm tra ngoại tuyến", lambda: self.start(False))
        self.run = btn("Chạy CST", lambda: self.start(True))
        self.run.setStyleSheet(
            "background:#146581;color:white;font-weight:bold;padding:7px"
        )
        self.stop = btn("Dừng sau lượt này", self.cancel)
        self.open = btn("Mở kết quả", lambda: self.browse(self.folder))
        self.best = btn("Mẫu tốt nhất", self.open_best)
        self.proc = QProcess(self)
        self.proc.setWorkingDirectory(str(ROOT_DIR))
        self.proc.readyReadStandardOutput.connect(self.read)
        self.proc.finished.connect(self.finish)
        self.proc.errorOccurred.connect(self.failure)
        self.busy(False)
        self.draw()

    def axes(self):
        return {
            k: [w.value() for w in fields[1:]]
            for k, fields in self.params.items()
            if fields[0].isChecked()
        }

    def count(self, *_):
        try:
            n = len(grid(self.seed, self.axes()))
            self.total.setText(_vi(f"{n} tổ hợp   •   Giới hạn 256"))
            ok = True
        except Exception as ex:
            self.total.setText(_vi(str(ex)))
            ok = False
        for b in (self.run, self.preview):
            b.setEnabled(ok and self.panel.isEnabled())

    def busy(self, active):
        self.panel.setEnabled(not active)
        self.stop.setEnabled(active)
        self.open.setEnabled(bool(self.folder))
        self.best.setEnabled(bool(self.folder and (self.folder / "best.json").exists()))
        self.count()

    def start(self, cst):
        if self.proc.state() != QProcess.NotRunning:
            return
        try:
            axes = self.axes()
            n = len(grid(self.seed, axes))
            vals = {k: w.value() for k, w in self.inputs.items()}
            req = replace(
                self.req,
                **{k: vals.pop(k) for k in ["bandwidth_mhz", "gain_dbi", "s11_db"]},
            )
            req.validate(library=True)
            opts = Settings(**vals, **self.controls.values())
            opts.validate()
            self.root.mkdir(parents=True, exist_ok=True)
            folder = Path(mkdtemp(prefix="cst_" if cst else "plan_", dir=self.root))
            DM.save_design(folder / "seed.json", self.seed)
            write_json(
                folder / "job.json",
                dict(
                    axes=axes,
                    requirements=asdict(req),
                    settings=asdict(opts),
                    objective=self.objective.currentData(),
                    cst=cst,
                ),
            )
        except Exception as ex:
            self.status.setText(_vi(str(ex)))
            return
        self.folder = folder
        self.rows = []
        self.keys = [
            "run",
            *axes,
            "state",
            "s11_db",
            "vswr",
            "gain_dbi",
            "efficiency_pct",
            "score",
            "seconds",
            "note",
        ]
        self.table.setRowCount(0)
        self.table.setColumnCount(len(self.keys))
        self.table.setHorizontalHeaderLabels(
            _labels([
                "Lượt",
                *[name.replace("_"," ") for name in axes],
                "Trạng thái",
                "S11 max dB",
                "VSWR",
                "Gain dBi",
                "η rad %",
                "Sai lệch",
                "Giây",
                "Ghi chú",
            ])
        )
        self.progress.setRange(0, n)
        self.progress.setValue(0)
        self.busy(True)
        self.draw()
        self.status.setText(_vi("Kết nối CST…" if cst else "Đang kiểm tra hình học…"))
        self.proc.setStandardErrorFile(str(folder / "worker.log"))
        from simulation.telemetry import configure_worker
        configure_worker(self.proc, self.root.parent, "Parameter Sweep")
        self.proc.start(
            sys.executable, ["-X", "utf8", "-u", "-m", "simulation.sweep", str(folder)]
        )

    def read(self):
        while self.proc.canReadLine():
            line = bytes(self.proc.readLine()).decode("utf8", "replace").strip()
            if not line.startswith("RESULT "):
                if line:
                    self.status.setText(_vi(line))
                continue
            r = json.loads(line[7:])
            i = len(self.rows)
            self.rows.append(r)
            self.table.insertRow(i)
            for col, key in enumerate(self.keys):
                x = r[key]
                s = "—" if x is None else f"{x:.6g}" if isinstance(x, float) else str(x)
                cell = QTableWidgetItem(s[:65])
                cell.setToolTip(_vi(s))
                self.table.setItem(i, col, cell)
            self.table.scrollToBottom()
            self.progress.setValue(i + 1)
        self.draw()

    def draw(self):
        fig = self.plot.figure
        fig.clear()
        ax = fig.subplots()
        ax.grid(alpha=0.2)
        data = [r for r in self.rows if r["state"] == "solved"]
        if data:
            for k, label in [("s11_db", "S11 max (dB)"), ("gain_dbi", "Gain (dBi)")]:
                ax.plot(
                    [r["run"] for r in data], [r[k] for r in data], ".-", label=_vi(label)
                )
            ax.legend()
        else:
            ax.text(
                0.5,
                0.5,
                _vi("S11 và Gain sẽ hiển thị sau khi có kết quả CST"),
                ha="center",
                transform=ax.transAxes,
            )
        ax.set_xlabel(_vi("Lượt"))
        self.plot.draw_idle()

    def cancel(self):
        if self.folder:
            (self.folder / "STOP").touch()
        self.stop.setEnabled(False)
        self.status.setText(_vi("Sẽ dừng sau lượt đang chạy."))

    def reject(self):
        if self.proc.state() == QProcess.NotRunning:
            super().reject()
        else:
            self.cancel()

    def closeEvent(self, event):
        if self.proc.state() != QProcess.NotRunning:
            self.cancel()
            event.ignore()
        else:
            super().closeEvent(event)

    def failure(self, error):
        if error == QProcess.FailedToStart:
            self.busy(False)
            self.status.setText(_vi(self.proc.errorString()))

    def finish(self, code, *_):
        self.read()
        self.busy(False)
        try:
            if code:
                self.status.setText(
                    _vi(json.loads((self.folder / "error.json").read_text(encoding="utf8"))[
                        "message"
                    ][:220])
                )
                return
            d = json.loads((self.folder / "summary.json").read_text(encoding="utf8"))
            c = d["counts"]
            best = d["best"]
            state = {
                "complete": "Hoàn tất",
                "time": "Hết thời gian",
                "stopped": "Đã dừng",
            }[d["state"]]
            label = f"{state}   •   {d['processed']}/{d['total']}   •   Offline {c['planned']}   •   CST {c['solved']}   •   Lỗi {c['error']+c['invalid']}"
            self.status.setText(
                _vi(label
                + (
                    f"   •   Tốt nhất #{best['run']}"
                    if best
                    else "   •   Chưa xếp hạng"
                )
                + "   |   Nhấp đúp để mở từng lượt")
            )
        except Exception:
            self.status.setText(_vi("Kiểm tra worker.log trong " + str(self.folder)))

    def browse(self, path):
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(path)))

    def case(self, i, *_):
        self.browse(self.folder / self.rows[i]["folder"])

    def open_best(self):
        self.browse(
            self.folder
            / json.loads((self.folder / "best.json").read_text(encoding="utf8"))[
                "folder"
            ]
        )
