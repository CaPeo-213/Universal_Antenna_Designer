import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from core.vi import vi, accentless
from antennas import library
from tests.qt_support import application
from simulation import microstrip as ms, microstrip_io as io
from core.config import DEMO_DIR


class Vietnamese(unittest.TestCase):
    def test_search(self):
        for query, key in (
            ("vi dai chu nhat", "rectangular"),
            ("lưỡng cực", "dipole"),
            ("ĐƠN CỰC", "monopole"),
            ("pro_slot_patch_u", "pro_slot_patch_u"),
        ):
            results = library.search(query)
            self.assertTrue(any(key in s.key for s in results), query)
        self.assertEqual(accentless("Độ lợi"), "do loi")

    def test_all_filters(self):
        self.assertEqual(len(set(vi(k) for k in ms.NAMES)), 7)
        for key in ms.NAMES:
            self.assertNotEqual(vi(key), key)

    def test_files_and_units(self):
        for text in [
            r"D:\Design\Antenna Library\Research.pdf",
            "S11 / S21",
            "filter.json",
            "design.json",
            "2.4 GHz • 50 Ω",
            "Ctrl+L",
            "feed_gap",
            "Universal Antenna Designer",
        ]:
            self.assertEqual(vi(text), text)

    def test_ui(self):
        app = application()
        from gui.vi_qt import Choice, StandardButtons
        from PySide6.QtWidgets import QMessageBox

        box = Choice()
        box.addItem("Copper", "Cu")
        self.assertEqual(box.currentText(), "Copper")
        self.assertEqual(box.currentData(), "Cu")
        self.assertEqual(box.itemDelegate().displayText("Copper", box.locale()), "Đồng")
        tr = StandardButtons()
        app.installTranslator(tr)
        try:
            alert = QMessageBox()
            alert.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
            self.assertEqual({b.text() for b in alert.buttons()}, {"Có", "Không"})
        finally:
            app.removeTranslator(tr)

    def test_legacy(self):
        from gui.microstrip import MicrostripDialog

        app = application()
        d = io.load(DEMO_DIR / "microstrip152/Hairpin/microstrip.json")
        dlg = MicrostripDialog(None, d["p"], None)
        self.assertIn("Cộng hưởng chữ U", dlg.header.text())
        self.assertEqual(dlg.fields["kind"].currentText(), "Hairpin")
        with TemporaryDirectory() as root:
            dest = Path(root) / "Bộ lọc"
            io.save(dest, dlg.d)
            restored = io.load(dest / "microstrip.json")
            self.assertEqual(io.macro(restored), io.macro(d))
            self.assertEqual(restored["rects"], d["rects"])
        dlg.close()
