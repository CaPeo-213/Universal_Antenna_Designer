"""Exercise the real Ribbon, test platform selection and shutdown ordering."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PySide6.QtWidgets import QFileSystemModel, QPushButton
from shiboken6 import isValid

from antennas.catalog import REGISTRY
from antennas.library import EXTRA
from core.config import ROOT_DIR
from gui.patch_dialog import PatchDialog
from main import create_window
from materials.material_database import MaterialDatabase
from tests.qt_support import (
    application,
    configure_platform,
    create_test_window,
    dispose_window,
)


def config(root):
    return dict(
        default_project_dir=str(root), cst_install_dir=str(root), python_api_paths=[]
    )


class StabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def test_windows_backend(self):
        env = {}
        configure_platform(env, "win32", ROOT_DIR)
        self.assertEqual(env, {"QT_QPA_PLATFORM": "windows"})

    def test_offscreen_fonts(self):
        env = {"QT_QPA_PLATFORM": "offscreen"}
        configure_platform(env, "win32", ROOT_DIR)
        self.assertEqual(env["QT_QPA_FONTDIR"], str(ROOT_DIR))
        env["QT_QPA_FONTDIR"] = "custom"
        configure_platform(env, "linux", ROOT_DIR)
        self.assertEqual(env["QT_QPA_FONTDIR"], "custom")

    def test_font_database(self):
        from PySide6.QtGui import QFontDatabase

        self.assertTrue(QFontDatabase.families())

    def test_temporary_project_lifecycle(self):
        for _ in range(3):
            with TemporaryDirectory() as tmp:
                w = create_test_window(config(tmp))
                model = w.model
                self.assertTrue(
                    model.testOption(QFileSystemModel.Option.DontWatchForChanges)
                )
                dispose_window(w)
                self.assertFalse(isValid(model))
                self.assertFalse(isValid(w))
            self.assertFalse(Path(tmp).exists())

    def test_desktop_watcher(self):
        w = create_window(config(ROOT_DIR / "assets"))
        self.addCleanup(dispose_window, w)
        self.assertFalse(
            w.model.testOption(QFileSystemModel.Option.DontWatchForChanges)
        )

    def test_ribbon(self):
        with TemporaryDirectory() as tmp:
            w = create_test_window(config(tmp))
            try:
                groups = {
                    w.groups.tabText(i): w.groups.widget(i).findChildren(QPushButton)
                    for i in range(w.groups.count())
                }
                self.assertEqual(
                    [b.text() for b in groups["Thiết kế"]],
                    ["Thư viện anten", "Phối hợp trở kháng…", "Quét từ JSON…", "Bộ lọc RF…", "Thiết kế tự động…", "Phác thảo CAD mới…", "Quản lý vật liệu", "Thiết lập mô phỏng"],
                )
                self.assertIn(w.btn_patch, groups["VBA"])
                self.assertFalse(w.btn_patch.isEnabled())
                groups["Thiết kế"][0].click()
                self.assertEqual(w.tabs.currentWidget().kind, "library")
                self.assertEqual(w.show_library().items.count(), len(REGISTRY.search()) + len(EXTRA))
                groups["Thiết kế"][0].click()
                self.assertEqual(w.tabs.count(), 2)
            finally:
                dispose_window(w)

    def test_switch_patch(self):
        d = PatchDialog(
            database=MaterialDatabase(), antenna_type="circular", allow_generate=False
        )
        try:
            self.assertTrue(d.antenna_type.isEnabled())
            self.assertEqual(d.get_antenna_type(), "circular")
            d.antenna_type.setCurrentIndex(d.antenna_type.findData("rectangular"))
            self.assertTrue(d.refresh_preview())
            self.assertEqual(d.get_antenna_type(), "rectangular")
        finally:
            d.close()
            d.deleteLater()

    def test_library_has_all_designers(self):
        for spec in REGISTRY.search():
            self.assertTrue(callable(spec.designer), spec.key)
