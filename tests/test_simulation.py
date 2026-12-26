import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from simulation.setup import Run, plan


class SimulationTests(unittest.TestCase):
    def setUp(self):
        self.d = dict(
            frequency_ghz=3.8,
            substrate_height_mm=1.6,
            copper_thickness_mm=0.035,
            ground_length_mm=40,
            patch_length_mm=20,
            feed_width_mm=3,
            patch_radius_mm=11,
        )
        self.p = plan("rectangular", self.d, 3, 5)
        self.c = Mock()
        self.c.project = SimpleNamespace(model3d=Mock())
        self.r = Run(self.c)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "test.cst"

    def prepare(self):
        self.r.prepare(self.path, "geometry", self.p, {})

    def test_rectangular(self):
        self.assertEqual(self.p.x, -20)
        self.assertIn('"-20.000000", "0", "1.600000"', self.p.blocks()[-1][1])

    def test_circular(self):
        p = plan("circular", self.d, 3, 5, offset=0.4)
        self.assertEqual(p.x, 4.4)

    def test_invalid_offset(self):
        for x in (0, 1, -1, float("nan")):
            with self.assertRaises(ValueError):
                plan("circular", self.d, 3, 5, offset=x)

    def test_band(self):
        for lo, hi in [(4, 5), (3, 3.8), (0, 5), (5, 1), (3, float("inf"))]:
            with self.assertRaises(ValueError):
                plan("rectangular", self.d, lo, hi)

    def test_boundaries_mesh(self):
        self.assertEqual(self.p.blocks()[2][1].count("expanded open"), 6)
        self.assertEqual(
            plan("rectangular", self.d, 3, 5, mesh=True).blocks()[-1][1], "Mesh.Update"
        )

    def test_prepare_run(self):
        self.prepare()
        self.assertEqual(self.c.execute_vba.call_count, 5)
        self.c.project.model3d.run_solver.assert_not_called()
        self.assertEqual(
            json.loads(self.path.with_suffix(".setup.json").read_text())["status"],
            "submitted",
        )
        self.r.solve()
        self.c.project.model3d.run_solver.assert_called_once()
        with self.assertRaises(RuntimeError):
            self.r.solve()

    def test_changed_project(self):
        self.prepare()
        self.c.project = object()
        with self.assertRaises(RuntimeError):
            self.r.solve()

    def test_failed_setup(self):
        self.c.execute_vba.side_effect = [True, True, False]
        with self.assertRaises(RuntimeError):
            self.prepare()
        self.assertEqual(self.r.step, "Band GHz")
        with self.assertRaises(RuntimeError):
            self.r.solve()

    def test_existing_path(self):
        self.path.touch()
        with self.assertRaises(FileExistsError):
            self.prepare()
        self.c.new_project.assert_not_called()

    def test_solver_failure(self):
        self.prepare()
        self.c.project.model3d.run_solver.return_value = False
        with self.assertRaises(RuntimeError):
            self.r.solve()
        self.assertEqual(self.r.state, "solver error")
