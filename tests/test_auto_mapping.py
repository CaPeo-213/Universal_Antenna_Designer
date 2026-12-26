import unittest, tempfile
from types import SimpleNamespace
from pathlib import Path
from research.dimension_tables import read_table, collect
from research.automatic_mapping import calibrate_links, table_matches, build
from research.arrow_mapping import locate, targets
from research.extract import run
import numpy as np


class AutomaticMapping(unittest.TestCase):
    def test_horizontal(self):
        rows = read_table(
            [["Parameter", "W₁", "W_f", "Lp"], ["Value (mm)", "2,5", "3", "20"]]
        )
        self.assertEqual(
            [(v["symbol"], v["mm"]) for v in rows], [("W1", 2.5), ("Wf", 3), ("Lp", 20)]
        )

    def test_pairs(self):
        self.assertEqual(
            [v["mm"] for v in read_table([["Wp", "2 cm", "Lp", "100 mil"]])], [20, 2.54]
        )

    def test_unit(self):
        self.assertIsNone(read_table([["A", "3"]])[0]["mm"])
        self.assertFalse(read_table([["W", "3 GHz"]]))

    def test_native_first(self):
        d = dict(
            pages=[dict(page=1, text="", tables=[dict(rows=[["Wp", "30 mm"]])])],
            equation_analysis=dict(
                ocr=[dict(page=1, image="t.png", caption="", rows=["Wp 80"])]
            ),
        )
        self.assertEqual([t["mm"] for t in collect(d)], [30])

    def test_ambiguity(self):
        g = dict(
            page=1,
            figure=1,
            parts=[dict(role="Feed", id=i, box=[0, 0, 5, 50]) for i in (1, 2)],
        )
        t = dict(page=1, source="PDF", table=1, refs=[], symbol="Wf", mm=1)
        self.assertEqual(table_matches([t], [g]), [])

    def test_conflict(self):
        a = dict(part_id=1, axis="X", whole=True, mm=10, source="Table", pixels=50)
        rows = [a, dict(a, mm=12)]
        calibrate_links(rows, {})
        self.assertTrue(all(r["status"] == "Xung đột" for r in rows))

    def test_position(self):
        line = locate(dict(box=[30, 5, 50, 15]), [(0, 20, 10, 70), (1, 78, 22, 60)])
        self.assertEqual(line[1], 0)
        g = dict(parts=[dict(role="Slot", box=[10, 28, 70, 38], id=2)])
        self.assertEqual(
            targets(g, np.zeros((90, 90)), *([0, 10, 70, 20]))["part_id"], 2
        )

    def test_pdf_ui(self):
        from tests.qt_support import application

        app = application()
        from research.auto_mapping_view import AutoMappingView

        with tempfile.TemporaryDirectory() as path:
            out = Path(path) / "output"
            d = run(Path("assets/demo/demo_mapping_079.pdf"), out)
            item = d["dimensions"]["figures"][0]
            self.assertEqual(item["status"], "Auto • Table")
            self.assertAlmostEqual(item["px_per_mm"], 12.5, delta=0.1)
            item.update(status="Manual", px_per_mm=7)
            build(d, out)
            self.assertEqual(item["px_per_mm"], 7)
            ui = AutoMappingView(SimpleNamespace(data=d, out=out))
            ui.load()
            self.assertEqual(ui.cells.rowCount(), 3)
            ui.tabs.setCurrentIndex(1)
            self.assertFalse(ui.preview.pixmap().isNull())
            self.assertTrue((out / "automatic_mapping.csv").is_file())
            ui.close()
