"""Top view, longitudinal projection, magnified port detail and solid geometry."""
from core.vi import vi as _vi

import numpy as np
from matplotlib.patches import Circle, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from antennas.monopole.model import endpoints


def draw(widget, d):
    circle = d["ground_shape"] == "circular"
    if circle:
        x = y = d["ground_radius_mm"]
    else:
        x = d["ground_length_mm"] / 2
        y = d["ground_width_mm"] / 2
    radius = d["radius_mm"]
    gap = d["gap_mm"]
    base = -d["ground_thickness_mm"]
    tip = d["tip_height_mm"]
    color = "#ffb875" if d["material"] == "Copper" else "#e4edf7"
    plate = "#ae7048" if d["material"] == "Copper" else "#6486a7"
    accent = "#41eacb"
    widget.figure2d.clear()
    grid = widget.figure2d.add_gridspec(2, 2)
    top = widget.figure2d.add_subplot(grid[0, :])
    section = widget.figure2d.add_subplot(grid[1, 0])
    detail = widget.figure2d.add_subplot(grid[1, 1])
    for ax, title, h, v in [
        (top, "Ground  /  XY", "X", "Y"),
        (section, "Rod  /  XZ", "X", "Z"),
        (detail, f"Port gap   {gap:g} mm", "X", "Z"),
    ]:
        widget.style_axis(ax)
        ax.set_xlabel(_vi(h + " (mm)"))
        ax.set_ylabel(_vi(v + " (mm)"))
        ax.set_title(_vi(title), fontsize=10)
        ax.tick_params(labelsize=8)
    top.add_patch(
        Circle((0, 0), x, color=plate)
        if circle
        else Rectangle((-x, -y), 2 * x, 2 * y, color=plate)
    )
    top.add_patch(Circle((0, 0), radius, color=color))
    top.set_xlim(-1.12 * x, 1.12 * x)
    top.set_ylim(-1.12 * y, 1.12 * y)
    top.set_aspect("equal")
    for ax in (section, detail):
        ax.add_patch(Rectangle((-x, base), 2 * x, -base, color=plate))
        ax.add_patch(Rectangle((-radius, gap), 2 * radius, tip - gap, color=color))
        ax.plot([0, 0], [0, gap], "o-", ms=4, color=accent)
    section.set_xlim(-1.08 * x, 1.08 * x)
    section.set_ylim(base - 0.05 * tip, 1.1 * tip)
    section.set_aspect("equal")
    detail.set_xlim(-min(3 * radius, x), min(3 * radius, x))
    detail.set_ylim(-0.45 * gap, 1.45 * gap)
    for label, z in [("P1", 0), ("P2", gap)]:
        detail.annotate(
            _vi(label),
            (0, z),
            xytext=(7, -12 if z else 5),
            textcoords="offset points",
            color=accent,
            fontsize=9,
        )
    widget.canvas2d.draw_idle()

    fig = widget.figure3d
    fig.clear()
    ax = fig.add_subplot(111, projection="3d")
    widget.ax3d = ax
    ax.set_facecolor(widget.BACKGROUND)
    bounds = (-x, x, -y, y, base, 0)
    ground = widget.cylinder_faces(bounds) if circle else widget.box_faces(bounds)
    rod = widget.cylinder_faces((-radius, radius, -radius, radius, gap, tip))
    for faces, shade, height in (
        (ground, plate, base / 2),
        (rod, color, (gap + tip) / 2),
    ):
        layer = Poly3DCollection(
            faces, facecolors=shade, edgecolors=shade, linewidths=0.25
        )
        ax.add_collection3d(layer)
        layer.set_sort_zpos(height)
    ax.plot(*zip(*endpoints(d)), color=accent, lw=2)
    for name, lim, coord in zip(
        "XYZ", [(-x, x), (-y, y), (base, tip)], (ax.xaxis, ax.yaxis, ax.zaxis)
    ):
        getattr(ax, "set_" + name.lower() + "lim")(*lim)
        coord.set_ticks(np.linspace(*lim, 3))
        coord.set_label_text(name + " (mm)", color=widget.TEXT_COLOR)
        coord.pane.set_facecolor(widget.BACKGROUND)
    ax.set_box_aspect((2 * x, 2 * y, tip - base), zoom=0.87)
    ax.tick_params(colors=widget.TEXT_COLOR, labelsize=8)
    ax.view_init(elev=22, azim=-55)
    ax.set_title(
        _vi(f"{d['material']}   /   {d['ground_shape']} ground   /   +Z"),
        color=widget.TEXT_COLOR,
    )
    widget.canvas3d.draw_idle()
