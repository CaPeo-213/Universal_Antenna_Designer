import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from types import SimpleNamespace
from unittest.mock import patch
import pymupdf as pdf
from research.equations import extract, solve, tree
from research.extract import run
from tests.qt_support import application


def sample(*lines):
    return extract(dict(pages=[dict(page=i + 1, text=t) for i, t in enumerate(lines)]))


class TestEquations(TestCase):
    def test_forward(self):
        r = solve(sample("W=12.5 mm\nW1=9.5 mm\nLresonance = 2W-W1 (1)"))
        self.assertEqual(r["selected"]["Lresonance"], 15.5)

    def test_inverse(self):
        r = solve(sample("W=12.5 mm\nLresonance=15.5 mm\nLresonance = 2W-W1"))
        self.assertAlmostEqual(r["selected"]["W1"], 9.5)

    def test_missing(self):
        r = solve(sample("L = W*2 + W1"))
        self.assertIn("L", r["errors"])
        self.assertNotIn("L", r["selected"])

    def test_explicit(self):
        r = solve(sample("fr=3600 MHz\ner=3.66\nW = c/(2*fr)*sqrt(2/(er+1))"))
        self.assertAlmostEqual(r["selected"]["W"], 27.277857, 5)

    def test_domain(self):
        for expr in ("W=1/0", "W=sqrt(-1)", "W=3^100"):
            self.assertIn("W", solve(sample(expr))["errors"])

    def test_input(self):
        r = sample("W=2 mm\nW=3 mm\nL=W/3")
        self.assertEqual(solve(r)["conflicts"], ["W"])
        self.assertEqual(solve(r, {"W": 12})["selected"]["L"], 4)
        with self.assertRaises(ValueError):
            solve(r, {"W": float("nan")})

    def test_scope(self):
        r = sample("W=12.5 mm\nL=2W-W1", "W1=9.3 mm")
        r["facts"].append(dict(page=1, key="W1", value=9.5, rank=1, text="OCR"))
        self.assertEqual(solve(r)["selected"]["L"], 15.5)

    def test_chain(self):
        r = sample("L=Wf/2\nWf=W/10\nW=2,4 cm")
        self.assertAlmostEqual(solve(r)["selected"]["L"], 1.2)

    def test_inset(self):
        r = sample("L=21 mm")
        r["formulas"].append(
            dict(key="y0", rhs="", mode="template", number="3", page=1)
        )
        self.assertIn("y0", solve(r)["errors"])
        self.assertAlmostEqual(solve(r, dict(Z0=50, Redge=100))["selected"]["y0"], 5.25)

    def test_no_code(self):
        for expr in (
            "open('x')",
            "W.__class__",
            "sqrt.__call__(2)",
            "[1]*5",
            "(lambda:2)()",
            "3%1",
        ):
            with self.assertRaises(ValueError):
                tree(expr)

    def test_patch(self):
        r = sample(
            "Rectangular patch antenna\nfr=3.6 GHz\ner=3.66\nh=3.54 mm\nW=30.29 mm"
        )
        s = solve(r)
        self.assertEqual(s["selected"]["W"], 30.29)
        self.assertAlmostEqual(s["calculated"]["L"], 20.158496, 5)

    def test_pipeline(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "case.pdf"
            out = Path(folder) / "out"
            with pdf.open() as d:
                p = d.new_page()
                p.insert_text((45, 90), "W=12 mm\nW1=9 mm\nL = 2W-W1 (1)", fontsize=12)
                d.save(path)
            with patch("research.equation_ocr.executable", return_value=None):
                data = run(path, out)
            r = data["equation_analysis"]
            self.assertEqual(r["solution"]["selected"]["L"], 15)
            self.assertEqual(
                json.loads((out / "equations.json").read_text(encoding="utf8"))[
                    "sha256"
                ],
                data["sha256"],
            )
            app = application()
            from research.equation_view import EquationView

            ui = EquationView(SimpleNamespace())
            ui.load(r, out)
            ui.edit.setText("W=13")
            ui.recalc()
            self.assertEqual(r["solution"]["selected"]["L"], 17)
            ui.deleteLater()
            app.processEvents()

    def test_later_revision(self):
        r = sample("W=12.5 mm\nL = 2W-W1", "", "", "W1=9.3 mm")
        self.assertNotIn("L", solve(r)["selected"])
        self.assertAlmostEqual(solve(r, {"W1": 9.5})["selected"]["L"], 15.5)

    def test_broken_glyphs(self):
        p = dict(
            page=1,
            text="Rectangular patch antenna\ner=3.66\nfr=3.6 GHz",
            math_source=dict(
                rows=[dict(x=32, y=75, text="The width is given by (1)")],
                clips=[dict(number="1", x=40, y=105, image="eq.png", broken=True)],
            ),
        )
        r = extract(dict(pages=[p]))
        self.assertEqual(r["formulas"][0]["mode"], "Mẫu theo ngữ cảnh")
        self.assertAlmostEqual(solve(r, {"er": 3.66})["selected"]["W"], 27.277857, 5)
