"""Square patch with edge notches, inset feed and optional second iteration."""

from .patterns import PATTERNS, rectangles
from preview.patch_geometry import GeometrySolid

from materials.metals import METALS

TEMPLATES = {
    "slot_patch_1": (
        "Cross-Slot Patch I",
        1,
        "Patch vuông với bốn rãnh, đường microstrip từ mép trái.",
    ),
    "slot_patch_2": (
        "Cross-Slot Patch II",
        2,
        "Patch fractal với rãnh lặp trong bốn góc và đường microstrip từ mép trái.",
    ),
}
TEMPLATES.update(PATTERNS)
# Label, default, lower limit, upper limit.
FIELDS = {
    "frequency_ghz": ("Target (GHz)", 0.9, 0.01, 100),
    "epsilon_r": ("Relative permittivity", 4.3, 1, 1000),
    "tan_delta": ("Loss tangent", 0.02, 0, 1),
    "substrate_height_mm": ("Substrate (mm)", 1.6, 0.01, 100),
    "copper_thickness_mm": ("Metal (mm)", 0.035, 0.001, 5),
    "ground_length_mm": ("Board X (mm)", 125, 0.1, 5000),
    "ground_width_mm": ("Board Y (mm)", 100, 0.1, 5000),
    "patch_length_mm": ("Patch side (mm)", 84, 0.1, 5000),
    "feed_width_mm": ("Feed width (mm)", 3, 0.01, 500),
    "slot_width_mm": ("Main slot width (mm)", 8, 0.01, 500),
    "slot_depth_mm": ("Inset depth (mm)", 28, 0.01, 2500),
    "child_width_mm": ("Child slot width (mm)", 6, 0.01, 500),
    "child_depth_mm": ("Child depth (mm)", 13, 0.01, 500),
    "tip_width_mm": ("Inner step width (mm)", 3, 0.01, 500),
    "tip_depth_mm": ("Inner step depth (mm)", 9, 0, 500),
}
SECOND = tuple(FIELDS)[-4:]


def defaults(kind):
    p = {k: v[1] for k, v in FIELDS.items()}
    p.update(material="Copper", substrate="FR4")
    if kind in PATTERNS:
        p.update(slot_depth_mm=6, iterations=2, pattern_ratio=0.74)
    if TEMPLATES[kind][1] == 2:
        p["slot_width_mm"] = 6
    return p


def normalize(kind, params):
    if kind not in TEMPLATES or not isinstance(params, dict):
        raise ValueError("Choose a cross-slot patch")
    p = defaults(kind)
    if set(params) - set(p):
        raise ValueError("Unknown patch parameter")
    p.update(params)
    if kind in PATTERNS:
        if type(p["iterations"]) is not int or not 1 <= p["iterations"] <= 3:
            raise ValueError("Order must be 1 to 3")
        r = p["pattern_ratio"]
        if type(r) not in (int, float) or not 0.1 <= r <= 0.9:
            raise ValueError("Pattern ratio must be 0.1 to 0.9")
        p["pattern_ratio"] = round(r, 6)
    for k, (label, _, lo, hi) in FIELDS.items():
        v = p[k]
        if type(v) not in (int, float) or not lo <= v <= hi:
            raise ValueError(f"Invalid {label}")
        p[k] = round(float(v), 6)
    if p["material"] not in METALS:
        raise ValueError("Invalid metal")
    if not isinstance(p["substrate"], str) or not p["substrate"].strip():
        raise ValueError("Invalid substrate")
    return p


