from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox
from materials.metals import METALS
import math
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QSplitter,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from antennas.patch.patch_parameters import (
    GEOMETRY_FIELDS,
    resolve_dimensions,
)
from antennas.patch.patch_registry import PatchRegistry
from core.config import VERSION
from designs.design_manager import DesignManager
from gui.antenna_preview import AntennaPreviewWidget
from materials.material_database import MaterialDatabase
from preview.patch_geometry import build_patch_geometry


class PatchDialog(QDialog):
    BASE_FIELDS = (
        ("frequency_ghz", "Frequency (GHz)", 3.8, 0.1, 100.0, 3),
        ("epsilon_r", "Relative Permittivity", 4.3, 1.000001, 1000.0, 6),
        ("tan_delta", "Loss Tangent", 0.02, 0.0, 1.0, 8),
        ("substrate_height_mm", "Substrate Height (mm)", 1.6, 0.05, 20.0, 3),
        ("copper_thickness_mm", "Metal Thickness (mm)", 0.035, 0.005, 1.0, 3),
        ("ground_margin_mm", "Auto Ground Margin (mm)", 9.6, 0.1, 100.0, 3),
    )

    GEOMETRY_LABELS = {
        "patch_length_mm": "Patch Length L",
        "patch_width_mm": "Patch Width W",
        "ground_length_mm": "Ground Length Lg",
        "ground_width_mm": "Ground Width Wg",
        "feed_width_mm": "Feed Width Wf",
        "patch_radius_mm": "Patch Radius R",
        "ground_radius_mm": "Ground Radius Rg",
    }

    def __init__(
        self, parent=None, database=None, antenna_type=None, allow_generate=True
    ):
        super().__init__(parent)

        self.database = database or MaterialDatabase()
        self.allow_generate = allow_generate

        self.last_dimensions = None
        self.loaded_path = None
        self.material_snapshot = None

        self.loading = False

        default_project_dir = Path(__file__).resolve().parents[1] / "projects"

        self.design_dir = (
            Path(getattr(parent, "project_dir", default_project_dir))
            / "antenna_designs"
        )

        self.setWindowTitle(_vi(f"UAD v{VERSION} - Parameter & Design Manager"))

        self.resize(1350, 850)

        self.init_ui(antenna_type)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setInterval(200)

        self.timer.timeout.connect(self.refresh_preview)

        self.load_materials()
        from gui.shared_settings import remember

        self.metal.setCurrentText("Copper")
        if parent is not None and hasattr(parent, "project_dir"):
            remember(self.metal, parent.project_dir, "metal")
            remember(self.material, parent.project_dir, "substrate")
            self.material_changed()
        self.connect_events()
        self.update_mode_controls()
        self.refresh_preview()

    # =====================================================
    # USER INTERFACE
    # =====================================================

    def init_ui(self, antenna_type):

        root = QVBoxLayout(self)

        toolbar = QHBoxLayout()

        self.name_edit = QLineEdit("Anten vi dải chưa đặt tên")

        self.btn_open = QPushButton(_vi("Open Design"))

        self.btn_save = QPushButton(_vi("Save Design"))

        toolbar.addWidget(QLabel(_vi("Design Name:")))

        toolbar.addWidget(self.name_edit, 1)
        toolbar.addWidget(self.btn_open)
        toolbar.addWidget(self.btn_save)
        self.optimize_btn = QPushButton(_vi("Optimize in CST…"))
        self.optimize_btn.setAutoDefault(False)
        self.optimize_btn.clicked.connect(self.optimize)
        toolbar.addWidget(self.optimize_btn)

        root.addLayout(toolbar)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        # LEFT PANEL
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        left = QWidget()
        left_layout = QVBoxLayout(left)

        parameter_group = QGroupBox(_vi("Antenna Parameters"))

        form = QFormLayout(parameter_group)

        self.antenna_type = _VN_QComboBox()

        for name in PatchRegistry.available_types():
            if name not in GEOMETRY_FIELDS:
                continue

            self.antenna_type.addItem(name.title() + " Patch", name)

        if antenna_type is not None:
            index = self.antenna_type.findData(antenna_type)

            if index < 0:
                raise ValueError(f"Unsupported antenna: {antenna_type}")

            self.antenna_type.setCurrentIndex(index)

        self.material = _VN_QComboBox()

        form.addRow(_vi("Antenna Type:"), self.antenna_type)

        form.addRow(_vi("Substrate Material:"), self.material)

        self.metal = _VN_QComboBox()
        self.metal.addItems(list(METALS))
        form.addRow(_vi("Conductor:"), self.metal)
        self.base_boxes = {}

        for key, label, value, minimum, maximum, decimals in self.BASE_FIELDS:
            spin = self.make_spin(value, minimum, maximum, decimals)

            self.base_boxes[key] = spin

            form.addRow(_vi(label + ":"), spin)

        left_layout.addWidget(parameter_group)

        # GEOMETRY MODE
        geometry_group = QGroupBox(_vi("Geometry Parameters (mm)"))

        geometry_layout = QVBoxLayout(geometry_group)

        self.mode = _VN_QComboBox()

        self.mode.addItem("Automatic Design", "automatic")

        self.mode.addItem("Manual Geometry", "manual")

        geometry_layout.addWidget(self.mode)

        self.geometry_stack = QStackedWidget()

        self.geometry_boxes = {}
        self.geometry_panels = {}

        for kind, fields in GEOMETRY_FIELDS.items():
            panel = QWidget()
            geometry_form = QFormLayout(panel)

            boxes = {}

            for key in fields:
                spin = self.make_spin(1.0, 0.0001, 1000000.0, 4)

                spin.setSingleStep(0.1)

                geometry_form.addRow(_vi(self.GEOMETRY_LABELS[key] + ":"), spin)

                boxes[key] = spin

            self.geometry_boxes[kind] = boxes
            self.geometry_panels[kind] = panel

            self.geometry_stack.addWidget(panel)

        geometry_layout.addWidget(self.geometry_stack)

        left_layout.addWidget(geometry_group)

        self.material_info = QLabel()
        self.material_info.setWordWrap(True)

        left_layout.addWidget(self.material_info)

        result_group = QGroupBox(_vi("Calculated / Resolved Dimensions"))

        result_layout = QVBoxLayout(result_group)

        self.result_view = QPlainTextEdit()
        self.result_view.setReadOnly(True)
        self.result_view.setMinimumHeight(160)

        result_layout.addWidget(self.result_view)

        left_layout.addWidget(result_group, 1)

        scroll.setWidget(left)

        # RIGHT PANEL
        right = QWidget()
        right_layout = QVBoxLayout(right)

        self.preview_widget = AntennaPreviewWidget()

        right_layout.addWidget(self.preview_widget, 1)

        self.preview_status = QLabel(_vi("Calculating geometry..."))

        self.preview_status.setWordWrap(True)

        right_layout.addWidget(self.preview_status)

        splitter.addWidget(scroll)
        splitter.addWidget(right)

        splitter.setSizes([470, 880])

        root.addWidget(splitter, 1)

        # BOTTOM BUTTONS
        self.generate_button = None

        if self.allow_generate:
            buttons = QDialogButtonBox(
                QDialogButtonBox.StandardButton.Ok
                | QDialogButtonBox.StandardButton.Cancel
            )

            self.generate_button = buttons.button(QDialogButtonBox.StandardButton.Ok)

            self.generate_button.setText(_vi("Generate in CST"))

            buttons.accepted.connect(self.accept)

        else:
            buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)

            root.addWidget(
                QLabel(_vi("Offline design mode. Save the design before closing."))
            )

        buttons.rejected.connect(self.reject)

        root.addWidget(buttons)

    @staticmethod
    def make_spin(value, minimum, maximum, decimals):
        spin = QDoubleSpinBox()

        spin.setDecimals(decimals)

        spin.setRange(minimum, maximum)

        spin.setValue(value)
        spin.setKeyboardTracking(False)

        return spin

    # =====================================================
    # MATERIAL DATABASE
    # =====================================================

    def load_materials(self):

        self.database.load()

        self.material.clear()

        for item in self.database.list_materials("dielectric"):
            if item["epsilon_r"] < 1.000001:
                continue

            self.material.addItem(item["name"], item["name"])

        self.material.addItem("Custom (manual)", None)

        index = self.material.findData("FR4")

        self.material.setCurrentIndex(index if index >= 0 else 0)

        self.material_changed()

    def material_changed(self, *_):

        if self.loading:
            return

        self.material_snapshot = None

        name = self.material.currentData()

        custom = name is None

        if not custom:
            material = self.database.get_material(name)

            for key in ("epsilon_r", "tan_delta"):
                self.base_boxes[key].setValue(material[key])

        for key in ("epsilon_r", "tan_delta"):
            self.base_boxes[key].setReadOnly(not custom)

        self.update_material_info()
        self.schedule_preview()

    def dielectric_changed(self, *_):

        if self.loading:
            return

        if self.material.currentData() is None:
            self.material_snapshot = None

            self.update_material_info()

        self.schedule_preview()

    def update_material_info(self):

        if self.material_snapshot:
            message = (
                f"Material snapshot: {self.material_snapshot}"
                "\nSaved dielectric properties retained."
            )

        else:
            message = f"Substrate: {self.material.currentText()}"

        self.material_info.setText(_vi(message + "\nMetal: " + self.metal.currentText()))

    # =====================================================
    # EVENTS
    # =====================================================

    def connect_events(self):

        self.antenna_type.currentIndexChanged.connect(self.antenna_changed)

        self.metal.currentIndexChanged.connect(self.schedule_preview)
        self.metal.currentIndexChanged.connect(lambda: self.update_material_info())
        self.material.currentIndexChanged.connect(self.material_changed)

        self.mode.currentIndexChanged.connect(self.mode_changed)

        for key, spin in self.base_boxes.items():
            if key in ("epsilon_r", "tan_delta"):
                spin.valueChanged.connect(self.dielectric_changed)

            else:
                spin.valueChanged.connect(self.schedule_preview)

        for boxes in self.geometry_boxes.values():
            for spin in boxes.values():
                spin.valueChanged.connect(self.schedule_preview)

        self.btn_open.clicked.connect(self.open_design)

        self.btn_save.clicked.connect(self.save_design)

    def antenna_changed(self, *_):

        if self.loading:
            return

        # A new antenna type starts in Automatic mode.
        self.mode.setCurrentIndex(0)

        self.update_mode_controls()
        self.schedule_preview()

    def mode_changed(self, *_):

        if self.loading:
            return

        if self.is_manual():
            try:
                dimensions = resolve_dimensions(
                    self.get_antenna_type(), self.get_base_parameters()
                )

                self.set_geometry_values(dimensions)

            except Exception as error:
                QMessageBox.warning(
                    self,
                    _vi("Manual Geometry"),
                    _vi("Could not initialize from the automatic "
                    f"design. Enter valid dimensions.\n\n{error}"),
                )

        self.update_mode_controls()
        self.schedule_preview()

    def is_manual(self):

        return self.mode.currentData() == "manual"

    def update_mode_controls(self):

        kind = self.get_antenna_type()

        self.geometry_stack.setCurrentWidget(self.geometry_panels[kind])

        manual = self.is_manual()

        for boxes in self.geometry_boxes.values():
            for spin in boxes.values():
                spin.setReadOnly(not manual)

        self.base_boxes["ground_margin_mm"].setEnabled(not manual)

    def schedule_preview(self, *_):

        if self.loading:
            return

        self.btn_save.setEnabled(False)

        if self.generate_button is not None:
            self.generate_button.setEnabled(False)

        self.preview_status.setText(_vi("Updating preview..."))

        self.timer.start()

    # =====================================================
    # DESIGN PARAMETERS
    # =====================================================

    def get_antenna_type(self):

        return self.antenna_type.currentData()

    def get_design_name(self):

        return self.name_edit.text().strip() or "Anten vi dải chưa đặt tên"

    def get_material_name(self):

        return self.material_snapshot or self.material.currentText()

    def get_base_parameters(self):

        return {key: spin.value() for key, spin in self.base_boxes.items()}

    def get_parameters(self):

        parameters = self.get_base_parameters()
        if self.metal.currentText() != "PEC":
            parameters["conductor"] = self.metal.currentText()

        if self.is_manual():
            boxes = self.geometry_boxes[self.get_antenna_type()]

            parameters["geometry_overrides"] = {
                key: spin.value() for key, spin in boxes.items()
            }

        return parameters

    def set_geometry_values(self, dimensions):

        boxes = self.geometry_boxes[self.get_antenna_type()]

        for key, spin in boxes.items():
            spin.blockSignals(True)

            spin.setValue(dimensions[key])

            spin.blockSignals(False)

    def commit_values(self):

        for spin in self.base_boxes.values():
            spin.interpretText()

        for spin in self.geometry_boxes[self.get_antenna_type()].values():
            spin.interpretText()

        self.timer.stop()

    # =====================================================
    # LIVE PREVIEW
    # =====================================================

    def refresh_preview(self):

        self.timer.stop()

        try:
            antenna_type = self.get_antenna_type()

            parameters = self.get_parameters()

            dimensions = resolve_dimensions(antenna_type, parameters)

            solids = build_patch_geometry(antenna_type, dimensions)

            self.preview_widget.set_geometry(solids)

            self.last_dimensions = dimensions

            if not self.is_manual():
                self.set_geometry_values(dimensions)

            lines = [
                (
                    f"{key}: {value:.8g}"
                    if isinstance(value, (int, float))
                    else f"{key}: {value}"
                )
                for raw, value in dimensions.items()
                for key in [raw.replace("_", " ")]
            ]

            self.result_view.setPlainText(_vi("\n".join(lines)))

            self.preview_status.setText(
                _vi(f"{dimensions['geometry_mode'].title()} mode"
                f" | {len(solids)} objects"
                " | Preview ready")
            )

            self.preview_status.setStyleSheet("color: #4DE09A;")

            self.btn_save.setEnabled(True)

            if self.generate_button is not None:
                self.generate_button.setEnabled(self.allow_generate)

            return True

        except Exception as error:
            self.last_dimensions = None

            self.preview_widget.clear_preview("Invalid geometry")

            self.result_view.setPlainText(_vi(str(error)))

            self.preview_status.setText(_vi(f"Geometry error: {error}"))

            self.preview_status.setStyleSheet("color: #FF6666;")

            self.btn_save.setEnabled(False)

            if self.generate_button is not None:
                self.generate_button.setEnabled(False)

            return False

    # =====================================================
    # SAVE DESIGN
    # =====================================================

    def optimize(self):
        from gui.library_opt import launch

        self.commit_values()
        if self.refresh_preview():
            seed = DesignManager.create_design(
                self.get_antenna_type(),
                self.get_parameters(),
                self.get_material_name(),
                self.get_design_name(),
            )
            launch(self, seed, self.design_dir.parent)

    def save_design(self):

        self.commit_values()

        if not self.refresh_preview():
            return

        try:
            self.design_dir.mkdir(parents=True, exist_ok=True)

            default_path = self.loaded_path or self.design_dir / "patch_design.json"

            path, _ = QFileDialog.getSaveFileName(
                self, _vi("Save Antenna Design"), str(default_path), _vi("UAD Design (*.json)")
            )

            if not path:
                return

            path = DesignManager.normalize_path(path)

            overwrite = path.exists()

            if overwrite:
                confirm = QMessageBox.question(
                    self,
                    _vi("Overwrite Design"),
                    _vi(f"Replace existing design?\n{path}"),
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No,
                )

                if confirm != QMessageBox.StandardButton.Yes:
                    return

            design = DesignManager.create_design(
                antenna_type=self.get_antenna_type(),
                parameters=self.get_parameters(),
                material_name=self.get_material_name(),
                name=self.get_design_name(),
                status="draft",
            )

            self.loaded_path = DesignManager.save_design(
                path, design, overwrite=overwrite
            )

            QMessageBox.information(
                self, _vi("Design Manager"), _vi(f"Design saved:\n{self.loaded_path}")
            )

        except Exception as error:
            QMessageBox.critical(self, _vi("Save Design Error"), _vi(str(error)))

    # =====================================================
    # OPEN DESIGN
    # =====================================================

    @staticmethod
    def check_spin_range(spin, value, name):

        if not spin.minimum() <= value <= spin.maximum():
            raise ValueError(f"{name} is outside the editor range: {value}")

    def apply_design(self, design):

        kind = design["antenna_type"]

        parameters = design["parameters"]

        index = self.antenna_type.findData(kind)

        if index < 0:
            raise ValueError(f"Unsupported design type: {kind}")

        # Check limits before changing the form.
        for key, spin in self.base_boxes.items():
            self.check_spin_range(spin, parameters[key], key)

        overrides = parameters.get("geometry_overrides")

        if overrides is not None:
            for key, spin in self.geometry_boxes[kind].items():
                self.check_spin_range(spin, overrides[key], key)

        self.loading = True

        try:
            self.timer.stop()

            self.name_edit.setText(design["name"])

            self.antenna_type.setCurrentIndex(index)

            # Restore material by its saved values.
            material_name = design["material_name"]

            material_index = self.material.findData(material_name)

            matches_library = False

            if material_index >= 0:
                material = self.database.get_material(material_name)

                matches_library = all(
                    math.isclose(
                        material[key], parameters[key], rel_tol=0, abs_tol=1e-12
                    )
                    for key in ("epsilon_r", "tan_delta")
                )

            if matches_library:
                self.material.setCurrentIndex(material_index)

                self.material_snapshot = None

            else:
                self.material.setCurrentIndex(self.material.count() - 1)

                self.material_snapshot = material_name

            self.metal.setCurrentText(parameters.get("conductor", "PEC"))
            for key, spin in self.base_boxes.items():
                spin.setValue(parameters[key])

            for key in ("epsilon_r", "tan_delta"):
                self.base_boxes[key].setReadOnly(matches_library)

            self.mode.setCurrentIndex(1 if overrides is not None else 0)

            if overrides is not None:
                self.set_geometry_values(overrides)

            self.update_material_info()
            self.update_mode_controls()

        finally:
            self.loading = False

        return self.refresh_preview()

    def open_design(self):

        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Open Antenna Design"), str(self.design_dir), _vi("UAD Design (*.json)")
        )

        if not path:
            return

        try:
            design = DesignManager.load_design(path)

            if self.apply_design(design):
                self.loaded_path = Path(path)

                QMessageBox.information(
                    self,
                    _vi("Design Manager"),
                    _vi("Design loaded successfully.\nGeometry has been recalculated."),
                )

        except Exception as error:
            QMessageBox.critical(self, _vi("Open Design Error"), _vi(str(error)))

    # =====================================================
    # GENERATE CST MODEL
    # =====================================================

    def accept(self):

        if not self.allow_generate:
            return

        self.commit_values()

        if self.refresh_preview():
            super().accept()
