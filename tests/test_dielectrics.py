"""Standalone tests of dielectric extraction and handoff without Qt or CST."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from designs.design_manager import DesignManager
from research.database import digest
from research.dielectrics import analyze, names, clean, patch_inputs
from research.extract import run
from research.paper_parameters import candidates, draft

DEMO = Path(__file__).resolve().parents[1] / "assets" / "demo"


def items(text="", rows=None):
    return analyze([dict(page=2, text=text, tables=[dict(rows=rows or [])])])["records"]


class DielectricTests(unittest.TestCase):
    def test_aliases(self):
        for raw, expected in [
            ("FR‑4", "FR4"), ("Rogers RO 4003C", "Rogers RO4003C"),
            ("RO4350B", "Rogers RO4350B"), ("RT/Duroid 5880", "Rogers RT/duroid 5880"),
            ("Taconic TLY-5", "Taconic TLY-5"), ("RF-35", "Taconic RF-35"),
            ("Teflon", "PTFE"), ("Al₂O₃", "Alumina"), ("Kapton", "Polyimide"),
            ("RO3003", "Rogers RO3003"), ("Rogers 5880", "Rogers RT/duroid 5880"),
        ]:
            with self.subTest(raw=raw):
                self.assertEqual(names(clean(raw)), [expected])

    def test_vietnamese(self):
        x = items("FR-4 có hằng số điện môi là 4,4, hệ số tổn hao 2%, độ dày đế 1600 µm")[0]
        self.assertEqual(patch_inputs(x), dict(epsilon_r=4.4, tan_delta=0.02, substrate_height_mm=1.6))

    def test_exponent(self):
        for loss in ("3.7 × 10⁻³", "0.37%", "3.7e-3", "3.7 x 10^-3"):
            x = items("RO4350B εr=3.48 tanδ=" + loss + " h=30mil")[0]
            self.assertAlmostEqual(patch_inputs(x)["tan_delta"], 0.0037)
            self.assertEqual(patch_inputs(x)["substrate_height_mm"], 0.762)

    def test_dimensions(self):
        for x in ("1.6 mm", "1600um", "0.16 cm"):
            self.assertEqual(patch_inputs(items("FR4 h=" + x)[0])["substrate_height_mm"], 1.6)

    def test_no_guess(self):
        self.assertEqual(patch_inputs(items("FR4 substrate")[0]), {})

    def test_copper(self):
        for x in ("FR4 copper thickness=35 um", "RO4350B 35 μm copper", "FR4 patch width 20 mm"):
            self.assertEqual(patch_inputs(items(x)[0]), {})

    def test_reject_effective(self):
        self.assertFalse(items("Effective dielectric constant = 3.2"))

    def test_invalid(self):
        for s in ("Dk = -4", "Dk = 4.0-4.5", "Df=2", "h=1.6", "Df=1e900", "h=0 mm"):
            self.assertFalse(items(s), s)

    def test_conflict(self):
        x = items("FR4 Dk=4.3, Dk=4.7, Df=0.02")[0]
        self.assertEqual(x["status"], "Conflicting values")
        self.assertEqual(patch_inputs(x), {"tan_delta": 0.02})

    def test_multiple(self):
        x = items("FR4 and PTFE substrates have Dk 4.4 and 2.1")[0]
        self.assertEqual(x["status"], "Multiple materials")
        with self.assertRaises(ValueError):
            patch_inputs(x)

    def test_unassigned(self):
        x = items("Relative permittivity of 3.15")[0]
        self.assertEqual(x["status"], "Unassigned")
        with self.assertRaises(ValueError):
            patch_inputs(x)

    def test_table(self):
        rows = [["Material", "Dk", "Df (%)", "Thickness (mil)"],
                ["RO4350B", "3.48", "0.37", "30"], ["FR4", "4.3", "2", ""]]
        a, b = items(rows=rows)
        self.assertAlmostEqual(patch_inputs(a)["tan_delta"], 0.0037)
        self.assertEqual(patch_inputs(a)["substrate_height_mm"], 0.762)
        self.assertNotIn("substrate_height_mm", patch_inputs(b))

    def test_vertical(self):
        x = items(rows=[["Substrate", "FR-4"], ["Dk", "4.3"], ["Df", "0.02"], ["h (mm)", "1.6"]])[0]
        self.assertEqual(x["status"], "Complete")

    def test_matrix(self):
        a, b = items(rows=[["Parameter", "FR4", "PTFE"], ["Dk", "4.4", "2.1"], ["h (mm)", "1.6", "1"]])
        self.assertEqual((a["materials"], patch_inputs(a)["epsilon_r"]), (["FR4"], 4.4))
        self.assertEqual((b["materials"], patch_inputs(b)["epsilon_r"]), (["PTFE"], 2.1))

    def test_references(self):
        self.assertEqual(len(items("FR4 Dk=4.3\nReferences\nPTFE Dk=2.1")), 1)

    def test_no_cross_page(self):
        r = analyze([dict(page=1, text="PTFE"), dict(page=2, text="Dk=4.3")])
        self.assertEqual(r["records"][0]["values"], {})
        self.assertEqual(r["records"][1]["materials"], [])

    def test_blank(self):
        r = analyze([dict(page=1, text="")])
        self.assertFalse(r["has_text"])
        self.assertFalse(r["records"])

    def test_demo_legacy(self):
        with TemporaryDirectory() as tmp:
            d = run(DEMO / "demo_research.pdf", Path(tmp) / "ex")
            self.assertEqual(patch_inputs(d["dielectrics"]["records"][0]), {"substrate_height_mm": 1.6})

    def test_demo_export_to_patch(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "result"
            pdf = DEMO / "demo_materials.pdf"
            d = run(pdf, out)
            m = json.loads((out / "materials.json").read_text(encoding="utf8"))
            self.assertEqual(m["sha256"], digest(pdf))
            self.assertEqual(m["records"], d["dielectrics"]["records"])
            self.assertEqual(len(m["materials"]), 3)
            self.assertEqual([r["status"] for r in m["records"]], ["Complete"] * 3)
            x = m["records"][1]
            fields = patch_inputs(x)
            for k, n, *_ in candidates(d):
                if k in ("frequency_ghz", "copper_thickness_mm"):
                    fields[k] = n
            obj = draft(fields, "demo", x["materials"][0])
            file = DesignManager.save_design(out / "draft.json", obj)
            saved = DesignManager.load_design(file)
            self.assertEqual(saved["material_name"], "Rogers RO4350B")
            self.assertEqual(saved["parameters"]["epsilon_r"], 3.48)
            self.assertEqual(saved["parameters"]["substrate_height_mm"], 0.762)
            self.assertEqual(saved["parameters"]["tan_delta"], 0.0037)
            self.assertEqual(saved["status"], "draft")