def calculate(kind, params):
    p = normalize(kind, params)
    order = TEMPLATES[kind][1]
    a = p["patch_length_mm"] / 2
    s = p["slot_width_mm"] / 2
    core = a - p["slot_depth_mm"]
    if 2 * a >= min(p["ground_width_mm"], p["ground_length_mm"]):
        raise ValueError("Board must extend beyond patch")
    if p["feed_width_mm"] >= 2 * s:
        raise ValueError("Feed must be narrower than main slot")
    if core <= s:
        raise ValueError(
            "Reduce inset depth or slot width to retain the central bridge"
        )
    if kind in PATTERNS:
        order = p["iterations"]
        if core - a * p["pattern_ratio"] <= 0.02:
            raise ValueError(
                "Reduce inset depth or pattern ratio. Keep 0.02 mm between feed and pattern."
            )
        if kind == "edge_minkowski" and s >= a * 0.65:
            raise ValueError("Inset is too wide")
    elif order == 2:
        w = p["child_width_mm"] / 2
        dep = p["child_depth_mm"]
        if 2 * dep >= a - s or (a + s) / 2 - w <= core:
            raise ValueError(
                "Child slots must stay inside quadrants and leave a metal bridge"
            )
        if p["tip_depth_mm"] and (
            p["tip_width_mm"] >= 2 * s
            or core - p["tip_depth_mm"] <= p["tip_width_mm"] / 2
        ):
            raise ValueError("Reduce inner step depth or width to keep centre intact")
    return dict(
        p,
        antenna_type=kind,
        order=order,
        geometry_mode="manual",
        patch_width_mm=2 * a,
        feed_length_mm=round(p["ground_length_mm"] / 2 - core, 7),
        feed_clearance_mm=round(s - p["feed_width_mm"] / 2, 7),
        feed_end_mm=-round(core, 7),
    )


def cuts(d):
    a = d["patch_length_mm"] / 2
    s = d["slot_width_mm"] / 2
    core = -d["feed_end_mm"]
    if d["antenna_type"] in PATTERNS:
        yield -a, -core, -s, s
        for rect in rectangles(d):
            yield tuple(round(v, 9) for v in rect)
        return
    # Positive and negative radial slots along X and Y.
    for u, v in ((-a, -core), (core, a)):
        yield u, v, -s, s
        yield -s, s, u, v
    if d["order"] == 1:
        return
    w = d["child_width_mm"] / 2
    dep = d["child_depth_mm"]
    for sign in (-1, 1):
        c = sign * (a + s) / 2
        for lo, hi in ((-a, -a + dep), (-s - dep, -s), (s, s + dep), (a - dep, a)):
            yield lo, hi, c - w, c + w
            yield c - w, c + w, lo, hi
    t = d["tip_width_mm"] / 2
    if d["tip_depth_mm"]:
        end = core - d["tip_depth_mm"]
        yield end, core, -t, t
        yield -t, t, end, core
        yield -t, t, -core, -end


def tiles(d):
    """Partition remaining patch into horizontal rectangles after rectangular subtraction."""
    a = d["patch_length_mm"] / 2
    holes = list(cuts(d))
    ys = sorted({-a, a} | {y for rect in holes for y in rect[2:]})
    for y, z in zip(ys, ys[1:]):
        start = -a
        for l, r in sorted((l, r) for l, r, b, t in holes if b <= y and z <= t):
            if l > start:
                yield start, l, y, z
            start = max(start, r)
        if start < a:
            yield start, a, y, z


def solids(d):
    h = d["substrate_height_mm"]
    t = d["copper_thickness_mm"]
    x = d["ground_length_mm"] / 2
    y = d["ground_width_mm"] / 2
    f = d["feed_width_mm"] / 2

    def box(name, role, bounds):
        return GeometrySolid(name, role, "box", tuple(bounds))

    return [
        box("Ground", "ground", (-x, x, -y, y, -t, 0)),
        box("Substrate", "substrate", (-x, x, -y, y, 0, h)),
        *[
            box(f"Island_{i}", "radiator", (*r, h, h + t))
            for i, r in enumerate(tiles(d))
        ],
        box("Inset_Feed", "feed", (-x, d["feed_end_mm"], -f, f, h, h + t)),
    ]
