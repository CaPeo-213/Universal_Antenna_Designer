"""XZ projection and a rotatable model. Colours identify the rod roles."""
from core.vi import vi as _vi

import numpy as np
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from antennas.yagi.model import rods


def draw(widget, d):
    r = d["radius_mm"]
    gap = d["gap_mm"]
    rows = list(rods(d))
    left, right = rows[0][1], rows[-1][1]
    height = max(t[3] for t in rows)
    pad = max((right - left) * 0.08, 2 * r)
    fig = widget.figure2d
    fig.clear()
    top, detail = fig.subplots(2, 1, gridspec_kw={"height_ratios": [3, 1]})
    for ax in (top, detail):
        widget.style_axis(ax)
    fig3 = widget.figure3d
    fig3.clear()
    ax = widget.ax3d = fig3.add_subplot(111, projection="3d")
    ax.set_facecolor(widget.BACKGROUND)
    angle = np.linspace(0, 2 * np.pi, 33)
    for name, x, a, b in rows:
        color = "#73bfff" if x < 0 else "#ffc368" if x == 0 else "#54d5b7"
        top.add_patch(Rectangle((x - r, a), 2 * r, b - a, fc=color, ec=color))
        if name != "Driven_N":
            label = "R" if x < 0 else "DE" if x == 0 else "D" + str(int(name[-2:]))
            top.text(x, b + height * 0.06, _vi(label), ha="center", color=color, fontsize=8)
        if x == 0:
            detail.add_patch(Rectangle((a, -r), b - a, 2 * r, color=color))
        rings = [
            list(zip(x + r * np.cos(angle), r * np.sin(angle), [z] * len(angle)))
            for z in (a, b)
        ]
        faces = [
            [rings[0][i], rings[0][i + 1], rings[1][i + 1], rings[1][i]]
            for i in range(len(angle) - 1)
        ]
        ax.add_collection3d(
            Poly3DCollection(
                faces + rings, facecolors=color, shade=True, linewidths=0
            )
        )
        ax.plot([x, x], [0, 0], [a, b], color=color, lw=0.7)
    top.set(
        xlim=(left - pad, right + pad),
        ylim=(-height * 1.12, height * 1.3),
        xlabel="X (mm)",
        ylabel="Z (mm)",
        title="Reflector    /    Driven    /    Directors  →  +X",
    )
    detail.plot([-gap / 2, gap / 2], [0, 0], "o-", color="#54d5b7", ms=4)
    lim = min(d["driven_mm"] * 0.55, max(2 * gap, 3 * r))
    detail.set(
        xlim=(-lim, lim),
        ylim=(-2 * r, 2 * r),
        xlabel="Z (mm)",
        ylabel="Y (mm)",
        title=f"Feed gap   /   {gap:g} mm",
    )
    widget.canvas2d.draw_idle()
    depth = max(height * 0.25, 2 * r)
    ax.set(
        xlim=(left - pad, right + pad),
        ylim=(-depth, depth),
        zlim=(-height * 1.1, height * 1.1),
    )
    ax.set_box_aspect((right - left + 2 * pad, 2 * depth, height * 2.2), zoom=0.88)
    for label, coord in zip("XYZ", (ax.xaxis, ax.yaxis, ax.zaxis)):
        coord.set_label_text(label + " (mm)", color=widget.TEXT_COLOR)
        coord.pane.set_facecolor(widget.BACKGROUND)
    ax.tick_params(colors=widget.TEXT_COLOR, labelsize=8)
    ax.set_yticks([0])
    ax.view_init(elev=22, azim=-65)
    ax.set_title(
        _vi(f"Yagi-Uda   /   {d['element_count']} elements   /   {d['material']}"),
        color=widget.TEXT_COLOR,
    )
    widget.canvas3d.draw_idle()
