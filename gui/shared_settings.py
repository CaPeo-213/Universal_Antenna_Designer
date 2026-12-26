"""Project preferences for new designs and solver runs. Loaded designs take priority."""

from pathlib import Path

from PySide6.QtCore import QSettings, Signal
from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QSpinBox,
    QCheckBox,
)

from designs.design_manager import DesignManager
from materials.material_database import MaterialDatabase
from materials.metals import METALS


def prefs(root):
    return QSettings(str(Path(root).resolve() / ".uad.ini"), QSettings.IniFormat)


def root_of(widget):
    while widget is not None:
        if hasattr(widget, "project_dir"):
            return widget.project_dir
        widget = widget.parentWidget() if hasattr(widget, "parentWidget") else None
    return None


def remember(box, root, key, restore=True):
    if root is None:
        return
    config = prefs(root)
    if restore:
        index = box.findText(config.value(key, "", type=str))
        if index >= 0:
            box.setCurrentIndex(index)

    def save(text):
        if getattr(box.window(), "loading", False):
            return
        if text and text not in ("Custom", "Custom (manual)", "Tùy chỉnh"):
            config.setValue(key, text)
        else:
            config.remove(key)
        config.sync()

    box.currentTextChanged.connect(save)


def defaults_for(root, base):
    p = dict(base)
    config = prefs(root)
    metal = config.value("metal", "Copper")
    if metal in METALS:
        p["material"] = metal
    if "substrate" in p:
        for item in MaterialDatabase().list_materials("dielectric"):
            if item["name"] == config.value("substrate"):
                p.update(
                    substrate=item["name"],
                    epsilon_r=item["epsilon_r"],
                    tan_delta=item["tan_delta"],
                )
    return p


class DensityBox(QSpinBox):
    def stepBy(self, steps):
        if self.value() == 0 and steps > 0:
            self.setValue(6)
        elif self.value() <= 6 and steps < 0:
            self.setValue(0)
        else:
            super().stepBy(steps)


class SolverControls(QWidget):
    def __init__(self, root):
        super().__init__()
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        config = prefs(root)
        self.gpu = QCheckBox("GPU")
        self.gpu.setToolTip(
            "CST Time Domain batch. Kiểm tra solver log để xác nhận GPU thực sự được dùng."
        )
        self.gpu.setChecked(config.value("gpu", False, type=bool))
        row.addWidget(self.gpu)

        def save(key, value):
            config.setValue(key, value)
            config.sync()

        self.gpu.toggled.connect(lambda state: save("gpu", state))
        for key, label, lo, hi, step, zero in [
            ("gpu_count", "Số GPU", 1, 16, 1, ""),
            ("cells_per_wave", "Ô / bước sóng", 0, 100, 1, "Tự động"),
            ("max_cells", "Mesh cells tối đa", 0, 2000000000, 100000, "Không giới hạn"),
        ]:
            box = DensityBox() if key == "cells_per_wave" else QSpinBox()
            box.setRange(lo, hi)
            box.setKeyboardTracking(False)
            box.setSingleStep(step)
            box.setGroupSeparatorShown(True)
            box.setSpecialValueText(zero)
            box.setValue(config.value(key, lo, type=int))
            box.valueChanged.connect(lambda n, k=key: save(k, n))
            row.addWidget(QLabel(label))
            row.addWidget(box)
            setattr(self, key, box)
        self.gpu.toggled.connect(self.gpu_count.setEnabled)
        self.gpu_count.setEnabled(self.gpu.isChecked())
        self.cells_per_wave.setToolTip(
            "0 = CST mặc định, hoặc bắt đầu với 20 khi có giới hạn. Tùy chỉnh 6–100 ô/λ."
        )
        self.update_mesh = QCheckBox("Mesh.Update")
        self.update_mesh.setToolTip(
            "Cập nhật lưới mặc định kể cả khi không đặt giới hạn."
        )
        self.update_mesh.setChecked(config.value("update_mesh", False, type=bool))
        self.update_mesh.toggled.connect(lambda v: save("update_mesh", v))
        row.addWidget(self.update_mesh)

    def values(self):
        return dict(
            gpu=self.gpu.isChecked(),
            gpu_count=self.gpu_count.value(),
            cells_per_wave=self.cells_per_wave.value(),
            max_cells=self.max_cells.value(),
            update_mesh=self.update_mesh.isChecked(),
        )


