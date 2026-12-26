import json
import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from PySide6.QtWidgets import QMessageBox

from antennas.catalog import REGISTRY
from antennas.dipole.model import TEMPLATES, calculate, spans
from antennas.patch.patch_registry import PatchRegistry
from cst_engine.vba_engine import VBAEngine
from designs.design_manager import DesignManager
from farfield.engine import Plan as MonitorPlan
from gui.dipole_dialog import DipoleDialog
from reports.report import design_rows, generate
from simulation.setup import Run, plan
from simulation.workflow import Setup
from tests.qt_support import application, create_test_window, dispose_window


class DipoleModelTests(unittest.TestCase):
    def test_templates(self):
        self.assertEqual(
            [s.key for s in REGISTRY.search(family="Dipole")], list(TEMPLATES)
        )
        self.assertEqual(REGISTRY.get("Half Wave Dipole").key, "dipole")
        self.assertEqual(
            len({REGISTRY.generate(k)[0]["radius_mm"] for k in TEMPLATES}), 3
        )

    def test_half_wave(self):
        d = calculate("dipole", dict(length_factor=1))
        self.assertAlmostEqual(d["total_length_mm"], 299.792458 / 2.45 / 2, 5)
        self.assertAlmostEqual(
            d["arm_length_mm"] * 2 + d["gap_mm"], d["total_length_mm"]
        )

    def test_manual(self):
        for f in (1, 3.8):
            d = calculate(
                "wire_dipole",
                dict(
                    frequency_ghz=f, geometry_mode="manual", arm_length_mm=20, gap_mm=2
                ),
            )
            self.assertEqual(spans(d), ((-21, -1), (1, 21)))
            self.assertNotIn("length_factor", d)

    def test_invalid(self):
        for key, val in [
            ("geometry_mode", "manual"),
            ("gap_mm", 100),
            ("axis", "XY"),
            ("axis", ""),
            ("gap_mm", 0),
            ("radius_mm", -1),
            ("frequency_ghz", float("nan")),
            ("radius_mm", True),
            ("material", "bad"),
            ("frequency_ghz", 0),
            ("length_factor", float("inf")),
        ]:
            with self.subTest(key=key, val=val), self.assertRaises(ValueError):
                REGISTRY.generate("dipole", {key: val})

    def test_materials(self):
        self.assertIn('.Material "PEC"', REGISTRY.generate("dipole")[1])
        code = REGISTRY.generate("dipole", dict(material="Copper"))[1]
        self.assertEqual(code.count("With Material"), 1)
        self.assertEqual(code.count('.Material "UAD_Dipole_Copper"'), 2)

    def test_port_contact(self):
        for kind in TEMPLATES:
            for i, axis in enumerate("XYZ"):
                with self.subTest(kind=kind, axis=axis):
                    d, code = REGISTRY.generate(kind, dict(axis=axis, gap_mm=1.000001))
                    self.assertEqual(code.count("With Cylinder"), 2)
                    self.assertNotIn("DiscretePort", code)
                    ranges = re.findall(rf'\.{axis}range "([^"]+)", "([^"]+)"', code)
                    self.assertEqual(len(ranges), 2)
                    p = plan(kind, d, 2, 3, 75)
                    self.assertEqual(float(ranges[0][1]), p.p1[i])
                    self.assertEqual(float(ranges[1][0]), p.p2[i])
                    self.assertEqual(sum(abs(v) for v in p.p1), 0.5000005)
                    block = p.blocks()[3][1]
                    self.assertIn('.Impedance "75"', block)
                    for j, pt in enumerate((p.p1, p.p2), 1):
                        line = next(
                            s for s in block.splitlines() if ".SetP" + str(j) in s
                        )
                        self.assertEqual(
                            tuple(map(float, re.findall(r'"(-?[\d.]+)"', line))), pt
                        )

    def test_monitors(self):
        d, _ = REGISTRY.generate("dipole")
        p = MonitorPlan(plan("dipole", d, 2, 3, mesh=True), "2.3,2.45,2.6")
        code = "\n".join(block for _, block in p.blocks())
        self.assertEqual(code.count("With DiscretePort"), 1)
        self.assertEqual(code.count("With Monitor"), 3)
        self.assertTrue(code.endswith("Mesh.Update"))

    def test_patch_isolation(self):
        with self.assertRaises(ValueError):
            PatchRegistry.create("dipole")
        api = Mock()
        engine = VBAEngine(api)
        engine.create_antenna("wire_dipole", dict(axis="Y"))
        self.assertIn(".Yrange", api.execute_vba.call_args.args[1])

    def test_saved_inputs(self):
        with TemporaryDirectory() as tmp:
            for kind in TEMPLATES:
                design = DesignManager.create_design(
                    kind,
                    {
                        "axis": "X",
                        "material": "Copper",
                        "arm_length_mm": 12,
                        "geometry_mode": "manual",
                    },
                )
                file = DesignManager.save_unique(tmp, design)
                self.assertNotIn("patch", file.name)
                record = DesignManager.load_design(file)
                self.assertEqual(record["parameters"], design["parameters"])
                self.assertEqual(record["material_name"], "Copper")
                self.assertEqual(record["calculated_dimensions"]["total_length_mm"], 25)

    def test_run_history(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "sample.cst"
            api = Mock()
            d, code = REGISTRY.generate("dipole")
            Run(api).prepare(
                file,
                code,
                MonitorPlan(plan("dipole", d, 2, 3), ""),
                DesignManager.create_design("dipole", {}),
            )
            setup = json.loads(file.with_suffix(".setup.json").read_text())
            self.assertEqual(setup["simulation"]["p1"], [0, 0, -0.5])
            self.assertEqual(setup["status"], "submitted")
            self.assertEqual(setup["history"][0][0], "Dipole geometry")
            self.assertIn(("Trục anten", "Z", ""), design_rows(setup))

    def test_reports(self):
        with TemporaryDirectory() as tmp:
            file = DesignManager.save_unique(
                tmp, DesignManager.create_design("dipole", {})
            )
            folder = generate(tmp, design=file)
            self.assertEqual(
                {p.suffix for p in folder.iterdir()}, {".docx", ".xlsx", ".pdf"}
            )


class DipoleUITests(unittest.TestCase):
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
        lib.family.setCurrentText("Dipole")
        self.assertEqual(lib.items.count(), 3)
        self.assertIn("Dipole_Negative", lib.code.toPlainText())
        self.assertFalse(
            lib.preview.exaggerate_z.isEnabled()
            and not lib.preview.exaggerate_z.isHidden()
        )
        lib.family.setCurrentText("Patch")
        self.assertTrue(lib.preview.solids)

    def test_design(self):
        dialog = DipoleDialog(self.w)
        self.assertFalse(dialog.generate_btn.isEnabled())
        dialog.boxes["geometry_mode"].setCurrentText("manual")
        dialog.boxes["arm_length_mm"].setValue(12)
        dialog.boxes["axis"].setCurrentText("Y")
        self.assertEqual(
            dialog.refresh()["calculated_dimensions"]["total_length_mm"], 25
        )
        self.assertIn(".Yrange", dialog.code.toPlainText())
        dialog.boxes["radius_mm"].setValue(14)
        self.assertIsNone(dialog.refresh())
        self.assertFalse(dialog.save_btn.isEnabled())

    def test_setup(self):
        dialog = DipoleDialog(self.w, "cylindrical_dipole")
        with patch.object(QMessageBox, "information"):
            dialog.save()
        file = next(dialog.folder.glob("*.json"))
        record = DesignManager.load_design(file)
        dialog.load(record["antenna_type"], record["parameters"], record["name"])
        setup = Setup(self.w)
        setup.load_file(file)
        self.assertIn("With DiscretePort", setup.code.toPlainText())
        self.assertIn("P1", setup.status.text())
        self.assertFalse(setup.prepare_button.isEnabled())
        self.assertFalse(setup.offset.isEnabled())
