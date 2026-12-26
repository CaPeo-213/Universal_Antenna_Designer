import unittest

from antennas.patch.patch_registry import PatchRegistry


def main():
    parameters = {
        "frequency_ghz": 3.8,
        "epsilon_r": 4.3,
        "substrate_height_mm": 1.6,
        "copper_thickness_mm": 0.035,
        "tan_delta": 0.02,
    }

    generator = PatchRegistry.create("circular", parameters)

    result, vba_code = generator.generate()

    print("CIRCULAR PATCH")
    print("-" * 40)

    for key, value in result.items():
        print(f"{key}: {value}")

    assert result["patch_radius_mm"] > 0
    assert result["ground_radius_mm"] > result["patch_radius_mm"]

    assert "Circular_Patch" in vba_code
    assert "Circular_Substrate" in vba_code
    assert "Circular_Ground" in vba_code

    print("\nCIRCULAR PATCH TEST: PASS")


class CircularPatchTests(unittest.TestCase):
    def test_geometry_and_vba(self):
        main()


if __name__ == "__main__":
    main()
