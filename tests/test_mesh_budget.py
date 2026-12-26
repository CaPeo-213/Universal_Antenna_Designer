import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from designs.automatic import Requirements, recommend
from simulation.mesh_budget import prepare_mesh, measure
from simulation.opt_worker import evaluate
from simulation.optimization import Settings, optimize
from tests.test_optimization import sweep


class MeshTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.ctrl = MagicMock()
        self.req = Requirements()
        self.seed = recommend(self.req)["candidates"][0]["design"]

    def test_default(self):
        prepare_mesh(self.ctrl, self.root, Settings())
        self.ctrl.execute_vba.assert_not_called()
        self.assertFalse((self.root / "mesh.json").exists())

    def test_validation(self):
        for kw in [
            dict(minutes=-1),
            dict(max_cells=-1),
            dict(max_cells=True),
            dict(cells_per_wave=5),
            dict(cells_per_wave=101),
        ]:
            with self.assertRaises(ValueError):
                Settings(**kw).validate()

    def test_manual(self):
        with patch("simulation.mesh_budget.measure", return_value=400000):
            prepare_mesh(self.ctrl, self.root, Settings(cells_per_wave=15))
        self.assertIn(
            '"StepsPerWaveNear", "15"', self.ctrl.execute_vba.call_args.args[1]
        )
        self.ctrl.save_project.assert_called_once()

    def test_reduce(self):
        with patch(
            "simulation.mesh_budget.measure", side_effect=[1350000, 700000, 459999]
        ):
            prepare_mesh(self.ctrl, self.root, Settings(max_cells=500000))
        m = json.loads((self.root / "mesh.json").read_text())
        self.assertTrue(m["accepted"])
        a = m["attempts"]
        self.assertEqual(a[0]["cells_per_wave"], 20)
        self.assertGreater(a[0]["cells_per_wave"], a[1]["cells_per_wave"])
        self.assertGreater(a[1]["cells_per_wave"], a[2]["cells_per_wave"])
        self.assertLessEqual(a[2]["mesh_cells"], 500000)

    def test_over_limit_blocks_solver(self):
        with patch(
            "simulation.mesh_budget.measure", return_value=2000000
        ), self.assertRaises(RuntimeError):
            evaluate(
                self.ctrl, self.root, self.seed, self.req, Settings(max_cells=300000)
            )
        self.ctrl.project.model3d.run_solver.assert_not_called()
        m = json.loads((self.root / "mesh.json").read_text())
        self.assertFalse(m["accepted"])
        self.assertEqual(m["attempts"][-1]["cells_per_wave"], 6)

    def test_missing_blocks_solver(self):
        with self.assertRaises(RuntimeError):
            evaluate(
                self.ctrl, self.root, self.seed, self.req, Settings(max_cells=500000)
            )
        self.ctrl.project.model3d.run_solver.assert_not_called()

    def test_readout(self):
        def execute(macro):
            self.assertIn("Mesh.Update", macro)
            self.assertIn("Mesh.GetNumberOfMeshCells", macro)
            (self.root / "cells_01.txt").write_text("5,21E+05")

        self.ctrl.project.schematic.execute_vba_code.side_effect = execute
        self.assertEqual(measure(self.ctrl.project, self.root, 1), 521000)
        with self.assertRaises(ValueError):
            measure(self.ctrl.project, self.root, 1)

    def test_invalid_count(self):
        for i, num in enumerate(["0", "NaN", "1.25", "X", "-4"]):

            def execute(_):
                (self.root / f"cells_{i:02d}.txt").write_text(num)

            self.ctrl.project.schematic.execute_vba_code.side_effect = execute
            with self.assertRaises(ValueError):
                measure(self.ctrl.project, self.root, i)

    def test_loop(self):
        options = Settings(max_cells=500000, minutes=5)
        with patch(
            "simulation.mesh_budget.measure", side_effect=[900000, 480000]
        ), patch(
            "simulation.opt_worker.read_project", return_value=(sweep(0.1), "S11")
        ), patch(
            "simulation.opt_worker.read_gain", return_value=6.1
        ):
            result = optimize(
                self.seed,
                self.req,
                options,
                self.root,
                lambda *args: evaluate(self.ctrl, *args, settings=options),
            )
        self.assertEqual(result["best"]["mesh_cells"], 480000)
        self.assertIn(
            "480000", (self.root / "history.csv").read_text(encoding="utf-8-sig")
        )
        self.ctrl.project.model3d.run_solver.assert_called_once()

    def test_time_budget(self):
        with patch(
            "simulation.optimization.time.monotonic", side_effect=[0, 0, 1, 62, 63, 63]
        ):
            r = optimize(
                self.seed,
                self.req,
                Settings(minutes=1),
                self.root,
                lambda *_: (sweep(0.5), 3),
            )
        self.assertEqual(r["state"], "time")
        self.assertEqual(r["count"], 1)
        self.assertEqual(r["best"]["elapsed_s"], 61)

    def test_ui(self):
        from tests.qt_support import application

        app = application()
        from gui.optimizer import Optimizer

        d = Optimizer(None, self.seed, self.req, self.root)
        d.inputs["max_cells"].setValue(500000)
        d.inputs["minutes"].setValue(20)
        box = d.inputs["cells_per_wave"]
        box.stepUp()
        self.assertEqual(box.value(), 6)
        box.setValue(14)
        with patch.object(d.proc, "start"):
            d.launch()
        s = json.loads((d.folder / "job.json").read_text(encoding="utf8"))["settings"]
        self.assertEqual(
            (s["max_cells"], s["cells_per_wave"], s["minutes"]), (500000, 14, 20)
        )
        d.close()
