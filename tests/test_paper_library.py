import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PySide6.QtTest import QTest
from PySide6.QtWidgets import QMessageBox
from reportlab.pdfgen.canvas import Canvas

from research.dashboard import DEMO
from research.database import PaperStore, classify, extract_doi, matches
from research.library import PaperEditor
from tests.qt_support import application, create_test_window, dispose_window


def paper(file, title="Sierpinski fractal patch", doi="10.1234/ABC.52"):
    c = Canvas(str(file))
    c.setTitle(title)
    c.setAuthor("UAD Test")
    c.drawString(10, 600, "DOI: " + doi)
    c.save()
    return file


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.db = PaperStore(self.root)
        self.file = paper(self.root / "Bài báo.PDF")

    def add(self):
        return self.db.get(self.db.add(self.file)[1])

    def test_metadata(self):
        r = self.add()
        self.assertEqual(
            (r["authors"], r["family"], r["pages"], r["doi"]),
            ("UAD Test", "Fractal Patch", 1, "10.1234/abc.52"),
        )
        self.assertEqual(r["year"], "")

    def test_doi(self):
        self.assertEqual(
            extract_doi("(https://doi.org/10.1109/ABC.77)."), "10.1109/abc.77"
        )
        self.assertFalse(extract_doi("References\n10.1234/example"))
        self.assertEqual(extract_doi("10.1234/x(y)"), "10.1234/x(y)")

    def test_family(self):
        for text, expected in [
            ("Yagi antenna", "Yagi-Uda"),
            ("Microstrip Hilbert iteration", "Fractal Patch"),
            ("unknown", "Unclassified"),
            ("Half-wave dipole", "Dipole"),
        ]:
            self.assertEqual(classify(text), expected)

    def test_exact_duplicate(self):
        r = self.add()
        self.db.edit(r, notes="Retain this")
        copy = self.root / "copy.pdf"
        copy.write_bytes(self.file.read_bytes())
        self.assertEqual(self.db.add(copy), ("Duplicate", r["id"]))
        self.assertEqual(self.db.all()[0]["notes"], "Retain this")
        self.assertEqual(len(self.db.all()), 1)

    def test_same_doi(self):
        self.add()
        second = paper(self.root / "second.pdf", "new revision")
        self.assertEqual(self.db.add(second)[0], "Added • same DOI")
        self.assertEqual(len(self.db.all()), 2)

    def test_relink(self):
        r = self.add()
        other = self.root / "moved.pdf"
        self.file.rename(other)
        self.db.relink(r, other)
        self.assertEqual(Path(self.db.get(r["id"])["path"]), other.resolve())

    def test_relink_wrong(self):
        r = self.add()
        with self.assertRaises(ValueError):
            self.db.relink(r, DEMO)
        self.assertEqual(self.db.get(r["id"])["path"], r["path"])

    def test_changed_file(self):
        r = self.add()
        self.file.write_bytes(DEMO.read_bytes())
        with self.assertRaises(ValueError):
            self.db.add(self.file)
        self.assertEqual(self.db.get(r["id"]), r)

    def test_delete(self):
        before = self.file.read_bytes()
        r = self.add()
        self.db.remove(r)
        self.assertFalse(self.db.all())
        self.assertEqual(self.file.read_bytes(), before)

    def test_edit_persistent(self):
        r = self.add()
        self.db.edit(
            r,
            notes="Đo độ lợi\nO'Brien",
            tags="Kiểm thử",
            collection="Mẫu",
            favorite=True,
            year="2025",
            doi="https://doi.org/10.1109/Example",
        )
        saved = PaperStore(self.root).get(r["id"])
        self.assertTrue(matches(saved, "do LOI kiem thu 2025"))
        self.assertEqual(saved["doi"], "10.1109/example")
        self.assertTrue(saved["favorite"])

    def test_validation(self):
        r = self.add()
        for changes in (
            {"year": "20"},
            {"title": " "},
            {"doi": "invalid"},
            {"cst": str(self.file)},
            {"path": "other"},
        ):
            with self.assertRaises(ValueError):
                self.db.edit(r, **changes)
        self.assertEqual(self.db.get(r["id"]), r)

    def test_cst(self):
        project = self.root / "example.cst"
        project.write_bytes(b"sample")
        r = self.add()
        self.db.edit(r, cst=str(project))
        r = self.db.get(r["id"])
        self.assertEqual(r["cst"], str(project.resolve()))
        self.db.remove(r)
        self.assertEqual(project.read_bytes(), b"sample")

    def test_stale(self):
        r = self.add()
        self.db.edit(r, title="updated")
        with self.assertRaises(ValueError):
            self.db.edit(r, title="outdated")
        with self.assertRaises(ValueError):
            self.db.remove(r)

    def test_backup(self):
        self.add()
        saved = self.root / "backup.sqlite3"
        self.db.backup(saved)
        with self.assertRaises(FileExistsError):
            self.db.backup(saved)
        db = sqlite3.connect(str(saved))
        try:
            self.assertEqual(db.execute("SELECT count(*) FROM papers").fetchone()[0], 1)
        finally:
            db.close()

    def test_invalid(self):
        self.file.write_bytes(b"broken")
        with self.assertRaises(ValueError):
            self.add()
        self.assertFalse(self.db.all())


