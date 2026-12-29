"""Board-space CAD primitives. Angles in degrees, positive counterclockwise."""

import math
from copy import deepcopy


def bearing(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def signed(deg):
    return math.remainder(deg, 360.0)


def endpoint(a, length, deg):
    if not math.isfinite(length) or length < 1e-9 or not math.isfinite(deg):
        raise ValueError("Góc hoặc chiều dài không hợp lệ.")
    if deg % 90 == 0:
        ux, uy = ((1, 0), (0, 1), (-1, 0), (0, -1))[int(deg // 90) % 4]
    else:
        rad = math.radians(deg)
        ux, uy = math.cos(rad), math.sin(rad)
    return [a[0] + length * ux, a[1] + length * uy]


class AngleLatch:
    """Different entry and release bands avoid flickering at a snap boundary."""

    def __init__(self):
        self.lock = None

    def update(self, deg, band=4.0, enabled=True):
        deg = signed(deg)
        if not enabled:
            self.lock = None
            return deg
        if self.lock is not None and abs(signed(deg - self.lock)) <= band * 2:
            return self.lock
        nearest = round(deg / 90) * 90
        self.lock = nearest if abs(deg - nearest) <= band else None
        return deg if self.lock is None else self.lock


def grid_point(pt, pitch):
    if not pitch > 0:
        raise ValueError("Bước lưới phải dương.")
    return [round(c / pitch) * pitch for c in pt]


def slot(kind, pts):
    if kind == "polygon":
        if len(pts) < 3:
            raise ValueError("Cần ít nhất ba đỉnh để khép khe.")
        return [list(pt) for pt in pts]
    (x, y), (u, v) = pts
    if kind == "box":
        if min(abs(x - u), abs(y - v)) < 1e-8:
            raise ValueError("Khe phải có cả chiều rộng và chiều cao.")
        return [[x, y], [u, y], [u, v], [x, v]]
    if kind == "circle":
        return [
            endpoint((x, y), math.hypot(u - x, v - y), n * 360 / 96) for n in range(96)
        ]
    raise ValueError("Kiểu khe không hợp lệ.")


def translate(rings, x, y):
    for ring in rings:
        for p in ring:
            p[0] += x
            p[1] += y


def transform(data, key, k, op, x=0.0, y=0.0, selected=(), points=()):
    new = deepcopy(data)
    i, j = key
    rings = new[i]["rings"]
    ring = rings[j]
    nxt = (k + 1) % len(ring)
    if op == "angle":
        ring[nxt] = endpoint(ring[k], math.dist(ring[k], ring[nxt]), x)
    elif op == "edge":
        translate([[ring[k], ring[nxt]]], x, y)
    elif op == "group":
        if not selected:
            raise ValueError("Giữ Shift và nhấp để chọn các đỉnh.")
        for a, b, c in set(selected):
            if not (
                0 <= a < len(new)
                and new[a]["layer"] == new[i]["layer"]
                and 0 <= b < len(new[a]["rings"])
                and 0 <= c < len(new[a]["rings"][b])
            ):
                raise ValueError("Chọn lại các đỉnh trên cùng mặt.")
            translate([[new[a]["rings"][b][c]]], x, y)
    elif op == "copy":
        if j:
            dup = deepcopy(ring)
            translate([dup], x, y)
            rings.append(dup)
        else:
            dup = deepcopy(new[i])
            translate(dup["rings"], x, y)
            new.append(dup)
    elif op in ("mirror_x", "mirror_y"):
        d = int(op == "mirror_x")
        for part in new:
            for path in part["rings"]:
                for p in path:
                    p[d] = -p[d]
    elif op in ("box", "polygon", "circle"):
        rings.append(slot(op, points))
    else:
        raise ValueError("Thao tác CAD không hợp lệ.")
    return new
