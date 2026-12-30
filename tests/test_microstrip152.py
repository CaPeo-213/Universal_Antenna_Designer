import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import numpy as np
from shapely import Point
from simulation import microstrip as ms, microstrip_io as io
from simulation.rlc import Branch
from tests.qt_support import application


def source(kind="BP", a=2400, b=2485):
    return dict(kind=kind, low=a, high=b, z0=50, n=3, family="Butterworth", ripple=0.5)


class PCB(unittest.TestCase):
    def test_line(self):
        s = ms.Spec()
        widths = []
        for z in (22, 50, 100):
            w, eff, wave, end = ms.synth(z, 2400, s)
            widths.append(w)
            self.assertAlmostEqual(ms.line(w, s.er, s.h, s.t)[0], z)
            self.assertTrue(1 < eff < s.er)
            self.assertAlmostEqual(wave * 2400 * eff**0.5, 299792.458)
        self.assertTrue(widths[0] > widths[1] > widths[2])
        self.assertAlmostEqual(widths[1], 1.0974, places=4)

    def test_presets(self):
        for name, (er, loss, h) in ms.MATERIALS.items():
            for a, b in ms.rf.BANDS:
                for k in ms.NAMES:
                    with self.subTest(name=name, band=a, kind=k):
                        d = ms.build(
                            source("LP" if k in ms.LP else "BP", a, b),
                            ms.Spec(kind=k, material=name, er=er, loss=loss, h=h),
                        )
                        self.assertEqual(len(d["islands"]), 5 if k in ms.BP else 1)
                        self.assertEqual(
                            len(d["vias"]),
                            3 if k in ("Short Stub", "Interdigital") else 0,
                        )
                        for pt in d["ports"]:
                            self.assertLess(
                                min(p.distance(Point(*pt)) for p in d["islands"]), 1e-6
                            )
                        for pt in d["vias"]:
                            self.assertTrue(
                                any(
                                    p.covers(Point(*pt).buffer(0.15))
                                    for p in d["islands"]
                                )
                            )

    def test_energy(self):
        for k in ms.NAMES:
            d = ms.build(source("LP" if k in ms.LP else "BP"), ms.Spec(kind=k))
            result = ms.transmission(d)
            if k in ms.BP:
                self.assertIsNone(result)
                self.assertEqual(len(d["coupling"]), 4)
                self.assertTrue(all(x > 0 for _, x in d["coupling"]))
            else:
                f, a, t, b = result
                for r in (a, b):
                    np.testing.assert_allclose(abs(r) ** 2 + abs(t) ** 2, 1, atol=1e-10)
                if k not in ms.LP:
                    self.assertAlmostEqual(
                        abs(t[f == d["f0"]][0]), float(k == "Short Stub")
                    )

    def test_invalid(self):
        for s in [
            ms.Spec(kind="Interdigital", via=3),
            ms.Spec(gap=0),
            ms.Spec(kind=ms.LP[0]),
        ]:
            with self.assertRaises(ValueError):
                ms.build(source(), s)

    def test_rlc(self):
        from gui.microstrip import from_rlc

        p = source("LP")
        parts = [
            Branch("A", "S", "RL_CP", 0.1, 2, 0.01),
            Branch("B", "P", "C", c=1),
            Branch("D", "S", "L", l=2),
        ]
        lc = from_rlc(p, parts)
        s = ms.Spec(kind=ms.LP[0])
        a = ms.build(p, s, lc)
        b = ms.build(p, s, [("S", 4, 0)] + lc[1:])
        self.assertAlmostEqual(b["rows"][0][3], 2 * a["rows"][0][3])
        with self.assertRaises(ValueError):
            from_rlc(p, [Branch("R", "S", "R", r=2)] + parts[1:])

    def test_export(self):
        with TemporaryDirectory() as t:
            for k in ms.NAMES:
                dest = Path(t) / k
                d = ms.build(source("LP" if k in ms.LP else "BP"), ms.Spec(kind=k))
                io.save(dest, d)
                self.assertEqual(io.load(dest / "microstrip.json")["rects"], d["rects"])
                macro = (dest / "microstrip.bas").read_text()
                self.assertEqual(macro.count(".PortNumber"), 2)
                self.assertEqual(
                    macro.count('Solid.Subtract "UAD_MS:Board"'), len(d["vias"])
                )
                self.assertIn("LWPOLYLINE", (dest / "layout.dxf").read_text())
                self.assertEqual((dest / "line_estimate.s2p").exists(), k not in ms.BP)

    def test_dialog(self):
        app = application()
        from gui.filters import FilterDialog
        from gui.microstrip import MicrostripDialog

        w = FilterDialog()
        with patch.object(MicrostripDialog, "exec", return_value=0) as run:
            w.ms_button.click()
            run.assert_called_once()
        w.close()
        p = source()
        d = MicrostripDialog(None, p, ms.rf.design(**p))
        d.fields["kind"].setCurrentText(ms.LP[0])
        self.assertFalse(d.save.isEnabled())
        d.fields["kind"].setCurrentText("Hairpin")
        self.assertTrue(d.save.isEnabled())
        with TemporaryDirectory() as root, patch(
            "gui.microstrip.QFileDialog.getExistingDirectory", return_value=root
        ):
            d.export()
            self.assertTrue((Path(root) / "PCB_Hairpin/layout.png").exists())
        d.close()
