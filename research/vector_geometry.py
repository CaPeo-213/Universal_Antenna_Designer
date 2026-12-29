"""Topology-checked contours in pixels; model coordinates in millimetres, Y up."""

import math
from functools import lru_cache
import numpy as np
from shapely import box, union_all, Polygon, MultiPolygon, Point
from shapely.geometry.polygon import orient
from shapely.errors import GEOSException
from .pdf_port import pitch, extents


def fit_circle(pts):
    x, y = pts.T
    sol, _, rank, _ = np.linalg.lstsq(
        np.column_stack((2 * x, 2 * y, np.ones(len(x)))), x * x + y * y, rcond=None
    )
    if rank < 3:
        return None
    c = sol[:2]
    ds = np.linalg.norm(pts - c, axis=1)
    return c, float(ds.mean()), float(np.max(abs(ds - ds.mean())))


def classify(pts):
    """Count reflex corners of a simple orthogonal slot in any quarter turn."""
    poly = orient(Polygon(pts))
    a = np.asarray(poly.exterior.coords)[:-1]
    v = np.roll(a, -1, axis=0) - a
    if np.any(np.min(abs(v), axis=1) > 1.0e-6):
        return "polygon"
    w = np.roll(v, 1, axis=0)
    idx = np.where(w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0] < 0)[0]
    if len(a) == 4:
        return "rectangle"
    if len(a) == 6 and len(idx) == 1:
        return "L"
    if len(a) == 8 and len(idx) == 2 and (idx[1] - idx[0]) in (1, 7):
        return "U"
    return "polygon"


def curve(pts, tol):
    # Only fit sustained smooth turns. Preserve the joints of rectilinear fractals.
    if len(pts) < 6 or not tol:
        return pts, []
    edges = np.roll(pts, -1, axis=0) - pts
    headings = np.arctan2(edges[:, 1], edges[:, 0])
    turns = (headings - np.roll(headings, 1) + np.pi) % (2 * np.pi) - np.pi
    start = int(np.argmax(abs(turns)))
    a = np.roll(pts, -start, axis=0)
    turns = np.roll(turns, -start)
    a = np.vstack([a, a[0]])
    out = [a[0]]
    arcs = []
    i = 0
    while i < len(a) - 1:
        j = i + 1
        while (
            j < len(a) - 1
            and 0.02 < abs(turns[j]) < 0.93
            and turns[j] * turns[i + 1] > 0
        ):
            j += 1
        if j - i >= 4:
            sub = a[i : j + 1]
            fit = fit_circle(sub)
            if fit:
                c, r, err = fit
                theta = np.unwrap(np.arctan2(sub[:, 1] - c[1], sub[:, 0] - c[0]))
                sweep = theta[-1] - theta[0]
                if r >= 5 and err <= tol * 0.85 and 1.05 <= abs(sweep) < 6.27:
                    # Exact endpoints and a centre on the perpendicular bisector.
                    d = sub[-1] - sub[0]
                    c = c - d * np.dot(c - (sub[0] + sub[-1]) / 2, d) / np.dot(d, d)
                    r = float(np.linalg.norm(sub[0] - c))
                    angle = np.unwrap(np.arctan2(sub[:, 1] - c[1], sub[:, 0] - c[0]))
                    sweep = float(angle[-1] - angle[0])
                    if max(abs(np.linalg.norm(sub - c, axis=1) - r)) <= tol and r >= 5:
                        n = max(
                            5, math.ceil(abs(sweep) / (2 * math.acos(1 - 0.06 / r)))
                        )
                        t = np.linspace(angle[0], angle[-1], n + 1)
                        arcs.append(
                            dict(
                                start=len(out) - 1,
                                end=len(out) + n - 1,
                                center=c.tolist(),
                                radius=r,
                                sweep=sweep,
                            )
                        )
                        out.extend(
                            c + r * np.column_stack([np.cos(t[1:-1]), np.sin(t[1:-1])])
                        )
                        out.append(sub[-1])
                        i = j
                        continue
        i += 1
        out.append(a[i])
    return np.array(out[:-1]), arcs


