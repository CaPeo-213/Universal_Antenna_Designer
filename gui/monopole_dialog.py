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
    QVBoxLayout,
    QWidget,
)

from antennas.catalog import REGISTRY
from antennas.monopole.model import RANGES, TEMPLATES, defaults
from core.config import VERSION
from gui.antenna_preview import AntennaPreviewWidget
from gui.conductor_dialog import ConductorDialog


class MonopoleDialog(ConductorDialog):
    family = "Monopole"

    def __init__(self, window, kind="monopole"):
        super().__init__(window)
        self.host = window
        self.folder = Path(window.project_dir) / "antenna_designs"
        self.setWindowTitle(_vi(f"UAD {VERSION}   /   Monopole Designer"))
        self.resize(1220, 820)
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.refresh)
        row = QHBoxLayout(self)
        panel = QScrollArea()
        panel.setWidgetResizable(True)
        panel.setMinimumWidth(370)
        panel.setMaximumWidth(420)
        inner = QWidget()
        panel.setWidget(inner)
        row.addWidget(panel)
        side = QVBoxLayout(inner)
        side.addWidget(QLabel(_vi("<h2>Vertical monopole</h2>")))
        form = QFormLayout()
        side.addLayout(form)
        self.boxes = {}
        self.name = QLineEdit()
        self.name.setPlaceholderText(_vi("Optional design name"))
        form.addRow(_vi("Name"), self.name)
        self.template = _VN_QComboBox()
        for key, (title, _, _) in TEMPLATES.items():
            self.template.addItem(title, key)
        form.addRow(_vi("Template"), self.template)

        def choice(key, label, options):
            box = _VN_QComboBox()
            box.addItems(options)
            box.currentTextChanged.connect(self.schedule)
            self.boxes[key] = box
            form.addRow(_vi(label), box)

        def number(key, label):
            box = QDoubleSpinBox()
            box.setDecimals(6)
            box.setRange(*RANGES[key])
            box.setSingleStep(0.01 if key == "length_factor" else 0.1)
            box.setKeyboardTracking(False)
            box.valueChanged.connect(self.schedule)
            self.boxes[key] = box
            form.addRow(_vi(label), box)

        choice("geometry_mode", "Mode", ["automatic", "manual"])
        choice("material", "Rod + ground", list(METALS))
        number("frequency_ghz", "Frequency (GHz)")
        number("length_factor", "Length factor k")
        number("rod_length_mm", "Rod length (mm)")
        number("radius_mm", "Rod radius (mm)")
        number("gap_mm", "Feed gap (mm)")
        form.addRow(_vi(QLabel(_vi("<b>Ground plane  /  XY</b>"))))
        choice("ground_shape", "Shape", ["rectangular", "circular"])
        number("ground_thickness_mm", "Thickness (mm)")
        number("ground_length_mm", "Length X (mm)")
        number("ground_width_mm", "Width Y (mm)")
        number("ground_radius_mm", "Radius (mm)")
        self.summary = QLabel()
        self.summary.setTextFormat(Qt.PlainText)
        self.summary.setWordWrap(True)
        side.addWidget(self.summary)
        note = QLabel(
            _vi("Automatic uses k × λ₀ / 4 for the rod alone. Verify resonance in CST. For a port, load the saved JSON in Simulation Setup.")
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
            btn = QPushButton(_vi(label))
            btn.setAutoDefault(False)
            btn.clicked.connect(fn)
            setattr(self, key, btn)
            side.addWidget(btn)
        self.preview = AntennaPreviewWidget()
        row.addWidget(self.preview, 1)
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
            raise ValueError("Choose a Monopole design JSON.")
        dims, _ = REGISTRY.generate(kind, params)
        values = {**defaults(kind), **dims}
        self.template.blockSignals(True)
        self.template.setCurrentIndex(self.template.findData(kind))
        self.template.blockSignals(False)
        self.name.setText(name)
        for key, box in self.boxes.items():
            box.blockSignals(True)
            if isinstance(box, QComboBox):
                box.setCurrentText(values[key])
            else:
                box.setValue(values[key])
            box.blockSignals(False)
        self.refresh()

    def refresh(self):
        self.timer.stop()
        auto = self.boxes["geometry_mode"].currentText() == "automatic"
        circle = self.boxes["ground_shape"].currentText() == "circular"
        self.boxes["length_factor"].setEnabled(auto)
        self.boxes["rod_length_mm"].setEnabled(not auto)
        self.boxes["ground_radius_mm"].setEnabled(circle)
        for key in ("ground_length_mm", "ground_width_mm"):
            self.boxes[key].setEnabled(not circle)
        try:
            record = self.record()
            d, code = REGISTRY.generate(record["antenna_type"], record["parameters"])
            if auto:
                rod = self.boxes["rod_length_mm"]
                rod.blockSignals(True)
                rod.setValue(d["rod_length_mm"])
                rod.blockSignals(False)
            self.preview.set_geometry(d)
            self.code.setPlainText(code)
            self.summary.setText(
                _vi(f"λ₀ = {d['wavelength_mm']:.4f} mm\nRod = {d['rod_length_mm']:.6f} mm\nTip above ground = {d['tip_height_mm']:.6f} mm")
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
