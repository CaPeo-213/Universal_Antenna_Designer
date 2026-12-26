import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from radiation.pattern import beam, db, export, read_ffs


class TestPattern(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a, cls.b = read_ffs(
            Path(__file__).resolve().parents[1] / "assets" / "demo" / "demo_pattern.ffs"
        )

    def test_peak(self):
        self.assertAlmostEqual(self.b.summary.Theta_deg, 20)
        self.assertEqual(self.b.GHz, 4)

    def test_wrap(self):
        p, l, r = beam(self.a.cut(0))
        self.assertEqual(p, 0)
        self.assertAlmostEqual(l + r, 90, places=4)

    def test_orthogonal(self):
        _, l, r = beam(self.a.cut(90))
        self.assertAlmostEqual(l + r, 65.53, delta=0.3)

    def test_tilt(self):
        p, l, r = beam(self.b.cut(0))
        self.assertAlmostEqual(p, 20)
        self.assertAlmostEqual(l + r, 90, delta=1e-5)  # rounded FFS fields

    def test_opposite(self):
        self.assertEqual(beam(self.b.cut(180))[0], 340)

    def test_no_crossing(self):
        self.assertIsNone(beam(np.ones(72))[1])
        self.assertIsNone(beam(np.zeros(72))[0])

    def test_separate_lobes(self):
        self.assertEqual(beam([1, 0, 0.8, 0, 0, 0]), (0, 30, 30))

    def test_mesh_closed(self):
        for a in self.a.mesh():
            np.testing.assert_allclose(a[0], a[-1], atol=1e-12)

    def test_azimuth_interpolation(self):
        np.testing.assert_allclose(self.b.cut(2.5), (self.b.cut(0) + self.b.cut(5)) / 2)

    def test_decibels(self):
        self.assertAlmostEqual(db(0.5), -3.01029995664)
        self.assertEqual(db(0), -np.inf)

    def test_csv(self):
        with TemporaryDirectory() as td:
            path = Path(td) / "out.csv"
            export(path, self.a, 0)
            with path.open(encoding="utf-8-sig") as f:
                data = list(csv.DictReader(f))
            self.assertEqual(len(data), 144)
            self.assertAlmostEqual(
                float(data[0]["gain_dBi"]), self.a.summary.Gain_peak_dBi
            )
            with self.assertRaises(FileExistsError):
                export(path, self.a, 0)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            beam([1, 2, np.nan, 0])
