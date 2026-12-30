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
    QScrollArea,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from antennas.catalog import REGISTRY
from antennas.fractal.model import RANGES, TEMPLATES, defaults
from core.config import VERSION
from gui.antenna_preview import AntennaPreviewWidget
from gui.conductor_dialog import ConductorDialog


class FractalDialog(ConductorDialog):
    family = "Fractal"

    def __init__(self, window, kind="minkowski"):
        super().__init__(window)
        self.host = window
        self.folder = Path(window.project_dir) / "antenna_designs"
        self.setWindowTitle(_vi(f"UAD {VERSION}   /   Fractal Designer"))
        self.resize(1140, 750)
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.refresh)
        root = QHBoxLayout(self)
        left = QWidget()
        left.setMaximumWidth(390)
        side = QVBoxLayout(left)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(left)
        scroll.setMinimumWidth(355)
        scroll.setMaximumWidth(410)
        root.addWidget(scroll)
        side.addWidget(QLabel(_vi("<h2>Fractal Dipole   /   XY</h2>")))
        form = QFormLayout()
        side.addLayout(form)
        self.name = QLineEdit()
        self.name.setPlaceholderText(_vi("Optional design name"))
        form.addRow(_vi("Name"), self.name)
        self.template = _VN_QComboBox(self)
        for key, (title, _, _) in TEMPLATES.items():
            self.template.addItem(title, key)
        form.addRow(_vi("Template"), self.template)
        self.boxes = {}
        for key, label, values in [
            ("geometry_mode", "Mode", ["automatic", "manual"]),
            ("material", "Conductor", list(METALS)),
        ]:
            box = _VN_QComboBox()
            box.addItems(values)
            self.boxes[key] = box
            form.addRow(_vi(label), box)
            box.currentTextChanged.connect(self.schedule)
        count = QSpinBox()
        count.setRange(0, 3)
        count.valueChanged.connect(self.schedule)
        self.boxes["order"] = count
        form.addRow(_vi("Order"), count)
        labels = [
            "Frequency (GHz)",
            "Strip width (mm)",
            "Thickness (mm)",
            "Feed gap (mm)",
            "Grid step (mm)",
        ]
        for key, label in zip(RANGES, labels):
            box = QDoubleSpinBox()
            box.setDecimals(6)
            box.setRange(*RANGES[key])
            box.setSingleStep(0.005 if key == "thickness_mm" else 0.01)
            box.setKeyboardTracking(False)
            box.valueChanged.connect(self.schedule)
            self.boxes[key] = box
            form.addRow(_vi(label), box)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        self.summary.setTextFormat(Qt.PlainText)
        side.addWidget(self.summary)
        note = QLabel(
            _vi("Free-space strips. Automatic sets the path length, not the resonance. Save JSON for port 1 in Simulation Setup. Generate creates geometry only.")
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
            raise ValueError("Choose a fractal design JSON.")
        d, _ = REGISTRY.generate(kind, params)
        self.template.blockSignals(True)
        self.template.setCurrentIndex(self.template.findData(kind))
        self.template.blockSignals(False)
        self.name.setText(name)
        for key, b in self.boxes.items():
            b.blockSignals(True)
            if key == "order":
                b.setMaximum(TEMPLATES[kind][1])
            if isinstance(b, QComboBox):
                b.setCurrentText(d[key])
            else:
                b.setValue(d[key])
            b.blockSignals(False)
        self.refresh()

    def refresh(self):
        self.timer.stop()
        auto = self.boxes["geometry_mode"].currentText() == "automatic"
        step = self.boxes["step_mm"]
        step.setEnabled(not auto)
        try:
            record = self.record()
            d, code = REGISTRY.generate(record["antenna_type"], record["parameters"])
            if auto:
                step.blockSignals(True)
                step.setValue(d["step_mm"])
                step.blockSignals(False)
            self.preview.set_geometry(d)
            self.code.setPlainText(code)
            self.summary.setText(
                _vi(f"{d['segments_per_arm']} segments per arm   /   {d['arm_length_mm']:.4f} mm\nFootprint {d['span_x_mm']:.4f} × {d['span_y_mm']:.4f} mm\nStep − width   {d['clearance_mm']:.4f} mm")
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