class MaterialControls(QWidget):
    changed = Signal()

    def __init__(self, root):
        super().__init__()
        self.root = root
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.metal = QComboBox()
        self.metal.addItems(list(METALS))
        self.board = QComboBox()
        row.addWidget(QLabel("Kim loại"))
        row.addWidget(self.metal, 1)
        row.addWidget(QLabel("Điện môi"))
        row.addWidget(self.board, 2)
        self.setEnabled(False)
        self.metal.currentTextChanged.connect(self.change)
        self.board.currentTextChanged.connect(self.change)

    def load(self, seed):
        self.seed = seed
        p = seed["parameters"]
        self.setEnabled(True)
        self.metal.blockSignals(True)
        self.board.blockSignals(True)
        self.metal.setCurrentText(p.get("material", p.get("conductor", "PEC")))
        self.board.clear()
        self.board.setEnabled("epsilon_r" in p)
        if "epsilon_r" in p:
            name = p.get("substrate", seed["material_name"])
            self.board.addItem(
                f"{name} • εr {p['epsilon_r']:g} • tanδ {p['tan_delta']:g}", None
            )
            for item in MaterialDatabase().list_materials("dielectric"):
                if item["epsilon_r"] > 1 or "substrate" in p:
                    self.board.addItem(item["name"], item)
        else:
            self.board.addItem("Không dùng đế")
        self.metal.blockSignals(False)
        self.board.blockSignals(False)

    def change(self, *_):
        cfg = prefs(self.root)
        if self.sender() is self.metal:
            cfg.setValue("metal", self.metal.currentText())
        elif self.board.isEnabled():
            item = self.board.currentData()
            cfg.setValue(
                "substrate",
                (
                    item["name"]
                    if item
                    else self.seed["parameters"].get(
                        "substrate", self.seed["material_name"]
                    )
                ),
            )
        cfg.sync()
        self.changed.emit()

    def design(self):
        p = dict(self.seed["parameters"])
        name = self.seed["material_name"]
        key = "material" if "material" in p else "conductor"
        item = self.board.currentData()
        if not item and self.metal.currentText() == p.get(key, "PEC"):
            return self.seed
        p[key] = self.metal.currentText()
        if item:
            name = item["name"]
            if "substrate" in p:
                p["substrate"] = name
            p.update(epsilon_r=item["epsilon_r"], tan_delta=item["tan_delta"])
        return DesignManager.create_design(
            self.seed["antenna_type"], p, name, self.seed["name"]
        )


def bind_port(root, z, offset):
    cfg = prefs(root)
    for key, field, default in (("port_ohm", z, 50.0), ("feed_offset", offset, 0.35)):
        field.setValue(cfg.value(key, default, type=float))
        field.valueChanged.connect(lambda value, k=key: cfg.setValue(k, value))


def monitor_key(f):
    return "monitors/f_" + format(f, ".12g")


def bind_monitors(root, field, frequency):
    cfg = prefs(root)

    def save(text):
        f = frequency()
        if f is not None:
            cfg.setValue(monitor_key(f), text)

    field.textChanged.connect(save)


def restore_monitors(root, field, f, low, high):
    text = prefs(root).value(monitor_key(f), "", type=str)
    try:
        values = [float(v) for v in text.split(",")]
        if not all(low < v < high for v in values):
            text = ""
    except ValueError:
        text = ""
    field.blockSignals(True)
    field.setText(text)
    field.blockSignals(False)
