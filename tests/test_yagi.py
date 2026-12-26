import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from PySide6.QtWidgets import QMessageBox

from antennas.catalog import REGISTRY
from antennas.yagi.model import SIZES, calculate, rods
from cst_engine.vba_engine import VBAEngine
from designs.design_manager import DesignManager
from farfield.engine import Plan as MonitorPlan
from gui.yagi_dialog import YagiDialog
from reports.report import design_rows, generate
from simulation.setup import Run, plan
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class ModelTests(unittest.TestCase):
    def test_default(self):
        d, v = REGISTRY.generate("yagi")
        self.assertEqual(d["element_count"], 5)
        self.assertAlmostEqual(d["array_span_mm"], 91.773201, places=5)
        self.assertNotIn("With DiscretePort", v)

    def test_count(self):
        for n in range(1, 13):
            d, v = REGISTRY.generate("yagi", dict(directors=n))
            self.assertEqual(v.count("With Cylinder"), n + 3)
            self.assertEqual(len(set(x[0] for x in rods(d))), n + 3)

    def test_geometry(self):
        d, v = REGISTRY.generate("yagi")
        for _, x, lo, hi in rods(d):
            self.assertIn(f'.Xcenter "{x:.7f}"', v)
            self.assertIn(f'.Zrange "{lo:.7f}", "{hi:.7f}"', v)
        self.assertLess(list(rods(d))[0][1], 0)
        self.assertGreater(list(rods(d))[3][1], 0)

    def test_scale(self):
        for k in SIZES:
            self.assertAlmostEqual(
                calculate("yagi", {})[k],
                2 * calculate("yagi", dict(frequency_ghz=4.9))[k],
                places=5,
            )

    def test_port(self):
        d = calculate("yagi", dict(gap_mm=0.123457))
        p = plan("yagi", d, 2, 3)
        self.assertEqual(
            (p.p1, p.p2), ((0, 0, list(rods(d))[1][3]), (0, 0, list(rods(d))[2][2]))
        )

    def test_invalid(self):
        for p in [dict(directors=i) for i in (True, 0, 13, 1.5)] + [
            dict(material="air"),
            dict(radius_mm=11),
            dict(gap_mm=80),
            dict(frequency_ghz=float("nan")),
            dict(geometry_mode="manual"),
            dict(extra=0),
        ]:
            with self.assertRaises(ValueError):
                calculate("yagi", p)

    def test_manual(self):
        p = dict.fromkeys(SIZES, 20)
        p.update(geometry_mode="manual", directors=4, pitch_mm=10)
        d = calculate("yagi", p)
        self.assertEqual(d["array_span_mm"], 70)
        with self.assertRaises(ValueError):
            calculate("yagi", dict(p, pitch_mm=1))

    def test_demo(self):
        for n in (3, 5, 7):
            d = DesignManager.load_design(
                Path(__file__).resolve().parents[1] / f"assets/demo/demo_yagi_{n}.json"
            )
            self.assertEqual(d["calculated_dimensions"]["element_count"], n)
            self.assertIn(("Tổng số phần tử", n, ""), design_rows(d))

    def test_copper(self):
        api = Mock()
        VBAEngine(api).create_antenna("yagi", dict(material="Copper"))
        v = api.execute_vba.call_args.args[1]
        self.assertEqual(v.count('.Material "UAD_Yagi_Copper"'), 6)
        self.assertEqual(v.count("With Material"), 1)

    def test_setup_file(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "mono.cst"
            d, code = REGISTRY.generate("yagi")
            sim = MonitorPlan(plan("yagi", d, 2, 3, mesh=True), "2.3,2.45,2.6")
            Run(Mock()).prepare(
                file, code, sim, DesignManager.create_design("yagi", {})
            )
            setup = json.loads(file.with_suffix(".setup.json").read_text())
            self.assertEqual(setup["history"][0][0], "Yagi-Uda geometry")
            self.assertEqual(setup["simulation"]["p2"], [0, 0, 0.5])
            commands = "\n".join(v for _, v in setup["history"])
            self.assertEqual(commands.count("With Monitor"), 3)
            self.assertEqual(commands.count("With DiscretePort"), 1)

    def test_report(self):
        with TemporaryDirectory() as tmp:
            file = DesignManager.save_unique(
                tmp, DesignManager.create_design("yagi", {})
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
        lib.family.setCurrentText("Yagi-Uda")
        self.assertEqual(lib.items.count(), 1)
        self.assertIn("Yagi_Director_03", lib.code.toPlainText())
        self.assertEqual(len(lib.preview.ax3d.collections), 6)
        lib.family.setCurrentText("Patch")
        self.assertTrue(lib.preview.solids)

    def test_manual_restore(self):
        ui = YagiDialog(self.w)
        ui.boxes["geometry_mode"].setCurrentText("manual")
        ui.boxes["director_mm"].setValue(48)
        ui.boxes["directors"].setValue(1)
        record = ui.refresh()
        self.assertFalse(ui.boxes["pitch_mm"].isEnabled())
        path = DesignManager.save_unique(ui.folder, record)
        saved = DesignManager.load_design(path)
        ui.reset()
        ui.load("yagi", saved["parameters"], saved["name"])
        self.assertEqual(ui.boxes["director_mm"].value(), 48)
        self.assertFalse(ui.generate_btn.isEnabled())

    def test_invalid_ui(self):
        ui = YagiDialog(self.w)
        ui.boxes["gap_mm"].setValue(150)
        self.assertIsNone(ui.refresh())
        self.assertFalse(ui.save_btn.isEnabled())
        self.assertFalse(ui.code.toPlainText())

    def test_setup_ui(self):
        ui = YagiDialog(self.w)
        with patch.object(QMessageBox, "information"):
            ui.save()
        sim = Setup(self.w)
        sim.load_file(next(ui.folder.glob("*.json")))
        self.assertIn("Yagi-Uda Z", sim.status.text())
        self.assertIn("With DiscretePort", sim.code.toPlainText())
        self.assertFalse(sim.prepare_button.isEnabled())
