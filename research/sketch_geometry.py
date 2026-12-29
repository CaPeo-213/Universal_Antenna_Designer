"""Planar CAD operations in mm. Never add a bridge to join a point contact."""

import math
from copy import deepcopy
import numpy as np
from shapely import Polygon, LineString, Point, union_all, box
from shapely.affinity import translate, rotate
from shapely.ops import nearest_points


def shape(part):
    rings = part["rings"]
    return Polygon(rings[0], rings[1:])


def polygons(g):
    if g.is_empty:
        return []
    if g.geom_type == "Polygon":
        return [g]
    return [p for child in getattr(g, "geoms", []) for p in polygons(child)]


def records(g, layer):
    out = []
    for p in sorted(polygons(g), key=lambda item: (-item.area, item.bounds)):
        if not p.is_valid or p.area < 1e-12:
            raise ValueError("Kết quả có vùng suy biến hoặc tự cắt.")
        out.append(
            dict(
                layer=layer,
                rings=[
                    [[float(x), float(y)] for x, y in path.coords[:-1]]
                    for path in [p.exterior, *p.interiors]
                ],
            )
        )
    if not out:
        raise ValueError("Kết quả không còn diện tích kim loại.")
    return out


def components(data):
    """Group exact corner contacts for rigid drag while preserving closed contours."""
    from shapely import STRtree

    parts = list(map(shape, data))
    tree = STRtree(parts)
    seen = set()
    result = []
    for seed in range(len(parts)):
        if seed in seen:
            continue
        comp = {seed}
        stack = [seed]
        while stack:
            i = stack.pop()
            for j in tree.query(parts[i], predicate="intersects"):
                j = int(j)
                if j not in comp and data[i]["layer"] == data[j]["layer"]:
                    comp.add(j)
                    stack.append(j)
        seen.update(comp)
        result.append(sorted(comp))
    return result


def replace(data, layer, removed, g, merge=True):
    """Replace selected regions in one transaction. Unrelated records stay intact."""
    removed = set(removed)
    if not g.is_valid:
        raise ValueError("Hình không hợp lệ.")
    if merge:
        hits = [
            (i, shape(q))
            for i, q in enumerate(data)
            if i not in removed and q["layer"] == layer
        ]
        touching = [(i, p) for i, p in hits if g.intersects(p)]
        if touching:
            removed.update(i for i, p in touching)
            g = union_all([g] + [p for i, p in touching])
    pos = min(removed, default=len(data))
    keep = [q for i, q in enumerate(data) if i not in removed]
    keep[pos:pos] = records(g, layer)
    return keep, pos


def primitive(kind, pts, width=1.0):
    if kind == "rect":
        (x, y), (u, v) = pts
        g = box(min(x, u), min(y, v), max(x, u), max(y, v))
    elif kind == "disk":
        g = Point(pts[0]).buffer(math.dist(*pts), quad_segs=24)
    elif kind == "trace":
        if width <= 0 or math.dist(*pts) < 1e-8:
            raise ValueError("Đường dẫn cần chiều dài và rộng dương.")
        g = LineString(pts).buffer(width / 2, cap_style="flat")
    elif kind == "poly":
        if len(pts) < 3:
            raise ValueError("Cần ít nhất 3 điểm.")
        g = Polygon(pts)
    else:
        raise ValueError("Kiểu hình không hợp lệ.")
    if not g.is_valid or g.area <= 1e-12:
        raise ValueError("Kiểm tra đường tự cắt hoặc kích thước bằng 0.")
    return g


def boolean(data, i, tool, op, merge=True, consume=None):
    layer = data[i]["layer"]
    a = shape(data[i])
    removed = {i}
    if consume is not None:
        if i == consume or data[consume]["layer"] != layer:
            raise ValueError("Chọn hai vùng khác nhau cùng mặt.")
        removed.add(consume)
    if op == "add":
        return replace(data, layer, [], tool, merge)
    if op == "union":
        g = a.union(tool)
    elif op == "subtract":
        if a.intersection(tool).area <= 1e-12:
            raise ValueError("Dụng cụ B chưa cắt vùng A.")
        g = a.difference(tool)
    elif op == "intersect":
        g = a.intersection(tool)
    elif op == "replace":
        g = tool
    else:
        raise ValueError("Phép Boolean không hợp lệ.")
    return replace(data, layer, removed, g, merge)


