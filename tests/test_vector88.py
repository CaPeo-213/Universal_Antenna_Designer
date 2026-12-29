import math
import tempfile
import unittest
from pathlib import Path
from shapely import Point, box
from designs.design_manager import DesignManager
from research import sketch_geometry as g
from research.new_sketch import board
from research.vector_edit import Editor
from research.reconstruction import macro
from research.reconstruction_export import write_bundle
from research.vector_geometry import model, stats


def demo():
    return DesignManager.load_design("assets/demo/sketch088/design.json")["parameters"]


def pair():
    return g.records(box(0, 0, 3, 3), "top") + g.records(box(5, 0, 7, 3), "top")


class TestSketch(unittest.TestCase):
    def test_seed(self):
        self.assertAlmostEqual(
            model(board(81, 60, 22.1, 11.3))[0]["area_mm2"], 22.1 * 11.3
        )
        with self.assertRaises(ValueError):
            board(20, 10, 21, 5)

    def test_contact(self):
        new, i = g.shift(pair(), [1], -2, 0)
        self.assertEqual(len(new), 1)
        self.assertAlmostEqual(g.shape(new[i]).area, 15)
        self.assertEqual(len(g.shift(pair(), [1], -1.99, 0)[0]), 2)

    def test_snap(self):
        new, i = g.shift(pair(), [1], -1.99, 0, magnet=0.02)
        self.assertEqual(len(new), 1)
        self.assertAlmostEqual(g.shape(new[i]).area, 15)

    def test_overlap(self):
        new, i = g.shift(pair(), [1], -3, 0)
        self.assertAlmostEqual(g.shape(new[i]).area, 12)
        self.assertEqual(len(new), 1)

    def test_point(self):
        new, i = g.shift(pair(), [1], -2, 3)
        self.assertEqual(len(new), 2)
        self.assertEqual(g.components(new), [[0, 1]])
        self.assertAlmostEqual(sum(g.shape(p).area for p in new), 15)
        moved, _ = g.shift(new, [0, 1], 1, 2)
        self.assertEqual(g.components(moved), [[0, 1]])

    def test_layers(self):
        data = pair()
        data[1]["layer"] = "bottom"
        new, _ = g.shift(data, [1], -4, 0)
        self.assertEqual(len(new), 2)
        self.assertEqual(g.components(new), [[0], [1]])

    def test_multiple(self):
        data = pair() + g.records(box(10, 0, 12, 3), "top")
        merged, i = g.shift(data, [2], -7, 0)
        self.assertEqual(len(merged), 1)
        self.assertAlmostEqual(g.shape(merged[i]).area, 21)

    def test_slot_undo_export(self):
        e = Editor(demo())
        old = e.data
        new, i = g.shift(old, [1], -8, 0)
        e.accept_geometry(new)
        self.assertEqual(stats(model(e.parameters()))["holes"], 1)
        e.undo()
        self.assertEqual(e.data, old)
        e.redo()
        with tempfile.TemporaryDirectory() as tmp:
            folder = write_bundle(e.parameters(), Path(tmp) / "a")
            p = DesignManager.load_design(folder / "design.json")["parameters"]
            self.assertEqual(len(model(p)), 1)
            self.assertEqual(macro(p).count("Solid.Subtract"), 1)
            self.assertTrue((folder / "model.obj").exists())

    def test_inside_hole(self):
        data = g.records(box(-10, -10, 10, 10).difference(box(-7, -7, 7, 7)), "top")
        new, i = g.boolean(data, 0, box(1, 1, 2, 2), "add")
        self.assertEqual(len(new), 2)

    def test_primitives(self):
        self.assertAlmostEqual(g.primitive("rect", [[1, 2], [4, 6]]).area, 12)
        self.assertAlmostEqual(g.primitive("trace", [[1, 2], [4, 6]], 2).area, 10)
        self.assertAlmostEqual(g.primitive("poly", [[0, 0], [0, 2], [2, 2]]).area, 2)
        self.assertAlmostEqual(
            g.primitive("disk", [[0, 0], [2, 0]]).area, 4 * math.pi, delta=0.02
        )

    def test_boolean(self):
        a = g.records(box(0, 0, 5, 5), "top")
        for op, expected in [("union", 37), ("subtract", 21), ("intersect", 4)]:
            result, i = g.boolean(a, 0, box(3, 3, 7, 7), op)
            self.assertAlmostEqual(g.shape(result[i]).area, expected)
        with self.assertRaises(ValueError):
            g.boolean(a, 0, box(6, 6, 8, 8), "intersect")

    def test_split(self):
        data, i = g.boolean(pair(), 0, box(1, -1, 2, 4), "subtract")
        self.assertEqual(len(data), 3)

    def test_edges(self):
        a = g.records(box(0, 0, 5, 5), "top")
        for fillet, expected in [(False, 24.5), (True, 24 + math.pi / 4)]:
            result, i = g.corner(a, (0, 0), 0, 1, fillet)
            self.assertAlmostEqual(g.shape(result[i]).area, expected, delta=0.001)
        with self.assertRaises(ValueError):
            g.corner(a, (0, 0), 0, 8, True)

    def test_offset(self):
        a = g.records(box(0, 0, 5, 5), "top")
        self.assertAlmostEqual(g.shape(g.offset(a, (0, 0), 1)[0][0]).area, 49)
        with self.assertRaises(ValueError):
            g.offset(a, (0, 0), -4)

    def test_trim_extend(self):
        a = [dict(layer="top", rings=[[[0, 0], [4, 0], [4, 5], [0, 5]]])]
        for x, extend in [(2, False), (6, True)]:
            result, i = g.limit_edge(a, (0, 0), 0, [[x, -1], [x, 1]], extend)
            self.assertEqual(result[i]["rings"][0][1], [x, 0])
        with self.assertRaises(ValueError):
            g.limit_edge(a, (0, 0), 0, [[2, -1], [2, 1]], True)

    def test_array(self):
        a = g.records(box(5, 5, 7, 7), "top")
        self.assertEqual(len(g.array(a, 0, 4, 3, 0)[0]), 4)
        self.assertEqual(len(g.array(a, 0, 4, 0, 0, 90)[0]), 4)
        self.assertEqual(len(g.array(a, 0, 4, 2, 0)[0]), 1)
        with self.assertRaises(ValueError):
            g.array(a, 0, 5, 0, 0, 90)


