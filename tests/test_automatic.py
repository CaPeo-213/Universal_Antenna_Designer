import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from antennas.catalog import REGISTRY
from designs.automatic import Requirements, recommend, save_bundle
from designs.design_manager import DesignManager


def choice(**kwargs):
    return recommend(Requirements(**kwargs))


class TestAutomatic(unittest.TestCase):
    def test_default(self):
        r = choice()
        self.assertEqual(r["band_ghz"], (3.75, 3.85))
        self.assertEqual(r["recommended"], "rectangular")
        self.assertAlmostEqual(r["candidates"][0]["size_mm"][2], 1.67)
        self.assertEqual(len(r["candidates"]), 5)

    def test_omni(self):
        self.assertEqual(choice(pattern="omni", ground="no")["recommended"], "dipole")
        self.assertEqual(
            choice(pattern="omni", ground="yes")["recommended"], "monopole"
        )

    def test_gain(self):
        self.assertEqual(choice(gain_dbi=9)["recommended"], "yagi")
        self.assertEqual(choice(gain_dbi=2)["recommended"], "dipole")
        self.assertEqual(
            choice(gain_dbi=9, pattern="broadside")["recommended"], "rectangular"
        )

    def test_yagi_resize(self):
        row = choice(pattern="endfire", gain_dbi=12, max_x_mm=50)["candidates"][0]
        self.assertEqual(row["kind"], "yagi")
        self.assertEqual(row["design"]["parameters"]["directors"], 2)
        self.assertLess(row["size_mm"][0], 50)
        self.assertIsNone(choice(pattern="endfire", max_x_mm=20)["recommended"])

    def test_compact(self):
        self.assertEqual(
            choice(priority="compact", construction="pcb")["recommended"], "circular"
        )
        self.assertEqual(
            choice(priority="low", pattern="omni")["recommended"], "monopole"
        )

    def test_incompatible(self):
        r = choice(pattern="omni", construction="pcb")
        self.assertIsNone(r["recommended"])
        with TemporaryDirectory() as folder, self.assertRaises(ValueError):
            save_bundle(folder, r)

    def test_axes(self):
        for axis in "xyz":
            self.assertIsNone(choice(**{"max_" + axis + "_mm": 0.1})["recommended"])
        self.assertEqual(choice(max_z_mm=2, max_y_mm=41)["recommended"], "circular")

    def test_invalid(self):
        for kw in [
            dict(pattern="unknown"),
            dict(bandwidth_mhz=7600),
            dict(frequency_ghz=0),
            dict(tan_delta=-1),
            dict(epsilon_r=1),
            dict(gain_dbi=float("nan")),
            dict(max_x_mm=-1),
            dict(s11_db=1),
            dict(priority="bad"),
            dict(ground="bad"),
        ]:
            with self.subTest(kw=kw), self.assertRaises(ValueError):
                choice(**kw)

    def test_custom(self):
        design = choice(substrate="RO", epsilon_r=3.55, substrate_height_mm=0.508)[
            "candidates"
        ][0]["design"]
        self.assertEqual(design["material_name"], "RO")
        self.assertEqual(design["parameters"]["epsilon_r"], 3.55)
        self.assertAlmostEqual(
            design["calculated_dimensions"]["substrate_height_mm"], 0.508
        )

    def test_roundtrip(self):
        r = choice()
        with TemporaryDirectory() as folder:
            for i, row in enumerate(r["candidates"]):
                path = save_bundle(folder, r, i)
                data = json.loads(
                    path.with_name("selection.json").read_text(encoding="utf8")
                )
                self.assertEqual(data["selected"], row["kind"])
                self.assertEqual(data["verification"], "pending")
                rec = DesignManager.load_design(path)
                dims, history = REGISTRY.generate(row["kind"], rec["parameters"])
                self.assertTrue(history)
                self.assertEqual(dims, rec["calculated_dimensions"])
            self.assertNotEqual(save_bundle(folder, r, 4), path)

    def test_gui(self):
        from tests.qt_support import application, create_test_window, dispose_window

        app = application()
        from gui.auto_design import AutoDesignDialog, Setup

        with TemporaryDirectory() as root:
            host = create_test_window(
                dict(
                    default_project_dir=root, cst_install_dir=root, python_api_paths=[]
                )
            )
            try:
                d = AutoDesignDialog(host)
                self.assertIn("18.5493", d.summary.text())
                d.fields["frequency_ghz"].setValue(2.45)
                self.assertFalse(d.save_button.isEnabled())
                d.fields["pattern"].setCurrentIndex(1)
                d.calculate()
                self.assertEqual(d.report["recommended"], "dipole")
                captured = []
                with patch.object(
                    Setup,
                    "exec",
                    lambda s: captured.append(
                        (s.low.value(), s.high.value(), s.design["antenna_type"])
                    ),
                ), patch("gui.auto_design.QMessageBox.warning") as warn:
                    d.export(True)
                    warn.assert_not_called()
                self.assertEqual(captured, [(2.4, 2.5, "dipole")])
                d.fields["max_x_mm"].setValue(0.1)
                d.calculate()
                self.assertFalse(d.setup_button.isEnabled())
                d.close()
            finally:
                dispose_window(host)
