"""Regression tests for the CAD editor and cursor interactions."""

import math
import tempfile
from pathlib import Path
import unittest
from designs.design_manager import DesignManager
from research.cad_geometry import AngleLatch, endpoint, grid_point, bearing, signed
from research.vector_edit import Editor
from research.vector_geometry import model, stats
from research.reconstruction import macro
from tests.test_vector83 import read


def demo():
    return DesignManager.load_design("assets/demo/cad087/design.json")["parameters"]


class TestCAD(unittest.TestCase):
    def test_capture_release(self):
        for a in (0, 90, -90, 180, -180):
            snap = AngleLatch()
            sign = -1 if a > 0 else 1
            self.assertEqual(snap.update(a + sign * 3), a)
            self.assertEqual(snap.update(a + sign * 7), a)
            self.assertEqual(snap.update(a + sign * 9), a + sign * 9)
            self.assertIsNone(snap.lock)

    def test_wrap_and_bypass(self):
        snap = AngleLatch()
        self.assertEqual(snap.update(179), 180)
        self.assertEqual(snap.update(-177), 180)
        self.assertEqual(snap.update(-177, enabled=False), -177)
        self.assertIsNone(snap.lock)

    def test_manual(self):
        e = Editor(demo())
        a, b = e.data[0]["rings"][0][:2]
        for deg in [90, -90, 180, -180, 37.5, -42.125, 88.7]:
            e.cad((0, 0), 0, "angle", x=deg)
            u, v = e.data[0]["rings"][0][:2]
            self.assertEqual(u, a)
            self.assertAlmostEqual(math.dist(a, b), math.dist(u, v))
            self.assertAlmostEqual(signed(bearing(u, v) - deg), 0)
            e.undo()

    def test_grid(self):
        self.assertEqual(grid_point([1.12, -3.28], 0.25), [1, -3.25])

    def test_group(self):
        e = Editor(demo())
        before = e.data
        e.cad((0, 0), 0, "group", selected={(0, 1, 0), (0, 1, 1)}, x=0.25, y=0.125)
        self.assertEqual(e.data[0]["rings"][1][0], [-13.75, -8.875])
        self.assertEqual(e.data[0]["rings"][1][2:], before[0]["rings"][1][2:])
        e.undo()
        self.assertEqual(e.data, before)

    def test_edge(self):
        e = Editor(demo())
        e.cad((0, 0), 0, "edge", x=0, y=0.5)
        self.assertEqual(e.data[0]["rings"][0][:2], [[0, 9.5], [4, 10.5]])

    def test_add_copy_and_reject(self):
        e = Editor(demo())
        e.cad((0, 0), 0, "box", points=[[-10, 0], [-9, 2]])
        e.cad((0, 5), 0, "copy", x=18, y=0)
        self.assertEqual(stats(model(e.parameters()))["holes"], 6)
        before = e.data
        with self.assertRaises(ValueError):
            e.cad((0, 5), 0, "copy", x=0.5, y=0)
        self.assertEqual(e.data, before)
        e.undo()
        e.redo()
        self.assertEqual(e.data, before)

    def test_copy_part(self):
        p = dict(demo(), padding_mm=45)
        e = Editor(p)
        e.cad((0, 0), 0, "copy", x=39, y=0)
        self.assertEqual(len(e.data), 2)
        self.assertEqual(len(e.data[1]["rings"]), 5)

    def test_all_layers(self):
        e = Editor(read("Antenna-1-d"))
        old = e.data
        e.cad((0, 0), 0, "mirror_y")
        for a, b in zip(old, e.data):
            self.assertEqual(a["rings"][0][0][0], -b["rings"][0][0][0])
        e.cad((0, 0), 0, "mirror_y")
        self.assertEqual(e.data, old)

    def test_export(self):
        from research.reconstruction_export import write_bundle

        e = Editor(demo())
        e.cad((0, 0), 0, "polygon", points=[[8, 0], [9, 0], [9, 2]])
        e.cad((0, 0), 0, "circle", points=[[-9, 0], [-8, 0]])
        with tempfile.TemporaryDirectory() as tmp:
            path = write_bundle(e.parameters(), Path(tmp) / "new")
            p = DesignManager.load_design(path / "design.json")["parameters"]
            self.assertEqual(e.data, p["edited_mm"])
            self.assertEqual(macro(p).count("Solid.Subtract"), 6)
            self.assertTrue((path / "contours.dxf").is_file())


class TestCadMouse(unittest.TestCase):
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

    def event(self, name, pt, key=None):
        from matplotlib.backend_bases import MouseEvent

        w = self.w
        x, y = w.ax.transData.transform(pt)
        ev = MouseEvent(name, w.canvas, x, y, button=1, key=key)
        w.canvas.callbacks.process(name, ev)
        w.canvas.draw()

    def click(self, pt, key=None):
        self.event("button_press_event", pt, key)
        self.event("button_release_event", pt, key)

    def test_rotate_handle(self):
        w = self.w
        a = w.xy[0]
        self.event("button_press_event", w.handle)
        self.event("motion_notify_event", endpoint(a, 4, 87))
        self.assertEqual(w.angle.value(), 90)
        self.assertTrue(w.badge.get_visible())
        self.event("motion_notify_event", endpoint(a, 4, 96))
        self.assertEqual(w.angle.value(), 90)
        self.event("button_release_event", endpoint(a, 4, 96))
        self.assertEqual(w.xy[1][0], a[0])
        w.back.click()
        self.assertEqual(w.xy[1], [4, 10])

    def test_angle_box(self):
        w = self.w
        w.angle.setValue(88.5)
        w.set_angle()
        self.assertAlmostEqual(bearing(*w.xy[:2]), 88.5)
        w.reference.setCurrentIndex(1)
        w.angle.setValue(30)
        w.set_angle()
        self.assertAlmostEqual(
            signed(bearing(*w.xy[:2]) - bearing(w.xy[-1], w.xy[0])), 30
        )

    def test_group_ui(self):
        w = self.w
        self.click((-14, -9), "shift")
        self.click((-12, -9), "shift")
        self.assertEqual(len(w.selected), 2)
        w.dy.setValue(0.5)
        w.translate_choice()
        self.assertEqual(w.editor.data[0]["rings"][1][0], [-14, -8.5])

    def test_measure(self):
        w = self.w
        w.mode.setCurrentIndex(w.mode.findData("measure"))
        self.click((-10, -8))
        self.click((-7, -4))
        self.assertIn("5.0000 mm", w.readout.text())
        self.assertFalse(w.apply.isEnabled())

    def test_slot_grid(self):
        w = self.w
        w.mode.setCurrentIndex(w.mode.findData("box"))
        w.grid.setChecked(True)
        self.click((-9.95, 0.1))
        self.click((-9.12, 2.03))
        self.assertEqual(w.xy, [[-10, 0], [-9, 0], [-9, 2], [-10, 2]])
        self.assertTrue(w.apply.isEnabled())
