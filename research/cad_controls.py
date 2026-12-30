"""Mouse tools for the vector editor. All edits go through Editor validation."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

import math
import numpy as np
from matplotlib.collections import LineCollection
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QCheckBox,
    QPushButton,
    QLabel,
    QHBoxLayout,
)
from .cad_geometry import bearing, signed, AngleLatch, endpoint, grid_point, slot
from .vector_edit import move_corner

MODES = {
    "vertex": (
        "Chọn / kéo đỉnh",
        "Kéo đỉnh đỏ hoặc kéo hình thoi cam để xoay cạnh. Shift + nhấp để chọn nhiều đỉnh.",
    ),
    "rotate": ("Xoay cạnh", "Kéo đầu cạnh quanh đỉnh đỏ. Giữ Alt để bỏ bắt góc."),
    "edge": ("Dịch cạnh", "Kéo để dịch hai đầu cạnh xanh theo cùng một hướng."),
    "measure": ("Đo hai điểm", "Nhấp hai điểm để đo khoảng cách, ΔX, ΔY và góc."),
    "box": ("Khe chữ nhật", "Nhấp hai góc đối diện bên trong vùng dẫn được chọn."),
    "circle": ("Khe tròn", "Nhấp tâm rồi nhấp một điểm trên đường tròn."),
    "polygon": (
        "Khe đa giác",
        "Nhấp các đỉnh rồi chọn Khép khe hoặc nhấp lại điểm đầu.",
    ),
}


def spin(low, high, value, unit, decimals=2):
    w = QDoubleSpinBox()
    w.setDecimals(decimals)
    w.setRange(low, high)
    w.setValue(value)
    w.setSuffix(unit)
    w.setKeyboardTracking(False)
    return w


def button(label, callback):
    b = QPushButton(_vi(label))
    b.setAutoDefault(False)
    b.clicked.connect(lambda checked=False: callback())
    return b


def line(layout, *widgets):
    box = QHBoxLayout()
    layout.addLayout(box)
    for w in widgets:
        box.addWidget(w)


class CadControls:
    def setup_cad(self, left, right):
        self.selected = set()
        self.sketch = []
        self.latch = AngleLatch()
        self.mode = _VN_QComboBox()
        for code, (label, _) in MODES.items():
            self.mode.addItem(label, code)
        self.snap_angle = QCheckBox(_vi("Bắt góc"))
        self.snap_angle.setChecked(True)
        self.band = spin(0.5, 15, 4, "°", 1)
        self.band.setToolTip(_vi("Bắt trong ngưỡng này. Nhả khi vượt gấp đôi ngưỡng."))
        self.snap_points = QCheckBox(_vi("Bắt đỉnh"))
        self.snap_points.setChecked(True)
        self.grid = QCheckBox(_vi("Bám lưới"))
        self.pitch = spin(0.001, 1000, 0.5, " mm", 3)
        self.pitch.setSingleStep(0.1)
        line(
            left,
            self.mode,
            self.snap_angle,
            self.band,
            self.snap_points,
            self.grid,
            self.pitch,
        )
        self.readout = QLabel()
        self.readout.setStyleSheet(
            "padding: 5px; background:#14324b; color:white; border-radius:4px;"
        )
        self.finish = button("Khép khe", self.close_polygon)
        self.finish.setEnabled(False)
        line(
            left, self.readout, self.finish, button("Hủy chọn / Esc", self.cancel_tool)
        )
        self.reference = _VN_QComboBox()
        self.reference.addItems(["Góc theo trục +X", "Góc rẽ từ cạnh trước"])
        self.angle = spin(-180, 180, 0, "°", 4)
        line(right, self.reference)
        line(right, self.angle, button("Đặt góc", self.set_angle))
        self.angle.setToolTip(
            _vi("Giữ chiều dài cạnh và cố định đỉnh đỏ. Góc dương ngược chiều kim đồng hồ.")
        )
        self.mode.currentIndexChanged.connect(self.change_tool)
        self.grid.toggled.connect(self.refresh_grid)
        self.pitch.valueChanged.connect(self.refresh_grid)
        self.reference.currentIndexChanged.connect(self.show_angle)

    def show_angle(self, *_):
        if not self.xy:
            return
        a, b = self.xy[self.k], self.xy[(self.k + 1) % len(self.xy)]
        self.angle.setValue(signed(bearing(a, b) - self.base_angle()))
        self.readout.setText(
            _vi(f"Cạnh {self.k+1}   •   {self.angle.value():g}°   •   {math.dist(a,b):.4f} mm   •   Chọn {len(self.selected)} đỉnh")
        )

    def base_angle(self):
        return (
            bearing(self.xy[self.k - 1], self.xy[self.k])
            if self.reference.currentIndex()
            else 0.0
        )

    def set_angle(self):
        self.cad_action("angle", x=self.base_angle() + self.angle.value())

    def change_tool(self, *_):
        self.cancel_tool()
        self.finish.setEnabled(self.mode.currentData() == "polygon")

    def clear_transient(self):
        self.sketch = []
        self.drag = None
        self.latch.lock = None
        self.selected.clear()

    def cancel_tool(self):
        self.clear_transient()
        self.paint_scene()

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Escape:
            self.cancel_tool()
            return
        super().keyPressEvent(e)

    def refresh_grid(self, *_):
        if not hasattr(self, "gridlines"):
            return
        segments = []
        if self.grid.isChecked():
            x, y = self.ax.get_xlim(), self.ax.get_ylim()
            step = self.pitch.value()
            # Thin the displayed grid at low zoom without changing the snap interval.
            stride = step * max(
                1, math.ceil(max(x[1] - x[0], y[1] - y[0]) / step / 105)
            )
            for v in np.arange(math.ceil(x[0] / stride) * stride, x[1], stride):
                segments.append([(v, y[0]), (v, y[1])])
            for v in np.arange(math.ceil(y[0] / stride) * stride, y[1], stride):
                segments.append([(x[0], v), (x[1], v)])
        self.gridlines.set_segments(segments)
        self.canvas.draw_idle()

    def decorate(self):
        self.gridlines = LineCollection(
            [], colors="#315f76", linewidths=0.5, alpha=0.32, zorder=2
        )
        self.ax.add_collection(self.gridlines, autolim=False)
        self.ax.callbacks.connect("xlim_changed", self.refresh_grid)
        self.ax.callbacks.connect("ylim_changed", self.refresh_grid)
        self.refresh_grid()
        if not self.xy:
            self.readout.setText(_vi(self.active_face.upper() + " • 0 vùng"))
            self.status.setText(
                _vi("Mặt trống • Vẽ Rectangle, Circle, Line, Polygon hoặc dán hình. Ctrl+Z để hoàn tác.")
            )
        else:
            self.show_angle()
            self.status.setText(_vi(MODES[self.mode.currentData()][1]))
            a, b = self.xy[self.k], self.xy[(self.k + 1) % len(self.xy)]
            self.handle = [(x + y) / 2 for x, y in zip(a, b)]
            self.ax.plot(
                *self.handle, "D", color="#ed7a13", mec="white", ms=8, zorder=6
            )
            if self.selected:
                coords = [
                    self.editor.data[i]["rings"][j][k] for i, j, k in self.selected
                ]
                self.ax.plot(
                    *zip(*coords), "o", ms=9, mfc="none", mec="#7c3aed", mew=2, zorder=7
                )
        self.guide.set_zorder(8)
        self.guide.set_marker("o")
        self.guide.set_markersize(4)
        self.guide.set_linewidth(2)
        self.marker.set_zorder(9)
        self.badge = self.ax.annotate(
            _vi(""),
            (0, 0),
            xytext=(12, 12),
            textcoords="offset points",
            color="white",
            fontsize=10,
            fontweight="bold",
            zorder=12,
            bbox=dict(boxstyle="round,pad=.36", fc="#006b50", ec="white"),
        )
        self.badge.set_visible(False)

    def cad_action(self, op, **kwargs):
        if not self.xy:
            return
        i, j = self.key
        try:
            self.editor.cad(self.key, self.k, op, **kwargs)
        except ValueError as exc:
            self.cancel_tool()
            self.status.setText(_vi("Không thể sửa • " + str(exc)))
            return False
        self.clear_transient()
        if op == "copy" and j == 0:
            i = len(self.editor.data) - 1
        if op in ("box", "circle", "polygon") or (op == "copy" and j):
            j = len(self.editor.data[i]["rings"]) - 1
            self.k = 0
        self.populate((i, j))
        return True

    def copy_region(self):
        self.cad_action("copy", x=self.dx.value(), y=self.dy.value())

    def translate_choice(self):
        if self.selected:
            self.cad_action(
                "group", selected=self.selected, x=self.dx.value(), y=self.dy.value()
            )
        else:
            self.run("offset", self.dx.value(), self.dy.value())

    def close_polygon(self):
        if len(self.sketch) < 3:
            self.status.setText(_vi("Cần ít nhất 3 đỉnh."))
        else:
            self.cad_action("polygon", points=self.sketch)

    def nearest(self, e, exclude=()):
        if not self.points:
            return None
        pts = self.ax.transData.transform([(x, y) for _, _, _, x, y in self.points])
        d = np.linalg.norm(pts - [e.x, e.y], axis=1)
        for n in np.where(d < 10)[0][np.argsort(d[d < 10])]:
            i, j, k, x, y = self.points[n]
            if (i, j, k) not in exclude:
                return (i, j, k), [x, y]
        return None

    def snap(self, e, exclude=()):
        pt = [float(e.xdata), float(e.ydata)]
        if "alt" in (e.key or ""):
            return pt
        if self.snap_points.isChecked():
            hit = self.nearest(e, exclude)
            if hit:
                return hit[1]
        return grid_point(pt, self.pitch.value()) if self.grid.isChecked() else pt

    def constrain(self, start, pt, base, e, length=None):
        radius = math.dist(start, pt) if length is None else length
        if radius < 1e-9:
            return pt
        raw = bearing(start, pt) - base
        deg = self.latch.update(
            raw,
            self.band.value(),
            self.snap_angle.isChecked() and "alt" not in (e.key or ""),
        )
        locked = self.latch.lock is not None
        self.guide.set_color("#009658" if locked else "#ca3429")
        self.badge.xy = (e.xdata, e.ydata)
        self.badge.set_position(
            (
                -88 if e.x > self.ax.bbox.x1 - 105 else 12,
                -24 if e.y > self.ax.bbox.y1 - 38 else 12,
            )
        )
        self.badge.set_text(_vi(f"BẮT {deg:+g}°"))
        self.badge.set_visible(locked)
        self.readout.setText(
            _vi(f"{'ĐÃ BẮT' if locked else 'Góc'}  {deg:+.3f}°    •    {radius:.5f} mm")
        )
        return (
            endpoint(start, radius, base + deg) if locked or length is not None else pt
        )

    def sketch_point(self, e):
        pt = self.snap(e)
        if self.sketch and self.mode.currentData() == "polygon":
            prev = self.sketch[-1]
            if (
                len(self.sketch) >= 3
                and math.dist(self.ax.transData.transform(self.sketch[0]), [e.x, e.y])
                < 10
            ):
                return self.sketch[0]
            base = (
                bearing(self.sketch[-2], prev)
                if self.reference.currentIndex() and len(self.sketch) > 1
                else 0
            )
            pt = self.constrain(prev, pt, base, e)
        return pt

    def preview_sketch(self, pt):
        mode = self.mode.currentData()
        a = self.sketch[0]
        if (mode == "circle" and math.dist(pt, a) > 1e-8) or (
            mode == "box" and min(abs(pt[0] - a[0]), abs(pt[1] - a[1])) > 1e-8
        ):
            path = slot(mode, [a, pt])
            path.append(path[0])
        else:
            path = self.sketch + [pt]
        self.guide.set_data(*zip(*path))
        if mode != "polygon":
            self.readout.setText(
                _vi(f"D {math.dist(a,pt):.4f} mm • ΔX {pt[0]-a[0]:.4f} • ΔY {pt[1]-a[1]:.4f} • {bearing(a,pt):+.2f}°")
            )
        self.canvas.draw_idle()

    def press(self, e):
        if self.toolbar.mode or e.button != 1 or e.inaxes != self.ax:
            return
        mode = self.mode.currentData()
        if mode in ("polygon", "circle", "box", "measure"):
            pt = self.sketch_point(e)
            self.latch.lock = None
            if mode == "polygon" and len(self.sketch) >= 3 and pt == self.sketch[0]:
                self.close_polygon()
            elif not self.sketch or mode == "polygon":
                self.sketch.append(pt)
                self.preview_sketch(pt)
            elif mode == "measure":
                self.preview_sketch(pt)
                self.sketch = []
            else:
                self.cad_action(mode, points=self.sketch + [pt])
            return
        hit = self.nearest(e)
        if mode == "vertex":
            if hit and "shift" in (e.key or ""):
                self.selected.symmetric_difference_update({hit[0]})
                self.paint_scene()
                return
            grip_distance = math.dist(
                self.ax.transData.transform(self.handle), [e.x, e.y]
            )
            if (
                hit
                and math.dist(self.ax.transData.transform(hit[1]), [e.x, e.y])
                <= grip_distance
            ):
                (i, j, k), pt = hit
                if hit[0] in self.selected:
                    mode = "group"
                else:
                    self.selected.clear()
                    self.k = k
                    self.populate((i, j))
                origin = pt
            elif grip_distance <= 11:
                mode = "rotate"
                origin = self.handle
            else:
                return
        else:
            origin = [float(e.xdata), float(e.ydata)]
        self.latch.lock = None
        self.drag = (e.x, e.y, mode, origin)

    def drag_value(self, e):
        _, _, mode, origin = self.drag
        k = self.k
        xy = self.xy
        a, b = xy[k], xy[(k + 1) % len(xy)]
        if mode == "rotate":
            pt = self.constrain(
                a, [e.xdata, e.ydata], self.base_angle(), e, math.dist(a, b)
            )
            self.guide.set_data(*zip(xy[k - 1], a, pt, xy[(k + 2) % len(xy)]))
            deg = (
                self.latch.lock
                if self.latch.lock is not None
                else signed(bearing(a, pt) - self.base_angle())
            )
            self.angle.setValue(deg)
            return "angle", dict(x=bearing(a, pt))
        exclude = self.selected if mode == "group" else {(*self.key, k)}
        if mode == "edge":
            exclude = {(*self.key, k), (*self.key, (k + 1) % len(xy))}
        pt = self.snap(e, exclude)
        if mode == "vertex":
            if (
                not self.axis.isChecked()
                or min(abs(a[d] - xy[k - 1][d]) for d in (0, 1)) > 1e-8
            ):
                base = (
                    bearing(xy[k - 2], xy[k - 1])
                    if self.reference.currentIndex()
                    else 0
                )
                pt = self.constrain(xy[k - 1], pt, base, e)
            else:
                self.readout.setText(_vi(f"X {pt[0]:.5f} mm • Y {pt[1]:.5f} mm"))
            self.marker.set_data([pt[0]], [pt[1]])
            preview = [list(p) for p in xy]
            move_corner(preview, k, *pt, self.axis.isChecked())
            self.guide.set_data(
                *zip(*(preview[(k + d) % len(xy)] for d in range(-2, 3)))
            )
            return "vertex", dict(x=pt[0], y=pt[1])
        pt = self.constrain(origin, pt, 0, e)
        x, y = pt[0] - origin[0], pt[1] - origin[1]
        if mode == "group":
            coords = [
                self.editor.data[i]["rings"][j][v] for i, j, v in sorted(self.selected)
            ]
            self.guide.set_data(*zip(*[(u + x, v + y) for u, v in coords]))
            return "group", dict(selected=self.selected, x=x, y=y)
        self.guide.set_data(
            *zip(
                xy[k - 1],
                (a[0] + x, a[1] + y),
                (b[0] + x, b[1] + y),
                xy[(k + 2) % len(xy)],
            )
        )
        return "edge", dict(x=x, y=y)

    def move(self, e):
        if e.inaxes != self.ax or self.toolbar.mode:
            return
        if self.sketch and not e.button:
            self.preview_sketch(self.sketch_point(e))
        if self.drag:
            self.drag_value(e)
            self.canvas.draw_idle()

    def release(self, e):
        if not self.drag or e.button != 1:
            return
        x, y, _, _ = self.drag
        if e.inaxes == self.ax and math.hypot(e.x - x, e.y - y) >= 3:
            op, kwargs = self.drag_value(e)
            self.drag = None
            if op == "vertex":
                self.run(op, **kwargs)
            else:
                self.cad_action(op, **kwargs)
        else:
            self.cancel_tool()
