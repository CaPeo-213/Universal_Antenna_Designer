"""CAD workspace integration with Qt events and the real sketch canvas."""

import unittest
from unittest.mock import patch
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QMessageBox
from tests.qt_support import application
from tests.test_vector88 import demo, TestSketchUI as _Base
from research.vector_edit_view import EditDialog
from research.new_sketch import board
from research.sketch_geometry import shape


class WorkspaceTests(unittest.TestCase):
    event, click, tearDown = _Base.event, _Base.click, _Base.tearDown

    def setUp(self):
        self.app = application()
        p = (
            board(80, 50, 22, 15, editable_back=True)
            if self._testMethodName == "test_back"
            else demo()
        )
        self.w = EditDialog(None, p)
        self.w.resize(1366, 735)
        self.w.show()
        self.app.processEvents()
        self.w.snap_points.setChecked(False)
        self.w.canvas.draw()

    def key(self, key, mods=Qt.NoModifier):
        QTest.keyClick(self.w.canvas, key, mods)
        self.app.processEvents()
        self.w.canvas.draw()

    def drag(self, x, y, u, v):
        self.event("button_press_event", x, y)
        self.event("motion_notify_event", u, v)
        self.event("button_release_event", u, v)

    def test_keys(self):
        for key, mode in [
            (Qt.Key_M, "solid"),
            (Qt.Key_R, "rotate"),
            (Qt.Key_C, "disk"),
            (Qt.Key_L, "trace"),
            (Qt.Key_B, "window"),
        ]:
            self.key(key)
            self.assertEqual(self.w.mode.currentData(), mode)
        self.key(Qt.Key_Escape)
        self.assertEqual(self.w.mode.currentData(), "vertex")

    def test_selection_move(self):
        w = self.w
        self.key(Qt.Key_B)
        self.drag(-31, -15, 30, 15)
        self.assertEqual(w.multi, {0, 1})
        self.key(Qt.Key_M)
        old = [shape(p).bounds for p in w.editor.data]
        self.drag(14, 0, 15, 1)
        for p, b in zip(w.editor.data, old):
            self.assertAlmostEqual(shape(p).bounds[0], b[0] + 1)
        w.back.click()
        self.assertEqual([shape(p).bounds for p in w.editor.data], old)

    def test_crossing(self):
        self.key(Qt.Key_B)
        self.drag(10, -2, 16, 2)
        self.assertFalse(self.w.multi)
        self.drag(16, 2, 10, -2)
        self.assertEqual(self.w.multi, {1})
        with patch.object(QMessageBox, "question", return_value=QMessageBox.Yes):
            self.key(Qt.Key_Delete)
        self.assertEqual(len(self.w.editor.data), 1)

    def test_clipboard(self):
        w = self.w
        w.populate((1, 0))
        self.key(Qt.Key_C, Qt.ControlModifier)
        self.key(Qt.Key_V, Qt.ControlModifier)
        self.assertEqual(w.mode.currentData(), "paste")
        self.click(15, 12)
        self.assertEqual(len(w.editor.data), 3)
        self.assertAlmostEqual(shape(w.editor.data[w.key[0]]).area, 168)

    def test_numeric(self):
        w = self.w
        w.activate_tool("rect")
        self.app.processEvents()
        w.canvas.draw()
        self.click(5, 10)
        w.num_a.setValue(8)
        w.num_b.setValue(3)
        w.num_a.setFocus()
        QTest.keyClick(w.num_a, Qt.Key_C)
        self.assertEqual(w.mode.currentData(), "rect")
        w.exact_draw()
        self.assertEqual(len(w.editor.data), 3, w.status.text())
        self.assertAlmostEqual(shape(w.editor.data[w.key[0]]).area, 24)

    def test_stack(self):
        w = self.w
        w.thickness["substrate_height_mm"].setValue(1.25)
        w.update_stack()
        self.assertTrue(w.apply.isEnabled())
        self.assertEqual(w.editor.parameters()["substrate_height_mm"], 1.25)
        self.assertEqual(w.viewport.currentIndex(), 1)
        w.layers["Ground"].setChecked(False)
        artists = [
            c for c in w.canvas3.figure.axes[0].collections if c.get_gid() == "Ground"
        ]
        self.assertTrue(artists)
        self.assertFalse(any(c.get_visible() for c in artists))
        w.set_view(0)
        self.assertEqual(w.viewport.currentIndex(), 0)

    def test_back(self):
        w = self.w
        w.switch_layer("bottom")
        w.operation.setCurrentIndex(w.operation.findData("subtract"))
        self.key(Qt.Key_C)
        self.click(0, 0)
        w.num_a.setValue(3)
        w.exact_draw()
        self.assertEqual(len(w.editor.data[1]["rings"]), 2, w.status.text())
        self.assertEqual(len(w.editor.data[0]["rings"]), 1)


del _Base
