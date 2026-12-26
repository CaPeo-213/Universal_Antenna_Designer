import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from io import BytesIO

from PIL import Image, ImageDraw
import pymupdf as pdf

from research.pdf_panels import segment, join_tiles
from research.extract import run, classify
from research.recognition import recognize
from research.dimension_mapping import manual_scale
from research.reconstruction import selected
from research.extraction_view import export_bundle
from research.crop_view import CropDialog
from tests.qt_support import application


class Panels(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "data"
        self.path = self.root / "paper.pdf"
        im = Image.new("RGB", (600, 300), "white")
        pen = ImageDraw.Draw(im)
        pen.rectangle((10, 10, 289, 289), fill="#ffdddd")
        pen.rectangle((310, 10, 589, 289), fill="yellow")
        pen.rectangle((375, 75, 525, 225), fill="#ffdddd")
        for x in (35, 200):
            for y in (35, 200):
                pen.rectangle((x, y, x + 55, y + 55), outline="yellow", width=9)
        self.im = im
        with pdf.open() as doc:
            p = doc.new_page(width=420, height=420)
            for x in range(0, 600, 200):
                buf = BytesIO()
                im.crop((x, 0, x + 200, 300)).save(buf, "PNG")
                p.insert_image(
                    (40 + x / 2, 90, 140 + x / 2, 240), stream=buf.getvalue()
                )
            p.insert_text(
                (40, 260), "Fig. 1. (a) Top view (b) bottom view", fontsize=10
            )
            doc.save(self.path)

    def test_split(self):
        d = run(self.path, self.out)
        g = d["geometry"]["figures"]
        self.assertEqual([v["method"] for v in g], ["mosaic", "panel", "panel"])
        self.assertEqual([v["side"] for v in g[1:]], ["top", "bottom"])
        self.assertEqual(sum(p["role"] == "Patch" for p in g[1]["parts"]), 4)
        self.assertEqual(sum(p["role"] == "Slot" for p in g[1]["parts"]), 4)
        self.assertEqual(sum(p["role"] == "Ground" for p in g[2]["parts"]), 1)
        manual_scale(d["dimensions"]["figures"][1], 1, "X", 60)
        self.assertEqual(selected(d, 1, self.out)["slot_count"], 4)

    def test_distinct(self):
        images = [([10, 20, 50, 40], "raster"), ([51, 20, 91, 40], "raster")]
        self.assertEqual(join_tiles(images), images)

    def test_manual(self):
        app = application()
        d = run(self.path, self.out)
        dlg = CropDialog(None, self.path, d, self.out, 1, [44, 94, 186, 236])
        dlg.color = [255, 255, 0]
        dlg.board.setChecked(True)
        dlg.render()
        self.assertTrue(dlg.save.isEnabled())
        dlg.commit()
        self.assertEqual(len(d["dimensions"]["figures"]), 4)
        self.assertEqual(d["geometry"]["figures"][-1]["method"], "manual")
        output = export_bundle(self.out, self.root, "review", d)
        self.assertEqual(
            json.loads((output / "geometry.json").read_text(encoding="utf8")),
            d["geometry"],
        )
        dlg.deleteLater()
        app.processEvents()

    def test_paper_focus(self):
        r = recognize(
            [dict(page=1, text="Four-Element/Eight-Port MIMO Antenna System")]
        )
        self.assertEqual(r["family"], "MIMO")
        self.assertIn("4 phần tử • 8 cổng", r["focus"])

    def test_optical(self):
        r = recognize(
            [
                dict(page=1, text="Silicon Photonics for Beamforming"),
                dict(page=2, text="We propose a phased array antenna"),
            ]
        )
        self.assertEqual(r["family"], "Unclassified")

    def test_mixed(self):
        self.assertEqual(classify("Fig. 2. Top view and S11"), "Geometry")
        self.assertEqual(classify("FIGURE 3. S-parameters"), "Results")

    def test_bad_color(self):
        with self.assertRaises(ValueError):
            segment(self.im, [0, 0, 0])
