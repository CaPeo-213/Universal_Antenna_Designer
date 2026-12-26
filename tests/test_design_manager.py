import json
import tempfile
import unittest
from pathlib import Path

from antennas.patch.patch_parameters import resolve_dimensions
from antennas.patch.patch_registry import PatchRegistry
from designs.design_manager import DesignManager


class TestDesignManager(unittest.TestCase):
    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.directory = Path(self.temp_dir.name)

        self.parameters = {
            "frequency_ghz": 3.8,
            "epsilon_r": 4.3,
            "tan_delta": 0.02,
            "substrate_height_mm": 1.6,
            "copper_thickness_mm": 0.035,
            "ground_margin_mm": 9.6,
        }

    def tearDown(self):

        self.temp_dir.cleanup()

    def manual_rectangular(self):

        return {
            **self.parameters,
            "geometry_overrides": {
                "patch_length_mm": 20.0,
                "patch_width_mm": 26.0,
                "ground_length_mm": 40.0,
                "ground_width_mm": 46.0,
                "feed_width_mm": 3.0,
            },
        }

    def test_automatic_geometry(self):

        for kind in ("rectangular", "circular"):
            dimensions = resolve_dimensions(kind, self.parameters)

            self.assertEqual(dimensions["geometry_mode"], "automatic")

    def test_manual_rectangular(self):

        generator = PatchRegistry.create("rectangular", self.manual_rectangular())

        dimensions, vba = generator.generate()

        self.assertEqual(dimensions["geometry_mode"], "manual")

        self.assertAlmostEqual(dimensions["patch_length_mm"], 20.0)

        self.assertIn('.Xrange "-10.000000", "10.000000"', vba)

    def test_manual_circular(self):

        parameters = {
            **self.parameters,
            "geometry_overrides": {
                "patch_radius_mm": 11.0,
                "ground_radius_mm": 20.0,
            },
        }

        generator = PatchRegistry.create("circular", parameters)

        dimensions, vba = generator.generate()

        self.assertAlmostEqual(dimensions["patch_diameter_mm"], 22.0)

        self.assertIn('.OuterRadius "11.000000"', vba)

    def test_invalid_geometry(self):

        parameters = self.manual_rectangular()

        parameters["geometry_overrides"]["ground_length_mm"] = 10.0

        with self.assertRaises(ValueError):
            resolve_dimensions("rectangular", parameters)

    def test_invalid_number(self):

        parameters = dict(self.parameters)

        parameters["frequency_ghz"] = float("nan")

        with self.assertRaises(ValueError):
            resolve_dimensions("rectangular", parameters)

    def test_save_load_design(self):

        design = DesignManager.create_design(
            antenna_type="rectangular",
            parameters=self.manual_rectangular(),
            material_name="Saved FR4",
            name="Manual Patch Test",
        )

        path = DesignManager.save_design(self.directory / "test.json", design)

        loaded = DesignManager.load_design(path)

        self.assertEqual(loaded["name"], "Manual Patch Test")

        self.assertEqual(loaded["material_name"], "Saved FR4")

        self.assertEqual(loaded["parameters"], design["parameters"])

        self.assertEqual(
            loaded["calculated_dimensions"], design["calculated_dimensions"]
        )

    def test_legacy_design(self):

        path = self.directory / "legacy.json"

        data = {
            "antenna_type": "rectangular_patch",
            "parameters": self.parameters,
            "calculated_dimensions": {"patch_length_mm": 99999},
        }

        path.write_text(json.dumps(data), encoding="utf-8")

        loaded = DesignManager.load_design(path)

        self.assertEqual(loaded["antenna_type"], "rectangular")

        self.assertNotEqual(loaded["calculated_dimensions"]["patch_length_mm"], 99999)

    def test_overwrite_protection(self):

        design = DesignManager.create_design("rectangular", self.parameters)

        path = self.directory / "design.json"

        DesignManager.save_design(path, design)

        with self.assertRaises(FileExistsError):
            DesignManager.save_design(path, design)

        DesignManager.save_design(path, design, overwrite=True)


if __name__ == "__main__":
    unittest.main()
