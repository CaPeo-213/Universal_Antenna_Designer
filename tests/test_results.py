import math
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

from results.data import TREE, bands, export, read_csv, read_project, samples


def sweep(db):
    return samples(range(len(db)), [10 ** (v / 20) for v in db])


class Results(unittest.TestCase):
    def test_complex(self):
        p = samples([1, 2], [0.3 + 0.4j, 0])[0]
        self.assertAlmostEqual(p.db, -6.020599913)
        self.assertAlmostEqual(p.vswr, 3)

    def test_two_bands(self):
        edges = bands(sweep([-5, -15, -5, -15, -5]))
        self.assertEqual(len(edges), 2)
        self.assertEqual(edges[0][:2], (0.5, 1.5))
        self.assertEqual(edges[1][:2], (2.5, 3.5))

    def test_open(self):
        edges = bands(sweep([-20, -5, -20]))
        self.assertIsNone(edges[0][0])
        self.assertIsNone(edges[1][1])

    def test_none(self):
        self.assertFalse(bands(sweep([-4, -7, -9])))

    def test_exact(self):
        self.assertEqual(bands(sweep([-5, -10, -11, -10, -5]))[0][:2], (1, 3))

    def test_special(self):
        pts = samples([1, 2, 3], [0, 1, 1.1])
        self.assertEqual(pts[0].db, -math.inf)
        self.assertEqual(pts[1].vswr, math.inf)
        self.assertTrue(math.isnan(pts[2].vswr))
        self.assertAlmostEqual(bands(pts)[0][1], 1 + 10 ** (-0.5))

    def test_bad(self):
        for x, y in [
            ([1], [1]),
            ([1, 1], [1, 2]),
            ([1, 2], [0, math.nan]),
            ([2, 3], [0]),
        ]:
            with self.assertRaises(ValueError):
                samples(x, y)

    def test_csv(self):
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td) / "test.csv"
            pts = samples([4, 3], [0.4j, 0.2])
            export(dest, pts)
            self.assertEqual(pts, read_csv(dest))
            with self.assertRaises(FileExistsError):
                export(dest, pts)

    def test_api(self):
        api = Mock()
        model = api.ProjectFile.return_value.get_3d.return_value
        model.get_tree_items.return_value = [TREE]
        item = model.get_result_item.return_value
        item.get_xdata.return_value = [3100, 3200]
        item.get_ydata.return_value = [0.1j, 0.2j]
        pts, name = read_project("a.cst", "MHz", api)
        self.assertEqual(name, TREE)
        self.assertAlmostEqual(pts[0].f, 3.1)

    def test_no_result(self):
        api = Mock()
        api.ProjectFile.return_value.get_3d.return_value.get_result_item.side_effect = (
            KeyError("missing")
        )
        with self.assertRaises(RuntimeError):
            read_project("a.cst", api=api)
