from gui.vi_qt import toolbar as _toolbar
"""Interactive board-space editor. Changes are committed only on Apply."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

import math
from shapely import Polygon
from shapely.plotting import plot_polygon
from PySide6.QtWidgets import (
    QDialog,
    QScrollArea,
    QHBoxLayout,
    QVBoxLayout,
    QFormLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QCheckBox,
    QDoubleSpinBox,
    QMessageBox,
    QWidget,
)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT
from gui.qt_canvas import PreviewCanvas
from .vector_edit import Editor
from .cad_controls import CadControls
from .pdf_port import extents


from .sketch_view import SketchControls


from .workspace import Workspace


class EditDialog(Workspace, SketchControls, CadControls, QDialog):
    def __init__(self, parent, p):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD • CAD Sketch & Boolean"))
        self.resize(1390, 850)
        self.editor = Editor(p)
        self.k = 0
        self.drag = None
        root = QVBoxLayout(self)
        row = QHBoxLayout()
        root.addLayout(row, 1)
        left = QVBoxLayout()
        row.addLayout(left, 1)
        self.canvas = PreviewCanvas(Figure(figsize=(6, 5)))
        self.canvas.enable_pointer_zoom()
        self.ax = self.canvas.figure.add_subplot()
        self.toolbar = _toolbar(self.canvas, self)
        left.addWidget(self.toolbar)

        left.addWidget(
            QLabel(
                _vi("Kéo đỉnh • Lăn để zoom • Giữ nút giữa để dịch • Nhấp đúp nút giữa để đặt lại")
            )
        )
        panel = QWidget()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(355)
        scroll.setWidget(panel)

        right = QVBoxLayout()
        self.setup_cad(left, right)
        self.setup_sketch(left, row, scroll)
        side = QVBoxLayout(panel)
        form = QFormLayout()
        side.addLayout(form)
        self.outline = _VN_QComboBox()
        form.addRow(_vi("Đường bao"), self.outline)
        self.outline.currentIndexChanged.connect(self.select)
        side.addLayout(right)
        self.axis = QCheckBox(_vi("Giữ cạnh ngang / dọc liền kề"))
        self.axis.setChecked(True)
        side.addWidget(self.axis)
        self.axis.setToolTip(_vi("Dịch đỉnh kề khi cần để giữ hướng cạnh ngang hoặc dọc."))

        def pair(label):
            line = QHBoxLayout()
            side.addWidget(QLabel(_vi(label)))
            side.addLayout(line)
            fields = []
            for _ in range(2):
                spin = QDoubleSpinBox()
                spin.setRange(-1e7, 1e7)
                spin.setDecimals(6)
                spin.setSingleStep(0.1)
                line.addWidget(spin)
                fields.append(spin)
            return fields

        def buttons(*items):
            line = QHBoxLayout()
            side.addLayout(line)
            result = []
            for name, fn in items:
                b = QPushButton(_vi(name))
                b.setAutoDefault(False)
                b.clicked.connect(lambda checked=False, callback=fn: callback())
                line.addWidget(b)
                result.append(b)
            return result

        self.info = QLabel()
        side.addWidget(self.info)
        buttons(
            ("‹ Đỉnh trước", lambda: self.step(-1)),
            ("Đỉnh sau ›", lambda: self.step(1)),
        )
        self.x, self.y = pair("Tọa độ đỉnh   X / Y")
        buttons(
            ("Đặt tọa độ", lambda: self.run("vertex", self.x.value(), self.y.value())),
            ("Xóa đỉnh", lambda: self.run("remove")),
        )
        self.length = QDoubleSpinBox()
        self.length.setRange(0, 1e7)
        self.length.setDecimals(6)
        side.addWidget(QLabel(_vi("Chiều dài đến đỉnh kế tiếp")))
        side.addWidget(self.length)
        buttons(
            ("Đặt chiều dài", lambda: self.run("length", self.length.value())),
            ("Chèn trung điểm", lambda: self.run("insert")),
        )
        self.w, self.h = pair("Khung bao khe   W / H")
        self.resize_slot = buttons(
            (
                "Đổi kích thước khe quanh tâm",
                lambda: self.run("size", self.w.value(), self.h.value()),
            )
        )[0]
        self.dx, self.dy = pair("Dịch chuyển   ΔX / ΔY")
        buttons(
            (
                "Dịch chuyển",
                self.translate_choice,
            ),
            ("Xóa vùng / khe", self.delete_shapes),
        )
        buttons(("Sao chép theo ΔX / ΔY", self.copy_region))
        side.addWidget(QLabel(_vi("Lật toàn bộ thiết kế qua trục")))
        buttons(
            ("Qua X", lambda: self.cad_action("mirror_x")),
            ("Qua Y", lambda: self.cad_action("mirror_y")),
        )
        side.addStretch()
        side = QHBoxLayout()
        root.addLayout(side)
        self.back, self.forward = buttons(
            ("Hoàn tác", lambda: self.history(False)),
            ("Làm lại", lambda: self.history(True)),
        )
        self.back.setShortcut("Ctrl+Z")
        self.forward.setShortcut("Ctrl+Y")
        self.apply, self.cancel = buttons(
            ("Áp dụng", self.commit), ("Hủy", self.reject)
        )
        self.status = QLabel()
        self.status.setWordWrap(True)
        root.addWidget(self.status)
        for name, fn in [
            ("button_press_event", self.press),
            ("motion_notify_event", self.move),
            ("button_release_event", self.release),
        ]:
            self.canvas.mpl_connect(name, fn)
        self.setup_workspace(root, row, left)
        self.show_face(self.active_face, True)

    def show_face(self, face, reset=False):
        self.active_face = face
        index = next(
            (i for i, q in enumerate(self.editor.data) if q["layer"] == face), None
        )
        self.populate((index, 0), reset)

    def populate(self, key, reset=False):
        self.outline.blockSignals(True)
        self.outline.clear()
        for i, q in enumerate(self.editor.data):
            for j, xy in enumerate(q["rings"]):
                name = f"{q['layer'].upper()} • Vùng {i+1}" + (
                    f" • Khe {j}" if j else ""
                )
                self.outline.addItem(name, (i, j))
        i, j = key
        if i is None or i >= len(self.editor.data):
            self.outline.setCurrentIndex(-1)
            self.outline.blockSignals(False)
            self.paint_scene(reset)
            return
        if j >= len(self.editor.data[i]["rings"]):
            j = 0
        idx = next(
            n
            for n in range(self.outline.count())
            if tuple(self.outline.itemData(n)) == (i, j)
        )
        self.outline.setCurrentIndex(idx)
        self.outline.blockSignals(False)
        self.paint_scene(reset)

    def select(self, *_):
        self.clear_transient()
        self.k = 0
        self.paint_scene(True)

    def step(self, amount):
        self.clear_transient()
        self.k += amount
        self.paint_scene()

    def history(self, redo):
        self.clear_transient()
        (self.editor.redo if redo else self.editor.undo)()
        i, j = self.key
        if (
            i is None
            or i >= len(self.editor.data)
            or self.editor.data[i]["layer"] != self.active_face
        ):
            self.show_face(self.active_face)
        else:
            self.populate((i, j))

    def paint_scene(self, reset=False):
        ax = self.ax
        lim = ax.get_xlim(), ax.get_ylim()
        empty = self.outline.currentIndex() < 0
        self.tabs.setTabEnabled(0, not empty)
        self.operation.setEnabled(not empty)
        if empty:
            self.operation.setCurrentIndex(self.operation.findData("add"))
            self.key = (None, 0)
            self.xy = []
            self.k = 0
            self.info.setText(_vi("Mặt trống"))
        else:
            self.key = i, j = tuple(self.outline.currentData())
            q = self.editor.data[i]
            self.active_face = q["layer"]
            self.xy = xy = q["rings"][j]
            self.k %= len(xy)
            a, b = xy[self.k]
            u, v = xy[(self.k + 1) % len(xy)]
            self.info.setText(_vi(f"Đỉnh {self.k+1} / {len(xy)}"))
            self.x.setValue(a)
            self.y.setValue(b)
            self.length.setValue(math.hypot(u - a, v - b))
            l, s, r, t = Polygon(xy).bounds
            for field, value in [(self.w, r - l), (self.h, t - s)]:
                field.setEnabled(bool(j))
                field.setValue(value)
            self.resize_slot.setEnabled(bool(j))
        self.back.setEnabled(bool(self.editor.past))
        self.forward.setEnabled(bool(self.editor.future))
        self.apply.setEnabled(bool(self.editor.past))
        ax.clear()
        ax.set_aspect("equal")
        ax.set_xlabel(_vi("X (mm)"))
        ax.set_ylabel(_vi("Y (mm)"))
        ax.set_facecolor("#f4f8fb")
        ax.grid(alpha=0.18)
        ax.set_axisbelow(True)
        self.points = []
        if empty:
            (self.marker,) = ax.plot([], [])
        else:
            for index, part in enumerate(self.editor.data):
                if part["layer"] != q["layer"]:
                    continue
                rings = part["rings"]
                plot_polygon(
                    Polygon(rings[0], rings[1:]),
                    ax=ax,
                    add_points=False,
                    facecolor="#efbe75" if index == i else "#d1dde3",
                    edgecolor="#835933",
                    linewidth=0.9,
                )
                for h, ring in enumerate(rings):
                    self.points.extend(
                        (index, h, k, x, y) for k, (x, y) in enumerate(ring)
                    )
                    ax.plot(
                        *zip(*ring),
                        ".",
                        color="#15536d",
                        ms=4 if len(ring) < 200 else 2,
                    )
            ax.plot(*zip(*(xy + [xy[0]])), color="#086788", lw=1.5)
            ax.plot([a, u], [b, v], color="#008567", lw=3)
            (self.marker,) = ax.plot(a, b, "o", ms=8, color="#ca3429", mec="white")
        (self.guide,) = ax.plot([], [], "--", color="#ca3429", lw=1.5)
        if reset:
            w, h = extents(self.editor.p)
            pad = self.editor.p["padding_mm"]
            ax.set_xlim(-(w / 2 + pad) * 1.06, (w / 2 + pad) * 1.06)
            ax.set_ylim(-(h / 2 + pad) * 1.06, (h / 2 + pad) * 1.06)
            ax._uad_home = ax.viewLim.get_points().copy()
            self.toolbar.update()
        else:
            ax.set_xlim(*lim[0])
            ax.set_ylim(*lim[1])
        self.decorate()
        self.canvas.draw_idle()

    def run(self, op, x=0, y=0):
        self.clear_transient()
        try:
            self.editor.change(
                *self.key, op, k=self.k, x=x, y=y, axis=self.axis.isChecked()
            )
        except ValueError as exc:
            self.paint_scene()
            self.status.setText(_vi("Không thể sửa • " + str(exc)))
            return
        if op == "insert":
            self.k += 1
        if op == "delete":
            self.k = 0
            if not self.key[1]:
                self.show_face(self.active_face, True)
                return
        self.populate(self.key, op == "delete")

    def delete(self):
        if self.key[0] is None:
            self.status.setText(_vi("Mặt trống. Không có vùng để xóa."))
            return
        title = (
            "Lấp khe đã chọn?"
            if self.key[1]
            else f"Xóa vùng {self.key[0]+1} trên {self.active_face.upper()} và toàn bộ khe bên trong?"
        )
        if (
            QMessageBox.question(
                self, _vi("UAD"), _vi(title), QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )
            == QMessageBox.Yes
        ):
            self.run("delete")

    def commit(self):
        from .vector_export import scene

        try:
            scene(self.editor.parameters())
        except ValueError as exc:
            self.status.setText(_vi(str(exc)))
            return
        self.accept()
