from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
from PySide6.QtWidgets import QFileDialog, QMessageBox
from tests.qt_support import application, create_test_window, dispose_window
from tests.test_pdf_generation import DEMO, save_stub
from designs.design_manager import DesignManager
from research.reconstruction_view import ReconstructionDialog


class DirectGenerationUi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)/"direct.cst"
        self.win = create_test_window(dict(default_project_dir=tmp.name,cst_install_dir=tmp.name,python_api_paths=[]))
        self.addCleanup(dispose_window,self.win)
        self.api = Mock()
        self.win.connection.interface = self.api
        self.project = self.api.DesignEnvironment.return_value.new_mws.return_value
        self.project.save.side_effect = save_stub
        self.d = ReconstructionDialog(self.win,DesignManager.load_design(DEMO)["parameters"],host=self.win)
        self.addCleanup(self.d.deleteLater)

    def test_stale(self):
        self.assertTrue(self.d.generate.isEnabled())
        self.d.inputs["epsilon_r"].setText("3.48")
        self.assertFalse(self.d.generate.isEnabled())
        self.d.update_button.click()
        self.assertTrue(self.d.generate.isEnabled())

    def test_cancel(self):
        with patch.object(QFileDialog,"getSaveFileName",return_value=(str(self.path),"")), \
             patch.object(QMessageBox,"exec",return_value=QMessageBox.No):
            self.d.generate.click()
        self.api.DesignEnvironment.assert_not_called()

    def test_button(self):
        self.d.merge.setChecked(False)
        with patch.object(QFileDialog,"getSaveFileName",return_value=(str(self.path),"")), \
             patch.object(QMessageBox,"exec",return_value=QMessageBox.Yes), \
             patch.object(QMessageBox,"critical") as errors, patch.object(QMessageBox,"information") as saved:
            self.d.generate.click()
        errors.assert_not_called()
        saved.assert_called_once()
        self.assertTrue(self.path.is_file())
        self.assertIn("direct.cst",self.win.active.text())
        self.assertTrue(self.win.btn_save.isEnabled())
        self.assertTrue(self.d.generate.isEnabled())
        self.assertNotIn("Solid.Add",str(self.project.model3d.add_to_history.call_args_list))

    def test_failure(self):
        self.project.model3d.add_to_history.return_value = False
        with patch.object(QFileDialog,"getSaveFileName",return_value=(str(self.path),"")), \
             patch.object(QMessageBox,"exec",return_value=QMessageBox.Yes), \
             patch.object(QMessageBox,"critical") as fail:
            self.d.generate.click()
        fail.assert_called_once()
        self.assertTrue(self.d.generate.isEnabled())
        self.assertFalse(self.path.exists())

    def test_pdf_to_new_project(self):
        self.check_pdf_project(False)

    def test_pdf_default_vector_project(self):
        self.check_pdf_project(True)

    def check_pdf_project(self, vector):
        from PySide6.QtTest import QTest
        self.win.open_file(DEMO.parents[1] / "demo_dimensions.pdf")
        ui = self.win.extract_pdf()
        for _ in range(400):
            if ui.data:
                break
            QTest.qWait(50)
        self.assertTrue(ui.data, ui.status.text())
        panel = ui.dimension_panel
        ui.tabs.setCurrentWidget(panel)
        panel.figure.setCurrentIndex(0)
        def press(dialog):
            if not vector:
                dialog.vector.setCurrentIndex(0)
                dialog.update_button.click()
            dialog.generate.click()
            return 0
        with patch.object(ReconstructionDialog,"exec",press), \
             patch.object(QFileDialog,"getSaveFileName",return_value=(str(self.path),"")), \
             patch.object(QMessageBox,"exec",return_value=QMessageBox.Yes), \
             patch.object(QMessageBox,"critical") as errors, patch.object(QMessageBox,"information") as info:
            panel.reconstruct.click()
        errors.assert_not_called()
        info.assert_called_once()
        self.assertTrue(self.path.is_file())
        history = str(self.project.model3d.add_to_history.call_args_list)
        if vector:
            self.assertIn("With Extrude", history)
            self.assertNotIn("Solid.Add", history)
        else:
            self.assertIn("Solid.Add", history)
        saved = next((self.path.parent / "antenna_designs").glob("*.json"))
        doc = DesignManager.load_design(saved)
        self.assertEqual("vector_tol" in doc["parameters"], vector)
        self.assertEqual(doc["parameters"]["source_sha256"],ui.data["sha256"])

    def test_reopen_to_new_project(self):
        def press(dialog):
            dialog.generate.click()
            return 0
        with patch.object(ReconstructionDialog,"exec",press), \
             patch.object(QFileDialog,"getOpenFileName",return_value=(str(DEMO),"")), \
             patch.object(QFileDialog,"getSaveFileName",return_value=(str(self.path),"")), \
             patch.object(QMessageBox,"exec",return_value=QMessageBox.Yes), \
             patch.object(QMessageBox,"critical") as errors, patch.object(QMessageBox,"information") as info:
            self.win.open_reconstruction()
        errors.assert_not_called()
        info.assert_called_once()
        self.assertEqual(self.project.model3d.add_to_history.call_count,3)
