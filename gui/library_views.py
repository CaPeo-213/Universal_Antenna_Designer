from gui.vi_qt import toolbar as _toolbar
"""Consistent orthographic projections from the same element used by Array Pro."""
from core.vi import vi as _vi

import numpy as np
from shapely import MultiPoint
from shapely.geometry.polygon import orient
from matplotlib.path import Path
from matplotlib.patches import PathPatch
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtWidgets import QWidget, QVBoxLayout
from gui.qt_canvas import PreviewCanvas
from gui.array_pro import draw_layout
from antennas.arrays import model

BG = "#f4f8fb"


def page(tabs, label):
    w = QWidget()
    lay = QVBoxLayout(w)
    lay.setContentsMargins(0, 0, 0, 0)
    c = PreviewCanvas(Figure(figsize=(6, 5), facecolor=BG))
    c.enable_pointer_zoom()
    lay.addWidget(_toolbar(c, w))
    lay.addWidget(c)
    tabs.addTab(w, _vi(label))
    return c


def project(c, e, title, axes, depth, sign):
    fig = c.figure
    fig.clear()
    fig.set_facecolor(BG)
    fig.set_layout_engine(None)
    fig.subplots_adjust(0.12, 0.22, 0.94, 0.88)
    ax = fig.add_subplot()
    ax.set_facecolor(BG)
    ax.set_axisbelow(True)
    ax.grid(color="#dfe8ed", lw=0.6)
    ax.tick_params(labelsize=8, colors="#486374")
    for spine in ax.spines.values():
        spine.set_visible(False)
    for part in sorted(e.parts, key=lambda p: sign * p.vertices[:, depth].mean()):
        if depth == 2 and np.array_equal(part.basis, np.eye(3)):
            poly = part.profile
        else:
            poly = MultiPoint(part.vertices[:, axes]).convex_hull
        if poly.geom_type != "Polygon":
            continue
        poly = orient(poly)
        p = Path.make_compound_path(
            *(
                Path(np.asarray(r.coords), closed=True)
                for r in (poly.exterior, *poly.interiors)
            )
        )
        ax.add_patch(
            PathPatch(
                p,
                facecolor="#218777" if part.dielectric else "#ffb447",
                edgecolor="#156c65" if part.dielectric else "#d48921",
                lw=0.45,
            )
        )
    for n, ends in enumerate(e.ports):
        ax.plot(
            *ends[:, axes].T, "o-", ms=3.6, color=["#c02654", "#3354da"][n], zorder=5
        )
    ax.set_aspect("equal")
    ax.margins(0.07)
    ax.set(xlabel="XYZ"[axes[0]] + " (mm)", ylabel="XYZ"[axes[1]] + " (mm)")
    lo, hi = e.bounds
    fig.text(
        0.035,
        0.94,
        _vi(title + "    /    " + e.key),
        color="#153e54",
        weight="bold",
        fontsize=10,
    )
    fig.text(
        0.035,
        0.028,
        _vi(" × ".join(f"{s:.3f}" for s in hi - lo)
        + " mm     •     "
        + f"{e.frequency:g} GHz     •     {len(e.ports)} port(s)"),
        fontsize=8,
        color="#406070",
    )
    c.draw_idle()


def display(l, e):
    v = l.preview
    v.solids = e.parts
    v.exaggerate_z.hide()
    v.tabs.setTabText(0, _vi("TOP"))
    project(v.canvas2d, e, "TOP", (0, 1), 2, 1)
    project(l.rear, e, "BOTTOM   ·   XY", (0, 1), 2, -1)
    project(l.side_view, e, "FRONT", (0, 2), 1, -1)
    v.figure3d.set_layout_engine(None)
    v.figure3d.set_facecolor(BG)
    draw_layout(v.figure3d, model.build(dict(nx=1), len(e.ports)), e)
    v.ax3d = v.figure3d.axes[0]
    v.canvas3d.draw_idle()
