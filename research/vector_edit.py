"""Editable planar contours, expressed in board-centred millimetres."""

from copy import deepcopy
import math
import numpy as np
from shapely import Polygon, MultiPolygon
from .pdf_port import extents
from .vector_geometry import model, classify, polygon


def snapshot(parts):
    return [
        dict(layer=q["layer"], rings=[deepcopy(r["xy"]) for r in q["rings"]])
        for q in parts
    ]


def checked(data, *, allow_empty=False):
    if not isinstance(data, list) or not (0 if allow_empty else 1) <= len(data) <= 512:
        raise ValueError("Danh sách vùng dẫn không hợp lệ hoặc vượt 512 vùng.")
    count = 0
    for q in data:
        if (
            not isinstance(q, dict)
            or q.get("layer") not in ("top", "bottom")
            or not isinstance(q.get("rings"), list)
            or not q["rings"]
        ):
            raise ValueError("Mặt hoặc đường bao không hợp lệ.")
        for xy in q["rings"]:
            if not isinstance(xy, list) or len(xy) < 3:
                raise ValueError("Đường bao cần ít nhất ba đỉnh.")
            count += len(xy)
            if count > 500000:
                raise ValueError("Quá nhiều đỉnh.")
            for point in xy:
                if (
                    not isinstance(point, list)
                    or len(point) != 2
                    or any(
                        type(n) not in (float, int) or not -1e8 <= n <= 1e8
                        for n in point
                    )
                ):
                    raise ValueError("Tọa độ không hợp lệ.")
    return deepcopy(data)


def restore(p, base):
    data = checked(p["edited_mm"], allow_empty=True)
    original = {
        (q["layer"], tuple(map(tuple, r["xy"]))): r for q in base for r in q["rings"]
    }
    w, h = extents(p)
    pad = p["padding_mm"]
    layers = {q["layer"]: [] for q in base}
    result = []
    driven = set()
    if "parametric" in p:
        from .parametric import solve

        data, expressions, _ = solve(p["parametric"])
        driven = {(i, j) for i, j, k, d in expressions}
    for i, q in enumerate(data):
        side = q["layer"]
        if side not in layers:
            raise ValueError("Mặt không có trong thiết kế.")
        rings = []
        for j, xy in enumerate(q["rings"]):
            old = original.get((side, tuple(map(tuple, xy))))
            if old is not None and (i, j) not in driven:
                rings.append(old)
                continue
            pts = np.asarray(xy, dtype=float)
            edges = np.roll(pts, -1, axis=0) - pts
            if np.min(np.linalg.norm(edges, axis=1)) < 1e-8:
                raise ValueError("Hai đỉnh liên tiếp trùng nhau.")
            if not Polygon(pts).is_valid:
                raise ValueError("Đường bao tự cắt hoặc suy biến.")
            rings.append(
                dict(
                    xy=xy,
                    kind=classify(pts),
                    arcs=[],
                    used_px=None,
                    diagonal=int((np.abs(edges).min(axis=1) > 1e-6).sum()),
                )
            )
        geom = polygon(rings)
        a, b, c, d = geom.bounds
        if max(-a, c) > w / 2 + pad + 1e-8 or max(-b, d) > h / 2 + pad + 1e-8:
            raise ValueError("Vượt biên bo mạch. Hãy tăng Extra margin.")
        if (
            not geom.is_valid
            or geom.area <= 0
            or any(
                not Polygon(geom.exterior).contains(Polygon(hole))
                or geom.exterior.intersects(hole)
                for hole in geom.interiors
            )
        ):
            raise ValueError("Khe chạm biên, nằm ngoài vùng dẫn hoặc chồng lấn.")
        layers[side].append(geom)
        result.append(
            dict(
                layer=side,
                role="Pattern" if side == p["layer"] else "Ground",
                rings=rings,
                area_mm2=geom.area,
                tolerance_px=p["vector_tol"],
            )
        )
    for geoms in layers.values():
        if geoms and not MultiPolygon(geoms).is_valid:
            raise ValueError("Các vùng dẫn trên cùng mặt bị chồng lấn hoặc chung cạnh.")
    return result


