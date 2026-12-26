"""End-to-end and unit tests of figure-local scale recovery, without GUI or CST."""
import csv
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from research.dimension_text import dimensions, extract
from research.dimension_mapping import map_document, manual_scale, reset, write_mapping
from research.extract import run

DEMO = Path(__file__).resolve().parents[1] / "assets/demo"


def page(text="", rows=None, n=1):
    return dict(page=n, text=text, tables=[dict(rows=rows)] if rows else [])


def part(i, role="Patch", w=300, h=200, shape="Rectangular"):
    return dict(id=i, role=role, shape=shape, box=[10, 20, 10+w, 20+h])


def drawing(*parts, n=1, number=1, caption=None):
    return dict(page=n, figure=number, source="test.png", label="Shape", parts=list(parts),
                caption=caption if caption is not None else "Fig. %s. Layout" % number)


def mapped(pages, *figures):
    return map_document(dict(file="test.pdf", sha256="demo", pages=pages,
                             geometry=dict(figures=figures)))["figures"]


def one(text, *parts):
    return mapped([page(text)], drawing(*parts))[0]


class ParsingTests(unittest.TestCase):
    def test_units(self):
        records = list(dimensions("Wp = 3 cm, L_p = 20 mm, Wf = 800 μm, Lf = 50 mil"))
        self.assertEqual([(key,n) for key,n,_ in records], [("Wp",30),("Lp",20),("Wf",.8),("Lf",1.27)])

    def test_vietnamese(self):
        self.assertEqual(list(dimensions("Chiều rộng patch là 2,5 cm")), [("Wp",25,"cm")])

    def test_reject_invalid(self):
        for text in ("W=0mm", "W=-2mm", "W=2–3 mm", "L=12", "R=50 Ω",
                     "W=3 GHz", "Wp=2e900 mm", "Wp=1.2 mm ± 0.1 mm", "L1=2mm"):
            self.assertEqual(extract([page(text)]), [], text)

    def test_vertical(self):
        data = extract([page(rows=[["Symbol","Value (mm)"],["Wp","30"],["Lf","7"]])])
        self.assertEqual([h["mm"] for h in data], [30,7])

    def test_horizontal(self):
        data = extract([page(rows=[["Parameter","W","L","Wf"],["Value (mm)","30","20","3"]])])
        self.assertEqual([h["mm"] for h in data], [30,20,3])

    def test_pair(self):
        records = extract([page("Board size 120 × 80 mm")])
        self.assertEqual([x["symbol"] for x in records], ["BoardX","BoardY"])

    def test_page_declaration(self):
        rows = [["Symbol","Value"],["W","30"],["L","20"]]
        hits = extract([page("All dimensions are in mm.\nR=50 ohm",rows), page("Wp=7",n=2)])
        self.assertEqual([h["mm"] for h in hits], [30,20])

    def test_shared_units(self):
        hits = extract([page("Wp = 30, Lp = 20, Wf = 1.8 mm")])
        self.assertEqual([h["mm"] for h in hits], [30,20,1.8])

    def test_ignore_bibliography(self):
        self.assertEqual(extract([page("References\nW=12 mm"), page("L=1 mm",n=2)]), [])

    def test_deduplicate(self):
        self.assertEqual(len(extract([page("Wp = 3 cm\nWp=30mm")])),1)


