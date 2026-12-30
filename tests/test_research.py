import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PySide6.QtCore import QModelIndex
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QMessageBox
from reportlab.pdfgen.canvas import Canvas

from research.dashboard import DEMO
from research.history import History
from research.reader import load_document
from tests.qt_support import application, create_test_window, dispose_window


class HistoryTests(unittest.TestCase):
    def test_limit(self):
        with TemporaryDirectory() as root:
            h = History(root)
            for i in range(23):
                h.remember(Path(root) / f"{i}.pdf", 2, 4)
            self.assertEqual(len(History(root).items), 20)
            h.clear()
            self.assertFalse(History(root).items)

    def test_corrupt(self):
        with TemporaryDirectory() as root:
            h = History(root)
            h.path.parent.mkdir()
            h.path.write_text("{")
            self.assertTrue(History(root).warning)

    def test_read_only(self):
        with TemporaryDirectory() as root:
            h = History(root)
            h.path.parent.touch()
            h.remember(DEMO, 2, 3)
            self.assertTrue(h.warning)
            self.assertEqual(h.position(DEMO), 2)


class ResearchTests(unittest.TestCase):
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
        self.addCleanup(dispose_window, self.w)

    def test_ribbon(self):
        self.assertEqual(self.w.groups.tabText(5), "Nghiên cứu")
        page = self.w.show_research()
        self.assertIs(page, self.w.show_research())
        self.assertFalse(self.w.is_connected())

    def test_metadata(self):
        r = self.w.open_file(DEMO)
        self.assertIn("UAD Research", r.summary.text())
        self.assertEqual(r.pages, 3)
        self.assertFalse(r.paper.pixmap().isNull())
        self.assertIn("Sierpinski", r.text.toPlainText())
        self.assertIn("demo_research.pdf", self.w.props.toPlainText())

    def test_navigation(self):
        r = self.w.open_file(DEMO)
        self.assertFalse(r.prev.isEnabled())
        r.next.click()
        self.assertEqual(r.page.value(), 2)
        r.page.setValue(3)
        self.assertFalse(r.next.isEnabled())
        r.go(-1)
        self.assertEqual(r.index, 2)
        r.prev.click()
        self.assertEqual(r.index, 1)

    def test_outline(self):
        r = self.w.open_file(DEMO)
        r.outline.clicked.emit(r.bookmarks.index(2, 0, QModelIndex()))
        self.assertIn("H-Tree", r.text.toPlainText())

    def test_zoom(self):
        r = self.w.open_file(DEMO)
        r.zoom.setCurrentText("100%")
        self.assertEqual(r.paper.width(), 800)
        r.magnify(1)
        self.assertEqual(r.zoom.currentText(), "125%")
        r.magnify(-1)
        self.assertEqual(r.paper.width(), 800)
        r.zoom.setCurrentText("400%")
        self.assertLessEqual(r.paper.width() * r.paper.height(), 10510000)

    def test_search(self):
        r = self.w.open_file(DEMO)
        r.query.setText("feed")
        r.find()
        for _ in range(60):
            QTest.qWait(30)
            if r.count() == 6:
                break
        self.assertEqual(r.count(), 6)
        self.assertEqual(r.current_hit, 0)
        r.hit(-1)
        self.assertEqual(r.index, 2)
        r.hit(1)
        self.assertEqual(r.index, 0)
        r.query.clear()
        r.find()
        self.assertEqual(r.count(), 0)

    def test_no_match(self):
        r = self.w.open_file(DEMO)
        r.query.setText("unmatched-word-abcdef")
        r.find()
        QTest.qWait(400)
        self.assertEqual(r.count(), 0)
        r.hit(1)
        self.assertEqual(r.index, 0)

    def test_close_search(self):
        r = self.w.open_file(DEMO)
        r.query.setText("patch")
        r.find()
        self.w.close_current()
        QTest.qWait(200)
        self.assertTrue(r.closed)

    def test_resume(self):
        home = self.w.show_research()
        r = self.w.open_file(DEMO)
        r.go(1)
        self.w.close_current()
        self.assertEqual(home.list.rowCount(), 1)
        self.assertIn("Bài báo gần đây", self.w.props.toPlainText())
        home.resume(0)
        self.assertEqual(self.w.tabs.currentWidget().widget().index, 1)
        self.assertEqual(len(self.w.history.items), 1)

    def test_duplicate(self):
        r = self.w.open_file(DEMO)
        self.assertIs(self.w.open_file(DEMO), r)
        self.assertEqual(self.w.tabs.count(), 2)

    def test_unicode(self):
        p = self.root / "Bài báo 01.PDF"
        raw = DEMO.read_bytes()
        p.write_bytes(raw)
        r = self.w.open_file(p)
        self.assertEqual(r.pages, 3)
        self.w.close_current()
        self.assertEqual(p.read_bytes(), raw)
        p.unlink()

    def test_scan(self):
        p = self.root / "scan.pdf"
        c = Canvas(str(p))
        c.circle(200, 200, 40, fill=1)
        c.showPage()
        c.save()
        r = self.w.open_file(p)
        self.assertIn("không tìm thấy văn bản", r.status.text())
        self.assertFalse(r.paper.pixmap().isNull())

    def test_invalid(self):
        p = self.root / "bad.pdf"
        p.write_bytes(b"bad")
        with patch.object(QMessageBox, "warning") as warning:
            self.w.open_file(p)
            self.assertTrue(warning.called)
        self.assertEqual(self.w.tabs.count(), 1)
        self.assertFalse(self.w.history.items)

    def test_missing(self):
        with self.assertRaises(FileNotFoundError):
            load_document(self.root / "missing.pdf")

    def test_encrypted(self):
        p = self.root / "locked.pdf"
        c = Canvas(str(p), encrypt="test-password")
        c.drawString(10, 10, "Private")
        c.save()
        with self.assertRaisesRegex(ValueError, "Protected"):
            load_document(p)

    def test_multiple(self):
        first = self.w.open_file(DEMO)
        second = self.root / "second.pdf"
        second.write_bytes(DEMO.read_bytes())
        self.w.open_file(second).go(2)
        self.assertEqual(first.index, 0)
        self.w.close()
        self.assertTrue(first.closed)
