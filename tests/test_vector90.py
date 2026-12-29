"""Regression coverage for deleting the last conductor on a face."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QMessageBox
from designs.design_manager import DesignManager
from research.vector_edit_view import EditDialog
from research.new_sketch import board
from research.vector_export import scene
from research.reconstruction_export import write_bundle
from research.reconstruction_view import ReconstructionDialog
from tests.qt_support import application
from tests.test_vector88 import TestSketchUI as _Base
from research.sketch_geometry import shape


class DeleteTests(unittest.TestCase):
    event, click, tearDown = _Base.event, _Base.click, _Base.tearDown

    def setUp(self):
        self.app = application()
        self.w = EditDialog(None, board(80, 60, 26, 26, editable_back=True))
        self.w.show()
        self.app.processEvents()
        self.w.canvas.draw()

    def test_top_and_history(self):
        w = self.w
        with patch.object(QMessageBox, "question", return_value=QMessageBox.Yes):
            w.actions["delete"][0].click()
        self.assertEqual(w.key, (None, 0))
        self.assertEqual(w.active_face, "top")
        self.assertEqual(len(w.editor.data), 1)
        self.assertEqual(shape(w.editor.data[0]).area, 4800)
        self.assertEqual(set(scene(w.editor.parameters())), {"Substrate", "Ground"})
        w.back.click()
        self.assertEqual(len(w.editor.data), 2)
        w.forward.click()
        self.assertEqual(w.key, (None, 0))
        w.activate_tool("rect")
        self.app.processEvents()
        w.canvas.draw()
        self.click(0, 0)
        w.num_a.setValue(10)
        w.num_b.setValue(4)
        w.exact_draw()
        self.assertEqual(w.editor.data[w.key[0]]["layer"], "top")
        self.assertAlmostEqual(shape(w.editor.data[w.key[0]]).area, 40)

    def test_cancel(self):
        with patch.object(QMessageBox, "question", return_value=QMessageBox.No):
            self.w.actions["delete"][0].click()
        self.assertEqual(len(self.w.editor.data), 2)
        self.assertFalse(self.w.editor.past)

    def test_bottom_and_paste(self):
        w = self.w
        w.copy_shapes()
        w.switch_layer("bottom")
        with patch.object(QMessageBox, "question", return_value=QMessageBox.Yes):
            QTest.keyClick(w.tree, Qt.Key_Delete)
        self.assertEqual(set(scene(w.editor.parameters())), {"Substrate", "Pattern"})
        w.paste_shapes()
        self.click(0, 0)
        self.assertEqual(w.editor.data[w.key[0]]["layer"], "bottom")
        self.assertAlmostEqual(shape(w.editor.data[w.key[0]]).area, 676)

    def test_empty_export(self):
        w = self.w
        for side in ("top", "bottom"):
            w.switch_layer(side)
            with patch.object(QMessageBox, "question", return_value=QMessageBox.Yes):
                QTest.keyClick(w.canvas, Qt.Key_Delete)
            w.set_view(1)
            w.canvas3.draw()
            w.set_view(0)
            with TemporaryDirectory() as tmp:
                folder = write_bundle(w.editor.parameters(), Path(tmp) / "board")
                p = DesignManager.load_design(folder / "design.json")["parameters"]
                self.assertEqual(p["edited_mm"], w.editor.data)
                self.assertNotIn("Pattern", scene(p))
        self.assertEqual(set(scene(p)), {"Substrate"})
        self.assertEqual(p["edited_mm"], [])
        w.commit()
        self.assertTrue(w.result())
        other = EditDialog(None, p)
        other.switch_layer("bottom")
        self.assertEqual(other.key, (None, 0))
        other.deleteLater()

    def test_blank_top(self):
        p = board(10, 10, 24, 16, ground=False, blank_top=True)
        parent = ReconstructionDialog(None, p)
        self.assertTrue(parent.edit_button.isEnabled())
        self.assertFalse(parent.param_button.isEnabled())
        self.assertEqual(set(scene(p)), {"Substrate"})
        with patch.object(QMessageBox, "question", return_value=QMessageBox.Yes):
            parent.reset_geometry()
        self.assertEqual(parent.current["edited_mm"], [])
        parent.deleteLater()

    def test_marquee_delete(self):
        w = self.w
        w.activate_tool("window")
        self.event("button_press_event", -18, -18)
        self.event("button_release_event", 18, 18)
        self.assertEqual(w.multi, {0})
        with patch.object(QMessageBox, "question", return_value=QMessageBox.Yes):
            w.actions["delete"][0].click()
            QTest.keyClick(w.canvas, Qt.Key_Delete)
        self.assertEqual(w.active_face, "top")
        self.assertEqual([p["layer"] for p in w.editor.data], ["bottom"])


del _Base
