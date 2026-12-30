from gui.vi_qt import toolbar as _toolbar
from core.vi import vi as _vi
import math

from gui.qt_canvas import PreviewCanvas
from matplotlib.backends.backend_qtagg import (
    NavigationToolbar2QT,
)
from matplotlib.figure import Figure
from matplotlib.patches import Circle, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PySide6.QtWidgets import (
    QCheckBox,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from preview.patch_geometry import geometry_bounds


class AntennaPreviewWidget(QWidget):
    BACKGROUND = "#18212C"
    TEXT_COLOR = "#DCE5EF"
    GRID_COLOR = "#536273"

    COLORS = {
        "ground": "#B68A4B",
        "substrate": "#42876C",
        "radiator": "#E0B66F",
        "feed": "#E0B66F",
    }

    def __init__(self, parent=None):
        super().__init__(parent)

        self.solids = []
        self.ax3d = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)

        self.tabs = QTabWidget()

        # 2D VIEW
        self.figure2d = Figure(
            figsize=(6, 5), facecolor=self.BACKGROUND, constrained_layout=True
        )

        self.canvas2d = PreviewCanvas(self.figure2d)
        self.canvas2d.enable_pointer_zoom()

        self.tab2d = QWidget()
        layout2d = QVBoxLayout(self.tab2d)

        self.toolbar2d = _toolbar(self.canvas2d, self.tab2d)

        layout2d.addWidget(self.toolbar2d)
        layout2d.addWidget(self.canvas2d)

        # 3D VIEW
        self.figure3d = Figure(
            figsize=(6, 5), facecolor=self.BACKGROUND, constrained_layout=True
        )

        self.canvas3d = PreviewCanvas(self.figure3d)
        self.canvas3d.enable_pointer_zoom()

        self.tab3d = QWidget()
        layout3d = QVBoxLayout(self.tab3d)

        self.toolbar3d = _toolbar(self.canvas3d, self.tab3d)

        self.exaggerate_z = QCheckBox(_vi("Exaggerate Z x5 (display only)"))

        self.exaggerate_z.toggled.connect(self.redraw_3d)

        layout3d.addWidget(self.toolbar3d)
        layout3d.addWidget(self.exaggerate_z)
        layout3d.addWidget(self.canvas3d)

        self.tabs.addTab(self.tab2d, _vi("2D Top / Section"))

        self.tabs.addTab(self.tab3d, _vi("3D Model"))

        root.addWidget(self.tabs)

        self.clear_preview("No geometry")

    # =====================================================
    # GEOMETRY INTERFACE
    # =====================================================

    def set_geometry(self, solids):

        if isinstance(solids, dict):
            if "segments_per_arm" in solids:
                from gui.fractal_preview import draw
            elif solids.get("antenna_type") == "yagi":
                from gui.yagi_preview import draw
            elif "ground_shape" in solids:
                from gui.monopole_preview import draw
            else:
                from gui.dipole_preview import draw

            self.solids = []
            self.exaggerate_z.hide()
            self.tabs.setTabText(0, _vi("2D / Feed gap"))
            draw(self, solids)
            return
        self.tabs.setTabText(0, _vi("2D Top / Section"))
        self.exaggerate_z.show()
        self.solids = list(solids)

        if not self.solids:
            self.clear_preview()
            return

        self.redraw_2d()
        self.redraw_3d()

    def clear_preview(self, message="No valid geometry"):

        self.solids = []
        self.ax3d = None

        for figure, canvas in (
            (self.figure2d, self.canvas2d),
            (self.figure3d, self.canvas3d),
        ):
            figure.clear()

            figure.text(
                0.5,
                0.5,
                _vi(message),
                ha="center",
                va="center",
                color=self.TEXT_COLOR,
                wrap=True,
            )

            canvas.draw_idle()

    # =====================================================
    # AXIS STYLE
    # =====================================================

    def style_axis(self, axis):

        axis.set_facecolor(self.BACKGROUND)

        axis.tick_params(colors=self.TEXT_COLOR, labelsize=8)

        axis.xaxis.label.set_color(self.TEXT_COLOR)

        axis.yaxis.label.set_color(self.TEXT_COLOR)

        axis.title.set_color(self.TEXT_COLOR)

        for spine in axis.spines.values():
            spine.set_color(self.GRID_COLOR)

        axis.grid(True, color=self.GRID_COLOR, alpha=0.25)

        axis.set_axisbelow(True)

    # =====================================================
    # 2D PREVIEW
    # =====================================================

    def redraw_2d(self):

        if not self.solids:
            return

        self.figure2d.clear()

        if self.solids[-1].name=="Inset_Feed":
            from gui.slot_preview import draw
            draw(self)
            return
        wide = getattr(self, "side_by_side", False)
        top = self.figure2d.add_subplot(121 if wide else 211)
        section = self.figure2d.add_subplot(122 if wide else 212)

        self.style_axis(top)
        self.style_axis(section)

        for solid in self.solids:
            xmin, xmax, ymin, ymax, zmin, zmax = solid.bounds

            color = self.COLORS.get(solid.role, "#A0A0A0")

            label = solid.name

            if solid.role == "ground":
                face_color = "none"
                edge_color = color
                line_style = "--"
                zorder = 5
            else:
                face_color = color
                edge_color = color
                line_style = "-"
                zorder = 2 if solid.role == "substrate" else 3

            # TOP VIEW
            if solid.shape == "box":
                primitive = Rectangle(
                    (xmin, ymin),
                    xmax - xmin,
                    ymax - ymin,
                    facecolor=face_color,
                    edgecolor=edge_color,
                    linewidth=1.4,
                    linestyle=line_style,
                    label=label,
                    zorder=zorder,
                )

            else:
                center = ((xmin + xmax) / 2, (ymin + ymax) / 2)

                primitive = Circle(
                    center,
                    (xmax - xmin) / 2,
                    facecolor=face_color,
                    edgecolor=edge_color,
                    linewidth=1.4,
                    linestyle=line_style,
                    label=label,
                    zorder=zorder,
                )

            top.add_patch(primitive)

            # X-Z CROSS SECTION AT Y = 0
            if ymin <= 0 <= ymax:
                section.add_patch(
                    Rectangle(
                        (xmin, zmin),
                        xmax - xmin,
                        zmax - zmin,
                        facecolor=color,
                        edgecolor=color,
                        linewidth=0.5,
                    )
                )

        xmin, xmax, ymin, ymax, zmin, zmax = geometry_bounds(self.solids)

        x_margin = (xmax - xmin) * 0.10
        y_margin = (ymax - ymin) * 0.10
        z_margin = (zmax - zmin) * 0.12

        top.set_xlim(xmin - x_margin, xmax + x_margin)

        top.set_ylim(ymin - y_margin, ymax + y_margin)

        top.set_aspect("equal", adjustable="box")

        top.set_title(_vi("TOP VIEW"))
        top.set_xlabel(_vi("X (mm)"))
        top.set_ylabel(_vi("Y (mm)"))

        legend = top.legend(
            loc="center left" if wide else "upper right",
            bbox_to_anchor=(1.01, 0.5) if wide else None,
            fontsize=7,
            facecolor=self.BACKGROUND,
            edgecolor=self.GRID_COLOR,
        )

        for text in legend.get_texts():
            text.set_color(self.TEXT_COLOR)

        section.set_xlim(xmin - x_margin, xmax + x_margin)

        section.set_ylim(zmin - z_margin, zmax + z_margin)

        section.set_aspect("auto")

        section.set_title(_vi("X-Z SECTION AT Y=0\nIndependent axis scales"), fontsize=9)

        section.set_xlabel(_vi("X (mm)"))
        section.set_ylabel(_vi("Z (mm)"))

        self.canvas2d.draw_idle()

    # =====================================================
    # 3D BOX FACES
    # =====================================================

    @staticmethod
    def box_faces(bounds):

        x0, x1, y0, y1, z0, z1 = bounds

        vertices = [
            (x0, y0, z0),
            (x1, y0, z0),
            (x1, y1, z0),
            (x0, y1, z0),
            (x0, y0, z1),
            (x1, y0, z1),
            (x1, y1, z1),
            (x0, y1, z1),
        ]

        indices = [
            (0, 1, 2, 3),
            (4, 5, 6, 7),
            (0, 1, 5, 4),
            (1, 2, 6, 5),
            (2, 3, 7, 6),
            (3, 0, 4, 7),
        ]

        return [[vertices[index] for index in face] for face in indices]

    # =====================================================
    # 3D CYLINDER FACES
    # =====================================================

    @staticmethod
    def cylinder_faces(bounds, segments=72):

        x0, x1, y0, y1, z0, z1 = bounds

        cx = (x0 + x1) / 2
        cy = (y0 + y1) / 2

        radius = (x1 - x0) / 2

        bottom = []
        top = []

        for index in range(segments):
            angle = 2 * math.pi * index / segments

            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)

            bottom.append((x, y, z0))
            top.append((x, y, z1))

        faces = [list(reversed(bottom)), top]

        for index in range(segments):
            next_index = (index + 1) % segments

            faces.append(
                [bottom[index], bottom[next_index], top[next_index], top[index]]
            )

        return faces

    # =====================================================
    # 3D PREVIEW
    # =====================================================

    def redraw_3d(self, *_):

        if not self.solids:
            return

        elev = 27
        azim = -58

        if self.ax3d is not None:
            elev = self.ax3d.elev
            azim = self.ax3d.azim

        self.figure3d.clear()

        self.ax3d = self.figure3d.add_subplot(111, projection="3d")

        ax = self.ax3d

        ax.set_facecolor(self.BACKGROUND)
        for solid in self.solids:
            if solid.shape == "box":
                faces = self.box_faces(solid.bounds)
            else:
                faces = self.cylinder_faces(solid.bounds)

            color = self.COLORS.get(solid.role, "#A0A0A0")

            alpha = 0.65 if solid.role == "substrate" else 1.0

            layer = Poly3DCollection(
                faces, facecolors=color, edgecolors=color, linewidths=0.25, alpha=alpha
            )
            ax.add_collection3d(layer)
            # Patch solids occupy separate horizontal layers. Compare their
            # heights on the same vertical line so wide layers cannot hide the feed.
            layer.set_sort_zpos(sum(solid.bounds[4:6]) / 2)

        xmin, xmax, ymin, ymax, zmin, zmax = geometry_bounds(self.solids)

        dx = xmax - xmin
        dy = ymax - ymin
        dz = zmax - zmin

        mx = dx * 0.08
        my = dy * 0.08
        mz = dz * 0.15

        ax.set_xlim(xmin - mx, xmax + mx)
        ax.set_ylim(ymin - my, ymax + my)
        ax.set_zlim(zmin - mz, zmax + mz)

        z_factor = 5 if self.exaggerate_z.isChecked() else 1

        ax.set_box_aspect((dx + 2 * mx, dy + 2 * my, (dz + 2 * mz) * z_factor))

        ax.set_xlabel(_vi("X (mm)"), color=self.TEXT_COLOR)

        ax.set_ylabel(_vi("Y (mm)"), color=self.TEXT_COLOR)

        thin = (dz + 2 * mz) * z_factor < max(dx, dy) * 0.16
        ax.set_zticks([] if thin else [zmin, zmax])
        ax.set_zlabel(
            _vi(f"Z span {dz:.3g} mm" if thin else "Z (mm)"), color=self.TEXT_COLOR
        )

        ax.tick_params(colors=self.TEXT_COLOR, labelsize=8)

        for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
            axis.pane.set_facecolor(self.BACKGROUND)

        title = "3D ANTENNA MODEL"

        if z_factor != 1:
            title += "\nDisplay Z x5"

        ax.set_title(_vi(title), color=self.TEXT_COLOR)

        ax.view_init(elev=elev, azim=azim)

        self.canvas3d.draw_idle()