class LibraryUI(unittest.TestCase):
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
        self.lib = self.w.show_papers()

    def finish(self):
        for _ in range(100):
            if not self.lib.queue:
                break
            QTest.qWait(20)
        self.assertFalse(self.lib.queue)

    def test_singleton(self):
        self.assertIs(self.w.show_papers(), self.lib)
        self.assertFalse(self.w.is_connected())

    def test_batch(self):
        self.lib.begin(
            [DEMO, DEMO, self.root / "missing.pdf", paper(self.root / "a.pdf")]
        )
        self.finish()
        self.assertEqual(
            [r[0] for r in self.lib.results], ["Added", "Duplicate", "Error", "Added"]
        )
        self.assertEqual(self.lib.grid.rowCount(), 2)

    def test_current(self):
        reader = self.w.open_file(DEMO)
        reader.go(1)
        self.w.add_paper()
        self.finish()
        self.lib.read()
        self.assertIs(self.w.tabs.currentWidget().widget(), reader)
        self.assertEqual(reader.index, 1)

    def test_stop(self):
        self.lib.begin([DEMO, DEMO])
        self.lib.step()
        self.lib.stop()
        self.assertEqual(self.lib.grid.rowCount(), 1)
        self.assertFalse(self.lib.timer.isActive())

    def test_notes(self):
        self.lib.begin([DEMO])
        self.finish()
        dlg = PaperEditor(self.lib, self.lib.rows[0])
        dlg.fields["collection"].setCurrentText("Prototype")
        dlg.notes.setPlainText("Điện môi")
        dlg.save()
        self.lib.refresh()
        self.lib.search.setText("dien moi")
        self.assertEqual(self.lib.grid.rowCount(), 1)
        self.lib.collection.setCurrentText("Prototype")
        self.lib.star()
        self.lib.fav.setChecked(True)
        self.assertEqual(self.lib.grid.rowCount(), 1)
        self.lib.star()
        self.assertEqual(self.lib.grid.rowCount(), 0)
        self.lib.reset()
        self.assertEqual(self.lib.grid.rowCount(), 1)

    def test_compare(self):
        self.lib.begin([DEMO, paper(self.root / "one.pdf")])
        self.finish()
        self.lib.grid.selectAll()
        self.assertTrue(self.lib.compare_btn.isEnabled())
        with patch("research.library.QDialog.exec", return_value=0) as show:
            self.lib.compare()
        show.assert_called_once()

    def test_remove_cancel(self):
        self.lib.begin([DEMO])
        self.finish()
        with patch.object(QMessageBox, "question", return_value=QMessageBox.No):
            self.lib.remove()
        self.assertEqual(len(self.lib.store.all()), 1)
