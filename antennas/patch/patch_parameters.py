from materials.metals import METALS
import math

from antennas.patch.circular_patch_calculator import calculate_circular_patch
from antennas.patch.patch_calculator import calculate_rectangular_patch
from preview.patch_geometry import build_patch_geometry

DEFAULT_PARAMETERS = {
    "frequency_ghz": 3.8,
    "epsilon_r": 4.3,
    "tan_delta": 0.02,
    "substrate_height_mm": 1.6,
    "copper_thickness_mm": 0.035,
    "ground_margin_mm": None,
}


GEOMETRY_FIELDS = {
    "rectangular": (
        "patch_length_mm",
        "patch_width_mm",
        "ground_length_mm",
        "ground_width_mm",
        "feed_width_mm",
    ),
    "circular": (
        "patch_radius_mm",
        "ground_radius_mm",
    ),
}


def normalize_antenna_type(antenna_type):

    antenna_type = antenna_type.strip().lower()

    aliases = {
        "rectangular_patch": "rectangular",
        "circular_patch": "circular",
    }

    antenna_type = aliases.get(antenna_type, antenna_type)

    if antenna_type not in GEOMETRY_FIELDS:
        raise ValueError(f"Unsupported patch type: {antenna_type}")

    return antenna_type


def finite_number(name, value):

    if isinstance(value, bool):
        raise ValueError(f"{name} must be a number.")

    try:
        value = float(value)

    except (ValueError, TypeError):
        raise ValueError(f"{name} must be a number.")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")

    return value


def positive_number(name, value):

    value = finite_number(name, value)

    if value <= 0:
        raise ValueError(f"{name} must be positive.")

    return value


def normalize_parameters(antenna_type, parameters=None):

    antenna_type = normalize_antenna_type(antenna_type)

    supplied = dict(parameters or {})

    allowed = set(DEFAULT_PARAMETERS) | {"geometry_overrides", "conductor"}

    unknown = set(supplied) - allowed

    if unknown:
        raise ValueError(f"Unknown parameters: {sorted(unknown)}")

    p = dict(DEFAULT_PARAMETERS)

    p.update(supplied)
    if p.get("conductor","PEC") not in METALS:
        raise ValueError("Invalid conductor")

    for name in ("frequency_ghz", "substrate_height_mm", "copper_thickness_mm"):
        p[name] = positive_number(name, p[name])

    p["epsilon_r"] = finite_number("epsilon_r", p["epsilon_r"])

    if p["epsilon_r"] <= 1:
        raise ValueError("Relative permittivity must be greater than 1.")

    p["tan_delta"] = finite_number("tan_delta", p["tan_delta"])

    if not 0 <= p["tan_delta"] <= 1:
        raise ValueError("Loss tangent must be between 0 and 1.")

    if p["ground_margin_mm"] is None:
        p["ground_margin_mm"] = 6 * p["substrate_height_mm"]

    p["ground_margin_mm"] = positive_number("ground_margin_mm", p["ground_margin_mm"])

    overrides = p.pop("geometry_overrides", None)

    if overrides is not None:
        if not isinstance(overrides, dict):
            raise ValueError("Geometry overrides must be a dictionary.")

        expected = set(GEOMETRY_FIELDS[antenna_type])

        if set(overrides) != expected:
            raise ValueError("Manual geometry requires: " + ", ".join(sorted(expected)))

        p["geometry_overrides"] = {
            name: positive_number(name, value) for name, value in overrides.items()
        }

    return p


def resolve_dimensions(antenna_type, parameters=None):

    antenna_type = normalize_antenna_type(antenna_type)

    normalized = normalize_parameters(antenna_type, parameters)

    p = dict(normalized)
    metal = p.pop("conductor",None)

    overrides = p.pop("geometry_overrides", None)

    # =====================================================
    # AUTOMATIC MODE
    # =====================================================

    if overrides is None:
        if antenna_type == "rectangular":
            dimensions = calculate_rectangular_patch(**p)

        else:
            dimensions = calculate_circular_patch(**p)

        dimensions["geometry_mode"] = "automatic"

    # =====================================================
    # MANUAL MODE
    # =====================================================

    else:
        dimensions = {
            "antenna_type": antenna_type,
            "geometry_mode": "manual",
            **p,
            **overrides,
        }

        nominal_margin = dimensions.pop("ground_margin_mm")

        dimensions["nominal_ground_margin_mm"] = nominal_margin

        if antenna_type == "rectangular":
            dimensions["ground_margin_x_mm"] = (
                dimensions["ground_length_mm"] - dimensions["patch_length_mm"]
            ) / 2

            dimensions["ground_margin_y_mm"] = (
                dimensions["ground_width_mm"] - dimensions["patch_width_mm"]
            ) / 2

        else:
            r = dimensions["patch_radius_mm"]
            rg = dimensions["ground_radius_mm"]

            dimensions["patch_diameter_mm"] = 2 * r

            dimensions["ground_diameter_mm"] = 2 * rg

            dimensions["ground_margin_mm"] = rg - r

    if metal is not None:
        dimensions["conductor"] = metal
    # Validate actual model geometry.
    build_patch_geometry(antenna_type, dimensions)

    return dimensions
