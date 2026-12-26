import math


def calculate_circular_patch(
    frequency_ghz=3.8,
    epsilon_r=4.3,
    substrate_height_mm=1.6,
    copper_thickness_mm=0.035,
    ground_margin_mm=None,
    tan_delta=0.02,
):
    if frequency_ghz <= 0:
        raise ValueError("Frequency must be positive.")

    if epsilon_r <= 1:
        raise ValueError("Epsilon_r must be greater than 1.")

    if substrate_height_mm <= 0:
        raise ValueError("Substrate height must be positive.")

    if copper_thickness_mm <= 0:
        raise ValueError("Copper thickness must be positive.")

    if tan_delta < 0:
        raise ValueError("Loss tangent cannot be negative.")

    f = frequency_ghz * 1e9
    h = substrate_height_mm * 1e-3

    F_cm = 8.791e9 / (f * math.sqrt(epsilon_r))

    F_m = F_cm * 1e-2

    correction = 1 + (2 * h / (math.pi * F_m * epsilon_r)) * (
        math.log(math.pi * F_m / (2 * h)) + 1.7726
    )

    radius_m = F_m / math.sqrt(correction)
    radius_mm = radius_m * 1000

    if ground_margin_mm is None:
        ground_margin_mm = 6 * substrate_height_mm

    ground_radius_mm = radius_mm + ground_margin_mm

    return {
        "antenna_type": "circular",
        "frequency_ghz": frequency_ghz,
        "epsilon_r": epsilon_r,
        "tan_delta": tan_delta,
        "substrate_height_mm": substrate_height_mm,
        "copper_thickness_mm": copper_thickness_mm,
        "patch_radius_mm": radius_mm,
        "patch_diameter_mm": 2 * radius_mm,
        "ground_radius_mm": ground_radius_mm,
        "ground_diameter_mm": 2 * ground_radius_mm,
        "ground_margin_mm": ground_margin_mm,
    }