def corners(xy):
    v = np.roll(xy, -1, axis=0) - xy
    w = np.roll(v, 1, axis=0)
    return xy[abs(w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0]) > 1.0e-9]


def snap(pts, tol):
    if tol < 1:
        return pts
    out = pts.copy()
    for axis in (0, 1):
        for i in range(len(out)):
            j = (i + 1) % len(out)
            if not 0 < abs(out[i, axis] - out[j, axis]) <= tol:
                continue
            if abs(out[i, 1 - axis] - out[j, 1 - axis]) < 4:
                continue
            # Shift a near-orthogonal edge only between transverse neighbours.
            if (
                abs(out[i - 1, axis] - out[i, axis]) < 2
                or abs(out[(j + 1) % len(out), axis] - out[j, axis]) < 2
            ):
                continue
            out[i, axis] = out[j, axis] = (out[i, axis] + out[j, axis]) / 2
    candidate = Polygon(out)
    return out if candidate.is_valid else pts


def segment_arc(ref, tol):
    # A long chord and an ordered set of points at nearly constant radius.
    v = np.roll(ref, -1, axis=0) - ref
    length = np.linalg.norm(v, axis=1)
    i = int(np.argmax(length))
    if length[i] < 0.2 * length.sum():
        return None
    a = np.roll(ref, -i - 1, axis=0)
    axis = a[-1] - a[0]
    normal = np.array([-axis[1], axis[0]]) / length[i]
    mid = (a[0] + a[-1]) / 2
    rhs = np.sum((a - mid) ** 2, axis=1) - (length[i] / 2) ** 2
    t = 2 * ((a - mid) @ normal)
    if t @ t < 1.0e-9:
        return None
    c = mid + normal * ((t @ rhs) / (t @ t))
    radius = float(np.linalg.norm(a[0] - c))
    if radius < 6 or max(abs(np.linalg.norm(a - c, axis=1) - radius)) > tol:
        return None
    angles = np.unwrap(np.arctan2(a[:, 1] - c[1], a[:, 0] - c[0]))
    sweep = float(angles[-1] - angles[0])
    if not 0.9 < abs(sweep) < 5.7:
        return None
    count = max(6, math.ceil(abs(sweep) / (2 * math.acos(1 - 0.05 / radius))))
    angle = np.linspace(angles[0], angles[-1], count + 1)
    pts = c + radius * np.column_stack([np.cos(angle), np.sin(angle)])
    pts[0] = a[0]
    pts[-1] = a[-1]
    return dict(
        kind="arc-segment",
        xy=pts.tolist(),
        diagonal=int(min(abs(axis)) > 0),
        arcs=[dict(start=0, end=count, center=c.tolist(), radius=radius, sweep=sweep)],
    )


def ring(raw, tol, circular):
    ref = corners(np.asarray(raw.coords)[:-1])
    length = np.linalg.norm(np.roll(ref, -1, axis=0) - ref, axis=1)
    start = np.argmax(np.minimum(length, np.roll(length, 1)))
    original = Polygon(np.roll(ref, -int(start), axis=0))
    simple = original.simplify(tol, preserve_topology=True)
    pts = corners(np.asarray(simple.exterior.coords)[:-1])
    if tol and circular and len(ref) >= 16:
        arc = segment_arc(ref, tol)
        if arc:
            return arc
        fit = fit_circle(ref)
        if fit:
            c, r, err = fit
            if (
                r >= 6
                and err <= tol
                and abs(math.pi * r * r / original.area - 1) < 0.03
            ):
                n = max(48, math.ceil(math.pi / math.acos(1 - 0.04 / r)))
                a = np.linspace(0, 2 * math.pi, n, endpoint=False)
                pts = c + r * np.column_stack([np.cos(a), np.sin(a)])
                return dict(
                    kind="circle",
                    xy=pts.tolist(),
                    center=c.tolist(),
                    radius=r,
                    arcs=[],
                    diagonal=0,
                )
    pts = snap(pts, tol)
    kind = classify(pts)
    pts, arcs = curve(pts, tol)
    skip = {i for a in arcs for i in range(a["start"], a["end"])}
    diag = sum(
        1
        for i, d in enumerate(np.roll(pts, -1, axis=0) - pts)
        if i not in skip and min(abs(d)) > 1e-6
    )
    return dict(kind=kind, xy=pts.tolist(), arcs=arcs, diagonal=diag)


