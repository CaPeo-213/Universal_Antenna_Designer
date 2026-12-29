"""Fractal Pro geometry, UI, JSON, export and recorded CST history."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from types import SimpleNamespace
from shapely import Point
from antennas.fractal import pro
from research.pdf_port import endpoints
from research.vector_export import scene
from research.vector_edit import Editor
from designs.design_manager import DesignManager
from tests.test_pdf_generation import Connection
from cst_engine.cst_controller import CSTController
from cst_engine.vba_engine import VBAEngine
from cst_engine.pdf_generation import submit
from tests.qt_support import application, create_test_window, dispose_window
from gui.fractal_pro import FractalPro


def check_family(self, kind):
    default = pro.geometry(dict(kind=kind))
    self.assertTrue(default.is_valid)
    other = pro.geometry(dict(kind=kind, ratio=0.9))
    self.assertGreater(default.symmetric_difference(other).area, 1e-8)
    for level in (1, pro.LIMITS[kind]):
        p = pro.build(dict(kind=kind, order=level))
        a, b = endpoints(p)
        self.assertEqual(a[2], 0)
        self.assertEqual(b[2], p["substrate_height_mm"])
        self.assertTrue(pro.geometry(p["fractal_recipe"]).contains(Point(*b[:2])))
        self.assertEqual(set(scene(p)), {"Ground", "Pattern", "Substrate"})
        self.assertEqual(Editor(p).data, p["edited_mm"])
        code = pro.setup_macro(p)
        self.assertEqual(code.count("With DiscretePort"), 1)
        self.assertNotIn("Solver.Start", code)
        self.assertEqual(code.count("Solid.Subtract"), p["slot_count"])
    with self.assertRaises(ValueError):
        pro.build(dict(kind=kind, order=level + 1))


class ProTests(unittest.TestCase):
    def test_grid(self):
        for fn, base, n in [(pro.peano, 3, 3), (pro.hilbert, 2, 5)]:
            pts = fn(n)
            self.assertEqual(len(set(pts)), base ** (2 * n))
            self.assertTrue(
                all(
                    abs(x - u) + abs(y - v) == 1 for (x, y), (u, v) in zip(pts, pts[1:])
                )
            )

    def test_count(self):
        for k, num in [
            ("Sierpinski", 13),
            ("Custom", 73),
            ("Vicsek", 124),
            ("Cantor", 7),
        ]:
            self.assertEqual(len(pro.geometry(dict(kind=k, order=3)).interiors), num)

    def test_port(self):
        p = pro.build(dict(kind="Custom", order=1, feed=[10.0, 0.0], ohms=75))
        self.assertAlmostEqual(endpoints(p)[0][0], 10.0, delta=0.04)
        self.assertIn('.Impedance "75"', pro.setup_macro(p))
        for pt in [[0, 0], [45, 0], [0], [0, float("nan")]]:
            with self.assertRaises(ValueError):
                pro.build(dict(kind="Custom", order=1, feed=pt))

    def test_input(self):
        for change in [
            dict(kind="Unknown"),
            dict(ratio=0),
            dict(mask="111111111"),
            dict(mask="000000000"),
            dict(order=True),
            dict(ohms=0),
            dict(width=5, kind="Peano", order=3),
        ]:
            with self.assertRaises(ValueError):
                pro.build(change)

    def test_export(self):
        p = pro.build(dict(kind="Custom", order=2, mask="010101010", ratio=0.95))
        with TemporaryDirectory() as td:
            root = pro.export(p, Path(td) / "custom")
            for name in ["design.json", "fractal.json"]:
                self.assertEqual(pro.build(pro.load_recipe(root / name)), p)
            self.assertEqual(
                DesignManager.load_design(root / "design.json")["parameters"], p
            )
            self.assertNotIn("DiscretePort", (root / "geometry.bas").read_text())
            self.assertIn("DiscretePort", (root / "fractal_setup.bas").read_text())
            with self.assertRaises(FileExistsError):
                pro.export(p, root)

    def test_submit(self):
        c = Connection()
        engine = VBAEngine(CSTController(c))
        job = pro.project(pro.build(dict(kind="Peano", frequency_ghz=2.45)))
        with TemporaryDirectory() as td:
            result = submit(engine, job, Path(td) / "a.cst", Path(td) / "records")
            self.assertEqual(result["history"], len(job.steps))
            blocks = dict(job.steps)
            self.assertIn("1.96", blocks["Band GHz"])
            self.assertIn("2.94", blocks["Band GHz"])
            self.assertIn(".SetP2", blocks["Discrete port 1"])
            self.assertEqual(
                c.project.model3d.add_to_history.call_count, len(job.steps)
            )
            self.assertEqual(pro.load_recipe(result["record"])["kind"], "Peano")

    def test_ui(self):
        app = application()
        w = FractalPro(None)
        try:
            w.show()
            app.processEvents()
            w.kind.setCurrentText("Custom")
            self.assertIsNotNone(w.snapshot, w.status.text())
            w.cells[1].click()
            self.assertFalse(w.save.isEnabled())
            w.draw.click()
            self.assertEqual(w.snapshot["fractal_recipe"]["mask"], "010010000")
            w.pick(
                SimpleNamespace(button=1, inaxes=True, dblclick=False, xdata=0, ydata=0)
            )
            self.assertFalse(w.save.isEnabled())
            w.auto.setChecked(True)
            w.draw.click()
            self.assertTrue(w.save.isEnabled())
            self.assertTrue(w.restore(pro.options(dict(kind="Hilbert", order=4))))
            self.assertEqual(w.order.value(), 4)
        finally:
            w.close()
            w.deleteLater()
            app.processEvents()

    def test_library(self):
        app = application()
        with TemporaryDirectory() as td:
            host = create_test_window(
                dict(default_project_dir=td, cst_install_dir=td, python_api_paths=[])
            )
            try:
                with patch.object(FractalPro, "exec", return_value=0) as launch:
                    host.show_library().fractal_pro.click()
                    launch.assert_called_once()
                self.assertEqual(host.vba_engine.history_count, 0)
            finally:
                dispose_window(host)


for family in pro.LIMITS:
    setattr(ProTests, "test_" + family, lambda self, k=family: check_family(self, k))
