from pathlib import Path
import unittest
from research.reconstruction import selected, solids, normalize, KIND
from research.paired_layers import align, inside
from research.pdf_port import endpoints
from research.local_digits import bank
from cst_engine.pdf_generation import plan
from designs.design_manager import DesignManager
import numpy as np


class TwoLayerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = DesignManager.load_design(
            Path("assets/demo/PPEECS_24041_OF/Model_1d/design.json")
        )["parameters"]

    def test_plan(self):
        b = plan(self.p)
        code = "".join(item[1] for item in b.steps)
        self.assertEqual(code.count('.Name "DGS_'), len(self.p["back_tiles_px"]))
        self.assertIn("Metal_0", code)
        self.assertNotIn('.Name "Ground"', code)

    def test_stack(self):
        seq = list(solids(self.p))
        self.assertTrue(all(t[-2:] == (-0.035, 0.0) for t in seq if t[0] == "Ground"))
        self.assertTrue(all(t[-2] == 1.6 for t in seq if t[0] == "Pattern"))
        self.assertEqual(self.p["slot_count"], 17)

    def test_overlap(self):
        for p in [
            dict(self.p, full_ground=True),
            dict(self.p, back_tiles_px=[[0, 0, 2, 2], [1, 1, 3, 3]]),
        ]:
            with self.assertRaises(ValueError):
                normalize(KIND, p)

    def test_port(self):
        p = dict(self.p, feed_px=[[332, 790]])
        self.assertEqual(endpoints(p)[0][2], 0.0)
        with self.assertRaises(ValueError):
            endpoints(dict(p, back_tiles_px=[[0, 0, 1, 1]]))

    def test_direction(self):
        m = np.zeros((40, 40), bool)
        m[5:30, 8:15] = True
        m[25:30, 8:29] = True
        self.assertTrue(align(m, ~np.fliplr(m))[0])
        self.assertFalse(align(m, ~m)[0])

    def test_roi(self):
        items = [dict(native=True, pdf_box=[1, 2, 5, 10], page=n) for n in [1, 2]]
        self.assertEqual(len(inside(items, 1, [0, 0, 20, 20])), 1)
        self.assertFalse(inside(items, 1, [10, 10, 20, 20]))

    def test_digit_data(self):
        self.assertEqual(set(bank()[1]), set("0123456789"))
