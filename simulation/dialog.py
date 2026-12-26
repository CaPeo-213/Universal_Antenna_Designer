from datetime import datetime
from PySide6.QtCore import QTimer
from .acceleration import Batch
from gui.shared_settings import SolverControls, MaterialControls
from .mesh_budget import prepare_mesh
from .optimization import Settings
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QSpinBox,
    QHBoxLayout,
    QGroupBox,
    QDialog,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)

from antennas.fractal.model import TEMPLATES as FRACTALS
from antennas.slotted.model import TEMPLATES as SLOTS
from antennas.monopole.model import TEMPLATES as MONOPOLES
from core.config import VERSION
from designs.design_manager import DesignManager

from .setup import Run, plan, model_history


class SimulationDialog(QDialog):
    def __init__(self, window):
        super().__init__(window)
        self.win = window
        self.run = Run(window.controller)
        self.design = None
        self.setWindowTitle(f"UAD {VERSION} | Simulation Setup")
        self.resize(740, 680)
        layout = QVBoxLayout(self)
        self.open_button = QPushButton("Open Design JSON…")
        self.open_button.clicked.connect(self.choose)
        layout.addWidget(self.open_button)
        self.description = QLabel("Save a design in Patch Antenna Designer first.")
        self.description.setWordWrap(True)
        layout.addWidget(self.description)
        form = QFormLayout()
        layout.addLayout(form)

        def field(label, default, minimum, maximum):
            box = QDoubleSpinBox()
            box.setDecimals(6)
            box.setRange(minimum, maximum)
            box.setValue(default)
            box.setSingleStep(0.05)
            form.addRow(label, box)
            box.valueChanged.connect(self.preview)
            return box

        self.low = field("Fmin (GHz)", 3.04, 0.000001, 1000)
        self.high = field("Fmax (GHz)", 4.56, 0.000001, 1000)
        self.z = field("Discrete port 1 (ohm)", 50, 0.001, 10000)
        self.offset = field("Circular feed x/R", 0.35, 0.001, 0.999)
        from gui.shared_settings import bind_port

        self.materials = MaterialControls(window.project_dir)
        layout.addWidget(self.materials)
        self.materials.changed.connect(self.refresh_materials)
        self.controls = SolverControls(window.project_dir)
        self.mesh = self.controls.update_mesh
        self.mesh.toggled.connect(self.preview)
        self.accel = self.controls
        self.gpu = self.controls.gpu
        self.gpu_count = self.controls.gpu_count
        self.mode = QLabel()
        layout.addWidget(self.controls)
        layout.addWidget(self.mode)
        self.gpu.toggled.connect(self.display_acceleration)
        self.gpu_count.valueChanged.connect(self.display_acceleration)
        self.poller = QTimer(self)
        self.poller.timeout.connect(self.poll_batch)
        self.code = QPlainTextEdit()
        self.code.setReadOnly(True)
        layout.addWidget(self.code, 1)
        self.status = QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.prepare_button = QPushButton("Create NEW CST project and apply setup…")
        self.prepare_button.clicked.connect(self.prepare)
        layout.addWidget(self.prepare_button)
        self.check = QCheckBox(
            "I checked geometry, band, boundaries, port contacts and mesh in CST."
        )
        self.check.setEnabled(False)
        layout.addWidget(self.check)
        self.start = QPushButton("Run Solver…")
        self.start.setEnabled(False)
        self.start.clicked.connect(self.solve)
        self.check.toggled.connect(self.start.setEnabled)
        bind_port(window.project_dir, self.z, self.offset)
        self.display_acceleration()
        self.controls.max_cells.valueChanged.connect(self.preview)
        self.controls.cells_per_wave.valueChanged.connect(self.preview)
        layout.addWidget(self.start)
        self.preview()

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open UAD design",
            str(self.win.project_dir / "antenna_designs"),
            "Design (*.json)",
        )
        if not path:
            return
        try:
            self.load_file(path)
        except Exception as exc:
            self.design = None
            self.description.setText("No valid design loaded.")
            self.preview()
            QMessageBox.critical(self, "Design error", str(exc))

    def load_file(self, path):
        self.design = None
        self.materials.setEnabled(False)
        d = DesignManager.load_design(path)
        kind = d["antenna_type"]
        self.dim, self.geometry = model_history(kind, d["parameters"])
        self.materials.load(d)
        self.source_name = Path(path).name
        f = self.dim["frequency_ghz"]
        self.low.setValue(0.8 * f)
        self.high.setValue(1.2 * f)
        self.offset.setEnabled(kind == "circular")
        self.description.setText(
            f"{Path(path).name}  |  {kind}  |  {f:g} GHz  |  {d['material_name']}"
        )
        if hasattr(self, "freqs"):
            from gui.shared_settings import restore_monitors

            restore_monitors(
                self.win.project_dir, self.freqs, f, self.low.value(), self.high.value()
            )
        self.design = d
        self.preview()

    def refresh_materials(self):
        try:
            d = self.materials.design()
            self.dim, self.geometry = model_history(d["antenna_type"], d["parameters"])
            self.design = d
            self.description.setText(
                f"{self.source_name} | {d['antenna_type']} | {self.dim['frequency_ghz']:g} GHz | {d['material_name']}"
            )
        except Exception as exc:
            self.design = None
            self.preview()
            self.status.setText(str(exc))
            return
        self.preview()

    def build(self):
        return plan(
            self.design["antenna_type"],
            self.dim,
            self.low.value(),
            self.high.value(),
            self.z.value(),
            self.offset.value(),
            self.mesh.isChecked()
            and not (
                self.controls.max_cells.value() or self.controls.cells_per_wave.value()
            ),
        )

    def preview(self, *_):
        self.prepare_button.setEnabled(False)
        self.code.clear()
        self.status.clear()
        if not self.design:
            return
        try:
            p = self.build()
            target = (
                "Patch (inset feed)"
                if p.kind in SLOTS
                else (
                    "Feed_Line"
                    if p.kind == "rectangular"
                    else "Circular_Patch (ideal direct excitation)"
                )
            )
            self.code.setPlainText(
                "\n\n".join("' " + name + "\n" + code for name, code in p.blocks())
            )
            contact = (
                f"{'PDF' if p.kind=='pdf_planar' else 'Fractal' if p.kind in FRACTALS else 'Yagi-Uda' if p.kind == 'yagi' else 'Monopole' if p.kind in MONOPOLES else 'Dipole'} {p.axis} | P1 {p.p1} → P2 {p.p2} mm"
                if hasattr(p, "p1")
                else f"Ground → {target}  |  x={p.x:.6f}, y=0, z=0…{p.h:g} mm"
            )
            self.status.setText(
                contact
                + (
                    ""
                    if self.win.is_connected()
                    else "\nOffline preview. Close, connect CST, then reopen setup."
                )
            )
            self.prepare_button.setEnabled(
                self.win.is_connected() and self.run.state == "new"
            )
        except Exception as exc:
            self.status.setText(str(exc))

    def prepare(self):
        policy = Settings(**self.controls.values())
        try:
            policy.validate()
        except ValueError as exc:
            QMessageBox.warning(self, "Mesh", str(exc))
            return
        default = "UAD_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".cst"
        path, _ = QFileDialog.getSaveFileName(
            self,
            "New simulation project",
            str(self.win.project_dir / default),
            "CST Project (*.cst)",
        )
        if not path:
            return
        path = Path(path).with_suffix(".cst")
        if path.exists() or path.with_suffix(".setup.json").exists():
            QMessageBox.warning(self, "File exists", "Choose another project name.")
            return
        if (
            QMessageBox.question(
                self,
                "Apply setup",
                f"Save any work on the current project first. Switch to a new project?\n{path}",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            return
        for item in (
            self.open_button,
            self.low,
            self.high,
            self.z,
            self.offset,
            self.mesh,
            self.materials,
            self.controls.max_cells,
            self.controls.cells_per_wave,
            self.prepare_button,
        ):
            item.setEnabled(False)
        try:
            self.run.prepare(path, self.geometry, self.build(), self.design)
            if policy.cells_per_wave or policy.max_cells:
                self.run.step = "Mesh limits"
                folder = path.with_suffix(".mesh")
                folder.mkdir()
                prepare_mesh(self.win.controller, folder, policy)
            self.check.setEnabled(True)
            self.status.setText(
                f"History submitted. Review CST before solving.\n{path}"
            )
            self.win.log(self.status.text())
        except Exception as exc:
            self.report(self.run.step or "Prepare", exc)
        finally:
            current = getattr(self.win.controller, "project_path", None)
            if current:
                self.win.active.setText(str(current))
            self.win.update_controls()

    def report(self, step, exc):
        msg = f"{step}: {exc}\nCheck CST Messages and History List. Reopen Setup for a fresh attempt."
        self.status.setText(msg)
        self.win.log(msg)
        QMessageBox.critical(self, "Simulation", msg)

    def display_acceleration(self, *_):
        enabled = self.gpu.isChecked()
        self.mode.setText(
            f"Batch • -withgpu={self.gpu_count.value()}"
            if enabled
            else "CST defaults • Python API"
        )
        self.start.setText("Run GPU Batch…" if enabled else "Run Solver…")

    def launch_batch(self):
        try:
            job = Batch(self.run, self.gpu_count.value())
        except Exception as exc:
            QMessageBox.warning(self, "GPU preflight", str(exc))
            return
        if (
            QMessageBox.question(
                self,
                "GPU batch • CST 2024",
                f"Save and close this project, then launch CST Time Domain with {job.count} GPU(s)?\n{self.run.path}\n\nRequires supported hardware and license tokens. Keep this file closed until CST finishes. Closing this dialog does not cancel CST.",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            return
        for control in self.start, self.check, self.accel:
            control.setEnabled(False)
        self.job = job
        try:
            pid = job.launch()
            self.poller.start(1500)
            self.batch_status(
                f"CST batch launched (PID {pid}). Requested {job.count} GPU(s). Check CST solver log to confirm use."
            )
            self.record_job("launched", pid=pid)
        except Exception as exc:
            self.report("GPU batch", exc)
        finally:
            if self.win.controller.project is None:
                self.win.active.setText("Project released for GPU batch")
            self.win.update_controls()

    def record_job(self, status, **data):
        try:
            self.job.event(status, **data)
        except OSError as exc:
            self.win.log(f"GPU log unavailable: {exc}")

    def batch_status(self, msg):
        self.status.setText(msg)
        self.win.log(msg)

    def poll_batch(self):
        rc = self.job.process.poll()
        if rc is None:
            return
        self.poller.stop()
        self.run.state = "gpu process exited" if rc == 0 else "gpu error"
        self.record_job("process exited", exit_code=rc)
        self.batch_status(
            f"CST process exited ({rc}). Verify solver status, GPU use and S11 in CST before reopening the project."
            if rc == 0
            else f"GPU batch process failed ({rc}). Check CST Messages and licensing. No automatic retry."
        )

    def solve(self):
        if not self.check.isChecked():
            return
        if self.gpu.isChecked():
            self.launch_batch()
            return
        if (
            QMessageBox.question(
                self,
                "Run Solver",
                f"Run the solver and save {self.run.path}?\nUAD may be busy until the API returns.",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            return
        self.start.setEnabled(False)
        self.check.setEnabled(False)
        self.accel.setEnabled(False)
        self.status.setText("Calling CST solver…")
        QApplication.processEvents()
        try:
            self.run.solve()
            msg = "Solver API returned. Check CST Messages, convergence and S1,1 in 1D Results."
            self.status.setText(msg)
            self.win.log(msg)
        except Exception as exc:
            self.report("Solver / save", exc)
