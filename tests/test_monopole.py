import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from PySide6.QtWidgets import QMessageBox

from antennas.catalog import REGISTRY
from antennas.monopole.model import TEMPLATES, calculate
from antennas.patch.patch_registry import PatchRegistry
from cst_engine.vba_engine import VBAEngine
from designs.design_manager import DesignManager
from farfield.engine import Plan as MonitorPlan
from gui.monopole_dialog import MonopoleDialog
from reports.report import design_rows, generate
from simulation.setup import Run, plan
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class ModelTests(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(
            [s.key for s in REGISTRY.search(family="Monopole")], list(TEMPLATES)
        )
        self.assertEqual(REGISTRY.get("Quarter Wave Monopole").key, "monopole")
        self.assertEqual(
            len({REGISTRY.generate(k)[0]["radius_mm"] for k in TEMPLATES}), 3
        )
        with self.assertRaises(ValueError):
            PatchRegistry.create("monopole")

    def test_default(self):
        d = calculate("monopole", {})
        self.assertEqual(d["rod_length_mm"], 30.591067)
        self.assertEqual(d["tip_height_mm"], 31.591067)

    def test_scaling(self):
        for f in (0.9, 2.45, 3.8):
            d = calculate(
                "wire_monopole", dict(frequency_ghz=f, length_factor=0.95, gap_mm=0.25)
            )
            self.assertAlmostEqual(d["rod_length_mm"], 299.792458 * 0.95 / (4 * f), 5)
            self.assertAlmostEqual(d["tip_height_mm"] - d["rod_length_mm"], 0.25)

    def test_manual(self):
        for f in (1, 4):
            d = calculate(
                "monopole",
                dict(
                    frequency_ghz=f, geometry_mode="manual", rod_length_mm=32, gap_mm=2
                ),
            )
            self.assertEqual(d["tip_height_mm"], 34)
            self.assertNotIn("length_factor", d)

    def test_invalid(self):
        for params in [
            dict(radius_mm=True),
            dict(gap_mm=0),
            dict(radius_mm=float("nan")),
            dict(frequency_ghz=float("inf")),
            dict(ground_shape="triangle"),
            dict(ground_width_mm=0.5),
            dict(ground_shape="circular", ground_radius_mm=0.4),
            dict(ground_thickness_mm=-0.1),
            dict(material="custom"),
            dict(axis="Y"),
            dict(geometry_mode="manual"),
            dict(geometry_mode="manual", rod_length_mm=0.2),
        ]:
            with self.subTest(params=params), self.assertRaises(ValueError):
                REGISTRY.generate("monopole", params)

    def test_rectangular(self):
        d, code = REGISTRY.generate(
            "monopole", dict(ground_length_mm=80, ground_width_mm=50)
        )
        self.assertNotIn("ground_radius_mm", d)
        self.assertIn('.Xrange "-40.0000000", "40.0000000"', code)
        self.assertIn('.Yrange "-25.0000000", "25.0000000"', code)
        self.assertEqual(code.count("With Brick"), 1)

    def test_circle(self):
        d, code = REGISTRY.generate(
            "monopole", dict(ground_shape="circular", ground_radius_mm=25)
        )
        self.assertNotIn("ground_length_mm", d)
        self.assertNotIn("With Brick", code)
        self.assertIn('.OuterRadius "25.000000"', code)
        self.assertEqual(code.count("With Cylinder"), 2)

    def test_contacts(self):
        for key in TEMPLATES:
            for shape in ("rectangular", "circular"):
                d, vba = REGISTRY.generate(
                    key,
                    dict(
                        ground_shape=shape, gap_mm=0.123456, ground_thickness_mm=0.035
                    ),
                )
                self.assertIn('.Zrange "-0.035000", "0.000000"', vba)
                self.assertIn('.Zrange "0.123456",', vba)
                self.assertNotIn("DiscretePort", vba)
                p = plan(key, d, 2, 3, 75)
                self.assertEqual(p.p1, (0, 0, 0))
                self.assertEqual(p.p2, (0, 0, 0.123456))
                block = p.blocks()[3][1]
                self.assertIn('.Impedance "75"', block)
                self.assertIn(
                    '.SetP2 "False", "0.0000000", "0.0000000", "0.1234560"', block
                )

    def test_copper_dispatch(self):
        api = Mock()
        VBAEngine(api).create_antenna("cylindrical_monopole", dict(material="Copper"))
        code = api.execute_vba.call_args.args[1]
        self.assertEqual(code.count("With Material"), 1)
        self.assertEqual(code.count('.Material "UAD_Monopole_Copper"'), 2)

    def test_setup_file(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "mono.cst"
            d, code = REGISTRY.generate("monopole")
            sim = MonitorPlan(plan("monopole", d, 2, 3, mesh=True), "2.3,2.45,2.6")
            Run(Mock()).prepare(
                file, code, sim, DesignManager.create_design("monopole", {})
            )
            setup = json.loads(file.with_suffix(".setup.json").read_text())
            self.assertEqual(setup["history"][0][0], "Monopole geometry")
            self.assertEqual(setup["simulation"]["p2"], [0, 0, 1])
            commands = "\n".join(v for _, v in setup["history"])
            self.assertEqual(commands.count("With Monitor"), 3)
            self.assertEqual(commands.count("With DiscretePort"), 1)

    def test_round_trip(self):
        with TemporaryDirectory() as tmp:
            for k in TEMPLATES:
                for shape in ["rectangular", "circular"]:
                    d = DesignManager.create_design(
                        k,
                        dict(
                            ground_shape=shape,
                            geometry_mode="manual",
                            rod_length_mm=24,
                            material="Copper",
                        ),
                    )
                    file = DesignManager.save_unique(tmp, d)
                    self.assertNotIn("patch", file.name)
                    recovered = DesignManager.load_design(file)
                    self.assertEqual(
                        recovered["calculated_dimensions"], d["calculated_dimensions"]
                    )
                    self.assertEqual(recovered["material_name"], "Copper")
                    self.assertIn(("Dạng mặt đất", shape, ""), design_rows(recovered))

    def test_report(self):
        with TemporaryDirectory() as tmp:
            file = DesignManager.save_unique(
                tmp, DesignManager.create_design("monopole", {})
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
        lib.family.setCurrentText("Monopole")
        self.assertEqual(lib.items.count(), 3)
        self.assertIn("Monopole_Rod", lib.code.toPlainText())
        lib.family.setCurrentText("Dipole")
        self.assertIn("Dipole_Negative", lib.code.toPlainText())
        lib.family.setCurrentText("Patch")
        self.assertTrue(lib.preview.solids)

    def test_fields(self):
        ui = MonopoleDialog(self.w)
        self.assertFalse(ui.generate_btn.isEnabled())
        ui.boxes["geometry_mode"].setCurrentText("manual")
        ui.boxes["rod_length_mm"].setValue(24)
        ui.boxes["ground_shape"].setCurrentText("circular")
        self.assertEqual(ui.refresh()["calculated_dimensions"]["tip_height_mm"], 25)
        self.assertFalse(ui.boxes["ground_length_mm"].isEnabled())
        self.assertTrue(ui.boxes["ground_radius_mm"].isEnabled())
        ui.boxes["ground_radius_mm"].setValue(0.1)
        self.assertIsNone(ui.refresh())
        self.assertFalse(ui.save_btn.isEnabled())

    def test_load_simulation(self):
        ui = MonopoleDialog(self.w, "wire_monopole")
        with patch.object(QMessageBox, "information"):
            ui.save()
        path = next(ui.folder.glob("*.json"))
        record = DesignManager.load_design(path)
        ui.load(record["antenna_type"], record["parameters"], record["name"])
        sim = Setup(self.w)
        sim.load_file(path)
        self.assertIn("Monopole Z", sim.status.text())
        self.assertIn("With DiscretePort", sim.code.toPlainText())
        self.assertFalse(sim.prepare_button.isEnabled())

    def test_confirm(self):
        self.w.controller.project = Mock()
        self.w.connection.connected = True
        ui = MonopoleDialog(self.w)
        with patch.object(QMessageBox, "question", return_value=QMessageBox.No):
            ui.submit()
        self.assertEqual(self.w.vba_engine.history_count, 0)
        with (
            patch.object(QMessageBox, "question", return_value=QMessageBox.Yes),
            patch.object(QMessageBox, "information"),
        ):
            ui.submit()
        self.assertEqual(self.w.vba_engine.history_count, 1)
        self.assertEqual(len(list(ui.folder.glob("*.json"))), 1)
