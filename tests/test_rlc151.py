from pathlib import Path
import unittest, json
from unittest.mock import patch
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
import numpy as np
from tests.qt_support import application
from gui.rlc import RLCDialog, schematic
from gui.filter_pro import ProDialog
from simulation import rlc, filter_pro as pro
from simulation.rlc import Branch

ROOT = Path(__file__).resolve().parents[1] / "assets"


class Conversion(unittest.TestCase):
    def setUp(self):
        self.p, self.s, self.items, *_ = pro.load(
            ROOT / "filter151/2400-2485/LP/filter_pro.json"
        )

    def test_all_designs(self):
        files = list((ROOT / "demo/v150").glob("*/*/filter.json"))
        self.assertEqual(len(files), 36)
        for file in files:
            d = json.loads(file.read_text())
            s, p = d["stages"], d["parameters"]
            parts = pro.select(s, pro.catalog())
            with self.subTest(filter=str(file)):
                net = rlc.convert(s, parts)
                f, *out = rlc.response(p, net)
                np.testing.assert_allclose(
                    out, pro.response(f, s, parts, p["z0"]), rtol=1e-10, atol=1e-10
                )
                ElementTree.fromstring(schematic(p, net))

    def test_resistors(self):
        for b in [Branch("a", "S", "R", 50), Branch("a", "P", "R", 50)]:
            f, a, t, d = rlc.response(self.p, [b])
            np.testing.assert_allclose(abs(t), 2 / 3)
            np.testing.assert_allclose(abs(a), 1 / 3)

    def test_invalid(self):
        r = Branch("R", "S", "R", 50)
        for bad in [
            [],
            [r, r],
            [Branch("a", "S", "L", 0, -1)],
            [Branch("x", "P", "C")],
            [Branch("b", "S", "R", 10, 1)],
        ]:
            with self.assertRaises(ValueError):
                rlc.response(self.p, bad)

    def test_roundtrip(self):
        branches = rlc.convert(self.s, self.items)
        branches.append(Branch("Extra", "P", "R", 220))
        with TemporaryDirectory() as t:
            root = Path(t) / "test"
            rlc.save(root, self.p, branches)
            self.assertEqual(rlc.load(root / "rlc.json"), (self.p, branches))
            self.assertIn(
                "R4 3 0 2.200000000000000e+02", (root / "rlc.cir").read_text()
            )

    def test_ui(self):
        app = application()
        pro_ui = ProDialog(None, self.p, self.s)
        d = RLCDialog(pro_ui, self.p, self.s, self.items)
        try:
            with patch("gui.rlc.RLCDialog.exec") as fn:
                pro_ui.rlc_button.click()
                fn.assert_called_once()
            self.assertTrue(d.svg.renderer().isValid())
            d.fill(d.p, [])
            d.kind.setCurrentText("L")
            d.add("S")
            d.kind.setCurrentText("C")
            d.add("P")
            d.table.item(0, 4).setText("6,8")
            self.assertFalse(d.export_button.isEnabled())
            d.update_circuit()
            self.assertTrue(d.export_button.isEnabled(), d.status.text())
            self.assertEqual(d.branches[0].l, 6.8)
            with TemporaryDirectory() as t:
                with patch("gui.rlc.QFileDialog.getExistingDirectory", return_value=t):
                    d.export()
                root = Path(t) / "RLC"
                self.assertTrue((root / "schematic.svg").exists())
                self.assertEqual(rlc.load(root / "rlc.json")[1], d.branches)
        finally:
            d.close()
            pro_ui.close()
