import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from designs.design_manager import DesignManager
from research.paper_parameters import FIELDS, candidates, draft


def scan(text="", rows=None):
    return candidates({"pages": [{"page": 3, "text": text, "tables": [{"rows": rows or []}]}]})


class PaperParameters(unittest.TestCase):
    def setUp(self):
        self.values = dict(zip(FIELDS, [3.8, 4.3, 0.02, 1.6, 0.035]))

    def test_text(self):
        hits = scan("f₀=3800 MHz, εr=4.3, tanδ=0.02, h=1,6 mm, copper thickness=35 µm")
        self.assertEqual(len(hits), 5)
        for key, value, page, location, raw in hits:
            self.assertAlmostEqual(value, self.values[key])
            self.assertEqual(page, 3)
            self.assertEqual(location, "line 1")
            self.assertIn("3800", raw)

    def test_table(self):
        hits = scan(rows=[["Frequency (GHz)", "3.8"], ["Substrate thickness", "1.6", "mm"]])
        self.assertEqual([h[1] for h in hits], [3.8, 1.6])
        self.assertEqual(hits[1][3], "table 1 / row 2")

    def test_vietnamese(self):
        self.assertEqual(scan("Tần số cộng hưởng là 3,8 GHz")[0][1], 3.8)

    def test_missing_units(self):
        self.assertFalse(scan("f0=3.8 h=1.6 copper thickness=35"))

    def test_conflicts(self):
        self.assertEqual([h[1] for h in scan("fr=2.4 GHz and fr=5 GHz")], [2.4, 5])

    def test_invalid(self):
        for key, value in zip(FIELDS, ["nan", "1", "-1", "inf", "0"]):
            with self.subTest(key=key), self.assertRaises(ValueError):
                draft({**self.values, key: value}, "demo")

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            draft({}, "demo")

    def test_json(self):
        design = draft(self.values, "Mẫu")
        with TemporaryDirectory() as tmp:
            p = DesignManager.save_design(Path(tmp) / "test.json", design)
            loaded = DesignManager.load_design(p)
            self.assertEqual(loaded["status"], "draft")
            self.assertAlmostEqual(loaded["calculated_dimensions"]["patch_width_mm"], 24.231716, places=5)
            self.assertAlmostEqual(loaded["calculated_dimensions"]["patch_length_mm"], 18.54929, places=5)
            with self.assertRaises(FileExistsError):
                DesignManager.save_design(p, design, overwrite=False)
