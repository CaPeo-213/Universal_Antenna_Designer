import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from simulation import matching as rf
from tests.qt_support import application, create_test_window, dispose_window
from tests.test_stability import config
from gui.matching import MatchingDialog

DEMO = Path(__file__).resolve().parents[1] / "assets/demo/matching140"


class Matching(unittest.TestCase):
    def test_exact(self):
        for k in ("L", "π", "T"):
            for r in [5, 25, 50, 75, 120]:
                for x in [-80, -5, 0, 10, 80]:
                    for ref in [50, 75]:
                        with self.subTest(kind=k, r=r, x=x, ref=ref):
                            z = r + 1j * x
                            nets = rf.synthesize(z, ref, 3.8, k)
                            self.assertTrue(nets)
                            for net in nets:
                                self.assertLessEqual(len(net), 3)
                                self.assertTrue(all(v > 0 for m, c, v in net))
                                self.assertLess(
                                    abs(rf.transform(3.8, z, net) - ref), 1e-8
                                )

    def test_component_units(self):
        self.assertAlmostEqual(rf.transform(1, 50, [("S", "L", 1)]), 50 + 2j * np.pi)
        self.assertAlmostEqual(
            rf.transform(1, 50, [("S", "C", 1)]), 50 - 1000j / (2 * np.pi)
        )

    def test_bypass(self):
        self.assertEqual(rf.synthesize(50, 50, 1), [[]])

    def test_invalid(self):
        for v in (0, -1, np.inf, np.nan):
            with self.assertRaises(ValueError):
                rf.synthesize(v, 50, 1)
            with self.assertRaises(ValueError):
                rf.transform(1, 50, [("P", "C", v)])

    def test_band(self):
        self.assertEqual(rf.band([1, 2, 3], [-5, -15, -5], 1), (1.5, 2.5))
        self.assertIsNone(rf.band([1, 2, 3], [-5, -15, -5], 0))

    def test_s1p(self):
        with TemporaryDirectory() as t:
            p = Path(t) / "r.s1p"
            for kind, a in [
                ("RI", "0 0.5"),
                ("MA", "0.5 90"),
                ("DB", "-6.020599913 90"),
            ]:
                p.write_text(f"! Test\n# MHz S {kind} R 75\n900 {a} ! sample\n1100 {a}")
                d = rf.read_load(p)
                f, z, i = rf.sweep(d, 1)
                np.testing.assert_allclose(f, [0.9, 1, 1.1])
                np.testing.assert_allclose(z, 45 + 60j)
                self.assertEqual(i, 1)

    def test_demo(self):
        np.testing.assert_allclose(
            rf.read_load(DEMO / "load.csv"),
            rf.read_load(DEMO / "example.s1p"),
            atol=1e-10,
        )
        d = rf.read_load(DEMO / "example_pi/matched.s1p")
        np.testing.assert_allclose(rf.sweep(d, 3.8)[1][150], 50, atol=1e-8)

    def test_bad_file(self):
        with TemporaryDirectory() as t:
            p = Path(t) / "r.s1p"
            for s in [
                "# GHz S DB R 50\n1 -10\n2 -20",
                "# GHz Z RI R 50\n1 0 0\n2 0 0",
                "# GHZ S RI R 50\n1 1 0\n2 1 0",
                "1 0 0\n1 0 0",
            ]:
                p.write_text(s)
                with self.assertRaises(ValueError):
                    rf.read_load(p)

    def test_outside(self):
        with self.assertRaises(ValueError):
            rf.sweep(rf.read_load(DEMO / "load.csv"), 1)

    def test_ui(self):
        app = application()
        d = MatchingDialog()
        try:
            self.assertTrue(d.save.isEnabled(), d.status.text())
            d.kind.setCurrentText("T")
            self.assertFalse(d.save.isEnabled())
            d.calculate()
            self.assertEqual(d.table.rowCount(), 3)
            d.table.item(0, 2).setText("2,2")
            self.assertFalse(d.save.isEnabled())
            d.apply.click()
            self.assertEqual(d.record[2][0][2], 2.2)
            with TemporaryDirectory() as t:
                with patch(
                    "gui.matching.QFileDialog.getExistingDirectory", return_value=t
                ):
                    d.export()
                folder = Path(t) / "Matching"
                for f in [
                    "matching.json",
                    "matched.s1p",
                    "components.csv",
                    "response.csv",
                    "circuit.png",
                    "Smith.png",
                    "S11.png",
                ]:
                    self.assertTrue((folder / f).is_file(), d.status.text())
                with patch(
                    "gui.matching.QFileDialog.getOpenFileName",
                    return_value=(str(folder / "matching.json"), ""),
                ):
                    d.restore()
                self.assertEqual(d.record[2][0][2], 2.2)
                with patch(
                    "gui.matching.QFileDialog.getOpenFileName",
                    return_value=(str(DEMO / "example.s1p"), ""),
                ):
                    d.read()
                self.assertFalse(d.fields["x"].isEnabled())
                self.assertTrue(d.save.isEnabled(), d.status.text())
        finally:
            d.close()

    def test_views(self):
        app = application()
        with TemporaryDirectory() as t:
            w = create_test_window(config(t))
            try:
                l = w.show_library()
                for key, f in [
                    ("edge_minkowski", 0.9),
                    ("pro_slot_patch_u", 3.8),
                    ("cross45", 3.8),
                ]:
                    l.search.setText(key)
                    tabs = l.preview.tabs
                    self.assertEqual(
                        [tabs.tabText(i) for i in range(tabs.count())],
                        ["Mặt trên", "Mô hình 3D", "Mặt dưới", "Mặt trước", "Kích thước", "VBA"],
                    )
                    self.assertTrue(l.preview.figure2d.axes[0].patches)
                    with patch.object(w, "open_matching") as fn:
                        l.match_button.click()
                        fn.assert_called_once_with(f)
            finally:
                dispose_window(w)