class TestSketchUI(unittest.TestCase):
    def setUp(self):
        from tests.qt_support import application
        from research.vector_edit_view import EditDialog

        self.app = application()
        self.w = EditDialog(None, demo())
        self.w.show()
        self.app.processEvents()
        self.w.canvas.draw()

    def tearDown(self):
        self.w.close()
        self.w.deleteLater()
        self.app.processEvents()

    def event(self, name, x, y):
        from matplotlib.backend_bases import MouseEvent

        w = self.w
        px, py = w.ax.transData.transform((x, y))
        ev = MouseEvent(name, w.canvas, px, py, button=1)
        w.canvas.callbacks.process(name, ev)
        w.canvas.draw()
        return ev

    def click(self, x, y):
        self.event("button_press_event", x, y)
        self.event("button_release_event", x, y)

    def test_drag(self):
        w = self.w
        w.tool("solid")
        self.event("button_press_event", 15, 0)
        self.event("motion_notify_event", 7, 0)
        self.assertTrue(w.badge.get_visible())
        self.assertEqual(len(w.editor.data), 2)
        self.event("button_release_event", 7, 0)
        self.assertEqual(len(w.editor.data), 1)
        self.assertEqual(w.tree.topLevelItem(0).childCount(), 1)
        w.back.click()
        self.assertEqual(len(w.editor.data), 2)
        w.forward.click()
        self.assertEqual(len(w.editor.data), 1)

    def test_auto_off(self):
        w = self.w
        w.auto.setChecked(False)
        self.event("button_press_event", 15, 0)
        self.event("button_release_event", 6, 0)
        self.assertFalse(w.editor.past)
        self.assertEqual(len(w.editor.data), 2)

    def test_new_shape(self):
        w = self.w
        w.tool("rect")
        self.click(3, 8)
        self.click(8, 13)
        self.assertEqual(len(w.editor.data), 3)
        w.tool("disk")
        w.operation.setCurrentIndex(w.operation.findData("subtract"))
        w.features.setChecked(False)
        w.snap_points.setChecked(False)
        self.click(5, 10)
        self.click(6, 10)
        self.assertEqual(len(w.editor.data[2]["rings"]), 2)

    def test_existing_tool(self):
        w = self.w
        w.sx.setValue(-10)
        w.operation.setCurrentIndex(w.operation.findData("intersect"))
        w.use_existing()
        self.assertEqual(len(w.editor.data), 1)
        self.assertAlmostEqual(g.shape(w.editor.data[0]).area, 16)

    def test_snaps(self):
        w = self.w
        w.tool("trace")
        for x, y, label in [(-15, 0.05, "Tâm"), (-15, 12.1, "Trung điểm")]:
            ev = self.event("motion_notify_event", x, y)
            w.snap(ev)
            self.assertIn(label, w.status.text())
        w.sketch = [[0.0, 2.0]]
        e = self.event("motion_notify_event", 5.05, 2)
        self.assertAlmostEqual(w.snap(e)[0], 5)
        self.assertIn("Giao điểm", w.status.text())
