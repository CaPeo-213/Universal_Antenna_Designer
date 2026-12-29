"""Fractal Pro: single connected planar conductors on a grounded board."""

import math
import hashlib
import json
from pathlib import Path
import numpy as np
from shapely import Polygon, Point, LineString, box, contains_xy, union_all
from shapely.affinity import scale, translate

from research.new_sketch import board
from research.reconstruction import design, tiles
from research.sketch_geometry import records
from research.pdf_port import pixel

LIMITS = {
    "Sierpinski": 5,
    "Koch": 4,
    "Minkowski": 3,
    "Hilbert": 5,
    "Peano": 3,
    "Cantor": 5,
    "Vicsek": 3,
    "Custom": 3,
}
TRACES = {"Minkowski", "Hilbert", "Peano"}
DEFAULTS = dict(
    kind="Sierpinski",
    order=2,
    ratio=1.0,
    span=30.0,
    width=0.24,
    margin=4.0,
    mask="000010000",
    frequency_ghz=3.8,
    substrate="FR4",
    epsilon_r=4.3,
    tan_delta=0.02,
    substrate_height_mm=1.6,
    copper_thickness_mm=0.035,
    feed=None,
    ohms=50.0,
)
N = 600


def options(raw):
    if not isinstance(raw, dict) or set(raw) - set(DEFAULTS):
        raise ValueError("Cấu hình Fractal Pro không hợp lệ.")
    s = dict(DEFAULTS, **raw)
    k = s["kind"]
    if (
        not isinstance(k, str)
        or k not in LIMITS
        or type(s["order"]) != int
        or not 1 <= s["order"] <= LIMITS[k]
    ):
        raise ValueError("Kiểm tra loại fractal và cấp lặp.")
    for name, lo, hi in [
        ("ratio", 0.7, 1),
        ("span", 1, 500),
        ("width", 0.01, 10),
        ("margin", 0.1, 100),
        ("frequency_ghz", 0.1, 60),
        ("epsilon_r", 1, 25),
        ("tan_delta", 0, 1),
        ("substrate_height_mm", 0.01, 10),
        ("copper_thickness_mm", 0.001, 1),
        ("ohms", 1, 1000),
    ]:
        x = s[name]
        if type(x) not in (int, float) or not lo <= x <= hi:
            raise ValueError(f"{name} ngoài phạm vi {lo} đến {hi}.")
    if (
        not isinstance(s["substrate"], str)
        or not 1 <= len(s["substrate"].strip()) <= 120
    ):
        raise ValueError("Tên điện môi không hợp lệ.")
    mask = s["mask"]
    if (
        not isinstance(mask, str)
        or len(mask) != 9
        or set(mask) - set("01")
        or mask.count("1") in (0, 9)
    ):
        raise ValueError("Chọn từ 1 đến 8 ô để khoét.")
    pt = s["feed"]
    if pt is not None and (
        not isinstance(pt, list)
        or len(pt) != 2
        or any(type(x) not in (int, float) or not -500 <= x <= 500 for x in pt)
    ):
        raise ValueError("Tọa độ cấp nguồn không hợp lệ.")
    return s


def hilbert(order):
    pts = [(0, 0)]
    for i in range(order):
        n = 2**i
        pts = (
            [(y, x) for x, y in pts]
            + [(x, y + n) for x, y in pts]
            + [(x + n, y + n) for x, y in pts]
            + [(2 * n - 1 - y, n - 1 - x) for x, y in pts]
        )
    return pts


def peano(order):
    pts = [(0, 0)]
    for j in range(order):
        n = 3**j
        pts = [
            (u * n + (n - 1 - x if v % 2 else x), v * n + (n - 1 - y if u % 2 else y))
            for v in range(3)
            for u in (range(2, -1, -1) if v % 2 else range(3))
            for x, y in pts
        ]
    return pts


