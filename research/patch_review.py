from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLineEdit, QLabel, QTableWidget,
    QTableWidgetItem, QAbstractItemView, QPushButton, QMessageBox, QFileDialog,
    QPlainTextEdit,QComboBox,
)
from core.config import ROOT_DIR
from designs.design_manager import DesignManager
from .database import digest
from .paper_parameters import FIELDS, candidates, draft


def review(parent, data, path, record=None):
    from .dielectrics import patch_inputs
    selected = patch_inputs(record) if record else {}
    material = record["materials"][0] if record else "Custom (manual)"
    dialog = QDialog(parent)
    dialog.setWindowTitle(_vi("Rectangular patch • Review PDF parameters"))
    dialog.resize(900, 680)
    layout = QVBoxLayout(dialog)
    if record:
        layout.addWidget(QLabel(_vi(f'{material}   •   Page {record["page"]}   •   {record["location"]}')))
    hits = candidates(data)
    if record:
        # The original extractor can include values for unrelated substrates.
        hits = [h for h in hits if h[0] in ("frequency_ghz", "copper_thickness_mm")]
    layout.addWidget(QLabel(
        _vi(f"{len(hits)} candidates • Select a row to read the source. Double-click to use its value.")))
    table = QTableWidget(len(hits), 4)
    table.setHorizontalHeaderLabels(_labels(["Input", "Value", "Page", "Location"]))
    table.setEditTriggers(QAbstractItemView.NoEditTriggers)
    table.setSelectionBehavior(QAbstractItemView.SelectRows)
    table.horizontalHeader().setStretchLastSection(True)
    table.setColumnWidth(0, 210)
    for row, (key, value, page, location, _) in enumerate(hits):
        for col, item in enumerate((FIELDS[key][0], f"{value:.12g}", page, location)):
            table.setItem(row, col, QTableWidgetItem(str(item)))
    layout.addWidget(table, 1)
    source = QPlainTextEdit()
    source.setReadOnly(True)
    source.setMaximumHeight(95)
    source.setPlaceholderText(_vi("Missing values can be entered manually."))
    layout.addWidget(source)
    form = QFormLayout()
    layout.addLayout(form)
    from materials.metals import METALS
    from gui.shared_settings import remember,root_of
    from materials.material_database import MaterialDatabase
    metal=_VN_QComboBox()
    metal.addItems(list(METALS))
    metal.setCurrentText("Copper")
    remember(metal,root_of(parent),"metal")
    form.addRow(_vi("Conductor"),metal)
    board=_VN_QComboBox()
    board.addItem("PDF / manual")
    for m in MaterialDatabase().list_materials("dielectric"):
        if m["epsilon_r"]>1:
            board.addItem(m["name"],m)
    form.addRow(_vi("Dielectric"),board)
    remember(board,root_of(parent),"substrate",False)
    edits = {}
    for key, (title, _, _) in FIELDS.items():
        edits[key] = QLineEdit()
        if key in selected:
            edits[key].setText(f"{selected[key]:.12g}")
        form.addRow(_vi(title), edits[key])
    layout.addWidget(QLabel(_vi("Check all five inputs. UAD will calculate new dimensions using its default ground margin.")))
    save = QPushButton(_vi("Preview and save draft…"))
    layout.addWidget(save)

    def change_board():
        data=board.currentData() or selected
        for key in ("epsilon_r","tan_delta"):
            edits[key].setText(str(data.get(key,"")))
    board.currentIndexChanged.connect(change_board)

    def preview():
        try:
            if digest(path) != data["sha256"]:
                raise ValueError("PDF changed. Reopen extraction.")
            design = draft({k: e.text() for k, e in edits.items()}, path.stem + " • Patch", material)
            board_item=board.currentData()
            name=board_item["name"] if board_item else material
            if board_item and any(design["parameters"][k]!=board_item[k] for k in ("epsilon_r","tan_delta")):
                name="Custom (manual)"
            design=DesignManager.create_design("rectangular",dict(design["parameters"],conductor=metal.currentText()),name,design["name"])
            dims = design["calculated_dimensions"]
            message = "\n".join(f"{k}: {dims[k]:.4f} mm" for k in (
                "patch_width_mm", "patch_length_mm", "feed_width_mm",
                "ground_width_mm", "ground_length_mm"))
            if QMessageBox.question(dialog, _vi("Save draft?"), _vi(message + "\n\nSave without running CST?")) != QMessageBox.Yes:
                return
            dest, _ = QFileDialog.getSaveFileName(
                dialog, _vi("Choose a new filename"), str(ROOT_DIR / "projects" /
                "antenna_designs" / (path.stem + "_patch.json")), _vi("JSON (*.json)"))
            if dest:
                saved = DesignManager.save_design(dest, design, overwrite=False)
                parent.info.setText(_vi("Saved • " + str(saved)))
                dialog.accept()
        except FileExistsError:
            QMessageBox.warning(dialog, _vi("File exists"), _vi("Choose a new filename."))
        except (ValueError, OSError, ArithmeticError) as exc:
            QMessageBox.warning(dialog, _vi("Review inputs"), _vi(str(exc)))

    table.currentCellChanged.connect(lambda r, *_: source.setPlainText(hits[r][4] if r >= 0 else ""))
    table.cellDoubleClicked.connect(lambda r, c: edits[hits[r][0]].setText(str(hits[r][1])))
    save.clicked.connect(preview)
    dialog.exec()
