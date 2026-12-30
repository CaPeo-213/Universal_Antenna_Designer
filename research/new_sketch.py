"""Start a planar design from an editable centred copper rectangle."""
from core.vi import vi as _vi

import hashlib
from .reconstruction import DEFAULTS, design


def board(
    width, height, metal_w, metal_h, ground=True, editable_back=False, blank_top=False
):
    if blank_top:
        # The original mask is required by the calibration format. Edited
        # contours, including an empty list, are authoritative for CAD.
        metal_w, metal_h = width, height
    if not (0 < metal_w <= width and 0 < metal_h <= height):
        raise ValueError("Kích thước vùng đồng phải nằm trong bo.")
    # The editable vector keeps exact dimensions, the backup mask is quantized.
    x, y = metal_w / 2, metal_h / 2
    a = min(399, round(400 * (1 - metal_w / width)))
    b = min(399, round(400 * (1 - metal_h / height)))
    p = dict(
        DEFAULTS,
        material="Copper",
        source_page=1,
        source_figure=1,
        slot_count=0,
        source_sha256=hashlib.sha256(
            repr((width, height, metal_w, metal_h)).encode()
        ).hexdigest(),
        board_detected=True,
        scale_status="Manual",
        full_ground=ground,
        layer="top",
        padding_mm=0.0,
        crop_px=[0, 0, 800, 800],
        px_per_mm=800 / width,
        pattern_x_mm=width,
        pattern_y_mm=height,
        tiles_px=[[a, b, 800 - a, 800 - b]],
        vector_tol=0.0,
        edited_mm=[dict(layer="top", rings=[[[x, y], [-x, y], [-x, -y], [x, -y]]])],
    )
    if blank_top:
        p["blank_top"] = True
        p["edited_mm"] = []
    if editable_back:
        p["full_ground"] = False
        p["back_tiles_px"] = [[0, 0, 800, 800]]
        u, v = width / 2, height / 2
        p["edited_mm"].append(
            dict(layer="bottom", rings=[[[u, v], [-u, v], [-u, -v], [u, -v]]])
        )
    return design(p)["parameters"]


def launch(parent):
    from PySide6.QtWidgets import (
        QDialog,
        QFormLayout,
        QDialogButtonBox,
        QDoubleSpinBox,
        QCheckBox,
        QLabel,
    )
    from .reconstruction_view import ReconstructionDialog

    dlg = QDialog(parent)
    dlg.setWindowTitle(_vi("UAD • Tạo bản vẽ CAD"))
    form = QFormLayout(dlg)
    fields = []
    for name, value in [
        ("Rộng bo", 80),
        ("Cao bo", 60),
        ("Rộng vùng đồng ban đầu", 24),
        ("Cao vùng đồng ban đầu", 16),
    ]:
        w = QDoubleSpinBox()
        w.setDecimals(4)
        w.setRange(0.001, 10000)
        w.setValue(value)
        w.setSuffix(" mm")
        form.addRow(_vi(name), w)
        fields.append(w)
    blank = QCheckBox(_vi("TOP trống • vẽ từ đầu"))
    for field in fields[2:]:
        blank.toggled.connect(field.setDisabled)
    form.addRow(_vi(blank))
    g = QCheckBox(_vi("Ground đặc mặt sau"))
    g.setChecked(True)
    form.addRow(_vi(g))
    back = QCheckBox(_vi("BOTTOM chỉnh được • tạo khe DGS"))
    back.toggled.connect(lambda on: g.setEnabled(not on))
    form.addRow(_vi(back))
    hint = QLabel(_vi("Vùng đồng đặt tại tâm. Dùng Thay vùng A để đổi hình."))
    blank.toggled.connect(
        lambda on: hint.setText(
            _vi("Chọn Chỉnh hình học… để vẽ trên TOP trống."
            if on
            else "Vùng đồng đặt tại tâm. Dùng Thay vùng A để đổi hình.")
        )
    )
    form.addRow(_vi(hint))
    buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
    buttons.accepted.connect(dlg.accept)
    buttons.rejected.connect(dlg.reject)
    form.addRow(_vi(buttons))
    while dlg.exec():
        try:
            p = board(
                *(w.value() for w in fields),
                ground=g.isChecked(),
                editable_back=back.isChecked(),
                blank_top=blank.isChecked()
            )
        except ValueError as exc:
            hint.setText(_vi(str(exc)))
            continue
        view = ReconstructionDialog(parent, p, host=parent)
        view.exec()
        view.deleteLater()
        break
    dlg.deleteLater()