def move_corner(xy, k, x, y, axis):
    a, b = xy[k]
    if axis:
        for idx in ((k - 1) % len(xy), (k + 1) % len(xy)):
            if abs(xy[idx][0] - a) < 1e-8:
                xy[idx][0] = x
            if abs(xy[idx][1] - b) < 1e-8:
                xy[idx][1] = y
    xy[k] = [x, y]


class Editor:
    def __init__(self, p):
        self.p = deepcopy(p)
        self.data = snapshot(model(p))
        self.merge_drag = False
        self.past = []
        self.future = []

    def parameters(self):
        return dict(self.p, edited_mm=deepcopy(self.data))

    def change(self, i, j, op, k=0, x=0, y=0, axis=False):
        if type(i) is not int or not 0 <= i < len(self.data):
            raise ValueError("Vùng dẫn không tồn tại. Chọn lại vùng.")
        selected = self.data[i]["rings"]
        if type(j) is not int or not 0 <= j < len(selected):
            raise ValueError("Đường bao hoặc khe không tồn tại. Chọn lại đường bao.")
        if type(k) is not int or not 0 <= k < len(selected[j]):
            raise ValueError("Đỉnh không tồn tại. Chọn lại đỉnh.")
        new = deepcopy(self.data)
        rings = new[i]["rings"]
        xy = rings[j]
        n = len(xy)
        nxt = (k + 1) % n
        a, b = xy[k]
        u, v = xy[nxt]
        if op == "vertex":
            move_corner(xy, k, x, y, axis)
        elif op == "length":
            if x <= 0:
                raise ValueError("Chiều dài phải dương.")
            scale = x / math.hypot(u - a, v - b)
            xx, yy = a + (u - a) * scale, b + (v - b) * scale
            if axis:
                after = (k + 2) % n
                if abs(xy[after][0] - u) < 1e-8:
                    xy[after][0] = xx
                if abs(xy[after][1] - v) < 1e-8:
                    xy[after][1] = yy
            xy[nxt] = [xx, yy]
        elif op == "insert":
            xy.insert(k + 1, [(a + u) / 2, (b + v) / 2])
        elif op == "remove":
            xy.pop(k)
        elif op == "delete":
            if j:
                rings.pop(j)
            else:
                new.pop(i)
        elif op == "size":
            if not j or min(x, y) <= 0:
                raise ValueError("Chọn khe kín và nhập W, H dương.")
            left, low, right, high = Polygon(xy).bounds
            cx, cy = (left + right) / 2, (low + high) / 2
            rings[j] = [
                [cx + (px - cx) * x / (right - left), cy + (py - cy) * y / (high - low)]
                for px, py in xy
            ]
        elif op == "offset":
            for ring in ([xy] if j else rings):
                for point in ring:
                    point[0] += x
                    point[1] += y
        else:
            raise ValueError("Thao tác không hợp lệ.")
        self.accept_geometry(new, op in ("vertex", "offset", "length"))

    def cad(self, key, k, op, **kwargs):
        from .cad_geometry import transform

        self.accept_geometry(
            transform(self.data, key, k, op, **kwargs), op in ("edge", "group", "angle")
        )

    def accept_geometry(self, new, dragging=False):
        if dragging and self.merge_drag:
            from .sketch_geometry import components, shape, records, union_all

            merged = []
            for indices in components(new):
                parts = [shape(new[i]) for i in indices]
                if len(indices) == 1 or not all(g.is_valid for g in parts):
                    merged.extend(new[i] for i in indices)
                else:
                    merged.extend(records(union_all(parts), new[indices[0]]["layer"]))
            new = merged
        if new == self.data:
            return
        model(dict(self.p, edited_mm=new))
        self.past = (self.past + [self.data])[-30:]
        self.future.clear()
        self.data = new

    def undo(self):
        if self.past:
            self.future.append(self.data)
            self.data = self.past.pop()

    def redo(self):
        if self.future:
            self.past.append(self.data)
            self.data = self.future.pop()
