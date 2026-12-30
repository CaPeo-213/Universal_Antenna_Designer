from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox
from gui.shared_settings import defaults_for, remember
from materials.metals import METALS
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from antennas.catalog import REGISTRY
from antennas.dipole.model import RANGES, TEMPLATES, defaults
from core.config import VERSION
from gui.antenna_preview import AntennaPreviewWidget
from gui.conductor_dialog import ConductorDialog


class DipoleDialog(ConductorDialog):
    family = "Dipole"

    def __init__(self, window, kind="dipole"):
        super().__init__(window)
        self.host = window
        self.folder = Path(window.project_dir) / "antenna_designs"
        self.setWindowTitle(_vi(f"UAD {VERSION}   /   Dipole Designer"))
        self.resize(1140, 750)
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.refresh)
        root = QHBoxLayout(self)
        left = QWidget()
        left.setMaximumWidth(390)
        side = QVBoxLayout(left)
        root.addWidget(left)
        side.addWidget(QLabel(_vi("<h2>Centre-fed dipole</h2>")))
        form = QFormLayout()
        side.addLayout(form)
        self.name = QLineEdit()
        self.name.setPlaceholderText(_vi("Optional design name"))
        form.addRow(_vi("Name"), self.name)
        self.template = _VN_QComboBox()
        for key, (title, _, _) in TEMPLATES.items():
            self.template.addItem(title, key)
        form.addRow(_vi("Template"), self.template)
        self.boxes = {}
        for key, label, values in [
            ("geometry_mode", "Mode", ["automatic", "manual"]),
            ("axis", "Axis", list("XYZ")),
            ("material", "Conductor", list(METALS)),
        ]:
            box = _VN_QComboBox()
            box.addItems(values)
            self.boxes[key] = box
            form.addRow(_vi(label), box)
            box.currentTextChanged.connect(self.schedule)
        labels = [
            "Frequency (GHz)",
            "Radius (mm)",
            "Feed gap (mm)",
            "Length factor",
            "One arm (mm)",
        ]
        for key, label in zip(RANGES, labels):
            box = QDoubleSpinBox()
            box.setDecimals(6)
            box.setRange(*RANGES[key])
            box.setSingleStep(0.01 if key == "length_factor" else 0.1)
            box.setKeyboardTracking(False)
            box.valueChanged.connect(self.schedule)
            self.boxes[key] = box
            form.addRow(_vi(label), box)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        self.summary.setTextFormat(Qt.PlainText)
        side.addWidget(self.summary)
        note = QLabel(
            _vi("Automatic: L = k × λ₀ / 2 including gap. Manual: L = 2 × arm + gap. Verify resonance in CST.\n\nGenerate creates geometry only. Use Simulation Setup with the saved JSON to create a new project with port 1.")
        )
        note.setWordWrap(True)
        side.addWidget(note)
        side.addStretch()
        for label, fn, key in [
            ("Open Design JSON…", self.choose, "open_btn"),
            ("Save Design JSON", self.save, "save_btn"),
            ("Optimize in CST…",self.optimize,"optimize_btn"),
            ("Generate Geometry in CST", self.submit, "generate_btn"),
            ("Close", self.reject, "close_btn"),
        ]:
            button = QPushButton(_vi(label))
            button.setAutoDefault(False)
            button.clicked.connect(fn)
            setattr(self, key, button)
            side.addWidget(button)
        self.preview = AntennaPreviewWidget()
        root.addWidget(self.preview, 1)
        self.code = QPlainTextEdit()
        self.code.setReadOnly(True)
        self.preview.tabs.addTab(self.code, _vi("VBA"))
        self.template.currentIndexChanged.connect(self.reset)
        self.load(kind, defaults_for(self.host.project_dir,defaults(kind)), "")

        remember(self.boxes["material"],self.host.project_dir,"metal",False)
        if "substrate" in self.boxes:
            remember(self.boxes["substrate"],self.host.project_dir,"substrate",False)

    def reset(self, *_):
        kind = self.template.currentData()
        self.load(kind, defaults_for(self.host.project_dir,defaults(kind)), "")

    def load(self, kind, params, name):
        if kind not in TEMPLATES:
            raise ValueError("Choose a dipole design JSON.")
        d, _ = REGISTRY.generate(kind, params)
        self.template.blockSignals(True)
        self.template.setCurrentIndex(self.template.findData(kind))
        self.template.blockSignals(False)
        self.name.setText(name)
        for key, b in self.boxes.items():
            b.blockSignals(True)
            if isinstance(b, QComboBox):
                b.setCurrentText(d[key])
            else:
                b.setValue(d.get(key, 0.95))
            b.blockSignals(False)
        self.refresh()

    def refresh(self):
        self.timer.stop()
        auto = self.boxes["geometry_mode"].currentText() == "automatic"
        self.boxes["length_factor"].setEnabled(auto)
        self.boxes["arm_length_mm"].setEnabled(not auto)
        try:
            record = self.record()
            d, code = REGISTRY.generate(record["antenna_type"], record["parameters"])
            if auto:
                arm = self.boxes["arm_length_mm"]
                arm.blockSignals(True)
                arm.setValue(d["arm_length_mm"])
                arm.blockSignals(False)
            self.preview.set_geometry(d)
            self.code.setPlainText(code)
            self.summary.setText(
                _vi(f"λ₀ = {d['wavelength_mm']:.4f} mm\nArm = {d['arm_length_mm']:.6f} mm\nTip to tip = {d['total_length_mm']:.6f} mm")
            )
            self.save_btn.setEnabled(True)
            self.generate_btn.setEnabled(self.host.has_project())
            return record
        except Exception as exc:
            self.summary.setText(_vi(str(exc)))
            self.preview.clear_preview("Check input parameters")
            self.code.clear()
            self.generate_btn.setEnabled(False)
            self.save_btn.setEnabled(False)
            return None
