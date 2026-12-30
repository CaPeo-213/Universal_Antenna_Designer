"""Longitudinal projection, gap detail and equal-scale Cartesian surface."""
from core.vi import vi as _vi

import numpy as np
from matplotlib.patches import Rectangle

from antennas.dipole.model import endpoints, spans


def draw(widget, d):
    radius = d["radius_mm"]
    length = d["total_length_mm"]
    gap = d["gap_mm"]
    axis = d["axis"]
    color = "#f4ad69" if d["material"] == "Copper" else "#c7dcf1"
    accent = "#47dbce"
    widget.figure2d.clear()
    overview, detail = widget.figure2d.subplots(2, 1)
    for ax, extent, title in (
        (overview, length * 0.54, f"{axis} axis   /   {length:g} mm tip to tip"),
        (
            detail,
            min(length * 0.54, max(2 * gap, 3 * radius)),
            f"Feed gap   /   {gap:g} mm",
        ),
    ):
        widget.style_axis(ax)
        for lo, hi in spans(d):
            ax.add_patch(
                Rectangle(
                    (lo, -radius), hi - lo, 2 * radius, facecolor=color, edgecolor=color
                )
            )
        ax.set_xlim(-extent, extent)
        ax.set_ylim(-3 * radius, 3 * radius)
        ax.plot([-gap / 2, gap / 2], [0, 0], "o-", color=accent, ms=4)
        ax.set_xlabel(_vi(f"{axis} (mm)"))
        ax.set_ylabel(_vi("Radial (mm)"))
        ax.set_title(_vi(title), fontsize=11)
    detail.text(
        0.5,
        0.88,
        _vi("P1  →  P2   •   independent axis scales"),
        ha="center",
        color=accent,
        transform=detail.transAxes,
        fontsize=9,
    )
    widget.canvas2d.draw_idle()

    fig = widget.figure3d
    fig.clear()
    ax = fig.add_subplot(111, projection="3d")
    widget.ax3d = ax
    ax.set_facecolor(widget.BACKGROUND)
    direction = "XYZ".index(axis)
    theta = np.linspace(0, 2 * np.pi, 65)
    for lo, hi in spans(d):
        for x, r in [
            ([lo, hi], [radius, radius]),
            ([lo, lo], [0, radius]),
            ([hi, hi], [radius, 0]),
        ]:
            xyz = [np.outer(r, np.cos(theta)), np.outer(r, np.sin(theta))]
            xyz.insert(direction, np.outer(x, np.ones_like(theta)))
            ax.plot_surface(
                *xyz, color=color, linewidth=0, shade=True, rcount=2, ccount=65
            )
    ax.plot(*zip(*endpoints(d)), color=accent, lw=2)
    limits = [max(length * 0.13, 1.2 * radius)] * 3
    limits[direction] = length * 0.54
    for name, lim, coord in zip("XYZ", limits, (ax.xaxis, ax.yaxis, ax.zaxis)):
        getattr(ax, "set_" + name.lower() + "lim")(-lim, lim)
        coord.set_ticks([-length / 2, length / 2] if name == axis else [])
        coord.set_label_text(name + " (mm)", color=widget.TEXT_COLOR)
        coord.pane.set_facecolor(widget.BACKGROUND)
    ax.set_box_aspect(limits, zoom=0.82)
    ax.tick_params(colors=widget.TEXT_COLOR, labelsize=8)
    ax.view_init(elev=20, azim=-65 if axis != "Y" else -25)
    ax.set_title(
        _vi(f"{d['material']}   /   {axis}   /   r = {radius:g} mm"), color=widget.TEXT_COLOR
    )
    widget.canvas3d.draw_idle()
