"""Top view, feed detail and 3D model from the same boxes as the CST history."""
from core.vi import vi as _vi

from matplotlib.collections import PatchCollection
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from antennas.fractal.model import TEMPLATES, strips


def draw(w, d):
    w.figure2d.clear()
    top, feed = w.figure2d.subplots(2, 1, gridspec_kw={"height_ratios": [3, 1]})
    for ax in top, feed:
        w.style_axis(ax)
    w.figure3d.clear()
    ax = w.ax3d = w.figure3d.add_subplot(111, projection="3d")
    ax.set_facecolor(w.BACKGROUND)
    boxes = list(strips(d))
    gap = d["gap_mm"] / 2
    width = d["width_mm"]
    y0 = min(b[2] for _, _, b in boxes)
    y1 = max(b[3] for _, _, b in boxes)
    x = d["span_x_mm"] / 2
    title = f"{TEMPLATES[d['antenna_type']][0]}   /   order {d['order']}   /   {d['material']}"
    for name, color in (("Left", "#5fbeef"), ("Right", "#ffa95d")):
        arm = [b for a, i, b in boxes if a == name]
        patches = [Rectangle((a, c), b - a, e - c) for a, b, c, e, _, _ in arm]
        for panel in (top, feed):
            panel.add_collection(
                PatchCollection(
                    patches, facecolor=color, edgecolor=color, linewidth=0.28
                )
            )
        faces = [face for box in arm for face in w.box_faces(box)]
        ax.add_collection3d(
            Poly3DCollection(faces, facecolors=color, shade=True, linewidths=0)
        )
    top.set(
        xlim=(-1.06 * x, 1.06 * x),
        ylim=(y0 - 0.08 * x, y1 + 0.08 * x),
        xlabel="X (mm)",
        ylabel="Y (mm)",
        title=title,
    )
    top.set_aspect("equal")
    extent = min(x * 1.02, gap + max(width, gap * 0.7))
    feed.set(
        xlim=(-extent, extent),
        ylim=(-width, width),
        xlabel="X (mm)",
        ylabel="Y (mm)",
        title=f"Port 1   /   gap {2 * gap:g} mm   /   detail",
    )
    feed.plot([-gap, gap], [0, 0], "o-", color="#63e7c7", ms=4)
    z = max(d["thickness_mm"], 0.15 * x)
    ax.set(
        xlim=(-1.06 * x, 1.06 * x), ylim=(y0 - 0.08 * x, y1 + 0.08 * x), zlim=(-z, z)
    )
    ax.set_box_aspect((2.12 * x, y1 - y0 + 0.16 * x, 2 * z), zoom=0.94)
    ax.set_zticks([0])
    for label, coord in zip("XYZ", (ax.xaxis, ax.yaxis, ax.zaxis)):
        coord.set_label_text(label + " (mm)", color=w.TEXT_COLOR)
        coord.pane.set_facecolor(w.BACKGROUND)
    ax.tick_params(colors=w.TEXT_COLOR, labelsize=8)
    ax.view_init(elev=53, azim=-72)
    ax.set_title(_vi(title), color=w.TEXT_COLOR)
    w.canvas2d.draw_idle()
    w.canvas3d.draw_idle()
