"""Sketch, layer tree, solid drag and contour tools for EditDialog."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

import math
from copy import deepcopy
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QTabWidget,
    QTreeWidget,
    QTreeWidgetItem,
    QCheckBox,
    QScrollArea,
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QFormLayout,
    QSpinBox,
)
from shapely import Point, Polygon, LineString
from shapely.affinity import translate
from shapely.errors import GEOSException
from .cad_controls import MODES, line, button, spin
from . import sketch_geometry as geo

TOOLS = {
    "solid": (
        "Kéo cả hình",
        "Kéo bên trong vùng đồng. Thả để gộp nếu chạm vùng khác trên cùng mặt.",
    ),
    "rect": (
        "Đồng • Rectangle",
        "Nhấp hai góc đối diện. Phép Boolean áp dụng cho vùng A đang chọn.",
    ),
    "disk": ("Đồng • Circle", "Nhấp tâm và một điểm trên đường tròn."),
    "poly": (
        "Đồng • Polygon",
        "Nhấp các đỉnh rồi bấm Khép hình hoặc nhấp lại đỉnh đầu.",
    ),
    "trace": (
        "Đồng • Line",
        "Đặt bề rộng đường dẫn trong Sketch, sau đó nhấp hai đầu.",
    ),
    "trim": (
        "Trim",
        "Chọn đỉnh đầu trước. Nhấp hai điểm đặt đường chuẩn cắt cạnh xanh.",
    ),
    "extend": (
        "Extend",
        "Nhấp hai điểm đặt đường chuẩn cắt phần kéo dài của cạnh xanh.",
    ),
}
MODES.update(TOOLS)


def lines(g):
    pts = []
    for p in geo.polygons(g):
        for ring in [p.exterior, *p.interiors]:
            pts.extend(ring.coords)
            pts.append((np.nan, np.nan))
    return list(zip(*pts))


class SketchControls:
    def setup_sketch(self, left, row, scroll):
        self.tabs = QTabWidget()
        self.tabs.setFixedWidth(376)
        row.addWidget(self.tabs)
        self.tabs.addTab(scroll, _vi("Đỉnh và cạnh"))
        sc = QScrollArea()
        sc.setWidgetResizable(True)
        panel = QWidget()
        sc.setWidget(panel)
        self.tabs.addTab(sc, _vi("Sketch / Boolean"))
        layout = QVBoxLayout(panel)
        self.auto = QCheckBox(_vi("Tự gộp khi chạm"))
        self.auto.toggled.connect(lambda on: setattr(self.editor, "merge_drag", on))
        self.auto.setChecked(True)
        self.magnet = QCheckBox(_vi("Hút cạnh"))
        self.magnet.setToolTip(
            _vi("Khi kéo cả hình, dịch sát nếu cách nhau dưới 6 pixel. Alt để bỏ qua.")
        )
        self.features = QCheckBox(_vi("Trung điểm / tâm / giao"))
        self.features.setChecked(True)
        line(
            left,
            button("Kéo cả hình", lambda: self.tool("solid")),
            self.auto,
            self.magnet,
            self.features,
        )
        layout.addWidget(QLabel(_vi("Chọn vùng A trong Navigation Tree")))
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setMinimumHeight(90)
        self.tree.setExpandsOnDoubleClick(False)
        self.tree.itemClicked.connect(self.pick_node)

        self.operation = _VN_QComboBox()
        for label, op in [
            ("Thêm đồng", "add"),
            ("Union • A ∪ B", "union"),
            ("Subtract • A − B", "subtract"),
            ("Intersect • A ∩ B", "intersect"),
            ("Thay vùng A bằng B", "replace"),
        ]:
            self.operation.addItem(label, op)
        self.trace_width = spin(0.001, 1e5, 1, " mm", 4)
        form = QFormLayout()
        form.addRow(_vi("Phép với hình B"), self.operation)
        form.addRow(_vi("Rộng Line"), self.trace_width)
        layout.addLayout(form)
        line(
            layout,
            *[
                button(t, lambda code=code: self.tool(code))
                for code, t in [
                    ("rect", "Rectangle"),
                    ("disk", "Circle"),
                    ("poly", "Polygon"),
                    ("trace", "Line"),
                ]
            ],
        )
        self.other = _VN_QComboBox()
        line(
            layout, QLabel(_vi("B có sẵn")), self.other, button("Dùng B", self.use_existing)
        )
        self.other.setToolTip(
            _vi("Dịch B theo ΔX, ΔY bên dưới trước phép tính. B được tiêu thụ khi phép tính thành công.")
        )
        self.distance = spin(-1e5, 1e5, 0.5, " mm", 4)
        line(layout, QLabel(_vi("R / vát / offset")), self.distance)
        line(
            layout,
            button("Fillet", lambda: self.corner(True)),
            button("Chamfer", lambda: self.corner(False)),
            button("Offset", self.offset),
        )
        line(
            layout,
            button("Trim", lambda: self.tool("trim")),
            button("Extend", lambda: self.tool("extend")),
            button("Xóa vùng / khe", self.delete_shapes),
        )
        self.n = QSpinBox()
        self.n.setRange(2, 100)
        self.n.setValue(4)
        self.step_angle = spin(-360, 360, 90, "°", 3)
        self.sx = spin(-1e6, 1e6, 0, " mm", 4)
        self.sy = spin(-1e6, 1e6, 0, " mm", 4)
        line(layout, QLabel(_vi("Số lượng")), self.n, QLabel(_vi("Bước góc")), self.step_angle)
        layout.addWidget(QLabel(_vi("ΔX, ΔY • với mảng tròn là tâm X, Y")))
        line(layout, self.sx, self.sy)
        line(
            layout,
            button("Dịch A", self.shift_numeric),
            button("Mảng thẳng", lambda: self.repeat(False)),
            button("Mảng tròn", lambda: self.repeat(True)),
        )
        self.moving = None
        self.landmarks = []

    def tool(self, name):
        self.mode.setCurrentIndex(self.mode.findData(name))
        self.tabs.setCurrentIndex(1)

    def change_tool(self, *_):
        super().change_tool()
        name = self.mode.currentData()
        if name in TOOLS:
            self.tabs.setCurrentIndex(1)
        self.finish.setText(_vi("Khép hình" if name == "poly" else "Khép khe"))
        self.finish.setEnabled(name in ("poly", "polygon"))

    def clear_transient(self):
        self.moving = None
        super().clear_transient()

    def pick_node(self, item, *_):
        face = item.data(0, Qt.UserRole + 1)
        if face:
            self.switch_layer(face)
            return
        key = item.data(0, Qt.UserRole)
        if key is not None:
            self.clear_transient()
            self.k = 0
            self.populate(
                tuple(key),
                self.editor.data[key[0]]["layer"] != self.active_face,
            )

    def decorate(self):
        super().decorate()
        self.tree.clear()
        self.other.clear()
        self.groups = geo.components(self.editor.data)
        self.landmarks = []
        self.outlines = []
        heads = {}
        side = self.active_face
        for group in self.groups:
            layer = self.editor.data[group[0]]["layer"]
            if layer not in heads:
                heads[layer] = QTreeWidgetItem(self.tree, [_vi(layer.upper())])
            root = heads[layer]
            if len(group) > 1:
                root = QTreeWidgetItem(root, [f"Nhóm chạm điểm • {len(group)} vùng"])
                root.setData(0, Qt.UserRole, [group[0], 0])
            for i in group:
                q = self.editor.data[i]
                geom = geo.shape(q)
                node = QTreeWidgetItem(root, [f"Vùng {i+1}    {geom.area:.3f} mm²"])
                if i != self.key[0] and layer == side:
                    self.other.addItem(f"Vùng {i+1}", i)
                for j, ring in enumerate(q["rings"]):
                    child = (
                        node
                        if not j
                        else QTreeWidgetItem(node, [f"Khe {j}   •   {len(ring)} đỉnh"])
                    )
                    child.setData(0, Qt.UserRole, [i, j])
                    if self.key == (i, j):
                        self.tree.setCurrentItem(child)
                    if layer != side:
                        continue
                    path = np.array(ring)
                    self.outlines.append(LineString(ring + [ring[0]]))
                    self.landmarks.extend(
                        ((p[0], p[1]), "Trung điểm")
                        for p in (path + np.roll(path, 1, axis=0)) / 2
                    )
                    if len(ring) >= 12:
                        center = (path.min(0) + path.max(0)) / 2
                        radii = np.linalg.norm(path - center, axis=1)
                        if np.ptp(radii) < 0.005 * radii.mean():
                            self.landmarks.append((tuple(center), "Tâm"))
        for face in self.editable_faces:
            if face not in heads:
                node = QTreeWidgetItem(self.tree, [_vi(face.upper()) + " • Trống"])
                node.setData(0, Qt.UserRole + 1, face)
                if face == side:
                    self.tree.setCurrentItem(node)
        self.tree.expandAll()
        if self.tree.currentItem():
            self.tree.scrollToItem(self.tree.currentItem())
        (self.target,) = self.ax.plot(
            [], [], "s", ms=7, mfc="white", mec="#8f2db5", mew=2, zorder=10
        )
        self.canvas.draw_idle()

    def snap(self, e, exclude=()):
        self.target.set_data([], [])
        if (
            "alt" in (e.key or "")
            or not self.features.isChecked()
            or self.mode.currentData() not in TOOLS
            and self.mode.currentData() not in ("box", "circle", "polygon", "measure")
        ):
            return super().snap(e, exclude)
        raw = np.array([e.xdata, e.ydata])
        candidates = list(self.landmarks)
        if self.sketch and self.mode.currentData() in (
            "poly",
            "trace",
            "polygon",
            "trim",
            "extend",
            "measure",
        ):
            a = np.array(self.sketch[-1])
            length = np.linalg.norm(raw - a)
            if length > 1e-8:
                ray = LineString(
                    [
                        a,
                        raw
                        + (raw - a)
                        / length
                        * 10
                        * self.ax.viewLim.width
                        / self.ax.bbox.width,
                    ]
                )
                for boundary in self.outlines:
                    cut = boundary.intersection(ray)
                    for pt in getattr(cut, "geoms", [cut]):
                        if (
                            pt.geom_type == "Point"
                            and not pt.is_empty
                            and math.dist(a, pt.coords[0]) > 1e-8
                        ):
                            candidates.append(((pt.x, pt.y), "Giao điểm"))
        if self.snap_points.isChecked():
            hit = self.nearest(e, exclude)
            if hit:
                candidates.append((hit[1], "Đỉnh"))
        if candidates:
            dist = np.linalg.norm(
                self.ax.transData.transform([p for p, _ in candidates]) - [e.x, e.y],
                axis=1,
            )
            idx = int(dist.argmin())
            if dist[idx] < 8:
                p, label = candidates[idx]
                self.target.set_data([p[0]], [p[1]])
                self.status.setText(_vi(f"{label} • X {p[0]:.4f}   Y {p[1]:.4f} mm"))
                return [float(v) for v in p]
        return super().snap(e, exclude)

    def transaction(self, func, *args):
        try:
            if self.key[0] is None:
                if func is not geo.boolean or args[2] != "add":
                    raise ValueError("Vẽ một vùng trước khi chỉnh sửa.")
                index = len(self.editor.data)
                new = self.editor.data + geo.records(args[1], self.active_face)
            else:
                new, index = func(self.editor.data, *args)
            before = len(self.editor.data)
            self.editor.accept_geometry(new)
        except (ValueError, GEOSException) as exc:
            self.cancel_tool()
            self.status.setText(_vi("Không thể áp dụng • " + str(exc)))
            return False
        self.clear_transient()
        self.k = 0
        self.populate((index, 0))
        if len(new) < before:
            self.status.setText(
                _vi(f"Đã cập nhật • {before} → {len(new)} vùng. Ctrl+Z để hoàn tác.")
            )
        elif any(index in g and len(g) > 1 for g in self.groups):
            self.status.setText(
                _vi("Chạm điểm • Kéo chung một nhóm. Hai đường bao vẫn riêng khi xuất.")
            )
        return True

    def use_existing(self):
        idx = self.other.currentData()
        op = self.operation.currentData()
        if idx is None or op == "add":
            self.status.setText(
                _vi("Chọn vùng B và phép Union, Subtract, Intersect hoặc Thay vùng.")
            )
            return
        g = translate(
            geo.shape(self.editor.data[idx]), self.sx.value(), self.sy.value()
        )
        self.transaction(geo.boolean, self.key[0], g, op, self.auto.isChecked(), idx)

    def repeat(self, circular):
        self.transaction(
            geo.array,
            self.key[0],
            self.n.value(),
            self.sx.value(),
            self.sy.value(),
            self.step_angle.value() if circular else None,
            self.auto.isChecked(),
        )

    def corner(self, fillet):
        self.transaction(geo.corner, self.key, self.k, self.distance.value(), fillet)

    def offset(self):
        self.transaction(
            geo.offset, self.key, self.distance.value(), self.auto.isChecked()
        )

    def members(self, i):
        return next(g for g in self.groups if i in g) if self.auto.isChecked() else [i]

    def shift_numeric(self):
        if self.key[0] is None:
            return
        self.transaction(
            geo.shift,
            self.members(self.key[0]),
            self.sx.value(),
            self.sy.value(),
            self.auto.isChecked(),
        )

    def close_polygon(self):
        if self.mode.currentData() != "poly":
            return super().close_polygon()
        if len(self.sketch) < 3:
            self.status.setText(_vi("Cần ít nhất 3 điểm."))
        else:
            self.finish_shape(self.sketch)

    def finish_shape(self, pts):
        mode = self.mode.currentData()
        if mode in ("trim", "extend"):
            self.transaction(geo.limit_edge, self.key, self.k, pts, mode == "extend")
            return
        try:
            tool = geo.primitive(mode, pts, self.trace_width.value())
        except (ValueError, GEOSException) as exc:
            self.cancel_tool()
            self.status.setText(_vi(str(exc)))
            return
        self.transaction(
            geo.boolean,
            self.key[0],
            tool,
            self.operation.currentData(),
            self.auto.isChecked(),
        )

    def sketch_pt(self, e):
        pt = self.snap(e)
        if self.sketch and self.mode.currentData() in ("poly", "trace"):
            if (
                len(self.sketch) > 2
                and math.dist(self.ax.transData.transform(self.sketch[0]), [e.x, e.y])
                < 9
            ):
                return self.sketch[0]
            if not len(self.target.get_xdata()):
                pt = self.constrain(self.sketch[-1], pt, 0, e)
        return pt

    def press(self, e):
        if self.toolbar.mode or e.button != 1 or e.inaxes != self.ax:
            return
        mode = self.mode.currentData()
        if mode in ("solid", "vertex"):
            if mode == "vertex" and (
                self.nearest(e)
                or math.dist(self.ax.transData.transform(self.handle), [e.x, e.y]) < 12
            ):
                return super().press(e)
            side = self.active_face
            hit = next(
                (
                    i
                    for i, q in enumerate(self.editor.data)
                    if q["layer"] == side
                    and geo.shape(q).covers(Point(e.xdata, e.ydata))
                ),
                None,
            )
            if hit is not None:
                self.clear_transient()
                self.k = 0
                self.populate((hit, 0))
                self.moving = (
                    self.members(hit),
                    float(e.xdata),
                    float(e.ydata),
                    e.x,
                    e.y,
                )
            return
        if mode not in TOOLS:
            return super().press(e)
        pt = self.sketch_pt(e)
        self.latch.lock = None
        if not self.sketch or mode == "poly":
            if len(self.sketch) > 2 and pt == self.sketch[0]:
                self.close_polygon()
            else:
                self.sketch.append(pt)
                self.guide.set_data(*zip(*self.sketch))
                self.canvas.draw_idle()
        else:
            self.finish_shape(self.sketch + [pt])

    def displacement(self, e):
        indices, x, y, _, _ = self.moving
        dx, dy = round(float(e.xdata) - x, 11), round(float(e.ydata) - y, 11)
        if "alt" not in (e.key or "") and self.grid.isChecked():
            step = self.pitch.value()
            dx, dy = round(dx / step) * step, round(dy / step) * step
        tol = (
            6 * self.ax.viewLim.width / self.ax.bbox.width
            if self.magnet.isChecked() and "alt" not in (e.key or "")
            else 0.0
        )
        return indices, dx, dy, tol

    def move(self, e):
        if e.inaxes != self.ax or self.toolbar.mode:
            return
        if self.moving:
            indices, dx, dy, tol = self.displacement(e)
            moved, hits = geo.drag_preview(self.editor.data, indices, dx, dy, tol)
            join = self.auto.isChecked() and hits
            self.guide.set_data(*lines(moved))
            self.guide.set_color("#008654" if join else "#bd4720")
            self.readout.setText(
                _vi(f"ΔX {dx:.3f}   ΔY {dy:.3f} mm"
                + (f" • Chạm {hits} vùng" if hits else ""))
            )
            self.badge.set_visible(bool(join))
            self.badge.xy = (e.xdata, e.ydata)
            self.badge.set_text(_vi("THẢ ĐỂ GỘP"))
            self.canvas.draw_idle()
            return
        mode = self.mode.currentData()
        if mode not in TOOLS:
            return super().move(e)
        if mode == "solid":
            return
        pt = self.sketch_pt(e)
        if self.sketch:
            pts = self.sketch + [pt]
            if mode in ("poly", "trim", "extend"):
                self.guide.set_data(*zip(*pts))
            else:
                try:
                    self.guide.set_data(
                        *lines(geo.primitive(mode, pts, self.trace_width.value()))
                    )
                except ValueError:
                    self.guide.set_data(*zip(*pts))
        self.canvas.draw_idle()

    def release(self, e):
        if self.moving and e.button == 1:
            _, _, _, x, y = self.moving
            if e.inaxes == self.ax and math.hypot(e.x - x, e.y - y) >= 3:
                indices, dx, dy, tol = self.displacement(e)
                self.transaction(geo.shift, indices, dx, dy, self.auto.isChecked(), tol)
            else:
                self.moving = None
            return
        super().release(e)
