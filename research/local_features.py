"""Local integer-grid edits of a calibrated planar reconstruction."""

import math
import numpy as np
from research.geometry import components, unpack, bounds, filled
from research.pdf_port import labels, pitch, endpoints
from research.reconstruction import tiles

NAMES = dict(F="Đường cấp", S="Khe kín", N="Rãnh hở", B="Nhánh dẫn", I="Miếng dẫn rời")


def keys(f):
    return tuple(f["id"] + "_" + a + "_mm" for a in "xy")


def sizes(features):
    return {k: v for f in features for k, v in zip(keys(f), f["mm"])}


def detect(p):
    m = labels(p) > 0
    result = []
    counts = {}

    def add(kind, box, anchor="center", mask=None):
        l, t, r, b = box
        counts[kind] = counts.get(kind, 0) + 1
        result.append(
            dict(
                id=f"{kind}{counts[kind]:02d}",
                kind=kind,
                box=box,
                anchor=anchor,
                mm=[(r - l) * pitch(p)[0], (b - t) * pitch(p)[1]],
                shape=None if mask is None else tiles(mask[t:b, l:r]),
            )
        )

    holes = filled(m) & ~m
    parts = components(m, 1)
    main = unpack(m.shape, parts[0][1])
    candidates = []
    for vertical in (False, True):
        a = main.T if vertical else main
        exterior = (~m) & ~holes
        if vertical:
            exterior = exterior.T
        for metal in (True, False):
            # Along a branch use the full strip. Across a notch use bounded gaps.
            for q in tiles((a if metal else exterior).T):
                l, t, r, b = [q[1], q[0], q[3], q[2]]
                if b - t < 2 or r - l < 1.5 * (b - t) or t == 0 or b == a.shape[0]:
                    continue
                if not metal:
                    # Include anti-aliased end pixels at a notch mouth/tip.
                    gap = exterior[t:b, :]
                    if (
                        l > 0
                        and gap[:, l - 1].all()
                        and a[max(0, t - 2) : t, l - 1].any()
                        and a[b : b + 2, l - 1].any()
                    ):
                        l -= 1
                    if (
                        r < a.shape[1]
                        and gap[:, r].all()
                        and a[max(0, t - 2) : t, r].any()
                        and a[b : b + 2, r].any()
                    ):
                        r += 1
                    if l and 0.25 < a[t:b, l - 1].mean() < 0.6:
                        l -= 1
                    if r < a.shape[1] and 0.25 < a[t:b, r].mean() < 0.6:
                        r += 1
                sides = [a[y, l:r].mean() for y in (t - 1, b)]
                if (metal and max(sides) > 0.12) or (not metal and min(sides) < 0.85):
                    continue
                left = a[t:b, l - 1].mean() if l else 0
                right = a[t:b, r].mean() if r < a.shape[1] else 0
                if max(left, right) < 0.6 or min(left, right) > 0.25:
                    continue
                box = [t, l, b, r] if vertical else [l, t, r, b]
                contact = any(
                    box[0] <= x < box[2] and box[1] <= y < box[3]
                    for x, y in p.get("feed_px", [])
                )
                kind = ("F" if contact else "B") if metal else "N"
                fixed_start = (left > right) == metal
                anchor = (("top", "bottom") if vertical else ("left", "right"))[
                    int(not fixed_start)
                ]
                candidates.append((kind, box, anchor))
    used = np.zeros_like(m)
    for kind, box, anchor in sorted(candidates, key=lambda v: v[0] != "F"):
        l, t, r, b = box
        if used[t:b, l:r].any():
            continue
        used[t:b, l:r] = True
        add(kind, box, anchor, m if kind != "N" else ~m)
    for kind, regions in (("S", components(holes, 4)), ("I", parts[1:])):
        for area, runs in regions:
            if area < 4:
                continue
            mask = unpack(m.shape, runs)
            add(kind, bounds(mask), mask=mask)
    # Keep the wall next to the feed stationary when varying notch width.
    for f in result:
        if f["kind"] != "N":
            continue
        l, t, r, b = f["box"]
        for feed in result:
            if feed["kind"] != "F":
                continue
            i, j, u, v = feed["box"]
            if min(r, u) > max(l, i) and (j == b or v == t):
                f["wall"] = "bottom" if j == b else "top"
            elif min(b, v) > max(t, j) and (i == r or u == l):
                f["wall"] = "right" if i == r else "left"
    return result


def topology(m):
    return len(components(m, 1)), len(
        components(np.pad(~m, 1, constant_values=True), 1)
    )


def edit(p, changes, features=None):
    features = detect(p) if features is None else features
    if set(changes) - sizes(features).keys():
        raise ValueError("Unknown PDF variable")
    m = labels(p) > 0
    out = m.copy()
    contacts = [point.copy() for point in p["feed_px"]]
    actual = {}
    touched = np.zeros_like(m)
    for f in features:
        l, t, r, b = f["box"]
        w, h = r - l, b - t

        def pixels(key, base, scale):
            value = changes.get(key, base * scale)
            if not math.isfinite(value) or value <= 0:
                raise ValueError("Invalid dimension")
            n = round(value / scale)
            if n < 1:
                raise ValueError("Below one pixel")
            if key in changes:
                actual[key] = n * scale
            return n

        W, H = [pixels(*v) for v in zip(keys(f), (w, h), pitch(p))]
        if (W, H) == (w, h):
            continue
        anchor = f["anchor"]
        x = l if anchor == "left" else r - W if anchor == "right" else l + (w - W) // 2
        y = t if anchor == "top" else b - H if anchor == "bottom" else t + (h - H) // 2
        wall = f.get("wall")
        if wall in ("left", "right"):
            x = l if wall == "left" else r - W
        if wall in ("top", "bottom"):
            y = t if wall == "top" else b - H
        if x < 0 or y < 0 or x + W > m.shape[1] or y + H > m.shape[0]:
            raise ValueError("Outside PDF crop")
        old = np.ones((h, w), bool)
        if f["shape"]:
            old[:] = False
            for i, j, u, v in f["shape"]:
                old[j:v, i:u] = True
        iy = ((np.arange(H) + 0.5) * h / H).astype(int)
        ix = ((np.arange(W) + 0.5) * w / W).astype(int)
        new = old[np.ix_(iy, ix)]
        ink = f["kind"] in ("B", "F", "I")
        before = np.zeros_like(m)
        before[t:b, l:r] = old
        after = np.zeros_like(m)
        after[y : y + H, x : x + W] = new
        overlap = after & ~before & (m == ink)
        if f["kind"] == "N":
            # One pixel at the open edge can already be exterior (rounded lip).
            if anchor == "left":
                overlap[:, l] = False
            if anchor == "right":
                overlap[:, r - 1] = False
            if anchor == "top":
                overlap[t, :] = False
            if anchor == "bottom":
                overlap[b - 1, :] = False
        if overlap.any() or (touched & (before | after)).any():
            raise ValueError("Feature collision")
        touched |= before | after
        out[before] = not ink
        out[after] = ink
        for j, (u, v) in enumerate(p["feed_px"]):
            if before[v, u]:
                contacts[j] = [
                    x + int((u - l + 0.5) * W / w),
                    y + int((v - t + 0.5) * H / h),
                ]
    if topology(out) != topology(m):
        raise ValueError("Connectivity or hole count changed")
    result = dict(p, tiles_px=tiles(out), feed_px=contacts)
    endpoints(result)
    return result, actual
