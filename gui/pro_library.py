"""Parameter strip shared by the new library entries. No CST calls on selection."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QDoubleSpinBox,
    QComboBox,
    QPushButton,
)
from materials.material_database import MaterialDatabase
from antennas import pro
from research.reconstruction import design, macro



class ProControls(QWidget):
    def __init__(self, library):
        super().__init__()
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)

        def field(label, lo, hi, value, step):
            row.addWidget(QLabel(_vi(label)))
            box = QDoubleSpinBox()
            box.setDecimals(4)
            box.setRange(lo, hi)
            box.setValue(value)
            box.setSingleStep(step)
            box.setKeyboardTracking(False)
            row.addWidget(box)
            return box

        self.frequency = field("GHz", 0.1, 60, 3.8, 0.05)
        self.material = _VN_QComboBox()
        for m in MaterialDatabase().list_materials("dielectric"):
            if 1.05 <= m["epsilon_r"] <= 25:
                self.material.addItem(m["name"], m)
        self.material.setCurrentText("FR4")
        row.addWidget(self.material)
        self.h = field("h (mm)", 0.01, 10, 1.6, 0.1)
        self.scale = field("Tỷ lệ", 0.5, 2, 1, 0.05)
        self.refresh = QPushButton(_vi("Tính lại"))
        row.addWidget(self.refresh)
        row.addStretch()
        self.refresh.clicked.connect(
            lambda: library.select(library.items.currentItem())
        )
        for w in (self.frequency, self.h, self.scale):
            w.valueChanged.connect(library.invalidate_pro)
        self.material.currentIndexChanged.connect(library.invalidate_pro)
        self.hide()

    def params(self, key):
        m = self.material.currentData()
        if not m:
            raise ValueError("Chưa có điện môi phù hợp.")
        return pro.build(
            key,
            self.frequency.value(),
            m["epsilon_r"],
            self.h.value(),
            m["tan_delta"],
            m["name"],
            self.scale.value(),
        )


def show_pro(library, spec, params=None):
    p = params or library.inputs.params(spec.key)
    library.pro_params = p
    d = design(p)["calculated_dimensions"]
    values = {
        k: d[k]
        for k in (
            "frequency_ghz",
            "board_x_mm",
            "board_y_mm",
            "metal_area_mm2",
            "substrate",
            "epsilon_r",
            "tan_delta",
            "substrate_height_mm",
            "copper_thickness_mm",
        )
    }
    values.update(d["vector"])
    if "fractal_recipe" in p:
        values["order"] = p["fractal_recipe"]["order"]
        from antennas.fractal.pro import setup_macro

        return values, setup_macro(p)
    values["library_scale"] = p["library_scale"]
    return values, macro(p)
