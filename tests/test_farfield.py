import csv
import math
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from farfield.engine import Plan, calculate, export, read_ffs
from simulation.setup import Plan as Base


class TestFarfield(unittest.TestCase):
    base = Base("rectangular", 3, 5, 3.8, 50, -20, 1.6, True)
    demo = Path(__file__).resolve().parents[1] / "assets" / "demo" / "demo_gain.ffs"
    grid = [[p, t, 1, 0, 0, 1] for p in range(0, 360, 90) for t in [0, 90, 180]]

    def test_default(self):
        self.assertEqual(Plan(self.base, "").monitors_GHz, [3.8])

    def test_order(self):
        blocks = Plan(self.base, "4,3.6").blocks()
        self.assertIn('.Frequency "3.6"', blocks[4][1])
        self.assertIn('.Frequency "4"', blocks[5][1])
        self.assertEqual(blocks[-1][1], "Mesh.Update")

    def test_invalid_monitor(self):
        for bad in ("NaN", "3.5,3.5", "3", "5", "1", "3.4,"):
            with self.assertRaises(ValueError):
                Plan(self.base, bad)

    def test_ffs(self):
        rows = read_ffs(self.demo)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[1].GHz, 3.8)
        self.assertAlmostEqual(rows[1].D_peak_dBi, 10 * math.log10(1.5), delta=0.01)
        self.assertAlmostEqual(rows[1].Radiation_pct, 80)
        self.assertAlmostEqual(rows[1].Total_pct, 72)

    def test_isotropic(self):
        r = calculate([0.4, 0.8, 1, 1e9], self.grid, 4, 3)
        self.assertAlmostEqual(r.D_peak_dBi, 0)
        self.assertAlmostEqual(r.Gain_peak_dBi, 10 * math.log10(0.5))
        self.assertAlmostEqual(r.Realized_peak_dBi, 10 * math.log10(0.4))

    def test_invalid_power(self):
        for p in ([0, 0, 1, 1], [1, 2, 1, 1], [0.9, 0.8, 1, 1]):
            with self.assertRaises(ValueError):
                calculate(p, self.grid, 4, 3)

    def test_incomplete_grid(self):
        with self.assertRaises(ValueError):
            calculate([1] * 4, self.grid[:-1], 4, 3)

    def test_partial_sphere(self):
        with self.assertRaises(ValueError):
            calculate([1] * 4, [[p, t / 2, *rest] for p, t, *rest in self.grid], 4, 3)

    def test_zero_field(self):
        with self.assertRaises(ValueError):
            calculate([1] * 4, [[p, t, 0, 0, 0, 0] for p, t, *_ in self.grid], 4, 3)

    def test_export(self):
        with TemporaryDirectory() as td:
            f = Path(td) / "summary.csv"
            export(f, read_ffs(self.demo))
            with f.open(encoding="utf-8-sig") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 3)
            with self.assertRaises(FileExistsError):
                export(f, read_ffs(self.demo))
