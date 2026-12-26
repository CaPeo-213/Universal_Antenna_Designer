"""Run in the real v0.3.3 source tree. Does not open CST."""

import unittest

from antennas.patch.patch_registry import PatchRegistry
from designs.design_manager import DesignManager
from preview.patch_geometry import build_patch_geometry
from simulation.setup import plan


class Integration(unittest.TestCase):
    def check_patch(self, kind, override=None):
        params = dict(
            frequency_ghz=3.8,
            epsilon_r=4.3,
            tan_delta=0.02,
            substrate_height_mm=1.6,
            copper_thickness_mm=0.035,
            ground_margin_mm=9.6,
        )
        if override:
            params["geometry_overrides"] = override
        design = DesignManager.create_design(kind, params)
        d, code = PatchRegistry.create(kind, design["parameters"]).generate()
        solids = build_patch_geometry(kind, d)
        p = plan(kind, d, 3.04, 4.56)
        top = next(
            s
            for s in solids
            if s.role == ("feed" if kind == "rectangular" else "radiator")
        )
        self.assertIn(top.name, code)
        self.assertLessEqual(round(top.bounds[0], 6), p.x)
        self.assertLess(p.x, top.bounds[1])
        self.assertEqual(round(top.bounds[4], 6), p.h)
        self.assertIn("With DiscretePort", p.blocks()[-1][1])

    def test_auto_rectangular(self):
        self.check_patch("rectangular")

    def test_auto_circular(self):
        self.check_patch("circular")

    def test_manual_rectangular(self):
        self.check_patch(
            "rectangular",
            dict(
                patch_length_mm=20,
                patch_width_mm=26,
                ground_length_mm=40,
                ground_width_mm=46,
                feed_width_mm=3,
            ),
        )

    def test_manual_circular(self):
        self.check_patch("circular", dict(patch_radius_mm=11, ground_radius_mm=20))
