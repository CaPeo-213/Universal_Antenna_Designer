from core.vi import vi as _vi
import logging
from pathlib import Path

from PySide6.QtWidgets import (
    QDialog,
    QFileDialog,
    QMainWindow,
    QMessageBox,
)

from designs.design_manager import DesignManager
from gui.material_dialog import MaterialDialog
from gui.patch_dialog import PatchDialog
from materials.material_database import MaterialDatabase

logger = logging.getLogger("UAD.GUI")


class MainWindow(QMainWindow):
    """CST and design actions shared by the single visible dashboard."""

    def __init__(self, connection, controller, vba_engine, project_dir):
        super().__init__()
        self.connection = connection
        self.controller = controller
        self.vba_engine = vba_engine
        self.project_dir = Path(project_dir)
        self.project_dir.mkdir(parents=True, exist_ok=True)

    def commands(self):
        return {
            "btn_detect": self.detect_api,
            "btn_connect": self.connect_cst,
            "btn_new": self.new_project,
            "btn_open": self.open_project,
            "btn_save": self.save_project,
            "btn_vba": self.test_vba,
            "btn_units": self.configure_units,
            "btn_brick": self.create_brick,
            "btn_patch": self.generate_patch,
            "btn_material": self.open_material_manager,
        }

    def log(self, message):

        message = str(message)

        self.console_out.appendPlainText(_vi(message))
        logger.info(message)

    def show_error(self, title, error):

        self.log(f"[ERROR] {title}: {error}")

        QMessageBox.critical(self, _vi(title), _vi(str(error)))

    @staticmethod
    def format_result(result):

        return "\n".join(
            (
                f"{key}: {value:.8g}"
                if isinstance(value, (float, int))
                else f"{key}: {value}"
            )
            for key, value in result.items()
        )

    def display_result(self, result):

        if isinstance(result, dict):
            self.log(self.format_result(result))

        elif result is not None:
            self.log(result)

    # =====================================================
    # CONNECTION STATE
    # =====================================================

    def is_connected(self):

        return bool(getattr(self.connection, "connected", False))

    def has_project(self):

        return (
            self.is_connected()
            and getattr(self.controller, "project", None) is not None
        )

    def require_project(self):

        if not self.has_project():
            QMessageBox.warning(
                self, _vi("CST Project"), _vi("Connect CST and create or open a project first.")
            )

            return False

        return True

    def update_controls(self):

        connected = self.is_connected()
        has_project = self.has_project()

        self.state.setText(_vi("CST CONNECTED" if connected else "CST DISCONNECTED"))

        self.state.setStyleSheet(
            "color: #08785A; font-weight: bold;"
            if connected
            else "color: #BE4539; font-weight: bold;"
        )

        self.btn_connect.setEnabled(not connected)

        self.btn_new.setEnabled(connected)
        self.btn_open.setEnabled(connected)

        for button in (
            self.btn_save,
            self.btn_vba,
            self.btn_units,
            self.btn_brick,
            self.btn_patch,
        ):
            button.setEnabled(has_project)

        self.btn_material.setEnabled(True)

    # =====================================================
    # CST CONNECTION
    # =====================================================

    def detect_api(self):

        try:
            self.connection.detect_api()

            self.log("[Thành công] CST Python API detected.")

        except Exception as error:
            self.show_error("API Detection", error)

        self.update_controls()

    def connect_cst(self):

        try:
            self.connection.connect()

            self.log("[Thành công] CST DesignEnvironment initialized.")

        except Exception as error:
            self.show_error("CST Connection", error)

        self.update_controls()

    # =====================================================
    # PROJECT MANAGER
    # =====================================================

    def new_project(self):

        path, _ = QFileDialog.getSaveFileName(
            self,
            _vi("Create CST Project"),
            str(self.project_dir / "UAD_Project_001.cst"),
            _vi("CST Project (*.cst)"),
        )

        if not path:
            return

        try:
            result = self.controller.new_project(path)

            self.active.setText(_vi(f"Project:\n{result}"))

            self.log("New CST project created.")

            self.log(f"[Thành công] New project: {result}")

        except Exception as error:
            self.show_error("New Project", error)

        self.update_controls()

    def open_project(self):

        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Open CST Project"), str(self.project_dir), _vi("CST Project (*.cst)")
        )

        if not path:
            return

        try:
            result = self.controller.open_project(path)

            self.active.setText(_vi(f"Project:\n{result}"))

            self.log("Existing CST project opened.")

            self.log(f"[Thành công] Project opened: {result}")

        except Exception as error:
            self.show_error("Open Project", error)

        self.update_controls()

    def save_project(self):

        try:
            result = self.controller.save_project()

            self.log(f"[Thành công] Project saved: {result}")

        except Exception as error:
            self.show_error("Save Project", error)

        self.update_controls()

    # =====================================================
    # VBA ENGINE
    # =====================================================

    def run_vba_action(self, title, callback):

        if not self.require_project():
            return False

        try:
            callback()

            self.log(f"[Thành công] {title} command submitted.")

            return True

        except Exception as error:
            self.show_error(title, error)

            return False

    def test_vba(self):

        self.run_vba_action("VBA Test", self.vba_engine.test_connection)

    def configure_units(self):

        self.run_vba_action("Configure Units", self.vba_engine.configure_units)

    def create_brick(self):

        if self.run_vba_action("Create Demo Brick", self.vba_engine.create_demo_brick):
            self.log("Check UAD_TestBrick in CST 3D Model.")

    # =====================================================
    # MATERIAL MANAGER
    # =====================================================

    def open_material_manager(self):

        dialog = None
        try:
            database = MaterialDatabase()

            dialog = MaterialDialog(self, database)

            dialog.exec()

            database.load()

            self.log(f"[INFO] {len(database.list_materials())} materials in library.")

        except Exception as error:
            self.show_error("Material Manager", error)
        finally:
            if dialog is not None:
                dialog.deleteLater()

    # =====================================================
    # QUICK TEST
    # =====================================================

    def generate_patch(self):

        if not self.require_project():
            return

        try:
            from gui.shared_settings import MaterialControls, defaults_for
            from PySide6.QtWidgets import QVBoxLayout, QDialogButtonBox

            values = defaults_for(
                self.project_dir, dict(substrate="FR4", epsilon_r=4.3, tan_delta=0.02)
            )
            if values["epsilon_r"] <= 1:
                values.update(substrate="FR4", epsilon_r=4.3, tan_delta=0.02)
            seed = DesignManager.create_design(
                "rectangular",
                dict(
                    frequency_ghz=3.8,
                    conductor=values["material"],
                    epsilon_r=values["epsilon_r"],
                    tan_delta=values["tan_delta"],
                    substrate_height_mm=1.6,
                    copper_thickness_mm=0.035,
                    ground_margin_mm=9.6,
                ),
                values["substrate"],
                "Quick Rectangular Test",
            )
            dialog = QDialog(self)
            dialog.setWindowTitle(_vi("Quick Rectangular Test • 3.8 GHz"))
            layout = QVBoxLayout(dialog)
            controls = MaterialControls(self.project_dir)
            controls.load(seed)
            layout.addWidget(controls)
            buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            buttons.accepted.connect(dialog.accept)
            buttons.rejected.connect(dialog.reject)
            layout.addWidget(buttons)
            try:
                if not dialog.exec():
                    return
                chosen = controls.design()
            finally:
                dialog.deleteLater()
            self.submit_patch(
                "rectangular",
                chosen["parameters"],
                chosen["material_name"],
                design_name=chosen["name"],
            )

        except Exception as error:
            self.show_error("Patch Generator", error)

    # =====================================================
    # PARAMETER & DESIGN MANAGER
    # =====================================================

    def open_patch_designer(self, antenna_type=None):

        dialog = None
        try:
            dialog = PatchDialog(
                parent=self,
                database=MaterialDatabase(),
                antenna_type=antenna_type,
                allow_generate=self.has_project(),
            )

            if dialog.exec() != QDialog.DialogCode.Accepted:
                return

            self.submit_patch(
                dialog.get_antenna_type(),
                dialog.get_parameters(),
                dialog.get_material_name(),
                design_name=dialog.get_design_name(),
            )

        except Exception as error:
            self.show_error("Patch Designer", error)
        finally:
            if dialog is not None:
                dialog.deleteLater()

    # =====================================================
    # CST GENERATION
    # =====================================================

    def submit_patch(self, antenna_type, parameters, material_name, design_name=None):

        if not self.require_project():
            return

        design = DesignManager.create_design(
            antenna_type=antenna_type,
            parameters=parameters,
            material_name=material_name,
            name=design_name,
            status="draft",
        )

        dimensions = design["calculated_dimensions"]

        preview = self.format_result(dimensions)

        confirm = QMessageBox.question(
            self,
            _vi("Confirm Antenna Design"),
            _vi(f"Design: {design['name']}\n"
            f"Mode: {design['geometry_mode']}\n"
            f"Substrate: {material_name} • Conductor: {parameters.get('conductor','PEC')}\n\n"
            f"{preview}\n\n"
            "Generate in a new empty CST project?"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if confirm != QMessageBox.StandardButton.Yes:
            return

        design_dir = self.project_dir / "antenna_designs"

        design_dir.mkdir(parents=True, exist_ok=True)

        result = self.vba_engine.create_patch(
            design["antenna_type"], design["parameters"]
        )

        self.log("[Thành công] Geometry submitted to CST.")

        self.display_result(result)

        self.log(
            f"{design['name']}\n\n"
            f"Mode: {design['geometry_mode']}\n"
            f"Substrate: {material_name} • Conductor: {parameters.get('conductor','PEC')}\n\n"
            f"{self.format_result(result)}\n\n"
            "Verify the geometry in CST."
        )

        # Save a separate generation record.
        design["status"] = "vba_submitted"

        design["project_path"] = str(getattr(self.controller, "project_path", "") or "")

        try:
            path = DesignManager.save_unique(design_dir, design)

        except Exception as error:
            self.show_error(
                "Design Save Error",
                "Geometry was already submitted to CST.\n"
                f"JSON could not be saved: {error}",
            )

            return

        self.log(f"[Thành công] Design record: {path}")

        QMessageBox.information(
            self,
            _vi("Patch Generator"),
            _vi("Geometry command submitted.\n\n"
            f"Design record:\n{path}\n\n"
            "Verify and save the CST project."),
        )