def drag_preview(data, indices, dx, dy, magnet=0):
    layer = data[indices[0]]["layer"]
    moved = union_all([translate(shape(data[i]), dx, dy) for i in indices])
    other = [
        shape(q) for i, q in enumerate(data) if i not in indices and q["layer"] == layer
    ]
    if other:
        near = min(other, key=moved.distance)
        if 0 < moved.distance(near) <= max(magnet, 1e-10):
            a, b = nearest_points(moved, near)
            moved = translate(moved, b.x - a.x, b.y - a.y)
    return moved, sum(moved.intersects(p) for p in other)


def shift(data, indices, dx, dy, merge=True, magnet=0):
    moved, _ = drag_preview(data, indices, dx, dy, magnet)
    return replace(data, data[indices[0]]["layer"], indices, moved, merge)


def array(data, i, n, dx, dy, angle=None, merge=True):
    if not 2 <= n <= 100:
        raise ValueError("Số phần tử từ 2 tới 100.")
    a = shape(data[i])
    if angle is None:
        if not dx and not dy:
            raise ValueError("Nhập bước lặp khác 0.")
        items = [translate(a, dx * t, dy * t) for t in range(n)]
    else:
        if not angle or any(
            abs(math.remainder(t * angle, 360)) < 1e-8 for t in range(1, n)
        ):
            raise ValueError("Bước góc làm trùng phần tử.")
        items = [rotate(a, t * angle, origin=(dx, dy)) for t in range(n)]
    g = union_all(items)
    if not merge and abs(g.area - a.area * n) > 1e-7:
        raise ValueError("Các bản sao chồng lấn.")
    if not merge and len(polygons(g)) != n:
        raise ValueError("Các bản sao chạm cạnh.")
    return replace(data, data[i]["layer"], [i], g, merge)


def corner(data, key, k, r, fillet):
    if r <= 0:
        raise ValueError("Nhập bán kính hoặc khoảng vát dương.")
    new = deepcopy(data)
    i, j = key
    path = new[i]["rings"][j]
    a, b, c = (np.array(path[t % len(path)], dtype=float) for t in (k - 1, k, k + 1))
    u, v = a - b, c - b
    l, m = np.linalg.norm(u), np.linalg.norm(v)
    u, v = u / l, v / m
    half = math.acos(float(np.clip(u @ v, -1, 1))) / 2
    if min(half, math.pi / 2 - half) < 1e-7:
        raise ValueError("Cần chọn đỉnh có góc.")
    d = r / math.tan(half) if fillet else r
    if d >= min(l, m) - 1e-8:
        raise ValueError("Kích thước vượt cạnh kề.")
    start, end = b + u * d, b + v * d
    pts = [start.tolist(), end.tolist()]
    if fillet:
        center = b + (u + v) / np.linalg.norm(u + v) * r / math.sin(half)
        first = math.atan2(*(start - center)[::-1])
        sweep = math.remainder(math.atan2(*(end - center)[::-1]) - first, 2 * math.pi)
        pts = [
            (center + r * np.array([math.cos(t), math.sin(t)])).tolist()
            for t in np.linspace(
                first, first + sweep, max(3, math.ceil(abs(sweep) * 48 / math.pi) + 1)
            )
        ]
    path[k : k + 1] = pts
    return new, i


def limit_edge(data, key, k, guide, extend):
    new = deepcopy(data)
    i, j = key
    path = new[i]["rings"][j]
    n = (k + 1) % len(path)
    a, b = np.array(path[k]), np.array(path[n])
    c, d = np.array(guide)

    def cross(u, v):
        return u[0] * v[1] - u[1] * v[0]

    den = cross(b - a, d - c)
    if abs(den) < 1e-12:
        raise ValueError("Đường chuẩn song song với cạnh.")
    t = cross(c - a, d - c) / den
    if not (t > 1 if extend else 0 < t < 1):
        raise ValueError(
            "Đường chuẩn cần cắt phần kéo dài."
            if extend
            else "Đường chuẩn cần cắt bên trong cạnh."
        )
    path[n] = (a + t * (b - a)).tolist()
    return new, i


def offset(data, key, distance, merge=True):
    i, j = key
    if not distance:
        raise ValueError("Nhập khoảng offset khác 0.")
    if not j:
        g = shape(data[i]).buffer(distance, join_style="mitre")
        return replace(data, data[i]["layer"], [i], g, merge)
    new = deepcopy(data)
    rings = new[i]["rings"]
    g = Polygon(rings[j]).buffer(distance, join_style="mitre")
    if g.is_empty or g.geom_type != "Polygon" or g.interiors:
        raise ValueError("Offset làm mất hoặc tách khe.")
    rings[j] = [list(xy) for xy in g.exterior.coords[:-1]]
    return new, i
