"""Live optimization monitor. A separate Python process owns all CST objects."""
from core.vi import vi as _vi, labels as _labels

import json
import sys
from gui.qt_canvas import PreviewCanvas
from dataclasses import asdict, replace
from pathlib import Path
from tempfile import mkdtemp

from matplotlib.figure import Figure
from PySide6.QtCore import QProcess, QUrl, Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QDialog,
    QCheckBox,
    QGridLayout,
    QLineEdit,
    QDoubleSpinBox,
    QSpinBox,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox,
)
from core.config import ROOT_DIR
from designs.design_manager import DesignManager
from simulation.optimization import AXES, Settings, write_json


from gui.shared_settings import SolverControls, MaterialControls
from designs.automatic import envelope


class Optimizer(QDialog):
    def __init__(self, parent, seed, requirements, project_dir):
        super().__init__(parent)
        self.seed = seed
        self.req = requirements
        self.root = Path(project_dir).resolve() / "optimization"
        self.folder = None
        self.rows = []
        self.setWindowTitle(_vi("UAD • Automatic Antenna Optimization"))
        self.resize(1110, 720)
        layout = QVBoxLayout(self)
        k = seed["antenna_type"]
        low, high = requirements.band
        from html import escape

        header = QLabel(
            _vi(f"<b>{escape(seed['name'])}</b> • f₀ = {requirements.frequency_ghz:g} GHz • Chọn biến tự động tối ưu")
        )
        header.setWordWrap(True)
        layout.addWidget(header)
        self.variables = {}
        grid = QGridLayout()
        layout.addLayout(grid)
        for i, key in enumerate(AXES[k]):
            label = {
                "pattern_x_mm": "Kích thước X",
                "pattern_y_mm": "Kích thước Y",
                "patch_length_mm": "Chiều dài patch",
                "patch_width_mm": "Chiều rộng patch",
                "feed_width_mm": "Rộng đường cấp",
                "gap_mm": "Khe cấp",
                "step_mm": "Bước fractal",
                "width_mm": "Rộng dải dẫn",
                "pattern_ratio": "Tỷ lệ họa tiết",
                "slot_width_mm": "Rộng khe",
                "slot_depth_mm": "Sâu khe",
                "child_width_mm": "Rộng khe con",
                "child_depth_mm": "Sâu khe con",
                "tip_width_mm": "Rộng bậc trong",
                "tip_depth_mm": "Sâu bậc trong",
                "arm_length_mm": "Dài nhánh",
                "rod_length_mm": "Dài thanh",
                "radius_mm": "Bán kính thanh",
                "patch_radius_mm": "Bán kính patch",
                "driven_mm": "Dài driven",
                "director_mm": "Dài director",
                "reflector_mm": "Dài reflector",
                "first_spacing_mm": "Cách director đầu",
                "rear_spacing_mm": "Cách reflector",
            }[key]
            check = QCheckBox(_vi(label))
            if seed["calculated_dimensions"][key] == 0:
                check.setEnabled(False)

            check.setChecked(check.isEnabled())
            check.setToolTip(
                _vi(f"{key} • Giá trị gốc {seed['calculated_dimensions'][key]:.7g}")
            )
            self.variables[key] = check
            grid.addWidget(check, i // 4, i % 4)
        self.local_axes = ()
        self.local_btn = None
        if k == "pdf_planar" and "library_id" not in seed["parameters"] and "fractal_recipe" not in seed["parameters"]:
            self.local_btn = QPushButton(_vi("Chi tiết PDF…"))
            self.local_btn.clicked.connect(self.choose_local)
            grid.addWidget(self.local_btn, 0, 2)
            self.local_label = QLabel(_vi("Đang tối ưu toàn hình"))
            grid.addWidget(self.local_label, 0, 3)
        goals = QHBoxLayout()
        layout.addLayout(goals)
        self.targets = {}
        for key, label, minimum, maximum in [
            ("bandwidth_mhz", "BW (MHz)", 0.002, 2000000),
            ("gain_dbi", "Gain min (dBi)", -100, 100),
            ("s11_db", "S11 max (dB)", -120, -0.01),
        ]:
            field = QDoubleSpinBox()
            field.setDecimals(4)
            field.setRange(minimum, maximum)
            field.setValue(getattr(requirements, key))
            self.targets[key] = field
            goals.addWidget(QLabel(_vi(label)))
            goals.addWidget(field)
        self.band = QLabel()
        goals.addWidget(self.band)

        def show_band():
            lo, hi = replace(
                self.req, bandwidth_mhz=self.targets["bandwidth_mhz"].value()
            ).band
            self.band.setText(_vi(f"{lo:g} – {hi:g} GHz"))

        self.targets["bandwidth_mhz"].valueChanged.connect(show_band)
        show_band()
        form = QHBoxLayout()
        layout.addLayout(form)
        self.materials = MaterialControls(project_dir)
        self.materials.load(seed)
        layout.addWidget(self.materials)
        self.controls = SolverControls(project_dir)
        self.gpu = self.controls.gpu
        self.gpu_count = self.controls.gpu_count
        layout.addWidget(self.controls)
        from gui.shared_settings import bind_port, bind_monitors, restore_monitors

        row = QHBoxLayout()
        layout.addLayout(row)
        self.z = QDoubleSpinBox()
        self.offset = QDoubleSpinBox()
        self.freqs = QLineEdit()
        self.freqs.setPlaceholderText(_vi("GHz • f₀ luôn được thêm"))
        for label, field, hi in [
            ("Cổng (Ω)", self.z, 10000),
            ("Feed x/R", self.offset, 0.999),
        ]:
            field.setDecimals(6)
            field.setRange(0.001, hi)
            field.setSingleStep(0.05)
            row.addWidget(QLabel(_vi(label)))
            row.addWidget(field)
        self.offset.setEnabled(k == "circular")
        row.addWidget(QLabel(_vi("Farfield (GHz)")))
        row.addWidget(self.freqs, 1)
        bind_port(project_dir, self.z, self.offset)
        restore_monitors(project_dir, self.freqs, requirements.frequency_ghz, low, high)
        bind_monitors(project_dir, self.freqs, lambda: requirements.frequency_ghz)
        self.inputs = {}
        for label, key, lo, hi, val in [
            ("Phút tối đa", "minutes", 0, 10080, 0),
            ("Số lượt tối đa", "runs", 1, 100, 9),
            ("Bước (%)", "step_pct", 0.1, 30, 3),
            ("Giới hạn ± (%)", "bound_pct", 0.1, 30, 12),
            ("VSWR tối đa", "vswr", 1.01, 20, 2),
        ]:
            field = QSpinBox() if key in ("runs", "minutes") else QDoubleSpinBox()
            field.setRange(lo, hi)
            field.setValue(val)
            if key == "minutes":
                field.setSpecialValueText("∞")
            self.inputs[key] = field
            form.addWidget(QLabel(_vi(label)))
            form.addWidget(field)
        self.inputs.update(
            max_cells=self.controls.max_cells,
            cells_per_wave=self.controls.cells_per_wave,
        )
        hint = QLabel(
            _vi("Mật độ 6–100 ô/λ. Khi đặt giới hạn ô, UAD giảm mật độ nếu cần (tự động bắt đầu ở 20). Hết giờ sẽ dừng sau lượt hiện tại.")
        )
        hint.setWordWrap(True)
        layout.addWidget(hint)
        self.plot = PreviewCanvas(Figure(figsize=(8, 2.2), layout="constrained"))
        layout.addWidget(self.plot, 1)
        self.table = QTableWidget(0, 9)
        self.table.setHorizontalHeaderLabels(
            _labels([
                "Lượt",
                "S11 max (dB)",
                "VSWR max",
                "Gain (dBi)",
                "Sai lệch",
                "Kết quả",
                "Mesh cells",
                "Ô/λ",
                "Giây/lượt",
            ])
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        layout.addWidget(self.table, 1)
        self.status = QLabel(
            _vi("Mỗi lượt tạo một dự án CST riêng và chạy solver. Có thể dừng sau lượt hiện tại.")
        )
        self.status.setWordWrap(True)
        self.status.setMaximumHeight(88)
        self.status.setTextFormat(Qt.PlainText)
        layout.addWidget(self.status)
        actions = QHBoxLayout()
        layout.addLayout(actions)
        self.start = QPushButton(_vi("Start Optimization"))
        self.stop = QPushButton(_vi("Dừng sau lượt này"))
        self.open = QPushButton(_vi("Thư mục kết quả"))
        self.best = QPushButton(_vi("Thư mục CST tốt nhất"))
        self.start.clicked.connect(self.launch)
        self.stop.clicked.connect(self.cancel)
        self.open.clicked.connect(lambda: self.browse(False))
        self.best.clicked.connect(lambda: self.browse(True))
        for button in (self.start, self.stop, self.open, self.best):
            actions.addWidget(button)
            button.setAutoDefault(False)
        self.proc = QProcess(self)
        self.proc.setWorkingDirectory(str(ROOT_DIR))
        self.proc.readyReadStandardOutput.connect(self.read)
        self.proc.finished.connect(self.finish)
        self.proc.errorOccurred.connect(self.failure)
        self.busy(False)
        self.draw()

    def browse(self, best):
        path = self.folder
        if best:
            path = (
                path
                / json.loads((path / "best.json").read_text(encoding="utf8"))["folder"]
            )
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(path)))

    def choose_local(self):
        from gui.feature_dialog import FeatureDialog
        from research.local_features import detect

        p = self.seed["parameters"]
        try:
            features = detect(p)
            if not features:
                raise ValueError(
                    "Không thấy chi tiết phù hợp. Kiểm tra vùng cắt và độ phân giải."
                )
            dlg = FeatureDialog(
                self, p, features, self.local_axes, self.inputs["bound_pct"].value()
            )
            if dlg.exec():
                self.local_axes = dlg.selected()
                self.local_label.setText(
                    _vi(f"{len(self.local_axes)} biến cục bộ"
                    if self.local_axes
                    else "Đang tối ưu toàn hình")
                )
                for box in self.variables.values():
                    box.setChecked(not self.local_axes)
                    box.setEnabled(not self.local_axes)
            dlg.deleteLater()
        except Exception as exc:
            QMessageBox.warning(self, _vi("PDF"), _vi(str(exc)))

    def busy(self, active):
        if self.local_btn:
            self.local_btn.setEnabled(not active)
        for key, box in self.variables.items():
            box.setEnabled(
                not active
                and not self.local_axes
                and self.seed["calculated_dimensions"][key] > 0
            )
        for field in self.targets.values():
            field.setEnabled(not active)
        self.materials.setEnabled(not active)
        self.controls.setEnabled(not active)
        self.z.setEnabled(not active)
        self.freqs.setEnabled(not active)
        self.offset.setEnabled(not active and self.seed["antenna_type"] == "circular")
        self.start.setEnabled(not active)
        self.stop.setEnabled(active)
        self.open.setEnabled(self.folder is not None)
        self.best.setEnabled(bool(self.rows))
        for field in self.inputs.values():
            field.setEnabled(not active)

    def launch(self):
        try:
            if self.local_axes:
                from research.local_features import detect, keys

                for f in detect(self.seed["parameters"]):
                    for j, key in enumerate(keys(f)):
                        if (
                            key in self.local_axes
                            and 100 / (f["box"][j + 2] - f["box"][j])
                            > self.inputs["bound_pct"].value() + 1e-9
                        ):
                            raise ValueError(
                                f"{key} cần giới hạn lớn hơn để thay đổi ít nhất 1 pixel."
                            )
            selected = self.local_axes or tuple(
                key for key, box in self.variables.items() if box.isChecked()
            )
            if not selected:
                raise ValueError("Chọn ít nhất một biến tối ưu.")
            options = Settings(
                variables=selected,
                port_ohm=self.z.value(),
                feed_offset=self.offset.value(),
                monitors=self.freqs.text(),
                **{
                    **{k: v.value() for k, v in self.inputs.items()},
                    **self.controls.values(),
                },
            )
            seed = self.materials.design()
            p = seed["parameters"]
            req = replace(
                self.req,
                conductor=self.materials.metal.currentText(),
                **{key: box.value() for key, box in self.targets.items()},
            )
            if "epsilon_r" in p:
                req = replace(
                    req,
                    substrate=p.get("substrate", seed["material_name"]),
                    epsilon_r=p["epsilon_r"],
                    tan_delta=p["tan_delta"],
                )
            req.validate(library=True)
            sizes = envelope(seed["antenna_type"], seed["calculated_dimensions"])
            if any(
                limit and v > limit + 1e-9
                for v, limit in zip(sizes, (req.max_x_mm, req.max_y_mm, req.max_z_mm))
            ):
                raise ValueError(
                    "Vật liệu mới làm thiết kế vượt giới hạn kích thước. Tính lại trong Auto Design."
                )
            options.validate()
            from simulation.opt_worker import make_plan

            make_plan(seed["antenna_type"], seed["calculated_dimensions"], req, options)
            self.root.mkdir(parents=True, exist_ok=True)
            folder = Path(mkdtemp(prefix="opt_", dir=self.root))
            write_json(
                folder / "job.json",
                dict(requirements=asdict(req), settings=asdict(options)),
            )
            DesignManager.save_design(folder / "seed.json", seed)
        except Exception as exc:
            QMessageBox.warning(self, _vi("CST"), _vi(str(exc)))
            return
        self.folder = folder
        self.rows.clear()
        self.table.setRowCount(0)
        self.draw()
        self.busy(True)
        self.status.setText(_vi("Đang khởi động CST…"))
        self.proc.setStandardErrorFile(str(folder / "worker.log"))
        from simulation.telemetry import configure_worker
        configure_worker(self.proc, self.root.parent, "Antenna Optimization")
        self.proc.start(
            sys.executable,
            ["-X", "utf8", "-u", "-m", "simulation.opt_worker", str(folder)],
        )

    def cancel(self):
        (self.folder / "STOP").touch()
        self.stop.setEnabled(False)
        self.status.setText(_vi("Đã yêu cầu dừng sau lượt hiện tại."))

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

    def read(self):
        while self.proc.canReadLine():
            line = bytes(self.proc.readLine()).decode("utf8", "replace").strip()
            if line.startswith("RESULT "):
                self.append(json.loads(line[7:]))
            elif line:
                self.status.setText(_vi(line))

    def append(self, row):
        i = len(self.rows)
        self.rows.append(row)
        self.table.insertRow(i)
        cells = (
            [str(row["run"])]
            + [f"{row[key]:.4f}" for key in ("s11_db", "vswr", "gain_dbi", "score")]
            + ["Đạt" if row["passed"] else "Chưa đạt"]
            + [
                f"{row['mesh_cells']:,}" if row.get("mesh_cells") else "—",
                str(row.get("cells_per_wave") or "—"),
                f"{row['elapsed_s']:.2f}" if "elapsed_s" in row else "—",
            ]
        )
        for j, value in enumerate(cells):
            item = QTableWidgetItem(value)
            item.setToolTip(
                _vi("\n".join(f"{k} = {v}" for k, v in row.items() if k.endswith("_mm")))
            )
            self.table.setItem(i, j, item)
        self.table.scrollToBottom()
        self.best.setEnabled(True)
        self.draw()

    def draw(self):
        fig = self.plot.figure
        fig.clear()
        ax = fig.subplots()
        from matplotlib.ticker import MaxNLocator

        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_xlabel(_vi("Lượt mô phỏng"))
        ax.set_ylabel(_vi("Sai lệch mục tiêu (dB)"))
        ax.grid(alpha=0.2)
        if self.rows:
            import itertools

            scores = [r["score"] for r in self.rows]
            x = range(1, len(scores) + 1)
            ax.plot(x, scores, "o-", color="#6186b6", label=_vi("Từng lượt"))
            ax.plot(
                x,
                list(itertools.accumulate(scores, min)),
                "o-",
                color="#128367",
                label=_vi("Tốt nhất"),
            )
            ax.legend()
        self.plot.draw_idle()

    def failure(self, error):
        if error == QProcess.FailedToStart:
            self.status.setText(_vi(self.proc.errorString()))
            self.busy(False)

    def finish(self, code, *_):
        self.read()
        self.busy(False)
        path = self.folder / ("error.json" if code else "summary.json")
        if not path.exists():
            self.status.setText(_vi("Kiểm tra worker.log trong " + str(self.folder)))
            return
        data = json.loads(path.read_text(encoding="utf8"))
        if code:
            self.status.setText(_vi(data["message"][:220] + " • Xem error.json"))
            return
        state = {
            "target": "Đạt mục tiêu",
            "time": "Đã hết thời gian",
            "budget": "Hết số lượt",
            "stopped": "Đã dừng",
            "no_change": "Chỉ chạy được hình gốc • xem rejected.jsonl",
            "converged": "Đã hết bước tìm kiếm",
        }[data["state"]]
        if data["best"]:
            state += f" • Tốt nhất ở lượt {data['best']['run']} • " + (
                "Đạt" if data["best"]["passed"] else "Chưa đạt đủ mục tiêu"
            )
        self.status.setText(_vi(state))
