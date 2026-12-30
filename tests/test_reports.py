import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from docx import Document

from reports.report import DEMO, generate, snapshot, width
from results.data import export, read_csv, samples


class ReportTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_empty(self):
        with self.assertRaises(ValueError):
            generate(self.root)

    def test_no_format(self):
        with self.assertRaises(ValueError):
            generate(self.root, [], design=DEMO[0])

    def test_partial_band(self):
        file = self.root / "edge.csv"
        export(file, samples([1, 2, 3], [0.1, 0.2, 0.8]))
        band = snapshot(s11=file)[2][3][0]
        self.assertIsNone(band[0])
        self.assertIsNone(band[2])

    def test_no_match(self):
        file = self.root / "no.csv"
        export(file, samples([1, 2], [0.7, 0.8]))
        self.assertEqual(snapshot(s11=file)[2][3], [])

    def test_sweep(self):
        tables = snapshot(s11=DEMO[1])[2]
        self.assertEqual(len(tables[2]), 321)
        self.assertAlmostEqual(tables[3][0][2], 180.71157, 4)

    def test_ffs(self):
        rows = snapshot(ffs=DEMO[2:])[2][4]
        self.assertEqual([r[1] for r in rows], [3.8, 4])
        self.assertAlmostEqual(rows[0][9], 90, 4)
        self.assertAlmostEqual(rows[0][6], 72, 4)
        self.assertIsNone(width([1, 1, 1, 1]))

    def test_setup(self):
        file = self.root / "c.setup.json"
        file.write_text(
            json.dumps(
                dict(
                    design=dict(
                        antenna_type="circular",
                        calculated_dimensions=dict(patch_radius_mm=11),
                    ),
                    simulation=dict(impedance=50),
                )
            )
        )
        self.assertIn(("Bán kính miếng bức xạ", 11, "mm"), snapshot(design=file)[2][1])

    def test_cst_adapter(self):
        project = self.root / "test.cst"
        project.touch()
        with patch(
            "reports.report.read_project", return_value=(read_csv(DEMO[1]), "S1,1")
        ) as read:
            snapshot(s11=project, unit="MHz")
            read.assert_called_once_with(project, "MHz")

    def test_export(self):
        folder = generate(
            self.root, title="=1+2", design=DEMO[0], s11=DEMO[1], ffs=DEMO[2:]
        )
        doc = Document(folder / "UAD_Report.docx")
        self.assertEqual(len(doc.inline_shapes), 3)
        self.assertIn("MẪU", doc.sections[0].header.paragraphs[0].text)
        self.assertTrue((folder / "UAD_Report.pdf").read_bytes().startswith(b"%PDF"))
        with ZipFile(folder / "UAD_Report.xlsx") as z:
            self.assertIsNone(z.testzip())
            sheets = [
                ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml"))
                for i in range(1, 7)
            ]
            self.assertFalse(sheets[0].findall(".//{*}f"))
            self.assertIn("=1+2", "".join(sheets[0].itertext()))
            self.assertEqual(len(sheets[2].findall(".//{*}row")), 325)
            self.assertAlmostEqual(
                float(sheets[3].find(".//{*}c[@r='D6']/{*}v").text), 180.71157, 4
            )

    def test_unique(self):
        a, b = [generate(self.root, ["pdf"], design=DEMO[0]) for _ in range(2)]
        self.assertNotEqual(a, b)
        self.assertTrue((a / "UAD_Report.pdf").exists())
        self.assertEqual(len(list(b.iterdir())), 1)

    def test_rollback(self):
        with patch("reports.writers.excel", side_effect=OSError("disk")):
            with self.assertRaises(OSError):
                generate(self.root, design=DEMO[0])
        self.assertFalse(list(self.root.iterdir()))