def polygon(rings):
    return Polygon(rings[0]["xy"], [r["xy"] for r in rings[1:]])


def acceptable(old, new, tol):
    if not new.is_valid or new.is_empty or len(new.interiors) != len(old.interiors):
        return False
    if old.symmetric_difference(new).area > old.area * 0.045:
        return False
    for a, b in zip([old.exterior, *old.interiors], [new.exterior, *new.interiors]):
        if a.hausdorff_distance(b) > tol + 0.001:
            return False
        if abs(Polygon(b).area / Polygon(a).area - 1) > 0.085:
            return False
    return True


@lru_cache(maxsize=18)
def trace(rectangles, tolerance, circular):
    a = np.asarray(rectangles)
    src = union_all(box(*a.T))
    polys = list(src.geoms) if src.geom_type == "MultiPolygon" else [src]
    if len(polys) > 256:
        raise ValueError("Quá nhiều vùng rời. Kiểm tra vùng cắt và nhiễu.")
    for max_tol in (tolerance, 0):
        result = []
        for poly in polys:
            for tol in dict.fromkeys([max_tol, max_tol * 0.9, max_tol * 0.65, 0]):
                rings = []
                for path in [poly.exterior, *poly.interiors]:
                    v = ring(path, tol, circular)
                    v["used_px"] = tol
                    if not acceptable(Polygon(path), polygon([v]), tol):
                        v = ring(path, 0, circular)
                        v["used_px"] = 0
                    rings.append(v)
                candidate = polygon(rings)
                if acceptable(poly, candidate, tol):
                    result.append((rings, tol))
                    break
            else:
                raise ValueError("Contour validation failed")
        final = MultiPolygon([polygon(rs) for rs, _ in result])
        if final.is_valid and all(
            polygon(rs).covers(poly.representative_point())
            for poly, (rs, _) in zip(polys, result)
        ):
            return result
    raise ValueError("Vectorization would join independent conductors.")


def _bounds(ring):
    return Polygon(ring["xy"]).bounds


def _order_fresh(parts):
    """GEOS collection order is unspecified. Never reorder saved user edits."""
    for part in parts:
        rings = part["rings"]
        rings[1:] = sorted(rings[1:], key=_bounds)
        for r in rings:
            if r["kind"] != "rectangle" or r["arcs"]:
                continue
            # Start at the upper right, then travel left in board coordinates.
            pts = r["xy"]
            start = max(range(len(pts)), key=lambda n: (pts[n][1], pts[n][0]))
            pts = pts[start:] + pts[:start]
            if not Polygon(pts).exterior.is_ccw:
                pts = pts[:1] + pts[:0:-1]
            r["xy"] = pts
    return sorted(parts, key=lambda q: (
        q["role"] != "Pattern", -round(q["area_mm2"], 10), _bounds(q["rings"][0])
    ))


