"""Offline geometry checks. All fixtures are local or generated in a temp directory."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
import pymupdf as pdf
from PIL import Image, ImageDraw

from research.database import digest
from research.extract import run
from research.geometry import infer, analyze_figure, filled

DEMO = Path(__file__).resolve().parents[1] / "assets" / "demo"


def draw(fn):
    image = Image.new("RGB", (320, 240), "white")
    fn(ImageDraw.Draw(image))
    return image


class ShapeTests(unittest.TestCase):
    def test_filled(self):
        a = np.zeros((36, 36), bool)
        a[5:25, 5:25] = True
        a[10:17, 10:17] = False
        self.assertEqual(int(filled(a).sum()), 400)

    def test_circle(self):
        im = draw(lambda d: d.ellipse((50, 15, 260, 225), fill="black"))
        self.assertEqual(infer(im)[0], "Circular patch")

    def test_ellipse(self):
        im = draw(lambda d: d.ellipse((50, 50, 260, 175), fill="black"))
        self.assertEqual(infer(im)[0], "Elliptical patch")

    def test_triangle(self):
        im = draw(lambda d: d.polygon([(140, 20), (45, 200), (235, 200)], fill="black"))
        self.assertEqual(infer(im)[0], "Triangular patch")

    def test_square_outline(self):
        im = draw(lambda d: d.rectangle((60, 20, 260, 220), outline="black", width=4))
        label, parts, _, notes = infer(im)
        self.assertEqual(label, "Square patch")
        self.assertEqual(len(parts), 1)
        self.assertTrue(any("Outline" in n for n in notes))

    def test_feeds(self):
        def sample(d):
            d.rectangle((85, 50, 245, 185), fill="black")
            d.rectangle((10, 110, 90, 126), fill="black")
        im = draw(sample)
        for angle in (0, 90, 180, 270):
            with self.subTest(angle=angle):
                _, parts, _, _ = infer(im.rotate(angle, expand=True))
                self.assertEqual([p[0] for p in parts], ["Patch", "Feed"])
                self.assertEqual(parts[0][1], "Rectangular")

    def test_pair(self):
        def sample(d):
            d.rectangle((25, 98, 149, 120), fill="black")
            d.rectangle((166, 98, 290, 120), fill="black")
        label, parts, _, _ = infer(draw(sample))
        self.assertEqual(label, "Dipole-like pair")
        self.assertEqual([p[0] for p in parts], ["Arm", "Arm"])

    def test_multiple_views(self):
        def sample(d):
            d.rectangle((8, 20, 130, 188), fill="black")
            d.rectangle((176, 20, 300, 188), fill="black")
        with self.assertRaisesRegex(ValueError, "Multiple"):
            infer(draw(sample))

    def test_blank(self):
        with self.assertRaises(ValueError):
            infer(Image.new("RGB", (400, 200), "white"))

    def test_skip_chart(self):
        f = dict(png="absent.png", method="raster", bbox=[1,2,3,4], category="Results", caption="S11")
        self.assertEqual(analyze_figure(f, 1, 1, ".")["status"], "Skipped")

    def test_open_notch(self):
        def sample(d):
            d.rectangle((30, 50, 270, 190), fill="black")
            d.rectangle((120, 40, 142, 124), fill="white")
        self.assertNotIn("Slot", [p[0] for p in infer(draw(sample))[1]])

    def test_single_vector(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "single.pdf"
            with pdf.open() as doc:
                page = doc.new_page()
                page.draw_rect((50, 100, 280, 220), fill=(0,0,0))
                page.insert_text((55, 240), "Fig. 1. Patch layout")
                doc.save(path)
            f = run(path, Path(tmp) / "out")["geometry"]["figures"][0]
            self.assertEqual(f["label"], "Rectangular patch")


class PDFGeometryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.out = Path(tmp.name) / "figs"
        cls.source = DEMO / "demo_geometry.pdf"
        cls.report = run(cls.source, cls.out)["geometry"]
        cls.items = cls.report["figures"]

    def test_sides(self):
        self.assertEqual([r["method"] for r in self.items], ["vector", "raster", "vector"])
        self.assertEqual([r["page"] for r in self.items], [1, 2, 3])
        self.assertEqual([r["status"] for r in self.items], ["Candidate"] * 3)

    def test_vector(self):
        self.assertEqual([p["role"] for p in self.items[0]["parts"]],
                         ["Board", "Patch", "Feed", "Slot", "Slot"])

    def test_raster(self):
        self.assertEqual(self.items[1]["label"], "Circular patch")
        self.assertEqual(self.items[1]["parts"][1]["role"], "Feed")

    def test_ground(self):
        ground, hole = self.items[2]["parts"]
        self.assertEqual(ground["role"], "Ground")
        self.assertIn("Caption", ground["basis"])
        self.assertEqual(hole["shape"], "Rectangular")

    def test_coordinates(self):
        for f in self.items:
            for p in f["parts"]:
                self.assertTrue(all(0 <= x <= 1 for x in p["normalized"]))
                a, b, c, d = p["pdf_box"]
                x, y, r, s = f["pdf_box"]
                self.assertTrue(x <= a < c <= r and y <= b < d <= s)

    def test_mask(self):
        for f in self.items:
            with Image.open(self.out / f["mask"]) as mask, Image.open(self.out / f["overlay"]) as preview:
                self.assertEqual(list(mask.size), f["analysis_size_px"])
                self.assertEqual(preview.size, mask.size)
                self.assertEqual(mask.mode, "P")
                ids = np.asarray(mask)
                self.assertEqual(set(np.unique(ids)) - {0}, {p["id"] for p in f["parts"]})
                for p in f["parts"]:
                    yy, xx = np.nonzero(ids == p["id"])
                    l, t, r, b = p["box"]
                    self.assertTrue(l <= xx.min() <= xx.max() < r and t <= yy.min() <= yy.max() < b)

    def test_export(self):
        data = json.loads((self.out / "geometry.json").read_text(encoding="utf8"))
        self.assertEqual(self.report, data)
        self.assertEqual(data["sha256"], digest(self.source))

    def test_fractal_examples(self):
        with TemporaryDirectory() as tmp:
            records = run(DEMO / "demo_research.pdf", Path(tmp) / "out")["geometry"]["figures"]
            self.assertEqual([sum(p["role"] == "Slot" for p in r["parts"]) for r in records], [9, 25, 5])
