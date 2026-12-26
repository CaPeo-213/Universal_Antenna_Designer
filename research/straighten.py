"""Regularize short deviations on axis-aligned boundaries in pixel coordinates."""

import numpy as np
from .geometry import components, bounds
from .reconstruction import tiles


def _tracks(mask, limit):
    # Link only unambiguous edge samples with the same polarity.
    changes = np.diff(np.pad(mask.astype(np.int8), ((0, 0), (1, 1))), axis=1)
    for sign in (-1, 1):
        prev = {}
        for y, line in enumerate(changes):
            positions = set(np.flatnonzero(line == sign).tolist())
            current = {}
            for x in positions:
                near = [v for v in range(x - limit, x + limit + 1) if v in prev]
                if (
                    len(near) == 1
                    and sum(
                        i in positions
                        for i in range(near[0] - limit, near[0] + limit + 1)
                    )
                    == 1
                ):
                    path = prev.pop(near[0])
                else:
                    path = []
                path.append((y, x))
                current[x] = path
            yield from prev.values()
            prev = current
        yield from prev.values()


def _axis(mask, limit):
    out = mask.copy()
    for path in _tracks(mask, limit):
        if len(path) < 5:
            continue
        pos = np.array([p[1] for p in path])
        if np.ptp(pos) > 2 * limit:
            continue
        anchor = int(np.median(pos))
        if max(abs(pos - anchor)) > limit:
            continue
        # Do not replace two sustained levels or intentional slopes.
        if np.count_nonzero(pos == anchor) < 0.48 * len(pos):
            continue
        if np.any(
            np.convolve((pos != anchor).astype(int), np.ones(4, dtype=int), "valid")
            >= 4
        ):
            continue
        for y, x in path:
            if x == anchor or x in (0, mask.shape[1]):
                continue
            a, b = sorted((x, anchor))
            window = mask[y, max(0, a - 2) : b + 2]
            if np.count_nonzero(np.diff(window)) != 1:
                continue
            out[y, a:b] = mask[y, x - 1] if anchor > x else mask[y, x]
    return out


def _preserved(a, b):
    if bounds(a) != bounds(b):
        return False
    if np.count_nonzero(a ^ b) > 0.035 * a.sum():
        return False
    # Check correspondence of individual metal islands AND dielectric gaps.
    for p, q in ((a, b), (~np.pad(a, 1), ~np.pad(b, 1))):
        one = components(p, 1)
        two = components(q, 1)
        if len(one) != len(two):
            return False
        ids = np.zeros(q.shape, np.int32)
        for i, (_, runs) in enumerate(two, 1):
            for y, l, r in runs:
                ids[y, l:r] = i
        seen = set()
        for size, runs in one:
            hits = set()
            for y, l, r in runs:
                hits.update(ids[y, l:r].tolist())
            hits.discard(0)
            if len(hits) != 1 or seen & hits:
                return False
            seen.update(hits)
            new = two[next(iter(hits)) - 1][0]
            if abs(new - size) > max(1, 0.09 * size):
                return False
    return True


def rectify(mask, limit=1):
    if limit not in (1, 2):
        return mask
    try:
        best = rectify(mask, 1) if limit == 2 else mask
        for trans in (False, True):
            a = mask.T if trans else mask
            result = _axis(_axis(a, limit).T, limit).T
            if trans:
                result = result.T
            if len(tiles(result)) < len(tiles(best)) and _preserved(mask, result):
                best = result
        return best
    except ValueError:
        return mask


def clean(p, limit):
    if not limit:
        return p, 0
    x, y, r, b = p["crop_px"]
    q = dict(p)
    changed = 0
    for key in ("tiles_px", "back_tiles_px"):
        if key not in p:
            continue
        mask = np.zeros((b - y, r - x), bool)
        for a, c, u, v in p[key]:
            mask[c:v, a:u] = True
        out = rectify(mask, limit)
        if any(mask[j, i] != out[j, i] for i, j in p.get("feed_px", [])):
            continue
        if out is not mask:
            changed += int((out ^ mask).sum())
            q[key] = tiles(out)
    return q, changed
