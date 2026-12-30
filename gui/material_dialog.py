from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from materials.material_database import MaterialDatabase


class MaterialDialog(QDialog):
    def __init__(self, parent=None, database=None):
        super().__init__(parent)

        self.database = database or MaterialDatabase()
        self.editing_name = None
        self.read_only = False

        self.setWindowTitle(_vi("UAD - Material Manager"))
        self.resize(750, 420)

        self.init_ui()
        self.refresh_list()

    def init_ui(self):
        root = QVBoxLayout(self)

        content = QHBoxLayout()

        # Material list
        self.material_list = QListWidget()
        from gui.vi_qt import DisplayDelegate
        self.material_list.setItemDelegate(DisplayDelegate(self.material_list))
        self.material_list.setMinimumWidth(230)
        content.addWidget(self.material_list, 1)

        # Material properties
        properties = QFormLayout()

        self.name = QLineEdit()

        self.material_type = _VN_QComboBox()
        self.material_type.addItems(["dielectric", "conductor"])

        self.epsilon = QLineEdit()
        self.tan_delta = QLineEdit()
        self.conductivity = QLineEdit()

        self.info = QLabel()
        self.info.setWordWrap(True)

        properties.addRow(_vi("Material Name:"), self.name)
        properties.addRow(_vi("Material Type:"), self.material_type)
        properties.addRow(_vi("Relative Permittivity:"), self.epsilon)
        properties.addRow(_vi("Loss Tangent:"), self.tan_delta)
        properties.addRow(_vi("Conductivity (S/m):"), self.conductivity)
        properties.addRow(_vi(self.info))

        content.addLayout(properties, 2)
        root.addLayout(content, 1)

        # Buttons
        toolbar = QHBoxLayout()

        self.btn_new = QPushButton(_vi("New Material"))
        self.btn_save = QPushButton(_vi("Save Material"))
        self.btn_delete = QPushButton(_vi("Delete"))
        self.btn_close = QPushButton(_vi("Close"))

        for button in (
            self.btn_new,
            self.btn_save,
            self.btn_delete,
        ):
            toolbar.addWidget(button)

        toolbar.addStretch()
        toolbar.addWidget(self.btn_close)

        root.addLayout(toolbar)

        # Events
        self.material_list.currentTextChanged.connect(self.load_material)

        self.material_type.currentTextChanged.connect(self.update_fields)

        self.btn_new.clicked.connect(self.new_material)
        self.btn_save.clicked.connect(self.save_material)
        self.btn_delete.clicked.connect(self.delete_material)
        self.btn_close.clicked.connect(self.close)

    def refresh_list(self, selected=None):
        self.database.load()

        self.material_list.blockSignals(True)
        self.material_list.clear()

        names = [material["name"] for material in self.database.list_materials()]

        self.material_list.addItems(names)
        self.material_list.blockSignals(False)

        if names:
            index = names.index(selected) if selected in names else 0
            self.material_list.setCurrentRow(index)
        else:
            self.new_material()

    def load_material(self, name):
        if not name:
            return

        material = self.database.get_material(name)

        self.editing_name = material["name"]
        self.read_only = material["builtin"]

        self.name.setText(material["name"])
        self.material_type.setCurrentText(material["type"])

        self.epsilon.setText(_vi(str(material.get("epsilon_r", ""))))

        self.tan_delta.setText(_vi(str(material.get("tan_delta", ""))))

        conductivity = material.get("conductivity_s_m")

        self.conductivity.setText(_vi("" if conductivity is None else str(conductivity)))

        self.update_fields()

    def update_fields(self, *_):
        is_dielectric = self.material_type.currentText() == "dielectric"

        editable = not self.read_only

        self.name.setReadOnly(not editable)
        self.material_type.setEnabled(editable)

        self.epsilon.setEnabled(is_dielectric)
        self.tan_delta.setEnabled(is_dielectric)
        self.conductivity.setEnabled(not is_dielectric)

        self.epsilon.setReadOnly(not editable)
        self.tan_delta.setReadOnly(not editable)
        self.conductivity.setReadOnly(not editable)

        self.btn_save.setEnabled(editable)

        self.btn_delete.setEnabled(editable and self.editing_name is not None)

        self.info.setText(
            _vi("Built-in material (read only)."
            if self.read_only
            else "Custom material. Click Save to store changes.")
        )

    def new_material(self):
        self.material_list.setCurrentRow(-1)

        self.editing_name = None
        self.read_only = False

        self.name.clear()
        self.material_type.setCurrentText("dielectric")
        self.epsilon.setText(_vi("4.3"))
        self.tan_delta.setText(_vi("0.02"))
        self.conductivity.clear()

        self.update_fields()
        self.name.setFocus()

    def save_material(self):
        try:
            material = {
                "name": self.name.text().strip(),
                "type": self.material_type.currentText(),
            }

            if material["type"] == "dielectric":
                material["epsilon_r"] = float(self.epsilon.text())

                material["tan_delta"] = float(self.tan_delta.text())

            else:
                material["conductivity_s_m"] = float(self.conductivity.text())

            if self.editing_name is None:
                saved = self.database.add_material(material)
            else:
                saved = self.database.update_material(self.editing_name, material)

            self.refresh_list(saved["name"])

            QMessageBox.information(
                self, _vi("Material Manager"), _vi("Material saved successfully.")
            )

        except Exception as error:
            QMessageBox.critical(self, _vi("Material Error"), _vi(str(error)))

    def delete_material(self):
        if not self.editing_name:
            return

        confirm = QMessageBox.question(
            self,
            _vi("Delete Material"),
            _vi(f"Delete {self.editing_name}?"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if confirm != QMessageBox.StandardButton.Yes:
            return

        try:
            self.database.delete_material(self.editing_name)

            self.refresh_list()

        except Exception as error:
            QMessageBox.critical(self, _vi("Material Error"), _vi(str(error)))
