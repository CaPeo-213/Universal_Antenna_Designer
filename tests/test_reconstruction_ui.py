from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tests.qt_support import application
from designs.design_manager import DesignManager
from research.reconstruction_view import ReconstructionDialog
from PySide6.QtWidgets import QFileDialog

DEMO = Path(__file__).resolve().parents[1] / "assets/demo/reconstructed_068/design.json"


class RebuildUiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def test_dialog(self):
        p = DesignManager.load_design(DEMO)["parameters"]
        dialog = ReconstructionDialog(None, p)
        self.addCleanup(dialog.deleteLater)
        dialog.show()
        self.app.processEvents()
        self.assertTrue(dialog.save.isEnabled(), dialog.status.text())
        self.assertEqual(dialog.tabs.count(), 2)
        dialog.tabs.setCurrentIndex(1)
        self.app.processEvents()
        dialog.inputs["epsilon_r"].setText("-1")
        dialog.update_button.click()
        self.assertFalse(dialog.save.isEnabled())
        dialog.inputs["epsilon_r"].setText("3,55")
        dialog.update_button.click()
        self.assertTrue(dialog.save.isEnabled(), dialog.status.text())
        with TemporaryDirectory() as tmp:
            with patch.object(QFileDialog,"getExistingDirectory",return_value=tmp):
                dialog.save.click()
            obj = DesignManager.load_design(next(Path(tmp).glob("*/design.json")))
            self.assertEqual(obj["parameters"]["epsilon_r"],3.55)
        dialog.close()

    def test_extract_to_dialog(self):
        from PySide6.QtTest import QTest
        from tests.qt_support import create_test_window, dispose_window
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        win = create_test_window(dict(default_project_dir=tmp.name, cst_install_dir=tmp.name,
                                      python_api_paths=[]))
        self.addCleanup(dispose_window, win)
        win.open_file(DEMO.parents[1] / "demo_dimensions.pdf")
        ui = win.extract_pdf()
        for _ in range(300):
            if ui.data:
                break
            QTest.qWait(50)
        self.assertTrue(ui.data, ui.status.text())
        panel = ui.dimension_panel
        ui.tabs.setCurrentWidget(panel)
        panel.figure.setCurrentIndex(2)
        self.assertFalse(panel.reconstruct.isEnabled())
        panel.figure.setCurrentIndex(0)
        self.assertTrue(panel.reconstruct.isEnabled())
        with patch.object(ReconstructionDialog, "exec", return_value=0) as opened:
            panel.reconstruct.click()
            opened.assert_called_once()
            with patch.object(QFileDialog,"getOpenFileName",return_value=(str(DEMO),"")):
                win.open_reconstruction()
            self.assertEqual(opened.call_count,2)
