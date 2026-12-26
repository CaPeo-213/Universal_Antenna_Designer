"""Port references use pixel indices in the cropped image, independent of trial scale."""

import math
import numpy as np


def extents(p):
    x, y, r, b = p["crop_px"]
    return (
        p.get("pattern_x_mm", (r - x) / p["px_per_mm"]),
        p.get("pattern_y_mm", (b - y) / p["px_per_mm"]),
    )


def pitch(p):
    x, y, r, b = p["crop_px"]
    w, h = extents(p)
    return w / (r - x), h / (b - y)


def pixel(p, x, y):
    dx, dy = pitch(p)
    w, h = extents(p)
    return [math.floor((x + w / 2) / dx), math.floor((h / 2 - y) / dy)]


def xy(p, i, j):
    dx, dy = pitch(p)
    w, h = extents(p)
    return (round(i * dx - w / 2, 9), round(h / 2 - j * dy, 9))


def labels(p):
    from cst_engine.pdf_generation import groups

    x, y, r, b = p["crop_px"]
    out = np.zeros((b - y, r - x), dtype=np.int32)
    for label, component in enumerate(groups(p["tiles_px"]), 1):
        for idx in component:
            a, c, u, v = p["tiles_px"][idx]
            out[c:v, a:u] = label
    return out


def contact(mask, point):
    if (
        not isinstance(point, list)
        or len(point) != 2
        or any(type(v) is not int for v in point)
    ):
        raise ValueError("Tọa độ cổng PDF không hợp lệ.")
    x, y = point
    if not (0 <= x < mask.shape[1] and 0 <= y < mask.shape[0] and mask[y, x]):
        raise ValueError("Chọn điểm nằm trên kim loại.")
    return int(mask[y, x])


def endpoints(p):
    points = p.get("feed_px")
    if not isinstance(points, list) or len(points) != (1 if p["full_ground"] or p.get("back_tiles_px") else 2):
        raise ValueError("Chọn lại điểm cấp điện trên hình PDF.")
    mask = labels(p)
    first = contact(mask, points[0])
    i, j = points[0]
    h = p["substrate_height_mm"]
    if p.get("back_tiles_px") and not any(a<=i<u and c<=j<v for a,c,u,v in p["back_tiles_px"]):
        raise ValueError("Điểm cấp nằm trên khe DGS. Chọn điểm khác có kim loại ở mặt sau.")
    if p["full_ground"] or p.get("back_tiles_px"):
        x, y = xy(p, i + 0.5, j + 0.5)
        return (x, y, 0.0), (x, y, h)
    second = contact(mask, points[1])
    if first == second:
        raise ValueError("Hai đầu cổng phải thuộc hai vùng kim loại tách rời.")
    u, v = points[1]
    t = p["copper_thickness_mm"]
    z = round(h + t / 2 if p["layer"] == "top" else -t / 2, 9)
    # Trace along the dominant click direction. Never jump across another conductor.
    horizontal = abs(u - i) >= abs(v - j)
    line = mask[j, :] if horizontal else mask[:, i]
    start, end = (i, u) if horizontal else (j, v)
    sign = 1 if end > start else -1
    pos = start
    while 0 <= pos < len(line) and line[pos] == first:
        pos += sign
    left = pos
    while 0 <= pos < len(line) and line[pos] == 0:
        pos += sign
    if (
        pos == left
        or not 0 <= pos < len(line)
        or line[pos] != second
        or abs(pos - start) > abs(end - start)
    ):
        raise ValueError(
            "Chọn hai phía đối diện của khe theo X hoặc Y, không có kim loại chắn giữa."
        )

    def point(a):
        edge = a + (1 if sign < 0 else 0)
        return (*xy(p, edge, j + 0.5), z) if horizontal else (*xy(p, i + 0.5, edge), z)

    a, b = point(left), point(pos)
    if max(abs(x - y) for x, y in zip(a, b)) < 0.0001:
        raise ValueError("Khe cấp nhỏ hơn 0,0001 mm.")
    return a, b
