import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

from antennas.catalog import REGISTRY
from cst_engine.cst_controller import CSTController
from cst_engine.pdf_generation import plan as pdf_plan
from designs.design_manager import DesignManager
from designs.automatic import recommend, Requirements
from materials.material_database import MaterialDatabase
from materials.metals import METALS
from research.reconstruction import macro
from simulation.optimization import Settings
from simulation.opt_worker import evaluate, make_plan
from tests.test_pdf_generation import DEMO
from tests.test_optimization import sweep
from tests.qt_support import application, create_test_window, dispose_window


class SharedTests(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.req = Requirements()
        self.seed = recommend(self.req)["candidates"][0]["design"]

    def window(self):
        self.app = application()
        w = create_test_window(
            dict(
                default_project_dir=str(self.root),
                cst_install_dir=str(self.root),
                python_api_paths=[],
            )
        )
        self.addCleanup(dispose_window, w)
        return w

    def test_solver_roundtrip(self):
        w = self.window()
        from gui.optimizer import Optimizer
        from simulation.workflow import Setup

        setup = Setup(w)
        setup.load_file(DesignManager.save_design(self.root / "test.json", self.seed))
        setup.gpu.setChecked(True)
        setup.gpu_count.setValue(2)
        setup.controls.cells_per_wave.setValue(14)
        setup.controls.max_cells.setValue(400000)
        setup.z.setValue(75)
        setup.freqs.setText("3.78")
        opt = Optimizer(w, self.seed, self.req, self.root)
        self.assertEqual(opt.freqs.text(), "3.78")
        self.assertEqual(opt.z.value(), 75)
        self.assertTrue(opt.gpu.isChecked())
        self.assertEqual(opt.gpu_count.value(), 2)
        self.assertEqual(opt.inputs["max_cells"].value(), 400000)
        self.assertEqual(opt.inputs["cells_per_wave"].value(), 14)
        opt.gpu.setChecked(False)
        self.assertFalse(Setup(w).gpu.isChecked())

    def test_optimizer_job(self):
        w = self.window()
        from gui.optimizer import Optimizer

        ui = Optimizer(w, self.seed, self.req, self.root)
        ui.materials.metal.setCurrentText("Aluminum")
        ui.materials.board.setCurrentText("Rogers RO4003C")
        ui.gpu.setChecked(True)
        with patch.object(ui.proc, "start"), patch(
            "gui.optimizer.QMessageBox.warning"
        ) as warning:
            ui.launch()
            warning.assert_not_called()
        data = json.loads((ui.folder / "job.json").read_text(encoding="utf8"))
        self.assertTrue(data["settings"]["gpu"])
        self.assertEqual(data["requirements"]["conductor"], "Aluminum")
        seed = DesignManager.load_design(ui.folder / "seed.json")
        self.assertEqual(seed["parameters"]["conductor"], "Aluminum")
        self.assertEqual(seed["parameters"]["epsilon_r"], 3.55)

    def test_setup_override(self):
        w = self.window()
        from simulation.workflow import Setup

        d = Setup(w)
        path = DesignManager.save_design(self.root / "test.json", self.seed)
        d.load_file(path)
        d.materials.metal.setCurrentText("Gold")
        self.assertIn("UAD_Patch_Gold", d.geometry)
        self.assertEqual(
            DesignManager.load_design(path)["parameters"]["conductor"], "Copper"
        )
        d.load_file(path)
        self.assertEqual(d.materials.metal.currentText(), "Copper")

    def test_persistence(self):
        w = self.window()
        from gui.patch_dialog import PatchDialog
        from gui.slot_dialog import SlotDialog
        from gui.fractal_dialog import FractalDialog
        from gui.auto_design import AutoDesignDialog

        a = PatchDialog(w)
        a.metal.setCurrentText("Silver")
        a.material.setCurrentText("Rogers RO4003C")
        self.assertEqual(FractalDialog(w).boxes["material"].currentText(), "Silver")
        b = SlotDialog(w)
        self.assertEqual(b.boxes["substrate"].currentText(), "Rogers RO4003C")
        b.boxes["material"].setCurrentText("Brass")
        c = AutoDesignDialog(w)
        self.assertEqual(c.report["requirements"]["conductor"], "Brass")
        self.assertEqual(c.report["requirements"]["epsilon_r"], 3.55)

    def test_pdf(self):
        params = DesignManager.load_design(DEMO)["parameters"]
        params["material"] = "Silver"
        for code in [macro(params), "\n".join(b for _, b in pdf_plan(params).steps)]:
            self.assertIn("UAD_PDF_Silver", code)
            self.assertNotIn('.Material "PEC"', code)

    def test_custom(self):
        file = self.root / "materials.json"
        file.write_bytes(MaterialDatabase.DEFAULT_PATH.read_bytes())
        with patch.object(MaterialDatabase, "DEFAULT_PATH", file):
            db = MaterialDatabase()
            name = 'My "custom" alloy'
            db.add_material(dict(name=name, type="conductor", conductivity_s_m=2456789))
            self.assertIn(name, METALS)
            for k in (
                "dipole",
                "hilbert",
                "slot_patch_1",
                "monopole",
                "yagi",
                "circular",
                "rectangular",
            ):
                key = "conductor" if k in ("circular", "rectangular") else "material"
                _, code = REGISTRY.generate(k, {key: name})
                self.assertIn("2456789", code)
                self.assertNotIn(name, code)
            db.delete_material(name)
            self.assertNotIn(name, METALS)

    def test_monitor(self):
        p = make_plan(
            "rectangular",
            self.seed["calculated_dimensions"],
            self.req,
            Settings(port_ohm=75, monitors="3.78,3.82"),
        )
        self.assertEqual(p.monitors_GHz, [3.78, 3.8, 3.82])
        self.assertEqual(p.impedance, 75)

    def test_gpu_settings(self):
        for kw in ({"gpu_count": 0}, {"gpu_count": 17}, {"gpu": "false"}):
            with self.assertRaises(ValueError):
                Settings(**kw).validate()

    def gpu_case(self, rc):
        env = Mock()
        env.connected = True
        env.install_dir = self.root
        (self.root / "CST Design Environment.exe").touch()
        c = CSTController(env)
        project = env.design_environment.new_mws.return_value
        project.save.side_effect = lambda path, **_: Path(path).touch()
        with patch("simulation.acceleration.subprocess.Popen") as spawn, patch(
            "simulation.opt_worker.read_project", return_value=(sweep(0.1), "S11")
        ), patch("simulation.opt_worker.read_gain", return_value=6.0) as gain:
            spawn.return_value.wait.return_value = rc
            if rc:
                with self.assertRaises(RuntimeError):
                    evaluate(c, self.root, self.seed, self.req, Settings(gpu=True))
                gain.assert_not_called()
                env.design_environment.open_project.assert_not_called()
            else:
                evaluate(
                    c, self.root, self.seed, self.req, Settings(gpu=True, gpu_count=2)
                )
                self.assertIn("-withgpu=2", spawn.call_args.args[0])
                env.design_environment.open_project.assert_called_once()
                self.assertIs(
                    gain.call_args.args[0],
                    env.design_environment.open_project.return_value,
                )
            project.model3d.run_solver.assert_not_called()
            spawn.return_value.wait.assert_called_once()

    def test_changed_conductivity(self):
        file = self.root / "metals.json"
        file.write_bytes(MaterialDatabase.DEFAULT_PATH.read_bytes())
        with patch.object(MaterialDatabase, "DEFAULT_PATH", file):
            db = MaterialDatabase()
            item = dict(name="My alloy", type="conductor", conductivity_s_m=12345678)
            db.add_material(item)
            d = DesignManager.create_design("dipole", dict(material="My alloy"))
            saved = DesignManager.save_design(self.root / "custom.json", d)
            db.update_material("My alloy", dict(item, conductivity_s_m=3456789))
            with self.assertRaises(ValueError):
                DesignManager.load_design(saved)

    def test_gpu_batch(self):
        self.gpu_case(0)

    def test_gpu_error(self):
        self.gpu_case(1)
