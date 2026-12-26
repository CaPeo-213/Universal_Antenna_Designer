"""Symmetric, centre-fed round conductors in free space. GHz, mm."""

from materials.metals import METALS
import math

TEMPLATES = {
    "dipole": (
        "Half-Wave Dipole",
        0.5,
        "Hai nhánh đối xứng. Khởi tạo theo nửa bước sóng.",
    ),
    "wire_dipole": ("Wire Dipole", 0.1, "Dây mảnh mô hình hóa bằng hai trụ đặc."),
    "cylindrical_dipole": (
        "Cylindrical Dipole",
        1.0,
        "Hai thanh trụ đặc, có thể đổi bán kính.",
    ),
}
RANGES = {
    "frequency_ghz": (0.001, 100.0),
    "radius_mm": (0.0001, 1000.0),
    "gap_mm": (0.0001, 100000.0),
    "length_factor": (0.1, 1.5),
    "arm_length_mm": (0.0001, 200000.0),
}


def defaults(kind):
    return dict(
        frequency_ghz=2.45,
        geometry_mode="automatic",
        axis="Z",
        material="PEC",
        radius_mm=TEMPLATES[kind][1],
        gap_mm=1.0,
        length_factor=0.95,
    )


def normalize(kind, parameters):
    if kind not in TEMPLATES or not isinstance(parameters, dict):
        raise ValueError("Expected a dipole template and parameters")
    p = defaults(kind)
    if set(parameters) - set(p) - {"arm_length_mm"}:
        raise ValueError("Unknown dipole parameter")
    p.update(parameters)
    p["axis"] = str(p["axis"]).upper()
    if p["axis"] not in ("X", "Y", "Z") or p["material"] not in METALS:
        raise ValueError("Choose X, Y, Z and a supported conductor")
    if p["geometry_mode"] == "automatic":
        p.pop("arm_length_mm", None)
    elif p["geometry_mode"] == "manual":
        p.pop("length_factor", None)
        if "arm_length_mm" not in p:
            raise ValueError("Enter the length of one arm")
    else:
        raise ValueError("Invalid geometry mode")
    for key, (low, high) in RANGES.items():
        if key not in p:
            continue
        value = p[key]
        if (
            isinstance(value, bool)
            or not isinstance(value, (float, int))
            or not math.isfinite(value)
            or not low <= value <= high
        ):
            raise ValueError(f"{key} must be between {low:g} and {high:g}")
        p[key] = round(float(value), 6)
    return p


def calculate(kind, parameters):
    p = normalize(kind, parameters)
    wave = 299.792458 / p["frequency_ghz"]
    gap = p["gap_mm"]
    if p["geometry_mode"] == "automatic":
        arm = round((wave * p["length_factor"] / 2 - gap) / 2, 6)
    else:
        arm = p["arm_length_mm"]
    if arm < 0.0001 or arm <= p["radius_mm"]:
        raise ValueError(
            "Each arm must be longer than its radius. Check length, gap and radius."
        )
    return dict(
        p,
        antenna_type=kind,
        arm_length_mm=arm,
        total_length_mm=round(2 * arm + gap, 6),
        wavelength_mm=wave,
    )


def endpoints(d):
    axis = "XYZ".index(d["axis"])
    return tuple(
        tuple(sign * d["gap_mm"] / 2 if i == axis else 0.0 for i in range(3))
        for sign in (-1, 1)
    )


def spans(d):
    half = d["total_length_mm"] / 2
    inner = d["gap_mm"] / 2
    return ((-half, -inner), (inner, half))