class MappingTests(unittest.TestCase):
    def test_conventional(self):
        result = one("W=30 mm, L=20 mm", part(1))
        self.assertEqual(result["status"], "Consistent")
        self.assertEqual(result["px_per_mm"], 10)
        self.assertEqual(result["parts"][0]["box_mm"], [1,2,31,22])

    def test_rotation(self):
        result = one("W=20mm, L=30mm, Wf=2mm, Lf=8mm", part(1), part(2,"Feed",80,20))
        self.assertEqual(result["width_axis"], "Y")
        self.assertEqual(result["px_per_mm"], 10)
        self.assertEqual([a["axis"] for a in result["links"]], ["Y","X","Y","X"])

    def test_circle(self):
        r = one("R=10 mm", part(1,"Patch",200,200,"Circular"))
        self.assertEqual(r["status"], "Single reference")
        self.assertEqual(r["px_per_mm"], 10)
        self.assertEqual(r["parts"][0]["size_mm"], [20,20])

    def test_no_radius_for_rectangle(self):
        self.assertIsNone(one("R=20mm", part(1))["px_per_mm"])

    def test_width_only(self):
        r = one("Wp=30mm", part(1))
        self.assertEqual(r["status"], "Ambiguous axis")
        self.assertIsNone(r["px_per_mm"])

    def test_ground_distinct(self):
        self.assertIsNone(one("Wg=30mm, Lg=20mm", part(1,"Board"))["px_per_mm"])
        self.assertEqual(one("Wg=30mm, Lg=20mm", part(1,"Ground"))["px_per_mm"], 10)

    def test_multiple_slots(self):
        r = one("slot width 2mm", part(1,"Slot"), part(2,"Slot"))
        self.assertFalse(r["links"])
        self.assertEqual(r["unmatched_ids"], [1])

    def test_conflict(self):
        for s in ("W=30mm, L=9mm", "W=30mm, W=31mm", "W=30mm, Wp=31mm"):
            r = one(s, part(1))
            self.assertEqual(r["status"], "Conflict")
            self.assertIsNone(r["parts"][0]["size_mm"])

    def test_no_cross_page(self):
        r = mapped([page("W=30mm, L=20mm")], drawing(part(1),n=2))
        self.assertIsNone(r[0]["px_per_mm"])

    def test_explicit_caption(self):
        r = mapped([page("Fig. 2. W=30mm, L=20mm")], drawing(part(1)), drawing(part(1),n=2,number=2))
        self.assertIsNone(r[0]["px_per_mm"])
        self.assertEqual(r[1]["px_per_mm"],10)

    def test_two_figures(self):
        r = mapped([page("W=30mm, L=20mm")], drawing(part(1)), drawing(part(1),number=2))
        self.assertTrue(all(x["px_per_mm"] is None for x in r))

    def test_no_scale(self):
        r = mapped([page("W=30mm, L=20mm")], drawing(part(1),caption="Fig. 1. Not to scale"))[0]
        self.assertEqual(r["status"], "Not to scale")
        self.assertIsNone(r["px_per_mm"])

    def test_reset(self):
        r = one("W=30mm, L=9mm", part(1))
        old = json.dumps(r, sort_keys=True)
        manual_scale(r,1,"X",30)
        self.assertEqual(r["mm_per_px"], .1)
        self.assertEqual(r["parts"][0]["size_mm"], [30,20])
        manual_scale(r,1,"Y",10)
        reset(r)
        self.assertEqual(json.dumps(r,sort_keys=True),old)

    def test_invalid_manual(self):
        r = one("", part(1))
        for mm in (-1,0,math.nan,math.inf):
            with self.assertRaises(ValueError):
                manual_scale(r,1,"Y",mm)
        with self.assertRaises(ValueError):
            manual_scale(r,1,"Radius",10)
        self.assertIsNone(r["manual"])

    def test_no_geometry(self):
        self.assertEqual(one("R=10mm")["status"],"No geometry")


class PDFTests(unittest.TestCase):
    def test_demo(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            data = run(DEMO / "demo_dimensions.pdf", out)
            report = data["dimensions"]
            self.assertEqual(report,json.loads((out/"dimensions.json").read_text(encoding="utf8")))
            self.assertEqual(report["sha256"],data["sha256"])
            a,b,c = report["figures"]
            self.assertEqual([x["status"] for x in (a,b,c)], ["Consistent","Consistent","Conflict"])
            self.assertEqual([x["symbol"] for x in a["links"]], ["Wp","Lp","Wf","Lf"])
            self.assertAlmostEqual(a["px_per_mm"], 800/46, delta=.35)
            self.assertAlmostEqual(b["px_per_mm"], 800/460*11, delta=.45)
            self.assertIsNone(c["px_per_mm"])
            with (out/"dimensions.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(list(csv.DictReader(f))[-1]["height_mm"], "")
            manual_scale(c,1,"X",36)
            write_mapping(report,out)
            with (out/"dimensions.csv").open(encoding="utf-8-sig") as f:
                ground = next(x for x in csv.DictReader(f) if x["role"]=="Ground")
                self.assertAlmostEqual(float(ground["height_mm"]),24,delta=.2)

    def test_legacy(self):
        with TemporaryDirectory() as tmp:
            data = run(DEMO/"demo_research.pdf",Path(tmp)/"out")
            for figure in data["dimensions"]["figures"]:
                self.assertAlmostEqual(figure["px_per_mm"],4.26,delta=.1)
