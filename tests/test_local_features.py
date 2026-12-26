import json
from unittest import TestCase
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

from research.local_features import detect, edit, sizes, topology
from research.reconstruction import tiles, design
from research.pdf_port import labels, pitch
from simulation.optimization import Settings, optimize, variant
from simulation.setup import model_history
from tests.test_optimization import sweep
from tests.qt_support import application
from gui.library_opt import targets
from designs.design_manager import DesignManager


class LocalTests(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.seed = DesignManager.load_design(Path("assets/demo/pdf_feed_074.json"))
        self.p = self.seed["parameters"]
        self.req = targets(self.seed)
        self.fs = detect(self.p)
        self.d = sizes(self.fs)

    def test_detect(self):
        self.assertEqual([f["kind"] for f in self.fs], ["F", "N", "N"] + ["S"] * 9)
        self.assertEqual(self.fs[0]["anchor"], "right")
        self.assertEqual(len(self.d), 24)

    def test_slot_isolated(self):
        p, _ = edit(self.p, dict(S01_x_mm=self.d["S01_x_mm"] * 0.8))
        changed = (labels(self.p) > 0) ^ (labels(p) > 0)
        self.assertTrue(changed.any())
        changed[169:257, 223:311] = False
        self.assertFalse(changed.any())
        self.assertEqual(p["feed_px"], self.p["feed_px"])
        self.assertNotEqual(
            model_history("pdf_planar", self.p)[1], model_history("pdf_planar", p)[1]
        )

    def test_feed_moves(self):
        rec = variant(self.seed, dict(F01_x_mm=self.d["F01_x_mm"] * 0.9), self.req)
        self.assertGreater(rec["parameters"]["feed_px"][0][0], 5)
        self.assertEqual(self.p["feed_px"], [[5, 213]])
        self.assertNotEqual(
            rec["calculated_dimensions"]["pdf_port"],
            self.seed["calculated_dimensions"]["pdf_port"],
        )

    def test_notch(self):
        p, _ = edit(self.p, dict(N01_x_mm=self.d["N01_x_mm"] * 1.2))
        self.assertTrue((labels(p)[201:206, 114] == 0).all())
        np.testing.assert_array_equal(labels(p)[220:], labels(self.p)[220:])

    def test_outside(self):
        with self.assertRaisesRegex(ValueError, "Outside"):
            edit(self.p, dict(F01_x_mm=self.d["F01_x_mm"] * 1.2))

    def test_irregular(self):
        a = np.zeros((60, 92), bool)
        a[5:55, 15:75] = True
        a[20:40, 30:35] = False
        a[35:40, 30:50] = False
        a[10:15, 75:88] = True
        a[44:50, 80:87] = True
        p = dict(self.p, tiles_px=tiles(a), crop_px=[0, 0, 92, 60], feed_px=[[20, 30]])
        fs = detect(p)
        self.assertEqual({f["kind"] for f in fs}, {"B", "I", "S"})
        s = sizes(fs)
        q, _ = edit(p, {k: s[k] * 1.2 for k in ("S01_x_mm", "I01_y_mm", "B01_x_mm")})
        b = labels(q) > 0
        self.assertEqual(topology(a), topology(b))
        self.assertTrue(b[25, 44])
        self.assertFalse(b[37, 51])
        self.assertTrue(b[43, 82])
        self.assertTrue(b[12, 89])

    def test_optimizer(self):
        key = "F01_y_mm"

        def evaluate(folder, rec, req):
            metal = labels(rec["parameters"]) > 0
            return sweep(0.55 if metal[:, 10].sum() == 14 else 0.4), -20

        result = optimize(
            self.seed, self.req, Settings(variables=(key,), runs=3), self.root, evaluate
        )
        self.assertEqual(result["count"], 3)
        self.assertAlmostEqual(result["best"][key], 13 * pitch(self.p)[1])
        best = DesignManager.load_design(self.root / "best_design.json")
        self.assertEqual((labels(best["parameters"])[:, 10] > 0).sum(), 13)
        self.assertIn(key, (self.root / "history.csv").read_text(encoding="utf-8-sig"))
        self.assertEqual(
            json.loads((self.root / "features.json").read_text())["selected"], [key]
        )

    def test_limits(self):
        for names in [("N01_y_mm",), ("pattern_x_mm", "S01_x_mm"), ("S33_x_mm",)]:
            with self.assertRaises(ValueError):
                optimize(
                    self.seed, self.req, Settings(variables=names), self.root, None
                )

    def test_ui(self):
        from gui.optimizer import Optimizer
        from gui.feature_dialog import FeatureDialog

        app = application()
        ui = Optimizer(None, self.seed, self.req, self.root)

        def select(d):
            d.mark(True)
            self.assertEqual(len(d.selected()), 22)
            d.mark(False)
            from PySide6.QtCore import Qt

            d.table.item(0, 5).setCheckState(Qt.Checked)
            return 1

        with patch.object(FeatureDialog, "exec", select), patch.object(
            ui.proc, "start"
        ), patch("gui.optimizer.QMessageBox.warning") as warn:
            ui.choose_local()
            ui.launch()
            warn.assert_not_called()
        self.assertEqual(
            json.loads((ui.folder / "job.json").read_text())["settings"]["variables"],
            ["F01_y_mm"],
        )
        ui.deleteLater()
        app.processEvents()

    def test_rotated(self):
        m = (labels(self.p) > 0).T
        p = dict(
            self.p, tiles_px=tiles(m), crop_px=[0, 0, 426, 534], feed_px=[[213, 5]]
        )
        fs = detect(p)
        self.assertEqual(fs[0]["anchor"], "bottom")
        q, _ = edit(p, {"F01_y_mm": sizes(fs)["F01_y_mm"] * 0.9})
        self.assertGreater(q["feed_px"][0][1], 5)

    def test_two_notches(self):
        q, _ = edit(self.p, {k: self.d[k] * 1.2 for k in ("N01_y_mm", "N02_y_mm")})
        a = labels(q) > 0
        self.assertTrue(a[206:220, 90:110].all())
        self.assertFalse(a[200:206, 90:110].any())
        self.assertFalse(a[220:226, 90:110].any())
