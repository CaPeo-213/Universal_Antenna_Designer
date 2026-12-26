from pathlib import Path
import tempfile, unittest
from unittest.mock import patch
import numpy as np
from research.straighten import rectify, clean, _preserved
from research.reconstruction import tiles, KIND, normalize
from research.extract import run


class Precision(unittest.TestCase):
    def test_ink(self):
        with tempfile.TemporaryDirectory() as folder, patch(
            "research.math_ocr.executable", return_value=None
        ), patch("research.stages.executable", return_value=None):
            d = run(Path("assets/demo/contrast_082.pdf"), Path(folder) / "out")
            self.assertEqual(len(d["dimensions"]["figures"]), 5)
            for item in d["dimensions"]["figures"]:
                self.assertEqual(
                    {v["axis"]: v["mm"] for v in item["auto_links"]},
                    {"X": 38.2, "Y": 12.5},
                )
                self.assertTrue(item["px_per_mm"])

    def test_pdf_vector(self):
        import pymupdf
        from research.contrast_ocr import embedded

        with pymupdf.open() as doc:
            page = doc.new_page()
            page.insert_text((50, 60), "12.75 mm", fontname="cour", color=(0, 0.8, 0.1))
            page.insert_text((200, 100), "1.25 cm", fontname="tiro", rotate=90)
            rows = embedded(
                page,
                dict(
                    bbox=[10, 10, 300, 150], png="img.png", caption="Antenna dimensions"
                ),
                1,
                (580, 280),
            )
            self.assertEqual({v["raw"] for v in rows}, {"12.75 mm", "1.25 cm"})

    def test_jitter(self):
        a = np.zeros((140, 180), bool)
        a[5:120, 10:159] = True
        a[35:60, 50:80] = False
        b = a.copy()
        b[12:95:4, 10] = False
        self.assertTrue(np.array_equal(rectify(b), a))
        self.assertTrue(np.array_equal(rectify(b.T), a.T))

    def test_slot(self):
        a = np.ones((180, 180), bool)
        a[30:140, 32] = False
        self.assertFalse(_preserved(a, np.ones_like(a)))
        self.assertTrue(np.array_equal(rectify(a, 2), a))

    def test_islands(self):
        a = np.ones((180, 180), bool)
        a[:, 32] = False
        self.assertFalse(_preserved(a, np.ones_like(a)))

    def test_original(self):
        a = np.ones((14, 14), bool)
        p = dict(tiles_px=tiles(a), crop_px=[0, 0, 14, 14])
        self.assertEqual(clean(p, 0), (p, 0))

    def test_two_layers(self):
        from designs.design_manager import DesignManager

        p = DesignManager.load_design(
            Path("assets/demo/PPEECS_24041_OF/Model_1d/design.json")
        )["parameters"]
        q, count = clean(p, 2)
        self.assertGreater(count, 0)
        for key in ("tiles_px", "back_tiles_px"):
            self.assertLess(len(q[key]), len(p[key]))
        self.assertEqual(normalize(KIND, q)["slot_count"], 17)
