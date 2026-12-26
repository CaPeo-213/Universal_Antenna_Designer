"""Free-space planar strips. All path vertices use integer grid coordinates."""

from functools import lru_cache

from materials.metals import METALS

TEMPLATES = {
    "minkowski": (
        "Minkowski Dipole",
        2,
        "Hai nhánh Minkowski bậc 0–2, khe giữa theo X. Bậc 0 là lưỡng cực thẳng.",
    ),
    "hilbert": (
        "Hilbert Dipole",
        3,
        "Hai nhánh Hilbert bậc 0–3. Mỗi nhánh có một đoạn nối từ khe đến đường Hilbert.",
    ),
}
RANGES = {
    "frequency_ghz": (0.01, 100.0),
    "width_mm": (0.0001, 1000.0),
    "thickness_mm": (0.0001, 100.0),
    "gap_mm": (0.0001, 10000.0),
    "step_mm": (0.0001, 100000.0),
}


def defaults(kind):
    return dict(
        frequency_ghz=2.45,
        geometry_mode="automatic",
        material="PEC",
        order=TEMPLATES[kind][1],
        width_mm=0.2,
        thickness_mm=0.035,
        gap_mm=1.0,
    )


def normalize(kind, params):
    if kind not in TEMPLATES or not isinstance(params, dict):
        raise ValueError("Expected fractal design")
    p = defaults(kind)
    if set(params) - set(p) - {"step_mm"}:
        raise ValueError("Unknown fractal parameter")
    p.update(params)
    if p["geometry_mode"] == "automatic":
        p.pop("step_mm", None)
    elif p["geometry_mode"] != "manual":
        raise ValueError("Invalid mode")
    if p["material"] not in METALS:
        raise ValueError("Invalid conductor")
    if type(p["order"]) is not int or not 0 <= p["order"] <= TEMPLATES[kind][1]:
        raise ValueError("Invalid fractal order")
    for k, (lo, hi) in RANGES.items():
        if k == "step_mm" and p["geometry_mode"] == "automatic":
            continue
        v = p.get(k)
        if type(v) not in (int, float) or not lo <= v <= hi:
            raise ValueError(f"{k} must be between {lo:g} and {hi:g}")
        p[k] = round(float(v), 6)
    return p


@lru_cache(maxsize=7)
def grid(kind, order):
    if (
        kind not in TEMPLATES
        or type(order) is not int
        or not 0 <= order <= TEMPLATES[kind][1]
    ):
        raise ValueError("Invalid template or order")
    if kind == "minkowski":
        directions = [(1, 0)]
        for _ in range(order):
            directions = [
                v
                for x, y in directions
                for v in (
                    (x, y),
                    (-y, x),
                    (x, y),
                    (y, -x),
                    (y, -x),
                    (x, y),
                    (-y, x),
                    (x, y),
                )
            ]
        pts = [(0, 0)]
        for x, y in directions:
            pts.append((pts[-1][0] + x, pts[-1][1] + y))
    else:
        # Four transformed copies of a Hilbert path, joined by unit edges.
        pts = [(0, 0)]
        for i in range(order):
            n = 2**i
            pts = (
                [(y, x) for x, y in pts]
                + [(x, y + n) for x, y in pts]
                + [(x + n, y + n) for x, y in pts]
                + [(2 * n - 1 - y, n - 1 - x) for x, y in pts]
            )
        pts = [(0, 0)] + [(x + 1, y) for x, y in pts]
    if len(set(pts)) != len(pts) or min(x for x, y in pts[1:]) < 1:
        raise ValueError("Path crosses itself or feed")
    return tuple(pts)


def strips(d):
    """Return both arms as overlapping bricks. Stop exactly at each port face."""
    pts = grid(d["antenna_type"], d["order"])
    step = d["step_mm"]
    h = d["width_mm"] / 2
    t = d["thickness_mm"] / 2
    for sign, name in ((-1, "Left"), (1, "Right")):
        for i, ((x, y), (u, v)) in enumerate(zip(pts, pts[1:])):
            a = d["gap_mm"] / 2 + min(x, u) * step - (h if i else 0)
            b = d["gap_mm"] / 2 + max(x, u) * step + h
            yield (
                name,
                i,
                tuple(
                    round(z, 7)
                    for z in (
                        min(sign * a, sign * b),
                        max(sign * a, sign * b),
                        min(y, v) * step - h,
                        max(y, v) * step + h,
                        -t,
                        t,
                    )
                ),
            )


def calculate(kind, params):
    p = normalize(kind, params)
    pts = grid(kind, p["order"])
    count = len(pts) - 1
    wave = 299.792458 / p["frequency_ghz"]
    if p["geometry_mode"] == "automatic":
        p["step_mm"] = round((0.475 * wave - p["gap_mm"]) / (2 * count), 6)
    step = p["step_mm"]
    if step <= p["width_mm"]:
        raise ValueError(
            f"Step {step:g} mm must exceed strip width. Reduce width, gap or order, or increase manual step."
        )
    return dict(
        p,
        antenna_type=kind,
        axis="X",
        wavelength_mm=wave,
        segments_per_arm=count,
        arm_length_mm=round(step * count, 6),
        clearance_mm=round(step - p["width_mm"], 6),
        span_x_mm=round(
            2 * max(x for x, y in pts) * step + p["gap_mm"] + p["width_mm"], 6
        ),
        span_y_mm=round(
            (max(y for x, y in pts) - min(y for x, y in pts)) * step + p["width_mm"], 6
        ),
    )