def curve(kind, n, r):
    if kind == "Minkowski":
        segments = [1 + 0j]
        for _ in range(n):
            segments = [
                d * q / 4
                for d in segments
                for q in (1, 1j * r, 1, -1j * r, -1j * r, 1, 1j * r, 1)
            ]
        z = np.cumsum([0j] + segments)
        return LineString(zip(z.real, z.imag))
    base = 2 if kind == "Hilbert" else 3
    pts = hilbert(n) if base == 2 else peano(n)
    # Recursively shrink each sub-grid about its centre and retain the joins.
    step = r / base
    loc = [
        sum((v // base ** (n - i - 1) % base) * step**i for i in range(n))
        for v in range(base**n)
    ]
    return LineString([(loc[x], loc[y]) for x, y in pts])


def snowflake(n, r):
    z = [0j, 1 + 0j, 0.5 + math.sqrt(3) * 0.5j, 0j]
    for _ in range(n):
        out = []
        for a, b in zip(z, z[1:]):
            v = (b - a) / 3
            out.extend([a, a + v, a + v * (1.5 - 0.5j * math.sqrt(3) * r), a + 2 * v])
        z = out + [z[0]]
    return Polygon([(a.real, a.imag) for a in z])


def gasket(n, r):
    tri = Polygon([(0, 0), (1, 0), (0.5, math.sqrt(3) / 2)])
    holes = []

    def cut(p, depth):
        if not depth:
            return
        a = np.asarray(p.exterior.coords[:-1])
        inner = Polygon((a + np.roll(a, -1, axis=0)) / 2)
        holes.append(scale(inner, 0.88, 0.88, origin="centroid"))
        for vertex in a:
            cut(scale(p, 0.5 * r, 0.5 * r, origin=tuple(vertex)), depth - 1)

    cut(tri, n)
    return tri - union_all(holes)


def carved(kind, n, r, mask):
    holes = []

    def visit(x, y, w, h, depth):
        if not depth:
            return
        if kind == "Cantor":
            holes.append(box(x - 0.13 * w, y - 0.4 * h, x + 0.13 * w, y + 0.4 * h))
            for sign in (-1, 1):
                visit(x + sign * w / 3, y, w * r / 3, h * 0.91, depth - 1)
            return
        for i, bit in enumerate(mask):
            u, v = x + (i % 3 - 1) * w / 3, y + (1 - i // 3) * h / 3
            if bit == "1":
                holes.append(
                    box(u - w * 0.127, v - h * 0.127, u + w * 0.127, v + h * 0.127)
                )
            else:
                visit(u, v, w * r / 3, h * r / 3, depth - 1)

    visit(0, 0, 1, 1, n)
    return box(-0.5, -0.5, 0.5, 0.5) - union_all(holes)


def geometry(raw):
    s = options(raw)
    k, n, r = s["kind"], s["order"], s["ratio"]
    span = s["span"]
    if k in TRACES:
        g = curve(k, n, r)
    elif k == "Koch":
        g = snowflake(n, r)
    elif k == "Sierpinski":
        g = gasket(n, r)
    else:
        g = carved(k, n, r, "101000101" if k == "Vicsek" else s["mask"])
    a, b, c, d = g.bounds
    unit = span / max(c - a, d - b)
    g = scale(translate(g, -(a + c) / 2, -(b + d) / 2), unit, unit, origin=(0, 0))
    if k in TRACES:
        width = s["width"]
        if not g.is_simple or width >= g.minimum_clearance * 0.95:
            raise ValueError(
                "Các nhánh quá gần. Giảm rộng nét, giảm cấp lặp hoặc tăng kích thước."
            )
        g = g.buffer(width / 2, cap_style=3, join_style=2)
        if g.geom_type != "Polygon" or len(g.interiors):
            raise ValueError("Nét chạm nhau. Giảm rộng nét.")
    if g.geom_type != "Polygon" or g.is_empty or not g.is_valid:
        raise ValueError("Hình học không liên thông.")
    return g


def build(raw):
    s = options(raw)
    g = geometry(s)
    a, b, c, d = g.bounds
    w, h = c - a + 2 * s["margin"], d - b + 2 * s["margin"]
    data = board(w, h, w, h)
    axis = (np.arange(N) + 0.5) / N - 0.5
    from shapely import prepare

    prepare(g)
    copper = contains_xy(g, axis[None, :] * w, -axis[:, None] * h)
    if not copper.any():
        raise ValueError("Không đủ độ phân giải để chọn cổng.")
    p = {
        **data,
        **{
            k: s[k]
            for k in (
                "substrate",
                "epsilon_r",
                "tan_delta",
                "frequency_ghz",
                "substrate_height_mm",
                "copper_thickness_mm",
            )
        },
    }
    p.update(
        crop_px=[0, 0, N, N],
        px_per_mm=N / w,
        tiles_px=tiles(copper),
        edited_mm=records(g, "top"),
        slot_count=len(g.interiors),
        fractal_recipe=s,
        source_sha256=hashlib.sha256(
            json.dumps(s, sort_keys=True).encode()
        ).hexdigest(),
    )
    pt = s["feed"]
    if pt is None:
        # Pick the nearest occupied cell to a guaranteed interior point.
        pt = list(g.representative_point().coords[0])
        j, i = np.where(copper)
        best = np.argmin((axis[i] * w - pt[0]) ** 2 + (-axis[j] * h - pt[1]) ** 2)
        i, j = int(i[best]), int(j[best])
    else:
        i, j = pixel(p, *pt)
        if not g.contains(Point(pt)) or not (
            0 <= i < N and 0 <= j < N and copper[j, i]
        ):
            raise ValueError(
                "Điểm cấp nằm ngoài đồng hoặc sát mép khe. Chọn sâu hơn trong vùng đồng."
            )
    p["feed_px"] = [[i, j]]
    return design(p)["parameters"]


def setup_steps(p):
    from simulation.setup import plan
    from research.reconstruction import KIND

    d = design(p)["calculated_dimensions"]
    f = d["frequency_ghz"]
    return plan(KIND, d, 0.8 * f, 1.2 * f, p["fractal_recipe"]["ohms"]).blocks()


def project(p):
    from cst_engine.pdf_generation import plan

    job = plan(p)
    job.steps.extend(setup_steps(p))
    return job


def setup_macro(p):
    from research.reconstruction import macro

    code = macro(p)
    return code.replace(
        "\nEnd Sub",
        "\n" + "\n".join(step for _, step in setup_steps(p)) + "\nEnd Sub",
        1,
    )


def export(p, destination):
    from research.reconstruction_export import write_bundle

    path = write_bundle(p, destination)
    (path / "fractal.json").write_text(
        json.dumps(p["fractal_recipe"], indent=2, ensure_ascii=False), encoding="utf8"
    )
    (path / "fractal_setup.bas").write_text(setup_macro(p), encoding="utf8")
    return path


def load_recipe(path):
    data = json.loads(Path(path).read_text(encoding="utf8"))
    if isinstance(data, dict) and "parameters" in data:
        data = (
            data["parameters"].get("fractal_recipe")
            if isinstance(data["parameters"], dict)
            else None
        )
    if not isinstance(data, dict) or set(data) != set(DEFAULTS):
        raise ValueError("Chọn fractal.json hoặc design.json xuất từ Fractal Pro.")
    return options(data)
