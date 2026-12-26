import unittest

from antennas.patch.patch_registry import PatchRegistry
from preview.patch_geometry import GeometrySolid, build_patch_geometry, geometry_bounds


class TestPatchGeometry(unittest.TestCase):
    def setUp(self):

        self.rectangular = {
            "patch_length_mm": 20.0,
            "patch_width_mm": 26.0,
            "ground_length_mm": 40.0,
            "ground_width_mm": 46.0,
            "substrate_height_mm": 1.6,
            "copper_thickness_mm": 0.035,
            "feed_width_mm": 3.0,
        }

        self.circular = {
            "patch_radius_mm": 10.0,
            "ground_radius_mm": 20.0,
            "substrate_height_mm": 1.6,
            "copper_thickness_mm": 0.035,
        }

    def test_rectangular_geometry(self):

        solids = build_patch_geometry("rectangular", self.rectangular)

        self.assertEqual(len(solids), 4)

        patch = next(s for s in solids if s.role == "radiator")

        self.assertAlmostEqual(patch.width, 20.0)

        self.assertAlmostEqual(patch.depth, 26.0)

    def test_feed_connection(self):

        solids = build_patch_geometry("rectangular", self.rectangular)

        patch = next(s for s in solids if s.role == "radiator")

        feed = next(s for s in solids if s.role == "feed")

        self.assertAlmostEqual(feed.bounds[1], patch.bounds[0])

        self.assertAlmostEqual(feed.bounds[4], patch.bounds[4])

    def test_circular_geometry(self):

        solids = build_patch_geometry("circular", self.circular)

        self.assertEqual(len(solids), 3)

        self.assertTrue(all(s.shape == "cylinder" for s in solids))

        patch = next(s for s in solids if s.role == "radiator")

        self.assertAlmostEqual(patch.width, 20.0)

    def test_geometry_bounds(self):

        solids = build_patch_geometry("rectangular", self.rectangular)

        bounds = geometry_bounds(solids)

        self.assertAlmostEqual(bounds[0], -20.0)

        self.assertAlmostEqual(bounds[1], 20.0)

        self.assertAlmostEqual(bounds[4], -0.035)

        self.assertAlmostEqual(bounds[5], 1.635)

    def test_invalid_geometry(self):

        parameters = dict(self.circular)

        parameters["patch_radius_mm"] = 30.0

        with self.assertRaises(ValueError):
            build_patch_geometry("circular", parameters)

    def test_nonfinite_coordinates(self):

        with self.assertRaises(ValueError):
            GeometrySolid(
                name="Invalid",
                role="radiator",
                shape="box",
                bounds=(float("nan"), 1.0, -1.0, 1.0, 0.0, 1.0),
            )

    def test_registry_integration(self):

        parameters = {
            "frequency_ghz": 3.8,
            "epsilon_r": 4.3,
            "tan_delta": 0.02,
            "substrate_height_mm": 1.6,
            "copper_thickness_mm": 0.035,
            "ground_margin_mm": 9.6,
        }

        for antenna_type in ("rectangular", "circular"):
            with self.subTest(antenna_type=antenna_type):
                generator = PatchRegistry.create(antenna_type, parameters)

                dimensions, vba_code = generator.generate()

                solids = build_patch_geometry(antenna_type, dimensions)

                self.assertGreater(len(solids), 0)

                self.assertTrue(len(vba_code) > 0)


if __name__ == "__main__":
    unittest.main()