def model(p):
    dx, dy = pitch(p)
    width, height = extents(p)
    tol = p.get("vector_tol", 1.0)

    def mm(a):
        return [a[0] * dx - width / 2, height / 2 - a[1] * dy]

    result = []
    for key, side in [("tiles_px", p["layer"]), ("back_tiles_px", "bottom")]:
        if key not in p:
            continue
        if "fractal_recipe" in p and "edited_mm" in p:
            # The analytic contours are authoritative. A rasterized fractal can
            # have touching pixels or thin branches that cannot be vectorized.
            result.append(dict(layer=side,rings=[]))
            continue
        same = math.isclose(dx, dy, rel_tol=1e-8)
        try:
            parts = trace(tuple(map(tuple, p[key])), tol, same)
        except GEOSException as exc:
            raise ValueError("Invalid planar geometry") from exc
        for rings, actual in parts:
            scaled = []
            for r in rings:
                v = dict(r, xy=list(map(mm, r["xy"])))
                if "center" in r:
                    v.update(center=mm(r["center"]), radius=r["radius"] * dx)
                v["arcs"] = (
                    [
                        dict(
                            a,
                            center=mm(a["center"]),
                            radius=a["radius"] * dx,
                            sweep=-a["sweep"],
                        )
                        for a in r["arcs"]
                    ]
                    if same
                    else []
                )
                scaled.append(v)
            shape = polygon(scaled)
            if not shape.is_valid:
                raise ValueError("Vector scale creates invalid polygon")
            result.append(
                dict(
                    layer=side,
                    role="Pattern" if key == "tiles_px" else "Ground",
                    tolerance_px=actual,
                    rings=scaled,
                    area_mm2=shape.area,
                )
            )
    if "fractal_recipe" not in p:
        result = _order_fresh(result)
    if "edited_mm" in p:
        from .vector_edit import restore
        result = restore(p, result)
    if p.get("feed_px"):
        from .pdf_port import endpoints

        for x, y, z in endpoints(p):
            side = "bottom" if z <= 0 else "top"
            if side == "bottom" and p["full_ground"]:
                continue
            if not any(
                q["layer"] == side and polygon(q["rings"]).distance(Point(x, y)) < 1e-7
                for q in result
            ):
                raise ValueError(
                    "Cổng rời khỏi kim loại. Giảm dung sai hoặc chọn lại cổng."
                )
    return result


def stats(parts):
    rings = [r for q in parts for r in q["rings"]]
    holes = [r for q in parts for r in q["rings"][1:]]
    return dict(
        islands=len(parts),
        holes=len(holes),
        vertices=sum(len(r["xy"]) for r in rings),
        diagonal=sum(r["diagonal"] for r in rings),
        arcs=sum(len(r["arcs"]) for r in rings),
        circles=sum(r["kind"] == "circle" for r in rings),
        U=sum(r["kind"] == "U" for r in holes),
        L=sum(r["kind"] == "L" for r in holes),
        exact_fallback=sum(r["used_px"] == 0 for r in rings),
    )


def preview(g, out):
    """Trace a view even when the paper has not supplied a physical scale."""
    if not g.get("mask"):
        return
    from .reconstruction import tiles, ROLES
    from PIL import Image, ImageDraw
    import json

    try:
        with Image.open(out / g["mask"]) as im:
            mask = np.isin(
                np.asarray(im), [p["id"] for p in g["parts"] if p["role"] in ROLES]
            )
        rects = tiles(mask)
        if not 1 <= len(rects) <= 4096:
            return
        parts = [
            dict(rings=r, tolerance_px=a)
            for r, a in trace(tuple(map(tuple, rects)), 1.1, True)
        ]
        h, w = mask.shape
        image = Image.new("RGB", (w * 2, h * 2), "#eff4fa")
        pen = ImageDraw.Draw(image)
        for obj in parts:
            for i, r in enumerate(obj["rings"]):
                xy = [(round(x * 2), round(y * 2)) for x, y in r["xy"]]
                color = (
                    "#0e7490"
                    if not i
                    else "#ce3953" if r["kind"] in ("U", "L") else "#c17a10"
                )
                pen.line(xy + xy[:1], fill=color, width=2)
        info = stats(parts)
        base = g["source"][:-4] + "_vector"
        image.save(out / (base + ".png"))
        (out / (base + ".json")).write_text(
            json.dumps(
                dict(
                    units="pixel", origin="top left", y="down", parts=parts, stats=info
                ),
                allow_nan=False,
            ),
            encoding="utf8",
        )
        g.update(vector_image=base + ".png", vector_stats=info)
    except (ValueError, ArithmeticError, GEOSException) as exc:
        g["notes"].append("Vector review • " + str(exc))
