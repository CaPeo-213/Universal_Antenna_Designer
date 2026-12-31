"""Ribbon workspace for the planar editor. Shares its history and validated data."""
from core.vi import vi as _vi

import math
from copy import deepcopy
from PySide6.QtCore import Qt, QSize, QEvent
from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QStackedWidget,
    QTabBar,
    QCheckBox,
    QAbstractSpinBox,
    QLineEdit,
    QMessageBox,
    QSizePolicy,
    QFormLayout,
    QFrame,
)
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from shapely import box, union_all
from shapely.affinity import translate
from gui.qt_canvas import PreviewCanvas
from .cad_controls import MODES, spin, line, button
from .cad_geometry import endpoint, bearing
from .sketch_view import lines
from . import sketch_geometry as geo
from .workspace_ribbon import build, icon
from .pdf_port import extents

MODES["window"] = (
    "Quét chọn",
    "Kéo sang phải để chọn hình nằm trọn trong khung, sang trái để chọn cả hình giao khung.",
)
MODES["paste"] = (
    "Đặt bản sao",
    "Nhấp để đặt tâm bản sao trên mặt hiện tại. Esc để dừng.",
)

STYLE = """
QDialog#studio {background:#e5ebf1;color:#172e46;}
#studio QWidget {font-size:12px;color:#1b354d;}
#studio QTabWidget::pane {border:1px solid #aabaca;background:#fbfcfd;}
#studio QTabBar::tab {background:#dbe6ef;padding:5px 12px;border:1px solid #c1cfdb;}
#studio QTabBar::tab:selected {background:white;color:#005a94;border-top:2px solid #0681ba;font-weight:bold;}
#studio QTabBar::tab:hover,#studio QPushButton:hover,#studio QToolButton:hover {background:#d5edff;color:#00466f;}
#studio QToolButton {border:1px solid transparent;border-radius:2px;padding:3px;}
#studio QToolButton:hover {border-color:#75add6;}
#studio QPushButton {border:1px solid #abbfce;padding:4px;background:#fafcfe;border-radius:2px;}
#studio QPushButton:disabled {color:#96a4b2;background:#edf1f5;}
#studio QPushButton#primary:enabled {background:#04649a;color:white;border-color:#045582;font-weight:bold;}
#studio QTreeWidget {background:white;border:1px solid #b5c5d5;alternate-background-color:#f5f8fa;}
#studio QTreeWidget::item {height:25px;}
#studio QTreeWidget::item:selected {background:#c8e8fd;color:#004978;}
#studio QLabel#title {background:#17486f;color:white;padding:6px;font-weight:bold;}
#studio QLabel#group {color:#4c667d;font-size:11px;}
#studio QLabel#hint {background:#e0f1fa;color:#144c70;padding:5px;}
#studio QScrollArea {border:0;background:#f6f9fc;}
#studio QFrame[frameShape="5"] {color:#b7c9d7;}
"""


def title(text):
    q = QLabel(_vi(text))
    q.setObjectName("title")
    return q


