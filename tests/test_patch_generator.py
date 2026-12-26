import unittest

from antennas.patch.patch_registry import PatchRegistry

PARAMETERS = {
    "frequency_ghz": 3.8,
    "epsilon_r": 4.3,
    "substrate_height_mm": 1.6,
    "copper_thickness_mm": 0.035,
    "tan_delta": 0.02,
}


def check_generator(antenna_type):
    print("\nTesting:", antenna_type)

    generator = PatchRegistry.create(antenna_type, PARAMETERS)

    result, vba_code = generator.generate()

    assert isinstance(result, dict)
    assert isinstance(vba_code, str)
    assert len(vba_code) > 0

    print("Calculated parameters:")

    for key, value in result.items():
        print(f"  {key}: {value}")

    print("VBA generation: PASS")

    return result, vba_code


class PatchTests(unittest.TestCase):
    def test_registry_vba(self):
        for kind in PatchRegistry.available_types():
            with self.subTest(kind=kind):
                check_generator(kind)


def main():
    print("=" * 50)
    print("UAD PATCH GENERATOR TEST")
    print("=" * 50)

    for antenna_type in PatchRegistry.available_types():
        check_generator(antenna_type)

    print("\nALL GENERATOR TESTS PASSED")


if __name__ == "__main__":
    main()
