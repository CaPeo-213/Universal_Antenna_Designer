import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from PySide6.QtWidgets import QMessageBox

from antennas.catalog import REGISTRY
from antennas.fractal.model import TEMPLATES, calculate, grid, strips
from cst_engine.vba_engine import VBAEngine
from designs.design_manager import DesignManager
from farfield.engine import Plan as MonitorPlan
from gui.fractal_dialog import FractalDialog
from reports.report import design_rows, generate
from simulation.setup import Run, plan
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class ModelTests(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(
            {s.key for s in REGISTRY.search(family="Fractal")}, set(TEMPLATES)
        )

    def test_orders(self):
        for k, base in (("hilbert", 4), ("minkowski", 8)):
            for n in range(TEMPLATES[k][1] + 1):
                pts = grid(k, n)
                self.assertEqual(len(set(pts)), base**n + 1)
                self.assertEqual(pts[0], (0, 0))
                self.assertEqual(pts[-1], ((2 if k == "hilbert" else 4) ** n, 0))
                for (x, y), (u, v) in zip(pts, pts[1:]):
                    self.assertEqual(abs(x - u) + abs(y - v), 1)

    def test_zero(self):
        for k in TEMPLATES:
            d, v = REGISTRY.generate(k, {"order": 0})
            self.assertEqual(v.count("With Brick"), 2)
            self.assertNotIn("Solid.Add", v)

    def test_path_length(self):
        for k in TEMPLATES:
            d = calculate(k, {})
            self.assertAlmostEqual(
                2 * d["arm_length_mm"] + d["gap_mm"],
                0.475 * d["wavelength_mm"],
                delta=0.00007,
            )

    def test_continuity(self):
        for k in TEMPLATES:
            for n in range(TEMPLATES[k][1] + 1):
                d = calculate(k, {"order": n})
                for arm in ["Left", "Right"]:
                    rows = [b for a, i, b in strips(d) if a == arm]
                    for i, b in enumerate(rows):
                        for j, c in enumerate(rows[:i]):
                            overlap = min(
                                min(b[t + 1], c[t + 1]) - max(b[t], c[t])
                                for t in (0, 2, 4)
                            )
                            if j == i - 1:
                                self.assertGreater(overlap, 0)
                            else:
                                self.assertLess(overlap, 0)

    def test_mirror(self):
        for k in TEMPLATES:
            rows = list(strips(calculate(k, {})))
            for (_, _, a), (_, _, b) in zip(rows, rows[len(rows) // 2 :]):
                self.assertEqual(a, (-b[1], -b[0], *b[2:]))

    def test_port(self):
        for k in TEMPLATES:
            d = calculate(k, {"gap_mm": 0.123457})
            p = plan(k, d, 2, 3)
            self.assertEqual(p.p1, (-0.0617285, 0, 0))
            self.assertEqual(p.p2, (0.0617285, 0, 0))
            self.assertEqual(max(b[1] for a, i, b in strips(d) if a == "Left"), p.p1[0])
            self.assertEqual(
                min(b[0] for a, i, b in strips(d) if a == "Right"), p.p2[0]
            )

    def test_invalid(self):
        for p in [{"order": v} for v in [True, -1, 1.5, 3]] + [
            {"geometry_mode": "manual"},
            {"width_mm": 0.5},
            {"gap_mm": 80},
            {"material": "unknown"},
            {"frequency_ghz": float("nan")},
            {"bad": 1},
            {"thickness_mm": 0},
        ]:
            with self.assertRaises(ValueError):
                calculate("minkowski", p)

    def test_manual(self):
        p = {"geometry_mode": "manual", "step_mm": 0.6}
        self.assertAlmostEqual(calculate("hilbert", p)["arm_length_mm"], 38.4)
        with self.assertRaises(ValueError):
            calculate("hilbert", dict(p, width_mm=0.6))

    def test_demo(self):
        files = list(
            (Path(__file__).resolve().parents[1] / "assets/demo").glob(
                "demo_hilbert_*.json"
            )
        )
        files += list(
            (Path(__file__).resolve().parents[1] / "assets/demo").glob(
                "demo_minkowski_*.json"
            )
        )
        self.assertEqual(len(files), 7)
        for f in files:
            d = DesignManager.load_design(f)
            self.assertIn(("Bậc fractal", int(f.stem[-1]), ""), design_rows(d))

    def test_vba(self):
        for k in TEMPLATES:
            d, v = REGISTRY.generate(k)
            self.assertEqual(v.count("With Brick"), 128)
            self.assertEqual(v.count("Solid.Add"), 126)
            self.assertNotIn("With DiscretePort", v)
            for a, i, b in strips(d):
                for axis, lo, hi in zip("XYZ", b[::2], b[1::2]):
                    self.assertIn(f'.{axis}range "{lo:.7f}", "{hi:.7f}"', v)

    def test_copper(self):
        api = Mock()
        VBAEngine(api).create_antenna("hilbert", {"material": "Copper"})
        v = api.execute_vba.call_args.args[1]
        self.assertEqual(v.count('.Material "UAD_Fractal_Copper"'), 128)
        self.assertEqual(v.count("With Material"), 1)

    def test_setup_file(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "mono.cst"
            d, code = REGISTRY.generate("hilbert")
            sim = MonitorPlan(plan("hilbert", d, 2, 3, mesh=True), "2.3,2.45,2.6")
            Run(Mock()).prepare(
                file, code, sim, DesignManager.create_design("hilbert", {})
            )
            setup = json.loads(file.with_suffix(".setup.json").read_text())
            self.assertEqual(setup["history"][0][0], "Fractal geometry")
            self.assertEqual(setup["simulation"]["p2"], [0.5, 0, 0])
            commands = "\n".join(v for _, v in setup["history"])
            self.assertEqual(commands.count("With Monitor"), 3)
            self.assertEqual(commands.count("With DiscretePort"), 1)

    def test_report(self):
        with TemporaryDirectory() as tmp:
            file = DesignManager.save_unique(
                tmp, DesignManager.create_design("hilbert", {})
            )
            folder = generate(tmp, design=file)
            self.assertEqual(
                {f.suffix for f in folder.iterdir()}, {".docx", ".pdf", ".xlsx"}
            )


class UiTests(unittest.TestCase):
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
        self.addCleanup(self.dispose)

    def dispose(self):
        dispose_window(self.w)

    def test_library(self):
        lib = self.w.show_library()
        lib.family.setCurrentText("Fractal")
        self.assertEqual(lib.items.count(), 2)
        self.assertIn("UAD_Fractal", lib.code.toPlainText())
        self.assertEqual(len(lib.preview.ax3d.collections), 2)
        lib.family.setCurrentText("Patch")
        self.assertTrue(lib.preview.solids)

    def test_template(self):
        ui = FractalDialog(self.w)
        self.assertEqual(ui.boxes["order"].maximum(), 2)
        ui.template.setCurrentIndex(1)
        self.assertEqual(ui.boxes["order"].value(), 3)
        self.assertEqual(ui.boxes["order"].maximum(), 3)
        self.assertFalse(ui.boxes["step_mm"].isEnabled())
        ui.boxes["order"].setValue(0)
        self.assertEqual(ui.refresh()["calculated_dimensions"]["segments_per_arm"], 1)

    def test_manual_restore(self):
        ui = FractalDialog(self.w, "hilbert")
        ui.boxes["geometry_mode"].setCurrentText("manual")
        ui.boxes["step_mm"].setValue(0.625)
        record = ui.refresh()
        path = DesignManager.save_unique(ui.folder, record)
        saved = DesignManager.load_design(path)
        ui.template.setCurrentIndex(0)
        ui.load("hilbert", saved["parameters"], saved["name"])
        self.assertEqual(ui.boxes["step_mm"].value(), 0.625)
        self.assertEqual(ui.boxes["order"].value(), 3)
        self.assertFalse(ui.generate_btn.isEnabled())

    def test_invalid_ui(self):
        ui = FractalDialog(self.w)
        ui.boxes["gap_mm"].setValue(150)
        self.assertIsNone(ui.refresh())
        self.assertFalse(ui.save_btn.isEnabled())
        self.assertFalse(ui.code.toPlainText())

    def test_setup_ui(self):
        ui = FractalDialog(self.w)
        with patch.object(QMessageBox, "information"):
            ui.save()
        sim = Setup(self.w)
        sim.load_file(next(ui.folder.glob("*.json")))
        self.assertIn("Fractal X", sim.status.text())
        self.assertIn("With DiscretePort", sim.code.toPlainText())
        self.assertFalse(sim.prepare_button.isEnabled())
