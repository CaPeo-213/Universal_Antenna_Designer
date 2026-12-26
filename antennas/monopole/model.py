"""Round vertical rod over a finite ground. All lengths in mm, frequency in GHz."""

from materials.metals import METALS
import math

TEMPLATES = {
    "monopole": (
        "Quarter-Wave Monopole",
        0.5,
        "Thanh đứng trên mặt đất hữu hạn, chiều dài khởi tạo theo λ₀/4.",
    ),
    "wire_monopole": (
        "Wire Monopole",
        0.1,
        "Dây mảnh mô hình hóa bằng trụ đặc trên mặt đất hữu hạn.",
    ),
    "cylindrical_monopole": (
        "Cylindrical Monopole",
        1.0,
        "Thanh trụ đặc, chỉnh được bán kính và kích thước mặt đất.",
    ),
}
RANGES = {
    "frequency_ghz": (0.001, 100.0),
    "length_factor": (0.1, 1.5),
    "rod_length_mm": (0.0001, 200000.0),
    "radius_mm": (0.0001, 1000.0),
    "gap_mm": (0.0001, 10000.0),
    "ground_thickness_mm": (0.0001, 1000.0),
    "ground_length_mm": (0.001, 500000.0),
    "ground_width_mm": (0.001, 500000.0),
    "ground_radius_mm": (0.001, 250000.0),
}


def defaults(kind):
    if kind not in TEMPLATES:
        raise ValueError("Unknown monopole template")
    return dict(
        geometry_mode="automatic",
        frequency_ghz=2.45,
        length_factor=1.0,
        radius_mm=TEMPLATES[kind][1],
        gap_mm=1.0,
        material="PEC",
        ground_shape="rectangular",
        ground_thickness_mm=0.5,
        ground_length_mm=60.0,
        ground_width_mm=60.0,
        ground_radius_mm=30.0,
    )


def normalize(kind, parameters):
    if not isinstance(parameters, dict) or set(parameters) - set(RANGES) - {
        "geometry_mode",
        "ground_shape",
        "material",
    }:
        raise ValueError("Invalid monopole parameters")
    p = defaults(kind)
    p.update(parameters)
    if p["material"] not in METALS:
        raise ValueError("Choose a supported conductor")
    if p["geometry_mode"] == "automatic":
        p.pop("rod_length_mm", None)
    elif p["geometry_mode"] == "manual" and "rod_length_mm" in p:
        p.pop("length_factor")
    else:
        raise ValueError("Choose Automatic or enter a manual rod length")
    if p["ground_shape"] == "rectangular":
        p.pop("ground_radius_mm")
    elif p["ground_shape"] == "circular":
        p.pop("ground_length_mm")
        p.pop("ground_width_mm")
    else:
        raise ValueError("Choose rectangular or circular ground")
    for key, (low, high) in RANGES.items():
        if key not in p:
            continue
        value = p[key]
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not low <= value <= high
            or not math.isfinite(value)
        ):
            raise ValueError(f"{key} must be between {low:g} and {high:g}")
        p[key] = round(float(value), 6)
    return p


def calculate(kind, parameters):
    p = normalize(kind, parameters)
    wave = 299.792458 / p["frequency_ghz"]
    length = (
        round(wave * p["length_factor"] / 4, 6)
        if p["geometry_mode"] == "automatic"
        else p["rod_length_mm"]
    )
    half = (
        p["ground_radius_mm"]
        if p["ground_shape"] == "circular"
        else min(p["ground_length_mm"], p["ground_width_mm"]) / 2
    )
    if half <= p["radius_mm"]:
        raise ValueError("Ground must extend beyond the rod on all sides.")
    if length <= p["radius_mm"]:
        raise ValueError("Rod length must exceed the radius.")
    return dict(
        p,
        antenna_type=kind,
        axis="Z",
        wavelength_mm=wave,
        rod_length_mm=length,
        tip_height_mm=round(length + p["gap_mm"], 6),
    )


def endpoints(d):
    return (0.0, 0.0, 0.0), (0.0, 0.0, d["gap_mm"])
