import csv
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from PySide6.QtTest import QTest
from tests.qt_support import application, create_test_window, dispose_window
from research.extract import run, safe_csv, classify
from research.extraction_view import export_bundle
from research.dashboard import DEMO
from research.database import digest
import pymupdf as pdf


class ExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.root = Path(cls.tmp.name)
        cls.out = cls.root / "out"
        cls.events = []
        cls.data = run(DEMO, cls.out, lambda i, n: cls.events.append((i, n)))
        cls.pages = cls.data["pages"]
        f = cls.root / "Ảnh.pdf"
        with pdf.open() as doc:
            p = doc.new_page(width=400, height=500)
            p.insert_text((30, 28), "I. Introduction")
            p.insert_text((30, 50), "L = 22 mm")
            p.insert_text((30, 85), "Table I. Dimensions")
            for i in range(3):
                p.draw_line((30, 100 + i * 30), (230, 100 + i * 30))
                p.draw_line((30 + i * 100, 100), (30 + i * 100, 160))
            for j, v in enumerate(["Name", "Value", "W", "12.5"]):
                p.insert_text((40 + 100 * (j % 2), 120 + 30 * (j // 2)), v)
            img = pdf.Pixmap(pdf.csRGB, pdf.IRect(0, 0, 120, 100), False)
            img.clear_with(125)
            p.insert_image((30, 200, 150, 300), pixmap=img)
            p.insert_text((30, 317), "Fig. 2. S11")
            p.set_rotation(90)
            p = doc.new_page(width=120, height=100)
            p.insert_image(p.rect, pixmap=img)
            doc.save(str(f))
        cls.grid, cls.scan = run(f, cls.root / "grid")["pages"]

    def test_progress(self):
        self.assertEqual(self.events, [(1, 3), (2, 3), (3, 3)])

    def test_fingerprint(self):
        self.assertEqual(self.data["sha256"], digest(DEMO))

    def test_json(self):
        self.assertEqual(
            json.loads((self.out / "extraction.json").read_text(encoding="utf8")),
            self.data,
        )

    def test_text(self):
        self.assertIn(
            "--- Page 3 ---", (self.out / "text.txt").read_text(encoding="utf8")
        )

    def test_aligned(self):
        for p in self.pages:
            self.assertEqual(len(p["tables"]), 1)
            t = p["tables"][0]
            self.assertEqual(t["method"], "aligned")
            with (self.out / t["csv"]).open(encoding="utf-8-sig", newline="") as f:
                self.assertEqual(list(csv.reader(f)), t["rows"])
            self.assertIn(["Feed width", "3 mm"], t["rows"])

    def test_figures(self):
        for p in self.pages:
            self.assertEqual(len(p["figures"]), 1)
            fig = p["figures"][0]
            self.assertEqual(fig["category"], "Geometry")
            self.assertEqual(fig["method"], "vector")
            self.assertTrue((self.out / fig["png"]).read_bytes().startswith(b"\x89PNG"))

    def test_grid(self):
        t = self.grid["tables"][0]
        self.assertEqual(t["method"], "grid")
        self.assertEqual(t["rows"][1], ["W", "12.5"])
        self.assertIn("Dimensions", t["caption"])

    def test_markers(self):
        self.assertEqual(self.grid["equations"][0]["text"], "L = 22 mm")
        self.assertIn("Introduction", self.grid["sections"][0]["text"])

    def test_rotation(self):
        self.assertEqual(self.grid["rotation"], 90)
        fig = self.grid["figures"][0]
        self.assertEqual(fig["method"], "raster")
        self.assertEqual(fig["category"], "Results")
        self.assertEqual(fig["bbox"], [30, 200, 150, 300])

    def test_scan(self):
        self.assertIn("OCR", self.scan["warnings"][0])
        self.assertEqual(self.scan["figures"][0]["category"], "Scan")

    def test_csv(self):
        self.assertEqual(safe_csv("-12.5"), "-12.5")
        self.assertTrue(safe_csv(" =1+1").startswith("'"))

    def test_categories(self):
        self.assertEqual(classify("Hình 3. Cấu trúc anten"), "Geometry")
        self.assertEqual(classify("Fig. 1"), "Other")

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            run(DEMO, self.out)

    def test_export(self):
        a, b = [export_bundle(self.out, self.root, "A") for _ in range(2)]
        self.assertNotEqual(a, b)
        self.assertEqual((a / "text.txt").read_bytes(), (b / "text.txt").read_bytes())

    def test_encrypted(self):
        with pdf.open(DEMO) as doc:
            doc.save(
                str(self.root / "locked.pdf"),
                encryption=pdf.PDF_ENCRYPT_AES_256,
                user_pw="test",
                owner_pw="owner",
            )
        with self.assertRaisesRegex(ValueError, "Password"):
            run(self.root / "locked.pdf", self.root / "locked")


class ExtractionUiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.w = create_test_window(
            dict(
                default_project_dir=tmp.name,
                cst_install_dir=tmp.name,
                python_api_paths=[],
            )
        )
        self.addCleanup(dispose_window, self.w)

    def test_reader(self):
        reader = self.w.open_file(DEMO)
        ui = self.w.extract_pdf()
        self.assertIs(self.w.extract_pdf(), ui)
        for _ in range(300):
            QTest.qWait(50)
            if ui.data:
                break
        self.assertTrue(ui.data, ui.status.text())
        self.assertEqual(ui.data["recognition"]["family"], "Fractal Patch")
        ui.tabs.setCurrentWidget(ui.dimension_panel)
        mapping = ui.dimension_panel
        self.assertEqual(mapping.figure.count(), 3)
        self.assertEqual(mapping.item["status"], "Consistent")
        mapping.part.setCurrentIndex(0)
        mapping.axis.setCurrentText("X")
        mapping.mm.setText("125")
        mapping.use.click()
        self.assertEqual(mapping.item["status"], "Manual")
        target = export_bundle(ui.out, ui.out.parent, "mapped", ui.data)
        saved = json.loads((target / "dimensions.json").read_text(encoding="utf8"))
        self.assertEqual(saved["figures"][0]["status"], "Manual")
        mapping.undo.click()
        self.assertEqual(mapping.item["status"], "Consistent")
        ui.tabs.setCurrentWidget(ui.geometry_panel)
        geo = ui.geometry_panel
        self.assertEqual(geo.choice.count(), 3)
        self.assertEqual(geo.table.rowCount(), 12)
        geo.choice.setCurrentIndex(1)
        geo.mode.setCurrentIndex(2)
        self.assertFalse(geo.image.pixmap().isNull())
        geo.open_button.click()
        self.assertEqual(reader.index, 1)
        ui.tabs.setCurrentWidget(ui.dielectrics)
        panel = ui.dielectrics
        self.assertEqual(panel.table.item(0, 0).text(), "FR4")
        self.assertEqual(panel.table.item(0, 1).text(), "—")
        self.assertEqual(panel.table.item(0, 3).text(), "1.6")
        self.assertTrue(panel.use.isEnabled())
        panel.table.setCurrentCell(1, 0)
        panel.open_button.click()
        self.assertEqual(reader.index, 1)
        ui.tabs.setCurrentWidget(ui.recognition)
        panel = ui.recognition
        self.assertEqual(panel.types.item(0, 0).text(), "Vi dải fractal")
        row = next(i for i, h in enumerate(panel.hits) if h["page"] == 2)
        panel.sources.setCurrentCell(row, 0)
        panel.open_button.click()
        self.assertEqual(reader.index, 1)
        ui.page.setValue(3)
        self.assertEqual(ui.grid.rowCount(), 5)
        self.assertFalse(ui.image.pixmap().isNull())
        ui.open_source()
        self.assertEqual(reader.index, 2)

    def test_library_and_cancel(self):
        lib = self.w.show_papers()
        lib.begin([DEMO])
        for _ in range(100):
            if not lib.queue:
                break
            QTest.qWait(20)
        lib.grid.selectRow(0)
        self.w.extract_pdf()
        ui = self.w.tabs.currentWidget().widget()
        QTest.qWait(10)
        ui.stop()
        self.w.close_tab(self.w.tabs.currentIndex())
        self.assertFalse(Path(ui.temp.name).exists())
