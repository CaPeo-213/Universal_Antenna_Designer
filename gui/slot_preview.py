from matplotlib.patches import Rectangle


def draw(w):
    top, section = w.figure2d.subplots(2, 1, gridspec_kw={"height_ratios": [4, 1]})
    for ax in top, section:
        w.style_axis(ax)
    palette = dict(
        ground="#bf9046", substrate="#23ad88", radiator="#f0c34b", feed="#f0c34b"
    )
    for obj in w.solids:
        a, b, c, d, e, f = obj.bounds
        color = palette[obj.role]
        if obj.role != "ground":
            top.add_patch(
                Rectangle(
                    (a, c), b - a, d - c, fc=color, ec=color, lw=0.15, antialiased=False
                )
            )
        if c <= 0 <= d:
            section.add_patch(
                Rectangle((a, e), b - a, f - e, fc=color, ec=color, lw=0.35)
            )
    x, _, y, _, z, _ = w.solids[0].bounds
    h = w.solids[1].bounds[-1]
    top.plot(x, 0, "o", ms=5, color="#ff4d64")
    top.set(
        aspect="equal",
        xlim=(1.08 * x, -1.08 * x),
        ylim=(1.08 * y, -1.08 * y),
        xlabel="X (mm)",
        ylabel="Y (mm)",
        title="Top view   /   inset feed from −X",
    )
    section.plot([x, x], [0, h], "o-", ms=3, color="#ff4d64")
    section.set(
        xlim=(1.08 * x, -1.08 * x),
        ylim=(z - 0.18 * h, h - z + 0.18 * h),
        xlabel="X (mm)",
        ylabel="Z (mm)",
        title="Y = 0   /   port 1 in red   /   independent scales",
    )
    w.canvas2d.draw_idle()