class Workspace:
    def setup_workspace(self, root, row, left):
        self.setObjectName("studio")
        self.setStyleSheet(STYLE)
        self.setWindowIcon(icon("3D"))
        self.setWindowFlag(Qt.WindowMaximizeButtonHint, True)
        self.multi = set()
        self.window_start = None
        self.clip = None
        self.ribbon = build(self)
        root.insertWidget(0, self.ribbon)
        self.sidebar = QWidget()
        self.sidebar.setFixedWidth(210)
        side = QVBoxLayout(self.sidebar)
        side.setContentsMargins(0, 0, 0, 0)
        side.setSpacing(3)
        row.insertWidget(0, self.sidebar)
        side.addWidget(title("Navigation Tree"))
        self.tree.setAlternatingRowColors(True)
        self.tree.installEventFilter(self)
        self.tree.setIndentation(15)
        side.addWidget(self.tree, 1)
        side.addWidget(title("Layers   /   3D"))
        self.layers = {}
        p = self.editor.p
        for role, text in [
            ("Pattern", p["layer"].upper() + "   ·   " + p["material"]),
            ("Substrate", p["substrate"]),
            ("Ground", "BOTTOM   ·   " + ("Ground" if p["full_ground"] else "DGS")),
        ]:
            if role == "Ground" and not (p["full_ground"] or p.get("back_tiles_px")):
                continue
            check = QCheckBox(_vi(text))
            check.setChecked(True)
            check.toggled.connect(self.visibility)
            self.layers[role] = check
            side.addWidget(check)
        self.faces = QHBoxLayout()
        self.editable_faces = [p["layer"]]
        if p.get("back_tiles_px") and "bottom" not in self.editable_faces:
            self.editable_faces.append("bottom")
        self.active_face = p["layer"]
        for face in self.editable_faces:
            self.faces.addWidget(
                button(face.upper(), lambda f=face: self.switch_layer(f))
            )
        side.addLayout(self.faces)
        self.thickness = {}
        form = QFormLayout()
        for key, text, minv, maxv in [
            ("substrate_height_mm", "h (mm)", 0.001, 500),
            ("copper_thickness_mm", "Cu (mm)", 0.0001, 5),
        ]:
            field = spin(minv, maxv, p[key], "", 6)
            field.setSingleStep(0.001 if minv < 0.001 else 0.1)
            self.thickness[key] = field
            form.addRow(_vi(text), field)
        side.addLayout(form)
        side.addWidget(button("Cập nhật độ dày", self.update_stack))
        self.original_stack = {k: p[k] for k in self.thickness}
        side.addWidget(title("Selection"))
        self.metrics = QLabel()
        self.metrics.setWordWrap(True)
        self.metrics.setMinimumHeight(64)
        side.addWidget(self.metrics)
        self.views = QTabBar()
        self.views.addTab(icon("2D"), _vi("2D Sketch"))
        self.views.addTab(icon("3D"), _vi("3D Model"))
        self.views.setExpanding(False)
        self.viewport = QStackedWidget()
        self.viewport.setMinimumSize(260, 190)
        self.canvas3 = PreviewCanvas(Figure(figsize=(5, 4)))
        self.canvas3.enable_pointer_zoom()
        for c in [self.canvas, self.canvas3]:
            c.installEventFilter(self)
            c.setFocusPolicy(Qt.StrongFocus)
            c.setMinimumSize(100, 100)
            c.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
            self.viewport.addWidget(c)
        self.views.currentChanged.connect(self.set_view)
        left.insertWidget(0, self.views)
        left.insertWidget(1, self.viewport, 1)
        self.toolbar.hide()
        self.tabs.setFixedWidth(355)
        self.tabs.setTabText(0, _vi("Properties"))
        self.tabs.setTabText(1, _vi("Modeling"))
        self.tabs.setTabIcon(0, icon("select"))
        self.tabs.setTabIcon(1, icon("3D"))
        self.status.setObjectName("hint")
        self.apply.setObjectName("primary")
        self.apply.setIcon(icon("apply"))
        self.back.setIcon(icon("undo"))
        self.forward.setIcon(icon("redo"))
        self.readout.setStyleSheet("background:#164567;color:white;padding:4px;")
        self.mode.setMinimumContentsLength(12)
        self.mode.setSizeAdjustPolicy(
            type(self.mode).AdjustToMinimumContentsLengthWithIcon
        )
        self.size_panel = QWidget()
        sizebox = QVBoxLayout(self.size_panel)
        sizebox.setContentsMargins(0, 0, 0, 0)
        self.num_a = spin(-1e5, 1e5, 10, "", 5)
        self.num_b = spin(-1e5, 1e5, 5, "", 5)
        self.la, self.lb = QLabel(_vi("W")), QLabel(_vi("H"))
        self.exact = button("Vẽ theo số", self.exact_draw)
        line(sizebox, self.la, self.num_a, self.lb, self.num_b, self.exact)
        left.insertWidget(2, self.size_panel)
        self.size_panel.hide()
        self.mode.currentIndexChanged.connect(self.mode_changed)
        self.canvas.figure.subplots_adjust(
            left=0.095, right=0.96, top=0.96, bottom=0.12
        )
        self.setWindowTitle(_vi("UAD 1.9.4   |   Professional CAD Workspace    •    mm"))
        root.setContentsMargins(4, 4, 4, 4)
        root.setSpacing(4)
        row.setSpacing(5)
        left.setSpacing(4)

    def toggle_side(self):
        hide = not self.sidebar.isHidden()
        self.sidebar.setHidden(hide)
        self.tabs.setHidden(hide)

    def fullscreen(self):
        if self.isFullScreen():
            self.showMaximized() if self.was_max else self.showNormal()
        else:
            self.was_max = self.isMaximized()
            self.showFullScreen()

    def fit_view(self):
        if self.viewport.currentIndex():
            self.set_view(1)
        else:
            self.paint_scene(True)

    def update_stack(self):
        from .reconstruction import design

        values = {key: w.value() for key, w in self.thickness.items()}
        try:
            design(dict(self.editor.parameters(), **values))
        except ValueError as e:
            self.status.setText(_vi(str(e)))
            return
        self.editor.p.update(values)
        self.apply.setEnabled(bool(self.editor.past) or values != self.original_stack)
        self.set_view(1)
        self.status.setText(_vi("Đã cập nhật độ dày • Nhấn Áp dụng để giữ thay đổi."))

    def switch_layer(self, face):
        self.set_view(0)
        self.clear_transient()
        self.k = 0
        self.show_face(face, True)

    def set_view(self, index):
        from .reconstruction_export import render

        if index:
            try:
                render(self.editor.parameters(), True, self.canvas3.figure)
            except ValueError as e:
                self.status.setText(_vi(str(e)))
                index = 0
        self.viewport.setCurrentIndex(index)
        self.views.blockSignals(True)
        self.views.setCurrentIndex(index)
        self.views.blockSignals(False)
        if index:
            self.visibility()
        self.viewport.currentWidget().setFocus()

    def visibility(self, *_):
        if self.viewport.currentIndex() == 1:
            for artist in self.canvas3.figure.axes[0].collections:
                role = artist.get_gid()
                if role in self.layers:
                    artist.set_visible(self.layers[role].isChecked())
            self.canvas3.draw_idle()

    def activate_tool(self, name):
        self.set_view(0)
        if name != "solid":
            self.multi.clear()
        self.mode.setCurrentIndex(self.mode.findData(name))
        if name in ("vertex", "rotate", "edge"):
            self.tabs.setCurrentIndex(0)
        self.canvas.setFocus()

    def boolean_tool(self, name):
        if self.key[0] is None:
            return
        self.activate_tool("rect")
        self.operation.setCurrentIndex(self.operation.findData(name))
        self.status.setText(_vi("Chọn dạng hình B để vẽ hoặc dùng B có sẵn trong Modeling."))

    def mode_changed(self, *_):
        self.set_view(0)
        t = self.mode.currentData()
        rect = t in ("rect", "box")
        circle = t in ("disk", "circle")
        self.size_panel.setVisible(rect or circle or t == "trace")
        self.la.setText(_vi("R (mm)" if circle else "L (mm)" if t == "trace" else "W (mm)"))
        self.lb.setText(_vi("Góc (°)" if t == "trace" else "H (mm)"))
        self.lb.setVisible(not circle)
        self.num_b.setVisible(not circle)

    def open_size(self):
        if self.mode.currentData() not in ("rect", "box", "disk", "circle", "trace"):
            self.activate_tool("rect")
        self.num_a.setFocus()
        self.num_a.selectAll()
        self.status.setText(
            _vi("Chọn điểm đầu trên bản vẽ, nhập kích thước rồi nhấn Vẽ theo số.")
        )

    def exact_draw(self):
        if not self.sketch:
            self.status.setText(
                _vi("Nhấp điểm đầu hoặc tâm trên bản vẽ trước khi vẽ theo số.")
            )
            return
        a = self.sketch[0]
        v, h = self.num_a.value(), self.num_b.value()
        mode = self.mode.currentData()
        if (
            v == 0
            or (mode in ("trace", "circle", "disk") and v < 0)
            or (mode in ("rect", "box") and not h)
        ):
            self.status.setText(
                _vi("Kiểm tra kích thước. Chiều dài và bán kính phải dương.")
            )
            return
        b = (
            endpoint(a, v, h)
            if mode == "trace"
            else [a[0] + v, a[1] + (h if mode in ("rect", "box") else 0)]
        )
        if mode in ("box", "circle"):
            self.cad_action(mode, points=[a, b])
        else:
            self.finish_shape([a, b])

    def clear_transient(self):
        self.window_start = None
        keep = getattr(self, "keep_multi", False)
        if not keep:
            self.multi.clear()
        super().clear_transient()

    def change_tool(self, *args):
        self.keep_multi = self.mode.currentData() == "solid"
        super().change_tool(*args)
        self.keep_multi = False

    def decorate(self):
        super().decorate()
        self.apply.setEnabled(
            bool(self.editor.past)
            or any(self.editor.p[k] != v for k, v in self.original_stack.items())
        )
        for name in (
            "delete",
            "copy",
            "rotate",
            "move",
            "box",
            "fillet",
            "chamfer",
            "offset",
            "trim",
            "extend",
            "union",
            "subtract",
            "intersect",
            "angle",
            "array",
        ):
            for action in self.actions.get(name, []):
                action.setEnabled(bool(self.xy))
        self.multi.intersection_update(range(len(self.editor.data)))
        self.selection_art = []
        for i in self.multi:
            self.selection_art.append(
                self.ax.plot(
                    *lines(geo.shape(self.editor.data[i])),
                    color="#0057d4",
                    lw=2.5,
                    zorder=5,
                )[0]
            )
        self.marquee = Rectangle(
            (0, 0),
            0,
            0,
            visible=False,
            facecolor="#4ea8fa",
            edgecolor="#0361ac",
            alpha=0.35,
            zorder=10,
        )
        self.ax.add_patch(self.marquee)
        w, h = extents(self.editor.p)
        w += 2 * self.editor.p["padding_mm"]
        h += 2 * self.editor.p["padding_mm"]
        self.ax.add_patch(
            Rectangle(
                (-w / 2, -h / 2),
                w,
                h,
                facecolor="#e5f2ef",
                edgecolor="#32857e",
                lw=1.1,
                zorder=-2,
            )
        )
        self.ax.set_facecolor("#f8fafc")
        self.ax.tick_params(labelsize=8, colors="#47647b")
        for s in self.ax.spines.values():
            s.set_color("#a5b9c9")
        self.dim = self.ax.annotate(
            _vi(""),
            (0, 0),
            xytext=(10, 12),
            textcoords="offset points",
            bbox=dict(boxstyle="round,pad=.35", fc="#123d65", ec="white"),
            color="white",
            fontsize=9,
            zorder=15,
        )
        self.dim.set_visible(False)
        self.info_selection()
        if self.viewport.currentIndex():
            self.set_view(1)

    def info_selection(self):
        if self.key[0] is None:
            self.metrics.setText(_vi(self.active_face.upper() + " • 0 vùng • 0 mm²"))
            return
        ids = self.multi or {self.key[0]}
        geom = union_all([geo.shape(self.editor.data[i]) for i in ids])
        x, y, u, v = geom.bounds
        self.metrics.setText(
            _vi(f" {self.editor.data[self.key[0]]['layer'].upper()}    •    {len(ids)} vùng\n {u-x:.3f} × {v-y:.3f} mm\n {geom.area:.3f} mm²")
        )

    def copy_shapes(self):
        if self.key[0] is None:
            return
        ids = sorted(self.multi or {self.key[0]})
        self.clip = union_all([geo.shape(self.editor.data[i]) for i in ids])
        self.status.setText(
            _vi(f"Đã sao chép {len(ids)} vùng gồm các khe. Ctrl+V rồi nhấp để đặt tâm.")
        )

    def paste_shapes(self):
        if self.clip is None:
            self.status.setText(_vi("Hãy sao chép vùng trước."))
            return
        self.activate_tool("paste")

    def paste_at(self, pt):
        x, y, u, v = self.clip.bounds
        return translate(self.clip, pt[0] - (x + u) / 2, pt[1] - (y + v) / 2)

    def delete_shapes(self):
        if not self.multi:
            return self.delete()
        if (
            QMessageBox.question(
                self,
                _vi("UAD"),
                _vi(f"Xóa {len(self.multi)} vùng đang chọn?"),
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            return
        try:
            self.editor.accept_geometry(
                [p for i, p in enumerate(self.editor.data) if i not in self.multi]
            )
        except ValueError as e:
            self.status.setText(_vi(str(e)))
            return
        self.clear_transient()
        self.show_face(self.active_face, True)

    def eventFilter(self, obj, event):
        # Matplotlib and tree views consume letter keys before QDialog.
        if event.type() == QEvent.KeyPress and (
            event.key() in (Qt.Key_Delete, Qt.Key_F11, Qt.Key_Escape)
            or (
                not event.modifiers()
                and event.key() in (Qt.Key_M, Qt.Key_R, Qt.Key_C, Qt.Key_L, Qt.Key_B)
            )
            or event.matches(QKeySequence.Copy)
            or event.matches(QKeySequence.Paste)
        ):
            self.dispatch_key(event)
            return True
        return super().eventFilter(obj, event)

    def keyPressEvent(self, e):
        if isinstance(
            QApplication.focusWidget(), (QLineEdit, QAbstractSpinBox)
        ) and e.key() not in (Qt.Key_F11, Qt.Key_Escape):
            return super().keyPressEvent(e)
        self.dispatch_key(e)

    def dispatch_key(self, e):
        tools = {
            Qt.Key_M: "solid",
            Qt.Key_R: "rotate",
            Qt.Key_L: "trace",
            Qt.Key_C: "disk",
            Qt.Key_B: "window",
        }
        if e.matches(QKeySequence.Copy):
            self.copy_shapes()
        elif e.matches(QKeySequence.Paste):
            self.paste_shapes()
        elif e.key() == Qt.Key_F11:
            self.fullscreen()
        elif e.key() == Qt.Key_Delete:
            self.delete_shapes()
        elif e.key() == Qt.Key_Escape:
            self.cancel_tool()
            if self.mode.currentData() in ("window", "paste"):
                self.activate_tool("vertex")
        elif e.key() in tools and not e.modifiers():
            self.activate_tool(tools[e.key()])
        else:
            return super().keyPressEvent(e)
        e.accept()

    def press(self, e):
        if self.toolbar.mode or e.button != 1 or e.inaxes != self.ax:
            return
        self.canvas.setFocus()
        t = self.mode.currentData()
        x, y = e.xdata, e.ydata
        if self.key[0] is None and t not in (
            "rect",
            "disk",
            "poly",
            "trace",
            "paste",
            "measure",
        ):
            self.status.setText(
                _vi("Mặt trống • Chọn Rectangle, Circle, Line hoặc Polygon để vẽ.")
            )
            return
        if t == "paste":
            if self.clip is None:
                self.status.setText(_vi("Ctrl+C để sao chép vùng trước."))
                return
            self.transaction(
                geo.boolean,
                self.key[0],
                self.paste_at((x, y)),
                "add",
                self.auto.isChecked(),
            )
            return
        if t == "window":
            self.window_start = (x, y)
            return
        if (
            t == "solid"
            and self.multi
            and any(
                geo.shape(self.editor.data[i]).covers(geo.Point(x, y))
                for i in self.multi
            )
        ):
            self.moving = (sorted(self.multi), x, y, e.x, e.y)
            return
        super().press(e)

    def move(self, e):
        if e.inaxes != self.ax or self.toolbar.mode:
            return
        if self.window_start is not None:
            a, b = self.window_start
            self.marquee.set_bounds(a, b, e.xdata - a, e.ydata - b)
            self.marquee.set_visible(True)
            self.canvas.draw_idle()
            return
        mode = self.mode.currentData()
        if mode == "paste" and self.clip is not None:
            self.guide.set_data(*lines(self.paste_at((e.xdata, e.ydata))))
            self.canvas.draw_idle()
            return
        super().move(e)
        if self.sketch and mode in (
            "rect",
            "disk",
            "trace",
            "box",
            "circle",
            "poly",
            "polygon",
        ):
            a, b = self.sketch[-1]
            x, y = e.xdata, e.ydata
            if mode in ("rect", "disk", "trace", "poly"):
                x, y = self.sketch_pt(e)
            else:
                x, y = self.sketch_point(e)
            d = math.hypot(x - a, y - b)
            txt = (
                f"W {abs(x-a):.3f}   H {abs(y-b):.3f} mm"
                if mode in ("rect", "box")
                else (
                    f"R {d:.3f} mm"
                    if mode in ("disk", "circle")
                    else f"L {d:.3f} mm    {bearing((a,b),(x,y)):.1f}°"
                )
            )
            self.dim.xy = (x, y)
            self.dim.set_position(
                (
                    -150 if e.x > self.ax.bbox.x1 - 155 else 10,
                    (
                        -30
                        if e.y > self.ax.bbox.y1 - 45 or self.badge.get_visible()
                        else 12
                    ),
                )
            )
            self.dim.set_text(_vi(txt))
            self.dim.set_visible(True)
            self.canvas.draw_idle()

    def release(self, e):
        if self.window_start is None:
            return super().release(e)
        a, b = self.window_start
        self.window_start = None
        if e.inaxes == self.ax:
            region = box(a, b, e.xdata, e.ydata)
            side = self.active_face
            test = region.covers if e.xdata >= a else region.intersects
            self.multi = {
                i
                for i, q in enumerate(self.editor.data)
                if q["layer"] == side and test(geo.shape(q))
            }
            if self.multi:
                self.k = 0
                self.populate((min(self.multi), 0))
            else:
                self.paint_scene()
            self.status.setText(
                _vi(f"Đã chọn {len(self.multi)} vùng. M để dịch, Ctrl+C để sao chép, Delete để xóa.")
            )
        else:
            self.paint_scene()
