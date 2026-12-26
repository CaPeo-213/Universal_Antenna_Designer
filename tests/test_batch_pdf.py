from pathlib import Path
import unittest, tempfile, csv
from research.paper_values import extra
from tools.batch_pdf import safe_name
from tests.qt_support import application


class BatchTest(unittest.TestCase):
    def test_caption(self):
        rows = list(
            extra(
                [
                    dict(
                        page=1,
                        text="Fig. 2. Dimensions in mm. L = 19, l = 8,\nW1 = 5, and gap = 1.25. Gain = 3 dBi.",
                    )
                ]
            )
        )
        self.assertEqual(
            [(r["symbol"], r["mm"]) for r in rows],
            [("L", 19), ("l", 8), ("W1", 5), ("gap", 1.25)],
        )

    def test_split(self):
        rows = list(
            extra([dict(page=1, text="𝑙p\n= 2.29 mm\n𝑤par = 3.29 mm. S11 = -20 dB")])
        )
        self.assertEqual(
            [(r["symbol"], r["mm"]) for r in rows], [("lp", 2.29), ("wpar", 3.29)]
        )

    def test_pair(self):
        rows = list(
            extra(
                [
                    dict(
                        page=1,
                        text="",
                        tables=[dict(rows=[["Feed(l3,w3)", "28.1,3mm"]])],
                    )
                ]
            )
        )
        self.assertEqual([r["mm"] for r in rows], [28.1, 3])

    def test_filename(self):
        self.assertEqual(safe_name("=data.pdf"), "'=data.pdf")

    def test_gui(self):
        app = application()
        from research.batch_view import BatchDialog
        from PySide6.QtCore import QEventLoop, QTimer

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            bad = root / "broken.pdf"
            bad.write_bytes(b"bad")
            dlg = BatchDialog(
                None, [bad, Path("assets/demo/demo_mapping_079.pdf")], root
            )
            loop = QEventLoop()
            dlg.progress.valueChanged.connect(lambda v: loop.quit() if v == 2 else None)
            QTimer.singleShot(30000, loop.quit)
            loop.exec()
            dlg.reject()
            with (root / "summary.csv").open(encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual([r["status"] for r in rows], ["ERROR", "CHECK_GEOMETRY"])
