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
from antennas.slotted.model import FIELDS, SECOND, TEMPLATES, defaults, solids
from antennas.slotted.patterns import PATTERNS
from core.config import VERSION
from gui.antenna_preview import AntennaPreviewWidget
from gui.conductor_dialog import ConductorDialog
from materials.material_database import MaterialDatabase


class SlotDialog(ConductorDialog):
    family = "Fractal Patch"

    def __init__(self, window, kind="slot_patch_1"):
        super().__init__(window)
        self.host = window
        self.folder = Path(window.project_dir) / "antenna_designs"
        self.setWindowTitle(_vi(f"UAD {VERSION}   /   Fractal Patch Designer"))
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
        panel = QWidget()
        panel.setMaximumWidth(415)
        actions = QVBoxLayout(panel)
        actions.setContentsMargins(0, 0, 0, 0)
        actions.addWidget(scroll, 1)
        root.addWidget(panel)
        side.addWidget(QLabel(_vi("<h2>Fractal Patch</h2>")))
        form = self.form = QFormLayout()
        side.addLayout(form)
        self.name = QLineEdit()
        self.name.setPlaceholderText(_vi("Optional design name"))
        form.addRow(_vi("Name"), self.name)
        self.template = _VN_QComboBox(self)
        for key, (title, _, _) in TEMPLATES.items():
            self.template.addItem(title, key)
        form.addRow(_vi("Template"), self.template)
        self.boxes = {}
        for key, label in (
            ("iterations", "Fractal order"),
            ("pattern_ratio", "Pattern / side"),
        ):
            if key == "iterations":
                b = QSpinBox()
                b.setRange(1, 3)
            else:
                b = QDoubleSpinBox()
                b.setDecimals(6)
                b.setRange(0.1, 0.9)
                b.setSingleStep(0.02)
            b.valueChanged.connect(self.schedule)
            self.boxes[key] = b
            form.addRow(_vi(label), b)
        metal = _VN_QComboBox()
        metal.addItems(list(METALS))
        form.addRow(_vi("Conductor"), metal)
        self.boxes["material"] = metal
        metal.currentTextChanged.connect(self.schedule)
        sub = _VN_QComboBox()
        sub.addItem("Custom")
        for m in MaterialDatabase().list_materials("dielectric"):
            sub.addItem(m["name"], m)
        self.boxes["substrate"] = sub
        form.addRow(_vi("Dielectric"), sub)
        sub.currentIndexChanged.connect(self.select_material)
        for key, (label, _, lo, hi) in FIELDS.items():
            box = QDoubleSpinBox()
            box.setDecimals(6)
            box.setRange(lo, hi)
            box.setSingleStep(
                0.001 if key in ("tan_delta", "copper_thickness_mm") else 0.1
            )
            box.setKeyboardTracking(False)
            box.valueChanged.connect(self.schedule)
            self.boxes[key] = box
            form.addRow(_vi(label), box)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        self.summary.setTextFormat(Qt.PlainText)
        actions.addWidget(self.summary)
        note = QLabel(
            _vi("Manual dimensions. Target sets the simulation band. Save JSON for port 1 in Simulation Setup.")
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
            actions.addWidget(button)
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
            raise ValueError("Choose a fractal patch design.")
        d, _ = REGISTRY.generate(kind, params)
        self.template.blockSignals(True)
        self.template.setCurrentIndex(self.template.findData(kind))
        self.template.blockSignals(False)
        self.name.setText(name)
        sub = self.boxes["substrate"]
        index = sub.findText(d["substrate"])
        if index < 0:
            sub.addItem(d["substrate"])
            index = sub.count() - 1
        for key, b in self.boxes.items():
            if key in ("iterations", "pattern_ratio"):
                self.form.setRowVisible(b, kind in PATTERNS)
                if kind not in PATTERNS:
                    continue
            if key in SECOND:
                self.form.setRowVisible(b, kind not in PATTERNS)
            b.blockSignals(True)
            if isinstance(b, QComboBox):
                b.setCurrentText(d[key])
            else:
                b.setValue(d[key])
            b.blockSignals(False)
            if key in SECOND:
                b.setEnabled(d["order"] == 2)
        self.lock_material()
        self.refresh()

    def record(self):
        from designs.design_manager import DesignManager

        kind = self.template.currentData()
        params = {
            k: b.currentText() if isinstance(b, QComboBox) else b.value()
            for k, b in self.boxes.items()
            if k in defaults(kind)
        }
        return DesignManager.create_design(kind, params, name=self.name.text().strip())

    def lock_material(self):
        sub = self.boxes["substrate"]
        for k in ("epsilon_r", "tan_delta"):
            self.boxes[k].setEnabled(sub.currentIndex() == 0)

    def select_material(self, *_):
        m = self.boxes["substrate"].currentData()
        if m:
            for k in ("epsilon_r", "tan_delta"):
                self.boxes[k].setValue(m[k])
        self.lock_material()
        self.schedule()

    def refresh(self):
        self.timer.stop()
        try:
            record = self.record()
            d, code = REGISTRY.generate(record["antenna_type"], record["parameters"])
            self.preview.set_geometry(solids(d))
            self.code.setPlainText(code)
            self.summary.setText(
                _vi(f"Feed {d['feed_length_mm']:g} mm   /   side gap {d['feed_clearance_mm']:g} mm\nPort 1 at x = {-d['ground_length_mm'] / 2:g} mm, y = 0")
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
