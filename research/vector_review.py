"""Compare vector copper to the calibrated, cleaned mask before simplification."""

import json
import numpy as np
from shapely import box, union_all
from shapely.errors import GEOSException
from .pdf_port import pitch, extents
from .vector_geometry import model, polygon, stats


def reference(p):
    dx, dy = pitch(p)
    w, h = extents(p)
    masks = {}
    for key, side in [("tiles_px", p["layer"]), ("back_tiles_px", "bottom")]:
        if not p.get(key):
            continue
        a, b, c, d = np.asarray(p[key]).T
        masks[side] = union_all(
            box(a * dx - w / 2, h / 2 - d * dy, c * dx - w / 2, h / 2 - b * dy)
        )
    return masks


def evaluate(p, masks):
    parts = model(p)
    layers = {}
    maps = {}
    for side, raw in masks.items():
        copper = union_all(
            [polygon(part["rings"]) for part in parts if part["layer"] == side]
        )
        added = copper.difference(raw)
        lost = raw.difference(copper)
        maps[side] = (raw, added, lost)
        layers[side] = dict(
            mask_mm2=raw.area,
            vector_mm2=copper.area,
            added_mm2=added.area,
            lost_mm2=lost.area,
            difference_pct=100 * (added.area + lost.area) / raw.area,
        )
    return (
        dict(
            tolerance_px=p["vector_tol"],
            layers=layers,
            stats=stats(parts),
            worst_pct=max(item["difference_pct"] for item in layers.values()),
        ),
        maps,
    )


def compare(p):
    masks = reference(p)
    for tol in sorted({0.0, 0.75, 1.1, 1.5, p["vector_tol"]}):
        try:
            yield evaluate(dict(p, vector_tol=tol), masks)
        except (ValueError, GEOSException) as exc:
            yield dict(tolerance_px=tol, error=str(exc)), {}


def recommend(rows, limit, orthogonal=False):
    valid = [
        (r["stats"]["vertices"], r["worst_pct"], r["tolerance_px"], i)
        for i, (r, _) in enumerate(rows)
        if "error" not in r and r["worst_pct"] <= limit
    ]
    if orthogonal:
        # Pixel stairs have zero diagonals. Compare only actual simplifications.
        baseline = next((v for v, _, tol, _ in valid if tol == 0), None)
        reduced = [key for key in valid if baseline is not None and key[0] < baseline]
        if reduced:
            return min(reduced, key=lambda k: (rows[k[-1]][0]["stats"]["diagonal"], k))[
                -1
            ]
    return min(valid)[-1] if valid else None


def draw(fig, maps):
    from shapely.plotting import plot_polygon
    from matplotlib.patches import Patch

    fig.clear()
    colors = ["#cedbe5", "#007b72", "#cd4020"]
    for i, (side, shapes) in enumerate(maps.items(), 1):
        ax = fig.add_subplot(1, len(maps), i)
        for j, (shape, color) in enumerate(zip(shapes, colors)):
            if not shape.is_empty:
                plot_polygon(
                    shape,
                    ax=ax,
                    add_points=False,
                    facecolor=color,
                    edgecolor=color if j else "#658096",
                    linewidth=0.9 if j else 0.35,
                )
        ax.set_aspect("equal")
        ax.set_title(side.upper() + "  ·  mm", fontsize=10)
        ax.tick_params(labelsize=8)
    fig.legend(
        handles=[
            Patch(color=c, label=l) for c, l in zip(colors, ["Mặt nạ", "Thừa", "Thiếu"])
        ],
        loc="lower center",
        ncol=3,
        frameon=False,
    )
    fig.subplots_adjust(bottom=0.2, top=0.88, wspace=0.32)


def export_review(p, folder):
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_agg import FigureCanvasAgg

    report, maps = evaluate(p, reference(p))
    report["reference"] = (
        "Calibrated tiles after cleanup, before vectorization. Sampled curves. Excludes solid ground."
    )
    (folder / "vector_review.json").write_text(
        json.dumps(report, indent=2, allow_nan=False), encoding="utf8"
    )
    fig = Figure(figsize=(6 * len(maps), 5), dpi=180)
    draw(fig, maps)
    FigureCanvasAgg(fig).print_png(str(folder / "vector_review.png"))
    fig.clear()
