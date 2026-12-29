import json
import tempfile
import unittest
from pathlib import Path
from tests.test_vector83 import read
from research.vector_review import compare, recommend, evaluate, reference


class TestReview(unittest.TestCase):
    def test_exact_and_threshold(self):
        rows = list(compare(read()))
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0][0]["worst_pct"], 0)
        self.assertEqual(recommend(rows, 0), 0)
        self.assertEqual(rows[recommend(rows, 1)][0]["tolerance_px"], 1.1)
        self.assertIsNone(recommend([({"error": "bad"}, {})], 1))

    def test_two_layers(self):
        p = read("Antenna-1-d")
        report, maps = evaluate(p, reference(p))
        self.assertEqual(set(maps), {"top", "bottom"})
        self.assertEqual(report["stats"]["holes"], 18)
        for v in report["layers"].values():
            self.assertAlmostEqual(
                v["mask_mm2"] + v["added_mm2"] - v["lost_mm2"], v["vector_mm2"]
            )

    def test_orthogonal(self):
        rows = list(compare(read("Antenna-1-d")))
        self.assertEqual(rows[recommend(rows, 1, True)][0]["tolerance_px"], 1.1)
        self.assertEqual(recommend(rows, 0, True), 0)

    def test_scale(self):
        p = dict(read(), pattern_x_mm=30, pattern_y_mm=25, vector_tol=0)
        report, _ = evaluate(p, reference(p))
        self.assertAlmostEqual(report["worst_pct"], 0)

    def test_export(self):
        from research.reconstruction_export import write_bundle

        with tempfile.TemporaryDirectory() as tmp:
            folder = write_bundle(read(), Path(tmp) / "demo")
            self.assertGreater((folder / "vector_review.png").stat().st_size, 1000)
            self.assertEqual(
                json.loads((folder / "vector_review.json").read_text())["tolerance_px"],
                1.1,
            )
            self.assertTrue((folder / "geometry.bas").exists())

    def test_apply(self):
        from tests.qt_support import application
        from research.reconstruction_view import ReconstructionDialog
        from PySide6.QtCore import QTimer

        app = application()
        w = ReconstructionDialog(None, read())

        def select():
            dialog = app.activeModalWidget()
            dialog.limit.setValue(0)
            dialog.apply.click()

        QTimer.singleShot(0, select)
        w.review.click()
        self.assertEqual(w.current["vector_tol"], 0)
        w.vector.setCurrentIndex(0)
        self.assertFalse(w.review.isEnabled())
        w.refresh()
        self.assertFalse(w.review.isEnabled())
        w.close()
        w.deleteLater()
        app.processEvents()
