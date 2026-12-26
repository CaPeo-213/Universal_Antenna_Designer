"""Uniform Yagi-Uda seed geometry, mm and GHz. No conductive boom."""

from materials.metals import METALS
import math

TEMPLATES = {
    "yagi": (
        "Yagi-Uda",
        3,
        "Phản xạ, chấn tử cấp nguồn và 1–12 thanh dẫn hướng. Trục dàn +X, phân cực Z.",
    )
}
SIZES = {
    "reflector_mm": 0.51,
    "driven_mm": 0.475,
    "director_mm": 0.45,
    "rear_spacing_mm": 0.20,
    "first_spacing_mm": 0.15,
    "pitch_mm": 0.20,
}
RANGES = {
    "frequency_ghz": (0.01, 100.0),
    "radius_mm": (0.0001, 1000.0),
    "gap_mm": (0.0001, 10000.0),
    **{k: (0.0001, 100000.0) for k in SIZES},
}


def defaults(kind="yagi"):
    return dict(
        frequency_ghz=2.45,
        geometry_mode="automatic",
        material="PEC",
        radius_mm=0.5,
        gap_mm=1.0,
        directors=TEMPLATES[kind][1],
    )


def normalize(kind, params):
    if kind not in TEMPLATES or not isinstance(params, dict):
        raise ValueError("Expected Yagi-Uda parameters")
    p = defaults(kind)
    if set(params) - set(p) - set(SIZES):
        raise ValueError("Unknown Yagi-Uda field")
    p.update(params)
    if type(p["directors"]) is not int or not 1 <= p["directors"] <= 12:
        raise ValueError("Choose 1 to 12 directors")
    if p["material"] not in METALS:
        raise ValueError("Choose a supported conductor")
    if p["geometry_mode"] == "automatic":
        for k in SIZES:
            p.pop(k, None)
    elif p["geometry_mode"] != "manual":
        raise ValueError("Invalid mode")
    for k, (lo, hi) in RANGES.items():
        if k in SIZES and p["geometry_mode"] == "automatic":
            continue
        v = p.get(k)
        if type(v) not in (float, int) or not lo <= v <= hi or not math.isfinite(v):
            raise ValueError(f"{k}: require {lo:g} to {hi:g}")
        p[k] = round(float(v), 6)
    return p


def calculate(kind, params):
    d = normalize(kind, params)
    wave = 299.792458 / d["frequency_ghz"]
    if d["geometry_mode"] == "automatic":
        d.update({k: round(wave * v, 6) for k, v in SIZES.items()})
    n = d["directors"]
    radius = d["radius_mm"]
    arm = (d["driven_mm"] - d["gap_mm"]) / 2
    if min(arm, d["director_mm"] / 2, d["reflector_mm"] / 2) <= radius:
        raise ValueError("Check feed gap, radius and rod lengths")
    gaps = [d["rear_spacing_mm"], d["first_spacing_mm"]]
    if n > 1:
        gaps.append(d["pitch_mm"])
    if min(gaps) <= 2 * radius:
        raise ValueError("Spacing must exceed the rod diameter")
    return dict(
        d,
        axis="Z",
        antenna_type=kind,
        wavelength_mm=wave,
        arm_length_mm=arm,
        element_count=n + 2,
        array_span_mm=round(sum(gaps[:2]) + (n - 1) * d["pitch_mm"], 6),
    )


def rods(d):
    """Name, X centre, Z lower/upper limits. Shared by VBA and previews."""
    h = d["reflector_mm"] / 2
    yield "Reflector", -d["rear_spacing_mm"], -h, h
    h = d["driven_mm"] / 2
    g = d["gap_mm"] / 2
    yield "Driven_N", 0.0, -h, -g
    yield "Driven_P", 0.0, g, h
    h = d["director_mm"] / 2
    for i in range(d["directors"]):
        yield (
            f"Director_{i + 1:02}",
            round(d["first_spacing_mm"] + i * d["pitch_mm"], 6),
            -h,
            h,
        )
