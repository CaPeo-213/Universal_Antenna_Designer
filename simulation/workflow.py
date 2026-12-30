"""Simulation setup with farfield monitors and solver handoff."""
from core.vi import vi as _vi

from PySide6.QtWidgets import QLabel, QLineEdit, QPushButton

from core.config import VERSION
from farfield.engine import Plan
from farfield.viewer import Viewer
from results.viewer import Viewer as Results
from simulation.dialog import SimulationDialog


class Setup(SimulationDialog):
    def __init__(self, window):
        super().__init__(window)
        self.setWindowTitle(_vi(f"UAD {VERSION} | Simulation & Farfield Monitors"))
        self.freqs = QLineEdit()
        self.freqs.setPlaceholderText(
            _vi("Blank = design frequency. Example: 3.5, 3.8, 4.1")
        )
        self.layout().insertWidget(
            3, QLabel(_vi("Farfield monitors (GHz) • comma-separated, decimal point"))
        )
        self.layout().insertWidget(4, self.freqs)
        from gui.shared_settings import bind_monitors

        bind_monitors(
            window.project_dir,
            self.freqs,
            lambda: self.dim["frequency_ghz"] if self.design else None,
        )
        self.freqs.textChanged.connect(self.preview)
        self.check.setText(
            _vi("I verified geometry, port, band, boundaries, mesh and farfield monitors in CST.")
        )
        self.view = QPushButton(_vi("Farfield Viewer…"))
        self.view.clicked.connect(self.farfield)
        self.layout().addWidget(self.view)

    def build(self):
        return Plan(super().build(), self.freqs.text())

    def prepare(self):
        super().prepare()
        self.freqs.setEnabled(self.run.state == "new" and self.open_button.isEnabled())

    def farfield(self):
        dialog = Viewer(self, self.run.path)
        dialog.exec()
        dialog.deleteLater()

    def solve(self):
        before = self.run.state
        super().solve()
        if before == "submitted" and self.run.state == "returned":
            viewer = Results(self, self.run.path)
            viewer.exec()
            viewer.deleteLater()
