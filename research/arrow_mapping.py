"""Locate axis-aligned dimension lines in the uncropped PDF figure."""

from PIL import Image
import numpy as np
from .equation_ocr import spans
from .math_ocr import number


def strokes(im, contrast=False):
    rgb = np.asarray(im.convert("RGB"), dtype=np.int16)
    v = rgb.max(2)
    dark = (v < 57) | ((v < 216) & (np.ptp(rgb, axis=2) < 29))
    if contrast:
        bg = np.median(np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]), axis=0)
        dark = np.max(abs(rgb - bg), axis=2) > 45
    collected = []
    for axis, mask in enumerate((dark, dark.T)):
        # Cover small slopes, compression gaps and anti-aliased lines.
        pad = np.pad(mask, ((2, 2), (0, 0)))
        rows = np.logical_or.reduce([pad[i : i + len(mask)] for i in range(5)])
        rows[:, 1:-1] |= rows[:, :-2] & rows[:, 2:]
        for k, row in enumerate(rows):
            for lo, hi in spans(row).tolist():
                if hi - lo < 15:
                    continue
                support = mask[max(0, k - 2) : k + 3, lo:hi].mean()
                if support > 0.90:
                    continue
                collected.append((axis, k, lo, hi))
    keep = []
    for a, k, l, r in sorted(collected, key=lambda v: v[2] - v[3]):
        if any(
            a == ax and abs(k - y) <= 5 and x - 4 <= l and r <= u + 4
            for ax, y, x, u in keep
        ):
            continue
        keep.append((a, k, l, r))
    yield from keep


def locate(item, lines):
    x, y, r, b = item["box"]
    height = max(8, b - y)
    best = None
    for axis, pos, lo, hi in lines:
        center, base = ((x + r) / 2, (y + b) / 2)[:: (-1 if axis else 1)]
        delta = abs(base - pos)
        if delta > max(60, 3.7 * height):
            continue
        length = hi - lo
        mid = abs((lo + hi) / 2 - center)
        if mid > max(9, length * 0.34):
            continue
        if length < height * 1.15:
            continue
        margin = (r - x) / 2 if axis else height / 2
        score = (
            max(0, delta - margin) / height
            + mid / max(height, length * 0.23)
            + max(0, 1.35 - length / height)
        )
        if delta < margin:
            score += 2
        if not axis and length < r - x:
            score += 3
        if delta < 0.45 * height:
            score += 2
        if best is None or score < best[0]:
            best = (score, axis, pos, lo, hi)
    return best


def targets(g, mask, axis, start, end, pos):
    """Compare endpoints to part outlines, then local horizontal / vertical runs."""
    best = None
    for part in g["parts"]:
        l, t, r, b = part["box"]
        if axis:
            l, t, r, b = t, l, b, r
        length = end - start
        distance = max(0, t - pos, pos - b)
        if distance > max(42, 0.4 * length):
            continue
        tol = max(10 if part["role"] == "Feed" else 6, 0.069 * length)

        def consider(a, z, y, whole):
            nonlocal best
            err = max(abs(a - start), abs(z - end))
            if err > tol:
                return
            score = (
                err / tol + abs(y - pos) / max(20, length) + (0.45 if not whole else 0)
            )
            if best is None or score < best[0]:
                best = (
                    score,
                    dict(
                        part_id=part["id"],
                        role=part["role"],
                        axis="XY"[axis],
                        whole=whole,
                        segment=[int(a), int(y), int(z)],
                        pixels=int(z - a),
                    ),
                )

        consider(l, r, min(b - 1, max(pos, t)), True)
        if (
            part["role"] not in ("Patch", "Feed", "Arm", "Ground")
            or start < l - tol
            or end > r + tol
        ):
            continue
        indexed = mask.T if axis else mask
        for y in range(max(t, pos - 50), min(b, pos + 51)):
            for a, z in spans(indexed[y] == part["id"]).tolist():
                consider(a, z, y, False)
        # A dimension can point to a shoulder of an otherwise continuous trace.
        low = max(t, pos - 48)
        high = min(b, pos + 49)
        if high > low:
            section = indexed[low:high] == part["id"]
            changes = np.diff(np.pad(section.astype("int8"), ((0, 0), (1, 1))), axis=1)
            ticks = np.flatnonzero(
                (np.abs(changes).sum(0) >= 3)
                | (np.abs(np.diff(section.sum(0), prepend=0, append=0)) >= 4)
            )
            if len(ticks):
                a, z = [int(ticks[np.argmin(abs(ticks - v))]) for v in (start, end)]
                if a < z and max(abs(a - start), abs(z - end)) <= max(tol, 10):
                    occupancy = section[:, a:z].mean(1)
                    occupied = np.flatnonzero(occupancy > 0.78)
                    if len(occupied):
                        y = min(
                            (low + int(v) for v in occupied), key=lambda y: abs(y - pos)
                        )
                        tol = max(tol, 10)
                        consider(a, z, y, False)
    return best[1] if best else None


def map_arrows(data, out):
    cache = {}
    result = []
    for i, item in enumerate(data["math_ocr"]["items"]):
        if item["kind"] != "number":
            continue
        parsed = number(item.get("corrected") or item["raw"])
        if not parsed:
            continue
        page = data["pages"][item["page"] - 1]
        src = next((f for f in page["figures"] if f["png"] == item["image"]), None)
        if not src:
            continue
        box = src["bbox"]
        name = item["image"]
        key = (name, tuple(item["size"]), bool(item.get("native")))
        if key not in cache:
            with Image.open(out / name) as im:
                cache[key] = list(strokes(im.resize(item["size"]), key[-1]))
        stroke = locate(item, cache[key])
        if not stroke:
            continue
        score, a, pos, lo, hi = stroke
        for j, g in enumerate(data["geometry"]["figures"]):
            if not g.get("mask") or g["page"] != item["page"]:
                continue
            rect = g["pdf_box"]
            if g["source"] != name and (
                g["method"] != "panel"
                or any(
                    rect[k] < box[k] - 1 or rect[k + 2] > box[k + 2] + 1 for k in (0, 1)
                )
            ):
                continue

            def project(v, k):
                f = box[k] + v * (box[k + 2] - box[k]) / item["size"][k]
                return round(
                    (f - rect[k]) * g["analysis_size_px"][k] / (rect[k + 2] - rect[k])
                )

            start, end, p = project(lo, a), project(hi, a), project(pos, 1 - a)
            if (
                start < -12
                or end > g["analysis_size_px"][a] + 12
                or p < -45
                or p > g["analysis_size_px"][1 - a] + 45
            ):
                continue
            with Image.open(out / g["mask"]) as im:
                hit = targets(g, np.asarray(im), a, start, end, p)
            if hit:
                result.append(
                    dict(
                        hit,
                        ocr=i,
                        index=j,
                        page=g["page"],
                        figure=g["figure"],
                        source="Drawing",
                        value=parsed[0],
                        unit=item.get("unit") or parsed[1],
                        raw=item["raw"],
                        line=[start, p, end],
                        score=round(score, 3),
                    )
                )
    return result
