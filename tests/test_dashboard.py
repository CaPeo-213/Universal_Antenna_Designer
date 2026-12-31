"""Offline tests with the real dashboard and a simulated external CST session."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from PySide6.QtWidgets import QFileDialog, QMainWindow

from core.config import VERSION
from designs.design_manager import DesignManager
from gui.material_dialog import MaterialDialog
from gui.patch_dialog import PatchDialog
from materials.material_database import MaterialDatabase
from reports.report import DEMO, snapshot
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class DashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.w = create_test_window(
            dict(
                default_project_dir=tmp.name,
                cst_install_dir=tmp.name,
                python_api_paths=[],
            )
        )
        self.addCleanup(self.dispose)

    def dispose(self):
        dispose_window(self.w)

    def test_single_window(self):
        self.assertFalse(self.w.findChildren(QMainWindow))
        self.assertIn(VERSION, self.w.windowTitle())
        self.assertEqual(self.w.tabs.count(), 1)
        self.assertEqual(self.w.groups.count(), 8)
        self.assertTrue(self.w.btn_material.isEnabled())
        self.assertFalse(self.w.btn_save.isEnabled())

    def test_commands(self):
        w = self.w
        api = Mock()
        w.connection.design_environment = api
        w.connection.connected = True
        w.sync()
        self.assertTrue(w.btn_new.isEnabled())
        with patch.object(
            QFileDialog,
            "getSaveFileName",
            return_value=(str(self.root / "trial.cst"), ""),
        ):
            w.btn_new.click()
        api.new_mws.assert_called_once()
        self.assertTrue(w.btn_save.isEnabled())
        self.assertTrue(w.btn_vba.isEnabled())
        self.assertIn("trial.cst", w.active.text())

    def test_patch_designers(self):
        for kind in ["rectangular", "circular"]:
            d = PatchDialog(
                parent=self.w,
                database=MaterialDatabase(),
                antenna_type=kind,
                allow_generate=False,
            )
            self.assertTrue(d.refresh_preview(), d.preview_status.text())
            self.assertEqual(d.get_antenna_type(), kind)
            d.deleteLater()

    def test_materials(self):
        d = MaterialDialog(self.w, MaterialDatabase())
        self.assertGreater(len(d.database.list_materials()), 0)

    def test_setup(self):
        for kind in ["rectangular", "circular"]:
            record = DesignManager.create_design(kind, {"frequency_ghz": 3.8})
            file = DesignManager.save_unique(self.root, record)
            d = Setup(self.w)
            d.load_file(file)
            d.freqs.setText("3.5,3.8,4.1")
            self.assertEqual(
                d.code.toPlainText().count("With Monitor"), 3, d.status.text()
            )
            self.assertFalse(d.prepare_button.isEnabled())
            self.assertIn(VERSION, snapshot(design=file)[0])
            self.assertEqual(d.build().kind, kind)

    def test_demo(self):
        self.w.demo()
        tabs = self.w.tabs
        self.assertEqual(tabs.count(), 5)
        self.assertEqual(len(tabs.widget(1).widget().pts), 321)
        self.assertEqual(len(tabs.widget(2).widget().results), 2)
        self.assertEqual(len(tabs.widget(3).widget().data), 2)
        self.assertEqual(Path(tabs.widget(4).widget().inputs[4].text()), DEMO[2])

    def test_report_transfer(self):
        self.w.open_file(DEMO[2])
        self.w.report_current()
        fields = self.w.tabs.currentWidget().widget().inputs
        self.assertEqual(Path(fields[4].text()), DEMO[2])
        self.assertFalse(fields[3].text())

    def test_tabs(self):
        self.w.open_file(DEMO[0])
        self.assertIn("FR-4", self.w.props.toPlainText())
        self.w.tabs.tabBar().moveTab(1, 0)
        self.w.close_tab(0)
        self.w.close_tab(0)
        self.assertEqual(self.w.tabs.count(), 1)
        self.assertEqual(self.w.tabs.widget(0), self.w.home)

    def test_refresh(self):
        dialog = self.w.open_tab("s11", DEMO[1])
        other = self.root / "copy.csv"
        other.write_bytes(DEMO[1].read_bytes())
        dialog.load(other)
        self.w.sync()
        self.assertIn("copy.csv", self.w.tabs.tabText(1))
        self.assertIn("copy.csv", self.w.props.toPlainText())
