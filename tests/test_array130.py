import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import numpy as np
from antennas import library
from antennas.arrays import model, output
from antennas.arrays.element import element, from_file, overlap
from antennas.arrays.model import build, analyze


class Arrays(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(len(library.search()), 70)
        self.assertEqual(set(x.key for x in library.search()), set(library.ENTRIES))

    def test_uniform(self):
        peak, width, sll = analyze(build({}))[2]
        self.assertAlmostEqual(peak, 0)
        self.assertAlmostEqual(width, 12.8, 1)
        self.assertAlmostEqual(sll, -12.8, 1)

    def test_single(self):
        self.assertEqual(analyze(build(dict(nx=1)))[2], (None, None, None))

    def test_scan(self):
        for t in [-40, 25]:
            self.assertAlmostEqual(analyze(build(dict(theta=t)))[2][0], t)

    def test_tapers(self):
        for taper in model.TAPERS[1:]:
            self.assertAlmostEqual(
                analyze(build(dict(nx=16, taper=taper)))[2][2], -30, delta=0.2
            )

    def test_invalid(self):
        for v in [
            dict(layout="Circular", nx=2),
            dict(frequency=float("nan")),
            dict(nx=1.1),
            dict(layout="Conformal", radius=0.05),
            dict(layout="Rectangular", nx=32, ny=10),
        ]:
            with self.assertRaises(ValueError):
                build(v)
        for w in [[], [[[0, 0]]], [[[-1, 0]]], [[[1, float("inf")]]]]:
            with self.assertRaises(ValueError):
                build(dict(nx=1), 1, w)

    def test_mm(self):
        a = build({})
        np.testing.assert_allclose(
            a.xyz, build(dict(unit="mm", dx=a.wavelength / 2)).xyz
        )

    def test_frames(self):
        for layout in model.LAYOUTS:
            a = build(dict(layout=layout))
            np.testing.assert_allclose(np.linalg.det(a.frames), 1)
            if layout == "Circular":
                np.testing.assert_allclose(
                    np.linalg.norm(a.xyz, axis=1), 2 * a.wavelength
                )
            if layout == "Conformal":
                np.testing.assert_allclose(
                    a.xyz[8:, 1] - a.xyz[:8, 1], 0.5 * a.wavelength
                )
                np.testing.assert_allclose(
                    a.xyz[:, [0, 2]] + [0, 2 * a.wavelength],
                    a.frames[:, [0, 2], 2] * 2 * a.wavelength,
                )
            np.testing.assert_allclose(a.xyz[:, :2].mean(axis=0), 0, atol=1e-10)

    def test_export(self):
        a = build(dict(nx=3, dx=1.0), 2)
        a.weights[:, 1, 1] = [0, 45, 90]
        self.assertFalse(np.allclose(analyze(a, 0)[1], analyze(a, 1)[1]))
        with TemporaryDirectory() as t:
            p = Path(t) / "out"
            output.export(p, a, element("cross45"))
            b, e = output.load(p / "array.json")
            np.testing.assert_allclose(a.weights, b.weights)
            self.assertIn('.PortNumber "6"', (p / "array.bas").read_text())
            with (p / "ports.csv").open(encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 6)
            self.assertEqual(float(rows[-1]["phase_deg"]), 90)

    def test_overlap(self):
        a = build(dict(dx=0.001))
        e = element("rectangular")
        self.assertTrue(overlap(a, e))
        with TemporaryDirectory() as t:
            p = Path(t) / "export"
            output.export(p, a, e)
            self.assertFalse((p / "array.bas").exists())
            self.assertTrue((p / "array.json").exists())

    def test_fractal(self):
        p = (
            Path(__file__).resolve().parents[1]
            / "assets/demo/fractal120/Peano/design.json"
        )
        self.assertEqual(from_file(p).key, "fp_peano")

    def test_submit(self):
        from tests.test_pdf_generation import Connection
        from cst_engine.cst_controller import CSTController
        from cst_engine.vba_engine import VBAEngine
        from cst_engine.pdf_generation import submit

        engine = VBAEngine(CSTController(Connection()))
        with TemporaryDirectory() as t:
            a = build(dict(nx=2, dx=1.0))
            result = submit(
                engine,
                output.project(a, element("rectangular")),
                Path(t) / "a.cst",
                Path(t) / "records",
                save_record=output.save_record,
            )
            np.testing.assert_allclose(output.load(result["record"])[0].xyz, a.xyz)

    def test_gui(self):
        from tests.qt_support import application
        from gui.array_pro import ArrayPro

        app = application()
        d = ArrayPro(None, "cross45")
        try:
            self.assertEqual(d.table.rowCount(), 16)
            d.table.item(0, 6).setText("0,4")
            self.assertFalse(d.save.isEnabled())
            d.apply.click()
            self.assertAlmostEqual(d.arr.weights[0, 0, 0], 0.4)
            self.assertEqual(d.arr.weights[0, 1, 0], 1.0)
            d.fields["layout"].setCurrentText("Rectangular")
            d.rebuild()
            self.assertEqual(d.table.rowCount(), 32)
        finally:
            d.close()


def check_template(self, key):
    e = element(key)
    self.assertEqual(e.key, key)
    self.assertTrue(e.parts)
    for part in e.parts:
        self.assertTrue(list(part.faces()))
    a = build(dict(nx=1), len(e.ports))
    code = output.macro(output.project(a, e))
    self.assertEqual(code.count("With DiscretePort"), len(e.ports))
    self.assertIn('.PortNumber "1"', code)
    self.assertTrue(np.isfinite(e.ports).all())


for key in library.ENTRIES:
    setattr(Arrays, "test_element_" + key, lambda self, k=key: check_template(self, k))
