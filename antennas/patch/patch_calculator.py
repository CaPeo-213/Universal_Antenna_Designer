import math


def calculate_rectangular_patch(
    frequency_ghz=3.8,
    epsilon_r=4.3,
    substrate_height_mm=1.6,
    copper_thickness_mm=0.035,
    ground_margin_mm=None,
    tan_delta=0.02,
):
    """Calculate rectangular microstrip patch dimensions."""

    if frequency_ghz <= 0:
        raise ValueError("Frequency must be greater than zero.")

    if epsilon_r <= 1:
        raise ValueError("Epsilon_r must be greater than 1.")

    if substrate_height_mm <= 0:
        raise ValueError("Substrate height must be positive.")

    if copper_thickness_mm <= 0:
        raise ValueError("Copper thickness must be positive.")

    if tan_delta < 0:
        raise ValueError("Loss tangent cannot be negative.")

    c = 299792458.0
    f = frequency_ghz * 1e9
    h = substrate_height_mm * 1e-3

    # Patch width
    width_m = c / (2 * f) * math.sqrt(2 / (epsilon_r + 1))

    # Effective dielectric constant
    effective_epsilon = (epsilon_r + 1) / 2 + (epsilon_r - 1) / 2 * (
        1 + 12 * h / width_m
    ) ** -0.5

    # Effective length extension
    wh = width_m / h

    delta_l = (
        0.412
        * h
        * ((effective_epsilon + 0.3) * (wh + 0.264))
        / ((effective_epsilon - 0.258) * (wh + 0.8))
    )

    effective_length = c / (2 * f * math.sqrt(effective_epsilon))

    length_m = effective_length - 2 * delta_l

    width_mm = width_m * 1000
    length_mm = length_m * 1000

    if ground_margin_mm is None:
        ground_margin_mm = 6 * substrate_height_mm

    ground_length = length_mm + 2 * ground_margin_mm
    ground_width = width_mm + 2 * ground_margin_mm

    # Initial 50-ohm microstrip width approximation
    z0 = 50.0

    A = z0 / 60 * math.sqrt((epsilon_r + 1) / 2) + (epsilon_r - 1) / (epsilon_r + 1) * (
        0.23 + 0.11 / epsilon_r
    )

    u = 8 * math.exp(A) / (math.exp(2 * A) - 2)

    if u > 2:
        B = 377 * math.pi / (2 * z0 * math.sqrt(epsilon_r))

        u = (
            2
            / math.pi
            * (
                B
                - 1
                - math.log(2 * B - 1)
                + (epsilon_r - 1)
                / (2 * epsilon_r)
                * (math.log(B - 1) + 0.39 - 0.61 / epsilon_r)
            )
        )

    feed_width = u * substrate_height_mm

    return {
        "antenna_type": "rectangular",
        "frequency_ghz": frequency_ghz,
        "epsilon_r": epsilon_r,
        "tan_delta": tan_delta,
        "substrate_height_mm": substrate_height_mm,
        "copper_thickness_mm": copper_thickness_mm,
        "effective_epsilon": effective_epsilon,
        "patch_length_mm": length_mm,
        "patch_width_mm": width_mm,
        "ground_length_mm": ground_length,
        "ground_width_mm": ground_width,
        "feed_width_mm": feed_width,
        "ground_margin_mm": ground_margin_mm,
    }


def calculate_circular_patch(
    frequency_ghz=3.8,
    epsilon_r=4.3,
    substrate_height_mm=1.6,
    copper_thickness_mm=0.035,
    ground_margin_mm=None,
    tan_delta=0.02,
):
    """
    Calculate circular microstrip patch dimensions.

    Uses the cavity-model approximation with effective radius.

    Returns dimensions in mm.
    """

    # Input validation
    if frequency_ghz <= 0:
        raise ValueError("Frequency must be greater than zero.")

    if epsilon_r <= 1:
        raise ValueError("Epsilon_r must be greater than 1.")

    if substrate_height_mm <= 0:
        raise ValueError("Substrate height must be positive.")

    if copper_thickness_mm <= 0:
        raise ValueError("Copper thickness must be positive.")

    if tan_delta < 0:
        raise ValueError("Loss tangent cannot be negative.")

    c = 299792458.0

    f = frequency_ghz * 1e9

    # Convert substrate height to meters
    h = substrate_height_mm * 1e-3

    # Effective dielectric constant approximation
    effective_epsilon = (epsilon_r + 1) / 2 + (epsilon_r - 1) / 2 * (
        1 + 12 * h / (math.pi * (c / f))
    ) ** -0.5

    # Effective radius
    F = 8.791e9 / (f * math.sqrt(epsilon_r))

    radius_effective_mm = F * 1000

    # Actual radius correction
    correction = 1 + (2 * h / (math.pi * epsilon_r * F)) * (
        math.log(math.pi * F / (2 * h)) + 1.7726
    )

    radius_mm = radius_effective_mm / math.sqrt(correction)

    diameter_mm = 2 * radius_mm

    # Ground plane dimensions
    if ground_margin_mm is None:
        ground_margin_mm = 6 * substrate_height_mm

    ground_length = diameter_mm + 2 * ground_margin_mm
    ground_width = diameter_mm + 2 * ground_margin_mm

    return {
        "antenna_type": "circular",
        "frequency_ghz": frequency_ghz,
        "epsilon_r": epsilon_r,
        "tan_delta": tan_delta,
        "substrate_height_mm": substrate_height_mm,
        "copper_thickness_mm": copper_thickness_mm,
        "effective_epsilon": effective_epsilon,
        "patch_radius_mm": radius_mm,
        "patch_diameter_mm": diameter_mm,
        "ground_length_mm": ground_length,
        "ground_width_mm": ground_width,
        "ground_margin_mm": ground_margin_mm,
    }


if __name__ == "__main__":
    print("\n===== RECTANGULAR PATCH =====")

    rectangular = calculate_rectangular_patch()

    for key, value in rectangular.items():
        print(f"{key}: {value}")

    print("\n===== CIRCULAR PATCH =====")

    circular = calculate_circular_patch()

    for key, value in circular.items():
        print(f"{key}: {value}")
