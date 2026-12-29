import json
import math
from pathlib import Path
import tempfile
import unittest
from shapely import Polygon
from tests.test_vector83 import read
from research.vector_edit import Editor
from research.vector_geometry import model, stats
from research.reconstruction import design, macro
from research.reconstruction_export import write_bundle
from designs.design_manager import DesignManager


class TestEditor(unittest.TestCase):
    def setUp(self):
        self.p = read()
        self.e = Editor(self.p)
        parts = model(self.p)
        self.board = next(i for i, q in enumerate(parts)
                          if q["rings"][0]["kind"] == "rectangle" and len(q["rings"]) == 3)
        self.slot = next(j for j, r in enumerate(parts[self.board]["rings"]) if r["kind"] == "U")
        self.circle = next(i for i, q in enumerate(parts) if q["rings"][0]["kind"] == "circle")
        self.noise = next(i for i, q in enumerate(parts) if q["rings"][0]["kind"] == "polygon")

    def test_vertex_and_history(self):
        old = self.e.data
        self.e.change(self.board, 0, "vertex", x=3, y=13, axis=True)
        self.assertEqual(self.e.data[self.board]["rings"][0][1][1], 13)
        self.assertEqual(self.e.data[self.board]["rings"][0][-1][0], 3)
        self.assertNotEqual(macro(self.e.parameters()), macro(self.p))
        self.e.undo()
        self.assertEqual(self.e.data, old)
        self.e.redo()
        self.assertEqual(self.e.data[self.board]["rings"][0][0], [3, 13])
        self.e.undo()
        self.e.change(self.board, 0, "length", x=27, axis=True)
        self.assertFalse(self.e.future)
        self.assertAlmostEqual(math.dist(*self.e.data[self.board]["rings"][0][:2]), 27)

    def test_insert_remove(self):
        before = self.e.data
        self.e.change(self.board, 0, "insert")
        self.assertEqual(len(self.e.data[self.board]["rings"][0]), 5)
        self.e.change(self.board, 0, "remove", k=1)
        self.assertEqual(self.e.data, before)

    def test_delete(self):
        self.e.change(self.board, self.slot, "delete")
        self.e.change(self.noise, 0, "delete")
        d = design(self.e.parameters())["calculated_dimensions"]["vector"]
        self.assertEqual((d["holes"], d["islands"]), (1, 3))
        self.assertEqual(macro(self.e.parameters()).count("Solid.Subtract"), 1)

    def test_invalid_transaction(self):
        old = self.e.data
        for op, j, x, y in [
            ("size", self.slot, 50, 80),
            ("offset", 0, 50, 0),
            ("offset", 0, 5, 0),
            ("length", 0, 0, 0),
            ("vertex", 0, -23.75, 13.75),
        ]:
            with self.assertRaises(ValueError):
                self.e.change(self.board, j, op, x=x, y=y)
        self.assertEqual(old, self.e.data)
        self.assertFalse(self.e.past)

    def test_curve(self):
        self.e.change(self.circle, 0, "offset", x=0.05)
        m = macro(self.e.parameters())
        self.assertNotIn("With Cylinder", m)
        self.assertEqual(stats(model(self.e.parameters()))["arcs"], 1)

    def test_dgs(self):
        e = Editor(read("Antenna-1-d"))
        i = next(i for i, q in enumerate(e.data) if q["layer"] == "bottom")
        e.change(i, 0, "delete")
        self.assertFalse(any(q["layer"]=="bottom" for q in model(e.parameters())))
        e.undo()
        e.change(i, 1, "delete")
        self.assertEqual(stats(model(e.parameters()))["holes"], 17)
        self.assertEqual(macro(e.parameters()).count("Solid.Subtract"), 17)

    def test_invalid_record(self):
        for d in [
            [None],
            None,
            [{}],
            [dict(layer="top", rings=[[[0, 1], [1, 2], [0, float("nan")]]])],
        ]:
            with self.assertRaises(ValueError):
                design(dict(self.p, edited_mm=d))

    def test_bundle(self):
        self.e.change(self.board, self.slot, "size", x=7.5, y=13)
        self.e.change(self.board, self.slot, "offset", x=0.1, y=0.2)
        p = self.e.parameters()
        l, b, r, t = Polygon(p["edited_mm"][self.board]["rings"][self.slot]).bounds
        self.assertAlmostEqual(r - l, 7.5)
        self.assertAlmostEqual(t - b, 13)
        with tempfile.TemporaryDirectory() as tmp:
            folder = write_bundle(p, Path(tmp) / "demo")
            saved = DesignManager.load_design(folder / "design.json")["parameters"]
            self.assertEqual(saved["edited_mm"], p["edited_mm"])
            self.assertEqual((folder / "geometry.bas").read_text(), macro(saved))
            self.assertEqual(
                json.loads((folder / "contours.json").read_text())["conductors"],
                model(saved),
            )
            for name in [
                "contours.dxf",
                "model.obj",
                "vector_review.png",
                "stack_3d.png",
            ]:
                self.assertGreater((folder / name).stat().st_size, 100)

    def test_permuted_trace(self):
        from unittest.mock import patch
        from research.vector_geometry import trace
        from copy import deepcopy

        def shuffled(*args):
            parts = deepcopy(trace(*args))
            parts.sort(key=lambda pair: pair[0][0]["kind"] != "circle")
            for rings, _ in parts:
                rings[1:] = rings[1:][::-1]
                if rings[0]["kind"] == "rectangle":
                    pts = rings[0]["xy"][::-1]
                    rings[0]["xy"] = pts[2:] + pts[:2]
            return parts

        before = macro(self.p)
        with patch("research.vector_geometry.trace", shuffled):
            restored = Editor(self.p)
            self.assertEqual(restored.data, self.e.data)
            self.assertEqual(macro(self.p), before)
            restored.change(self.board, self.slot, "size", x=7.5, y=13)
            self.assertEqual(stats(model(restored.parameters()))["holes"], 2)

    def test_bad_selection(self):
        for i, j, k in [(-1,0,0), (99,0,0), (self.circle,1,0), (self.board,0,100)]:
            with self.assertRaises(ValueError):
                self.e.change(i, j, "delete", k=k)
        self.assertFalse(self.e.past)

    def test_saved_order(self):
        p = self.e.parameters()
        p["edited_mm"].reverse()
        self.assertEqual(Editor(design(p)["parameters"]).data, p["edited_mm"])

    def test_drag(self):
        from tests.qt_support import application
        from research.vector_edit_view import EditDialog
        from matplotlib.backend_bases import MouseEvent

        app = application()
        w = EditDialog(None, self.p)
        w.populate((self.board, 0), True)
        w.show()
        app.processEvents()
        w.canvas.draw()
        start = w.xy[0]
        for name, pt in [
            ("button_press_event", start),
            ("motion_notify_event", (3, 13)),
            ("button_release_event", (3, 13)),
        ]:
            x, y = w.ax.transData.transform(pt)
            ev = MouseEvent(name, w.canvas, x, y, button=1)
            w.canvas.callbacks.process(name, ev)
        self.assertTrue(w.apply.isEnabled())
        self.assertAlmostEqual(w.xy[0][0], 3)
        self.assertAlmostEqual(w.xy[0][1], 13)
        w.back.click()
        self.assertEqual(w.xy[0], start)
        w.reject()
        w.deleteLater()
        app.processEvents()

    def test_integration(self):
        from tests.qt_support import application
        from research.reconstruction_view import ReconstructionDialog
        from PySide6.QtCore import QTimer

        app = application()
        w = ReconstructionDialog(None, self.p)

        def edit():
            dlg = app.activeModalWidget()
            try:
                dlg.populate((self.board, 0), True)
                dlg.run("length", 27)
                dlg.apply.click()
            finally:
                if dlg.isVisible():
                    dlg.reject()

        QTimer.singleShot(0, edit)
        w.edit_button.click()
        self.assertTrue(w.save.isEnabled())
        self.assertFalse(w.vector.isEnabled())
        self.assertFalse(w.review.isEnabled())
        w.inputs["frequency_ghz"].setText("3.5")
        w.refresh()
        self.assertIn("edited_mm", w.current)
        self.assertAlmostEqual(
            math.dist(*w.current["edited_mm"][self.board]["rings"][0][:2]), 27
        )
        w.close()
        w.deleteLater()
        app.processEvents()
