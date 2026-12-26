"""Non-GUI tests including real PDF extraction, export and provenance."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import pymupdf

from research.database import classify, digest
from research.extract import run
from research.recognition import recognize, RULES


def report(*texts, title=""):
    return recognize([dict(page=i + 1, text=t) for i, t in enumerate(texts)], title)


class RecognitionTests(unittest.TestCase):
    def test_all_families(self):
        cases = {
            "Fractal Patch": "Microstrip Hilbert iteration",
            "Fractal": "Koch fractal dipole",
            "Yagi-Uda": "Quasi–Yagi antenna",
            "LPDA": "Log-periodic dipole array",
            "Monopole": "Planar monopole",
            "Dipole": "Half-wave dipole",
            "Patch": "Circular microstrip patch antenna",
            "Vivaldi": "Vivaldi tapered slot antenna",
            "Horn": "Pyramidal horn antenna",
            "Helical": "Helical antenna",
            "Loop": "Magnetic loop antenna",
            "PIFA": "Planar inverted-F antenna",
            "Slot": "Slotted waveguide antenna",
            "Bow-tie": "Bow-tie antenna",
            "Spiral": "Archimedean spiral antenna",
            "Reflector": "Parabolic reflector",
            "Array": "Phased array antenna",
            "MIMO": "Dual-polarized MIMO antenna system",
        }
        self.assertEqual(set(cases), set(RULES))
        for expected, text in cases.items():
            with self.subTest(text=text):
                self.assertEqual(classify(text), expected)

    def test_vietnamese(self):
        for phrase, expected in [
            ("Thiết kế anten lưỡng cực", "Dipole"), ("Anten đơn cực", "Monopole"),
            ("Anten vi dải hình chữ nhật", "Patch"), ("Ăng ten lưỡng cực", "Dipole"),
            ("Mảng anten", "Array"), ("Anten loa", "Horn"),
        ]:
            self.assertEqual(classify(phrase), expected)

    def test_competing_families(self):
        r = report("Dipole and monopole antennas")
        self.assertEqual((r["status"], r["family"]), ("Ambiguous", "Unclassified"))
        self.assertEqual(len(r["candidates"]), 2)

    def test_noisy_intro(self):
        r = report("Prior work used a patch. We propose a Yagi-Uda antenna compared with a dipole.")
        self.assertEqual(r["family"], "Yagi-Uda")

    def test_references(self):
        for heading in ["REFERENCES", "VII. References", "Tài liệu tham khảo", "Bibliography:"]:
            r = report("Dipole antenna\n" + heading + "\nVivaldi", "Horn antenna")
            self.assertEqual([x["family"] for x in r["candidates"]], ["Dipole"])

    def test_array(self):
        r = report("Rectangular patch array")
        self.assertEqual(r["family"], "Patch")
        self.assertEqual(r["candidates"][0]["tags"], ["Rectangular"])
        self.assertEqual(r["candidates"][1]["family"], "Array")

    def test_duplicate_headers(self):
        r = report(*(["A folded dipole antenna"] * 20))
        self.assertEqual(len(r["candidates"][0]["evidence"]), 1)
        self.assertEqual(r["candidates"][0]["tags"], ["Folded"])

    def test_empty(self):
        self.assertEqual(report("")["status"], "No text")
        self.assertEqual(report("", title="Horn antenna")["family"], "Unclassified")

    def test_weak(self):
        self.assertEqual(report("Previous work used a dipole.")["status"], "Weak evidence")

    def test_no_match(self):
        self.assertEqual(report("An array of data and software patches")["status"], "No match")

    def test_line_break(self):
        self.assertEqual(classify("A mono-\npole antenna"), "Monopole")

    def test_repeated_title_keeps_page(self):
        r = report("Yagi-Uda antenna", title="Yagi-Uda antenna")
        evidence = r["candidates"][0]["evidence"]
        self.assertEqual(len(evidence), 1)
        self.assertEqual(evidence[0]["page"], 1)
        self.assertEqual(evidence[0]["weight"], 10)

    def test_metadata_conflict(self):
        r = report("We propose a Vivaldi antenna.", title="Horn antenna")
        self.assertEqual(r["status"], "Ambiguous")

    def test_real_demo(self):
        demo = Path(__file__).resolve().parents[1] / "assets/demo/demo_research.pdf"
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "demo"
            data = run(demo, out)
            saved = json.loads((out / "antenna_type.json").read_text(encoding="utf8"))
            self.assertEqual(saved["sha256"], digest(demo))
            self.assertEqual(saved["family"], "Fractal Patch")
            self.assertEqual(saved["candidates"], data["recognition"]["candidates"])
            best = saved["candidates"][0]
            self.assertEqual(best["tags"], ["Sierpinski", "Vicsek", "H-Tree"])
            self.assertEqual([h["page"] for h in best["evidence"] if h["page"]], [1, 2, 3])

    def test_pdf_second_page(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "Nghiên cứu.pdf"
            with pymupdf.open() as pdf:
                pdf.new_page().insert_text((50, 50), "Measurements")
                pdf.new_page().insert_text((50, 50), "We propose a Vivaldi antenna.")
                pdf.new_page().insert_text((50, 50), "References\nDipole antenna")
                pdf.save(path)
            r = run(path, Path(tmp) / "result")["recognition"]
            self.assertEqual(r["family"], "Vivaldi")
            self.assertEqual(r["candidates"][0]["evidence"][0]["page"], 2)
            self.assertEqual(len(r["candidates"]), 1)
