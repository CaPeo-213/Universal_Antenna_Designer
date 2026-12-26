import json
import math
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from antennas.catalog import REGISTRY
from cst_engine.cst_controller import CSTController
from designs.automatic import Requirements, recommend
from designs.design_manager import DesignManager
from materials.metals import METALS
from results.data import samples
from simulation.optimization import Settings, metrics, optimize, variant, AXES
from simulation.opt_worker import evaluate, read_gain


def sweep(m):
    return samples([3.75, 3.8, 3.85], [m, m / 2, m * 1j])


class OptimizationTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.req = Requirements(conductor="Aluminum")
        self.rows = recommend(self.req)["candidates"]
        self.seed = self.rows[0]["design"]

    def test_metal_history(self):
        for metal, sigma in METALS.items():
            for row in recommend(Requirements(conductor=metal))["candidates"]:
                d, vba = REGISTRY.generate(row["kind"], row["design"]["parameters"])
                if sigma:
                    self.assertIn(f'.Kappa "{sigma:.12g}"', vba)
                    self.assertNotIn('.Material "PEC"', vba)
                    self.assertIn("_" + metal + '"', vba)
                else:
                    self.assertIn('.Material "PEC"', vba)

    def test_unknown_conductor(self):
        with self.assertRaises(ValueError):
            recommend(Requirements(conductor='bad"'))

    def test_variants_roundtrip(self):
        for row in self.rows:
            k = row["kind"]
            for key in AXES[k]:
                d = row["design"]
                v = variant(
                    d,
                    {
                        a: d["calculated_dimensions"][a] * (0.98 if a == key else 1)
                        for a in AXES[k]
                    },
                    self.req,
                )
                path = DesignManager.save_design(self.root / (k + key + ".json"), v)
                dims, vba = REGISTRY.generate(
                    k, DesignManager.load_design(path)["parameters"]
                )
                self.assertLess(dims[key], d["calculated_dimensions"][key])
                self.assertIn("Aluminum", vba)

    def test_mechanical_limits(self):
        seed = next(r["design"] for r in self.rows if r["kind"] == "dipole")
        with self.assertRaises(ValueError):
            variant(seed, {"arm_length_mm": 22}, Requirements(max_z_mm=38))

    def test_metrics(self):
        r = metrics(sweep(0.1), 5, self.req, 2)
        self.assertTrue(r["passed"])
        self.assertAlmostEqual(r["vswr"], 1.1 / 0.9)
        self.assertAlmostEqual(r["s11_db"], -20)
        self.assertFalse(metrics(sweep(0.1), 4.8, self.req, 2)["passed"])
        self.assertFalse(metrics(sweep(0.1), 6, self.req, 1.2)["passed"])

    def test_edges(self):
        p = samples([3.7, 3.8, 3.9], [0.3, 0.1, 0.5])
        self.assertAlmostEqual(
            metrics(p, 5, self.req, 2)["s11_db"], 20 * math.log10(0.3)
        )

    def test_invalid(self):
        for pts, g in [
            (sweep(1), 5),
            (sweep(0.2), math.nan),
            (sweep(0.2)[1:], 5),
            (samples([3.79, 3.8, 3.81], [0.1] * 3), 5),
        ]:
            with self.assertRaises(ValueError):
                metrics(pts, g, self.req, 2)
        for settings in [Settings(runs=0), Settings(vswr=1), Settings(bound_pct=1)]:
            with self.assertRaises(ValueError):
                settings.validate()

    def test_feedback(self):
        base = self.seed["calculated_dimensions"]["patch_length_mm"]

        def fake(folder, d, r):
            diff = abs(d["calculated_dimensions"]["patch_length_mm"] / base - 0.97)
            return sweep(0.1 + 4 * diff), 6

        result = optimize(self.seed, self.req, Settings(), self.root, fake)
        self.assertEqual(result["state"], "target")
        self.assertEqual(result["count"], 2)
        best = DesignManager.load_design(self.root / "best_design.json")
        self.assertAlmostEqual(
            best["calculated_dimensions"]["patch_length_mm"], 0.97 * base, places=5
        )

    def test_limit(self):
        result = optimize(
            self.seed, self.req, Settings(runs=4), self.root, lambda *_: (sweep(0.4), 2)
        )
        self.assertEqual(result["state"], "budget")
        self.assertEqual(result["count"], 4)
        self.assertFalse(result["best"]["passed"])

    def test_stop(self):
        result = optimize(
            self.seed,
            self.req,
            Settings(),
            self.root,
            lambda *_: (sweep(0.5), 3),
            lambda r: (self.root / "STOP").touch(),
        )
        self.assertEqual(result["state"], "stopped")
        self.assertEqual(result["count"], 1)

    def test_preserve_best(self):
        def fake(folder, *args):
            if folder.name == "run_002":
                raise RuntimeError("no result")
            return sweep(0.5), 2

        with self.assertRaises(RuntimeError):
            optimize(self.seed, self.req, Settings(), self.root, fake)
        self.assertEqual(json.loads((self.root / "best.json").read_text())["run"], 1)

    def test_cst_adapter(self):
        conn = MagicMock()
        proj = conn.design_environment.new_mws.return_value

        def vba(code):
            self.assertIn("Farfields\\farfield (f=3.8) [1]", code)
            self.assertIn('.SetPlotMode "gain"', code)
            (self.root / "gain_dbi.txt").write_text("6,34")

        proj.schematic.execute_vba_code.side_effect = vba
        with patch(
            "simulation.opt_worker.read_project", return_value=(sweep(0.1), "S11")
        ):
            pts, gain = evaluate(CSTController(conn), self.root, self.seed, self.req)
        self.assertEqual(gain, 6.34)
        proj.model3d.run_solver.assert_called_once()
        proj.close.assert_called_once()
        self.assertTrue((self.root / "s11.csv").exists())
        self.assertIn("Aluminum", proj.model3d.add_to_history.call_args_list[0].args[1])

    def test_missing_gain(self):
        with self.assertRaises(RuntimeError):
            read_gain(MagicMock(), self.root, 3.8)

    def test_gui(self):
        from tests.qt_support import application

        app = application()
        from gui.optimizer import Optimizer
        from gui.patch_dialog import PatchDialog

        widget = Optimizer(None, self.seed, self.req, self.root)
        widget.append(dict(run=1, **metrics(sweep(0.1), 6, self.req, 2)))
        self.assertEqual(widget.table.item(0, 5).text(), "Đạt")
        widget.close()
        patch_ui = PatchDialog()
        patch_ui.apply_design(self.seed)
        self.assertEqual(patch_ui.get_parameters()["conductor"], "Aluminum")
        patch_ui.close()
