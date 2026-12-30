import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from PySide6.QtWidgets import QMessageBox

from antennas.catalog import REGISTRY
from antennas.slotted.model import TEMPLATES, calculate, cuts, solids
from cst_engine.vba_engine import VBAEngine
from designs.design_manager import DesignManager
from farfield.engine import Plan as MonitorPlan
from gui.slot_dialog import SlotDialog
from reports.report import design_rows, generate
from simulation.setup import Run, plan
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class ModelTests(unittest.TestCase):
    def test_registry(self):
        self.assertEqual(
            {s.key for s in REGISTRY.search(family="Fractal Patch")}, set(TEMPLATES)
        )

    def test_reference(self):
        for k, count, clearance in (
            ("slot_patch_1", 4, 2.5),
            ("slot_patch_2", 23, 1.5),
        ):
            d, v = REGISTRY.generate(k)
            self.assertEqual(len(list(cuts(d))), count)
            self.assertEqual(v.count("Solid.Subtract"), count)
            self.assertEqual(d["feed_clearance_mm"], clearance)
            self.assertEqual(d["feed_length_mm"], 48.5)
            self.assertEqual(solids(d)[-1].bounds[:4], (-62.5, -14, -1.5, 1.5))

    def test_connected(self):
        for k in TEMPLATES:
            for p in (
                {},
                {
                    "feed_width_mm": 2.5,
                    "slot_depth_mm": 27 if k.startswith("slot_patch") else 7,
                    "patch_length_mm": 86,
                    "tip_depth_mm": 0,
                },
            ):
                shapes = [s.bounds for s in solids(calculate(k, p))[2:]]
                feed = shapes.pop()
                linked = [feed]
                for a in linked:
                    for b in shapes[:]:
                        x = min(a[1], b[1]) - max(a[0], b[0])
                        y = min(a[3], b[3]) - max(a[2], b[2])
                        if min(x, y) >= 0 and max(x, y) > 0:
                            if a == feed:
                                self.assertEqual(a[1], b[0])
                            linked.append(b)
                            shapes.remove(b)
                self.assertFalse(shapes)

    def test_area(self):
        for k in TEMPLATES:
            d = calculate(k, {})
            area = sum(s.width * s.depth for s in solids(d)[2:-1])
            self.assertAlmostEqual(
                area, 84**2 - sum((b - a) * (e - c) for a, b, c, e in cuts(d))
            )

    def test_layers(self):
        d = calculate(
            "slot_patch_2", {"substrate_height_mm": 0.8, "copper_thickness_mm": 0.018}
        )
        ground, sub, *top = solids(d)
        self.assertEqual(ground.bounds[-1], sub.bounds[4])
        self.assertTrue(all(s.bounds[4] == sub.bounds[-1] for s in top))

    def test_port(self):
        for k in TEMPLATES:
            d = calculate(k, {"ground_length_mm": 125.123457})
            p = plan(k, d, 0.7, 1.1)
            self.assertEqual(p.x, solids(d)[-1].bounds[0])
            self.assertEqual(p.h, solids(d)[-1].bounds[4])
            self.assertIn('"-62.5617285"', p.port_lines())

    def test_invalid(self):
        for k, v in [
            ("feed_width_mm", 6),
            ("slot_depth_mm", 40),
            ("child_depth_mm", 21),
            ("child_width_mm", 19),
            ("tip_depth_mm", 14),
            ("tip_width_mm", 6),
            ("ground_length_mm", 84),
            ("material", "Bad"),
            ("tan_delta", float("nan")),
            ("epsilon_r", 0),
            ("unsupported", 3),
        ]:
            with self.assertRaises(ValueError):
                calculate("slot_patch_2", {k: v})

    def test_vba(self):
        api = Mock()
        VBAEngine(api).create_antenna("slot_patch_2", {"epsilon_r": 3.55})
        v = api.execute_vba.call_args.args[1]
        self.assertIn('.Epsilon "3.550000"', v)
        self.assertEqual(v.count('.Material "UAD_Slot_Copper"'), 3)
        self.assertTrue(v.endswith('Solid.Add "UAD_Slot:Patch", "UAD_Slot:Inset_Feed"'))
        self.assertNotIn("With DiscretePort", v)
        self.assertNotIn(
            "UAD_Slot_Copper", REGISTRY.generate("slot_patch_1", {"material": "PEC"})[1]
        )

    def test_demo(self):
        for k in TEMPLATES:
            file = (
                Path(__file__).resolve().parents[1] / "assets/demo" / f"demo_{k}.json"
            )
            record = DesignManager.load_design(file)
            self.assertEqual(record["antenna_type"], k)
            self.assertIn(("Vật liệu nền", "FR4", ""), design_rows(record))

    def test_setup_file(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "slot.cst"
            d, code = REGISTRY.generate("slot_patch_2")
            sim = MonitorPlan(plan("slot_patch_2", d, 0.7, 1.1, mesh=True), ".8,.9,1")
            Run(Mock()).prepare(
                file, code, sim, DesignManager.create_design("slot_patch_2", {})
            )
            setup = json.loads(file.with_suffix(".setup.json").read_text())
            self.assertEqual(setup["history"][0][0], "Patch geometry")
            self.assertEqual(setup["simulation"]["x"], -62.5)
            commands = "\n".join(v for _, v in setup["history"])
            self.assertEqual(commands.count("With Monitor"), 3)
            self.assertEqual(commands.count("With DiscretePort"), 1)

    def test_report(self):
        with TemporaryDirectory() as tmp:
            file = DesignManager.save_unique(
                tmp, DesignManager.create_design("slot_patch_2", {})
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
        lib.family.setCurrentText("Fractal Patch")
        self.assertEqual(lib.items.count(), 8)
        lib.items.setCurrentRow(1)
        self.assertEqual(lib.preview.solids[-1].name, "Inset_Feed")
        self.assertEqual(lib.code.toPlainText().count("Solid.Subtract"), 23)
        lib.family.setCurrentText("Patch")
        self.assertEqual(len(lib.preview.solids), 4)

    def test_ui(self):
        ui = SlotDialog(self.w)
        self.assertFalse(ui.boxes["tip_width_mm"].isEnabled())
        ui.template.setCurrentIndex(1)
        self.assertTrue(ui.boxes["tip_width_mm"].isEnabled())
        ui.boxes["feed_width_mm"].setValue(7)
        self.assertIsNone(ui.refresh())
        self.assertFalse(ui.save_btn.isEnabled())

    def test_material_restore(self):
        ui = SlotDialog(self.w, "slot_patch_2")
        ui.boxes["substrate"].setCurrentText("Custom")
        ui.boxes["epsilon_r"].setValue(3.2)
        record = ui.refresh()
        saved = DesignManager.load_design(DesignManager.save_unique(ui.folder, record))
        ui.template.setCurrentIndex(0)
        ui.load(saved["antenna_type"], saved["parameters"], saved["name"])
        self.assertEqual(ui.boxes["epsilon_r"].value(), 3.2)
        self.assertEqual(ui.template.currentIndex(), 1)

    def test_setup_ui(self):
        ui = SlotDialog(self.w)
        with patch.object(QMessageBox, "information"):
            ui.save()
        sim = Setup(self.w)
        sim.load_file(next(ui.folder.glob("*.json")))
        self.assertIn("cấp nguồn khoét lõm", sim.status.text())
        self.assertIn("With DiscretePort", sim.code.toPlainText())
