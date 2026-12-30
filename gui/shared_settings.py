"""Project preferences for new designs and solver runs. Loaded designs take priority."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path

from PySide6.QtCore import QSettings, Signal
from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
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
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        row = QHBoxLayout()
        outer.addLayout(row)
        config = prefs(root)
        self.gpu = QCheckBox(_vi("GPU"))
        self.gpu.setToolTip(
            _vi("CST Time Domain. Batch hoặc GPU cùng phiên CST. Kiểm tra solver log để xác nhận.")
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
            row.addWidget(QLabel(_vi(label)))
            row.addWidget(box)
            setattr(self, key, box)
        self.gpu.toggled.connect(self.gpu_count.setEnabled)
        self.gpu_count.setEnabled(self.gpu.isChecked())
        self.cells_per_wave.setToolTip(
            _vi("0 = CST mặc định, hoặc bắt đầu với 20 khi có giới hạn. Tùy chỉnh 6–100 ô/λ.")
        )
        self.update_mesh = QCheckBox(_vi("Mesh.Update"))
        self.update_mesh.setToolTip(
            _vi("Cập nhật lưới mặc định kể cả khi không đặt giới hạn.")
        )
        self.update_mesh.setChecked(config.value("update_mesh", False, type=bool))
        self.update_mesh.toggled.connect(lambda v: save("update_mesh", v))
        row.addWidget(self.update_mesh)
        modes = QHBoxLayout()
        self.gpu_mode = QComboBox()
        self.gpu_mode.addItem("Batch • giải phóng phiên trống an toàn", "batch")
        self.gpu_mode.addItem("API cùng phiên CST • thử nghiệm", "session")
        choice = config.value("gpu_mode", "batch", type=str)
        self.gpu_mode.setCurrentIndex(max(0, self.gpu_mode.findData(choice)))
        self.gpu_mode.setToolTip("API cùng phiên: yêu cầu GPU qua Solver VBA, không chạy thêm batch. Cần kiểm tra CST 2024. Batch là đường tương thích.")
        self.gpu_mode.currentIndexChanged.connect(lambda _: save("gpu_mode", self.gpu_mode.currentData()))
        self.gpu_mode.setEnabled(self.gpu.isChecked())
        self.gpu.toggled.connect(self.gpu_mode.setEnabled)
        modes.addWidget(QLabel("Cách chạy GPU CST"))
        modes.addWidget(self.gpu_mode, 1)
        outer.addLayout(modes)

    def values(self):
        return dict(
            gpu=self.gpu.isChecked(),
            gpu_count=self.gpu_count.value(),
            gpu_mode=self.gpu_mode.currentData(),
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
        self.metal = _VN_QComboBox()
        self.metal.addItems(list(METALS))
        self.board = _VN_QComboBox()
        row.addWidget(QLabel(_vi("Kim loại")))
        row.addWidget(self.metal, 1)
        row.addWidget(QLabel(_vi("Điện môi")))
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
