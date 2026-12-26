import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
from PySide6.QtWidgets import QMessageBox
from antennas.slotted.model import PATTERNS, calculate, solids, cuts
from antennas.catalog import REGISTRY
from designs.design_manager import DesignManager
from gui.slot_dialog import SlotDialog
from simulation.setup import Run, plan
from simulation.acceleration import Batch, gpu_command
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class Patterns(unittest.TestCase):
    def test_count(self):
        self.assertEqual(len(PATTERNS), 6)
        for key in PATTERNS:
            self.assertEqual(REGISTRY.get(key).family, "Fractal Patch")

    def test_recursion(self):
        for key, expected in zip(
            PATTERNS,
            [
                (1, 9, 73),
                (5, 25, 125),
                (5, 25, 125),
                (2, 10, 42),
                (3, 15, 63),
                (3, 9, 21),
            ],
        ):
            for n, count in enumerate(expected, 1):
                d, code = REGISTRY.generate(key, {"iterations": n})
                self.assertEqual(code.count("Solid.Subtract"), count + 1)
                self.assertEqual(d["order"], n)
                self.assertEqual(code.count("Solid.Add"), 1)

    def test_connectivity(self):
        for k in PATTERNS:
            for n in range(1, 4):
                d = calculate(k, {"iterations": n})
                pieces = [s.bounds for s in solids(d)[2:]]
                reached = [pieces.pop()]
                for a in reached:
                    for b in pieces[:]:
                        x = min(a[1], b[1]) - max(a[0], b[0])
                        y = min(a[3], b[3]) - max(a[2], b[2])
                        if min(x, y) >= 0 and max(x, y) > 0:
                            reached.append(b)
                            pieces.remove(b)
                self.assertFalse(pieces, (k, n))

    def test_clearance(self):
        for k in PATTERNS:
            for params in (
                {"slot_depth_mm": 12},
                {"iterations": 0},
                {"iterations": True},
                {"iterations": 4},
                {"pattern_ratio": float("nan")},
                {"pattern_ratio": 0.99},
            ):
                with self.assertRaises(ValueError):
                    calculate(k, params)

    def test_port(self):
        for k in PATTERNS:
            d = calculate(k, {})
            p = plan(k, d, 0.6, 1.2)
            self.assertEqual((p.x, p.h), (-62.5, 1.6))
            self.assertEqual(solids(d)[-1].bounds[1], -36)
            self.assertTrue(all(box[0] > -36 for box in list(cuts(d))[1:]))

    def test_roundtrip(self):
        with TemporaryDirectory() as t:
            for k in PATTERNS:
                rec = DesignManager.create_design(
                    k, {"iterations": 3, "pattern_ratio": 0.63}
                )
                self.assertEqual(
                    DesignManager.load_design(DesignManager.save_unique(t, rec))[
                        "calculated_dimensions"
                    ],
                    rec["calculated_dimensions"],
                )


class GPU(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.exe = self.root / "CST Design Environment.exe"
        self.exe.touch()
        self.path = self.root / "my model & test.cst"
        self.path.touch()
        self.c = Mock()
        self.c.connection.install_dir = self.root
        self.r = Run(self.c)
        self.c.project_path = self.r.path = self.path
        self.r.state = "submitted"
        self.project = self.r.project = self.c.project

    def test_command(self):
        self.assertEqual(
            gpu_command(self.root, self.path, 2),
            [str(self.exe), "-m", "-r", "-withgpu=2", str(self.path)],
        )

    def test_count(self):
        for n in (True, 0, 1.2, 17, "1"):
            with self.assertRaises(ValueError):
                Batch(self.r, n)

    def test_missing(self):
        self.exe.unlink()
        with self.assertRaises(FileNotFoundError):
            Batch(self.r, 1)
        self.project.close.assert_not_called()

    @patch("simulation.acceleration.subprocess.Popen")
    def test_launch(self, spawn):
        job = Batch(self.r, 2)
        spawn.return_value.pid = 12
        self.assertEqual(job.launch(), 12)
        self.c.save_project.assert_called_once()
        self.project.close.assert_called_once()
        self.assertIsNone(self.c.project)
        self.assertFalse(spawn.call_args.kwargs["shell"])
        self.assertEqual(spawn.call_args.args[0][-1], str(self.path))
        self.assertEqual(json.loads(job.log.read_text())["status"], "requested")
        with self.assertRaises(RuntimeError):
            job.launch()
        spawn.assert_called_once()

    @patch("simulation.acceleration.subprocess.Popen")
    def test_switch(self, spawn):
        job = Batch(self.r, 1)
        self.c.project = Mock()
        with self.assertRaises(RuntimeError):
            job.launch()
        spawn.assert_not_called()

    @patch("simulation.acceleration.subprocess.Popen")
    def test_close_failure(self, spawn):
        self.project.close.return_value = False
        with self.assertRaises(RuntimeError):
            Batch(self.r, 1).launch()
        spawn.assert_not_called()
        self.assertIs(self.c.project, self.project)

    @patch("simulation.acceleration.subprocess.Popen")
    def test_save_failure(self, spawn):
        self.c.save_project.side_effect = OSError()
        with self.assertRaises(OSError):
            Batch(self.r, 1).launch()
        self.project.close.assert_not_called()
        spawn.assert_not_called()


class UI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.w = create_test_window(
            dict(
                default_project_dir=tmp.name,
                cst_install_dir=tmp.name,
                python_api_paths=[],
            )
        )
        self.addCleanup(dispose_window, self.w)

    def test_acceleration(self):
        ui = Setup(self.w)
        self.assertFalse(ui.gpu.isChecked())
        self.assertFalse(ui.gpu_count.isEnabled())
        ui.gpu.setChecked(True)
        ui.gpu_count.setValue(2)
        self.assertIn("-withgpu=2", ui.mode.text())
        self.assertIn("GPU", ui.start.text())
        ui.gpu.setChecked(False)
        self.assertNotIn("GPU", ui.start.text())

    def test_template_switch(self):
        ui = SlotDialog(self.w, "sierpinski_carpet")
        ui.boxes["iterations"].setValue(3)
        self.assertEqual(ui.refresh()["parameters"]["iterations"], 3)
        ui.template.setCurrentIndex(0)
        self.assertNotIn("iterations", ui.refresh()["parameters"])
        ui.template.setCurrentIndex(3)
        self.assertEqual(ui.refresh()["parameters"]["iterations"], 2)

    def test_choose_gpu(self):
        ui = Setup(self.w)
        ui.gpu.setChecked(True)
        with patch.object(ui, "launch_batch") as launch:
            ui.solve()
            launch.assert_not_called()
            ui.check.setChecked(True)
            ui.solve()
            launch.assert_called_once()

    def test_cancel_gpu(self):
        ui = Setup(self.w)
        ui.gpu.setChecked(True)
        ui.check.setChecked(True)
        with (
            patch("simulation.dialog.Batch") as batch,
            patch.object(QMessageBox, "question", return_value=QMessageBox.No),
        ):
            ui.solve()
            batch.return_value.launch.assert_not_called()
