import unittest
from pathlib import Path
from designs.design_manager import DesignManager
from research.vector_geometry import model, stats, polygon
from research.reconstruction import macro, normalize
from cst_engine.pdf_generation import plan
from research.vector_export import scene


def read(name="shapes"):
    return DesignManager.load_design(
        Path("assets/demo/vector083") / name / "design.json"
    )["parameters"]


class TestVectors(unittest.TestCase):
    def test_features(self):
        parts = model(read())
        self.assertTrue(all(polygon(i["rings"]).is_valid for i in parts))
        counts = stats(parts)
        for key in ("U", "L", "arcs", "diagonal", "circles"):
            self.assertEqual(counts[key], 1, key)

    def test_history(self):
        p = read()
        text = macro(p)
        self.assertIn(".LineTo", text)
        self.assertIn("With Cylinder", text)
        self.assertEqual(text.count("Solid.Subtract"), 2)
        self.assertEqual(len(plan(p).steps), 7)
        self.assertTrue(scene(p))

    def test_pixel_mode(self):
        p = read()
        base = stats(model(p))
        p["vector_tol"] = 0
        exact = stats(model(p))
        self.assertGreater(exact["vertices"], base["vertices"])
        self.assertEqual(exact["holes"], base["holes"])

    def test_bad_tolerance(self):
        for v in (-1, 3, float("nan"), True):
            with self.assertRaises(ValueError):
                normalize("pdf_planar", dict(read(), vector_tol=v))

    def test_fractal_dgs(self):
        parts = model(read("Antenna-1-d"))
        self.assertEqual(
            {q["layer"]: len(q["rings"]) - 1 for q in parts}, {"top": 17, "bottom": 1}
        )

    def test_dialog(self):
        from tests.qt_support import application
        from research.reconstruction_view import ReconstructionDialog

        app = application()
        dialog = ReconstructionDialog(None, read())
        self.assertEqual(dialog.vector.currentData(), 1.1)
        dialog.close()
        dialog.deleteLater()
        app.processEvents()
