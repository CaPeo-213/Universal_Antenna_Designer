from unittest import TestCase, skipUnless
from unittest.mock import patch
from types import SimpleNamespace
from pathlib import Path
from tempfile import TemporaryDirectory
import json
from PIL import Image
from research import math_ocr as m
from research.equations import solve
from research.extract import run
from research.extraction_view import export_bundle
from tests.qt_support import application

DEMO = Path(__file__).resolve().parents[1] / "assets/demo/demo_math_078.pdf"


class MathOCRTests(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "out"

    def test_parser(self):
        self.assertEqual(m.equation("L = 2W − W1 (6)"), "L = 2W-W1")
        self.assertIsNone(m.equation("L = open('x')+2"))
        self.assertIsNone(m.equation("L = 15mm"))

    def test_units(self):
        self.assertAlmostEqual(m.to_mm("1,35", "cm"), 13.5)
        self.assertAlmostEqual(m.to_mm("35", "μm"), 0.035)
        self.assertAlmostEqual(m.to_mm("10 mil", "mil"), 0.254)
        for v in ["nan", "0", "-4", "5.6.7", "2 cm"]:
            with self.assertRaises(ValueError):
                m.to_mm(v, "mm")

    def test_coordinates(self):
        self.assertEqual(
            m.project([50, 30, 90, 60], [10, 25, 60, 55], [100, 60]), [35, 40, 55, 55]
        )

    def test_no_tesseract(self):
        with patch("research.math_ocr.executable", return_value=None):
            d = run(DEMO, self.out)
            self.assertFalse(d["math_ocr"]["available"])
            self.assertEqual(d["math_ocr"]["items"], [])
            self.assertEqual(d["equation_analysis"]["solution"]["inputs"]["W"], 24)

    def test_preview_keeps_source(self):
        base = dict(
            formulas=[], facts=[dict(key="W", value=30, page=1, rank=2)], patch=False
        )
        base["solution"] = solve(base)
        _, s = m.preview(base, dict(image="x.png", page=1), "L = W/2")
        self.assertEqual(s["selected"]["L"], 15)
        self.assertNotIn("L", base["solution"]["selected"])

    def test_scan(self):
        im = Image.new("RGB", (400, 450), "white")
        with patch.object(
            m,
            "words",
            return_value=[
                ("L=W/2", [10, 20, 80, 45], 95, (1,)),
                ("22mm", [25, 55, 89, 88], 90, (2,)),
            ],
        ):
            hits = m.scan(im, [0, 0, 400, 450], 2, "x.png", "scan")
            self.assertEqual(len(hits), 2)
            self.assertEqual(hits[1]["expression"], "L = W/2")

    def test_large_number(self):
        self.assertIsNone(m.number("999999999"))

    @skipUnless(m.executable(), "Tesseract required")
    def test_real_bitmap(self):
        d = run(DEMO, self.out)
        rows = d["math_ocr"]["items"]
        self.assertEqual(len([a for a in rows if a["kind"] == "formula"]), 2)
        self.assertEqual(
            {v.get("estimate") for v in rows if v.get("estimate")}, {12, 39}
        )
        self.assertEqual(
            {float(v["raw"]) for v in rows if v["kind"] == "number"}, {12, 24}
        )
        self.assertNotIn("L = W", d["pages"][0]["text"])
        self.assertEqual(
            json.loads((self.out / "math_ocr.json").read_text(encoding="utf8")),
            d["math_ocr"],
        )

    def test_ui_and_export(self):
        from research.math_ocr_view import MathView
        from research.equation_view import EquationView
        from research.dimension_view import DimensionView
        from PySide6.QtWidgets import QTabWidget

        app = application()
        with patch.object(m, "executable", return_value=None):
            d = run(DEMO, self.out)
        f = d["pages"][0]["figures"][0]
        t = dict(
            page=1,
            image=f["png"],
            box=[20, 20, 65, 40],
            size=[413, 190],
            method="Test",
            alternatives=[],
            expression="",
            raw="24",
            kind="number",
        )
        d["math_ocr"]["items"] = [t, dict(t, kind="formula", expression="L = W/2")]
        h = SimpleNamespace(data=d, out=self.out, tabs=QTabWidget())
        h.eq_panel = EquationView(h)
        h.dimension_panel = DimensionView(lambda i: None)
        h.eq_panel.load(d["equation_analysis"], self.out)
        h.dimension_panel.load(d["dimensions"], self.out)
        for widget in (h.eq_panel, h.dimension_panel):
            h.tabs.addTab(widget, "test")
        ui = MathView(h)
        ui.load()
        with patch("research.math_ocr_view.QMessageBox.warning") as warn:
            ui.unit.setCurrentText("mm")
            ui.confirm()
            self.assertEqual(h.dimension_panel.mm.text(), "24")
            ui.table.setCurrentCell(1, 0)
            ui.confirm()
            warn.assert_not_called()
        self.assertEqual(d["equation_analysis"]["solution"]["selected"]["L"], 12)
        dest = export_bundle(self.out, self.out.parent, "demo", d)
        self.assertEqual(
            json.loads((dest / "math_ocr.json").read_text(encoding="utf8"))["items"][0][
                "mm"
            ],
            24,
        )
        ui.deleteLater()
        h.tabs.deleteLater()
        app.processEvents()
