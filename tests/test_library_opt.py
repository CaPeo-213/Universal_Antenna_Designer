"""All installed templates and the separate PDF geometry path, without a CST seat."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import MagicMock, patch
from types import SimpleNamespace

from antennas.catalog import REGISTRY
from designs.design_manager import DesignManager as DM
from designs.automatic import envelope
from gui.library_opt import targets
from simulation.optimization import AXES, Settings, optimize, variant
from simulation.opt_worker import make_plan, evaluate
from simulation.setup import model_history
from tests.test_pdf_generation import DEMO
from tests.qt_support import application, create_test_window, dispose_window
from research.reconstruction import design, solids
from research.pdf_port import xy
from cst_engine.cst_controller import CSTController


class LibraryOptTests(TestCase):
    def setUp(self):
        t = TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.pdf = DM.load_design(DEMO)["parameters"]
        self.pdf.update(full_ground=True, feed_px=[[100, 55]])

    def host(self):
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

    def seeds(self):
        for spec in REGISTRY.search():
            yield DM.create_design(spec.key, spec.defaults(), material_name="FR4")
        yield design(self.pdf)

    def test_all_installed(self):
        self.assertEqual(set(AXES), {s.key for s in REGISTRY.search()} | {"pdf_planar"})

    def test_each_dimension_drives_geometry(self):
        for seed in self.seeds():
            k = seed["antenna_type"]
            _, original = model_history(k, seed["parameters"])
            for key in AXES[k]:
                with self.subTest(k=k, key=key):
                    req = targets(seed)
                    val = seed["calculated_dimensions"][key]
                    rec = variant(seed, {key: val * 0.99}, req)
                    d, code = model_history(k, rec["parameters"])
                    self.assertNotEqual(code, original)
                    self.assertAlmostEqual(d[key], val * 0.99, places=5)
                    self.assertTrue(all(v > 0 for v in envelope(k, d)))
                    self.assertIn(
                        "Discrete port 1",
                        dict(make_plan(k, d, req, Settings()).blocks()),
                    )

    def test_end_to_end_all(self):
        for seed in self.seeds():
            k = seed["antenna_type"]
            with self.subTest(k=k):
                root = self.root / k
                root.mkdir()
                req = targets(seed)
                settings = Settings(runs=3)
                ctrl = CSTController(MagicMock())
                with patch("simulation.opt_worker.read_project") as read, patch(
                    "simulation.opt_worker.read_gain", return_value=6.0
                ):

                    def run(folder, d, r):
                        from results.data import samples

                        low, high = r.band
                        m = 0.35 if folder.name == "run_001" else 0.1
                        read.return_value = (
                            samples([low, r.frequency_ghz, high], [m, m / 2, m]),
                            "S11",
                        )
                        return evaluate(ctrl, folder, d, r, settings)

                    result = optimize(seed, req, settings, root, run)
                self.assertEqual(result["state"], "target")
                self.assertEqual(result["best"]["run"], 2)
                best = DM.load_design(root / "best_design.json")
                self.assertEqual(best["antenna_type"], k)
                self.assertNotEqual(
                    best["calculated_dimensions"], seed["calculated_dimensions"]
                )
                saved = json.loads(
                    (root / "run_002" / "antenna.setup.json").read_text(encoding="utf8")
                )
                self.assertIn("Discrete port 1", dict(saved["history"]))
                if k == "pdf_planar":
                    self.assertIn("UAD PDF - pattern 2", dict(saved["history"]))

    def test_freeze(self):
        d = DM.create_design("hilbert", {})
        opt = Settings(runs=2, variables=("width_mm",))
        optimize(d, targets(d), opt, self.root, lambda *_: (sweep_at(d), 3.0))
        new = DM.load_design(self.root / "run_002" / "design.json")[
            "calculated_dimensions"
        ]
        self.assertEqual(new["step_mm"], d["calculated_dimensions"]["step_mm"])
        self.assertLess(new["width_mm"], d["calculated_dimensions"]["width_mm"])

    def test_no_port(self):
        with self.assertRaises(ValueError):
            model_history("pdf_planar", DM.load_design(DEMO)["parameters"])

    def test_pdf_scaling(self):
        d = design(self.pdf)
        old = d["calculated_dimensions"]
        new = variant(d, {"pattern_x_mm": 1.08 * old["pattern_x_mm"]}, targets(d))
        dim = new["calculated_dimensions"]
        self.assertEqual(new["parameters"]["px_per_mm"], self.pdf["px_per_mm"])
        self.assertEqual(new["parameters"]["tiles_px"], self.pdf["tiles_px"])
        self.assertAlmostEqual(
            dim["pdf_port"][1][0], 1.08 * old["pdf_port"][1][0], places=7
        )
        self.assertAlmostEqual(dim["metal_area_mm2"], 1.08 * old["metal_area_mm2"])
        self.assertEqual(dim["pdf_port"][1][1:], old["pdf_port"][1][1:])
        self.assertAlmostEqual(
            list(solids(new["parameters"]))[0][2] * 2, dim["board_x_mm"]
        )

    def gap(self):
        return dict(
            self.pdf,
            crop_px=[0, 0, 20, 10],
            tiles_px=[[0, 1, 8, 9], [12, 1, 20, 9]],
            px_per_mm=2.0,
            full_ground=False,
            feed_px=[[6, 4], [14, 4]],
        )

    def test_gap(self):
        for layer in ["top", "bottom"]:
            p = dict(self.gap(), layer=layer)
            a, b = design(p)["calculated_dimensions"]["pdf_port"]
            self.assertEqual((a[0], b[0]), (-1.0, 1.0))
            self.assertEqual(a[1:], b[1:])
            self.assertEqual(a[2] > 0, layer == "top")
            p["feed_px"].reverse()
            self.assertEqual(design(p)["calculated_dimensions"]["pdf_port"], (b, a))

    def test_bad_feed(self):
        for points in (
            [[1, 2], [4, 2]],
            [[9, 1], [14, 4]],
            [[0, -1], [14, 4]],
            [[0, 2]],
        ):
            with self.assertRaises(ValueError):
                design(dict(self.gap(), feed_px=points))
        p = self.gap()
        p["tiles_px"].append([9, 1, 11, 8])
        with self.assertRaises(ValueError):
            design(p)

    def test_limits(self):
        for seed in self.seeds():
            req = targets(seed)
            from dataclasses import replace

            with self.assertRaises(ValueError):
                variant(seed, {}, replace(req, max_x_mm=0.0001))

    def test_pdf_gui(self):
        w = self.host()
        from gui.library_opt import FeedPicker
        from simulation.workflow import Setup

        d = FeedPicker(w, self.pdf)
        d.reset()
        self.assertFalse(d.ok.isEnabled())
        x, y = xy(self.pdf, 100.5, 55.5)
        d.click(SimpleNamespace(button=1, inaxes=d.ax, xdata=x, ydata=y))
        self.assertTrue(d.ok.isEnabled())
        setup = Setup(w)
        setup.load_file(DM.save_design(self.root / "pdf.json", d.record))
        self.assertIn("DiscretePort", setup.code.toPlainText())

    def test_optimizer_gui(self):
        w = self.host()
        from gui.optimizer import Optimizer

        for k in (
            "hilbert",
            "wire_monopole",
            "slot_patch_2",
            "sierpinski_carpet",
            "pdf_planar",
        ):
            seed = design(self.pdf) if k == "pdf_planar" else DM.create_design(k, {})
            ui = Optimizer(w, seed, targets(seed), self.root)
            ui.targets["gain_dbi"].setValue(7.3)
            ui.variables[AXES[k][-1]].setChecked(False)
            with patch.object(ui.proc, "start"), patch(
                "gui.optimizer.QMessageBox.warning"
            ) as warn:
                ui.launch()
                warn.assert_not_called()
            data = json.loads((ui.folder / "job.json").read_text(encoding="utf8"))
            self.assertNotIn(AXES[k][-1], data["settings"]["variables"])
            self.assertEqual(data["requirements"]["gain_dbi"], 7.3)

    def test_library_button(self):
        w = self.host()
        from gui.antenna_library import AntennaLibrary

        ui = AntennaLibrary(w)
        with patch("gui.library_opt.launch") as launch:
            ui.optimize_button.click()
            self.assertEqual(launch.call_args.args[1]["antenna_type"], ui.current.key)
        ui.close()


def sweep_at(seed):
    from results.data import samples

    r = targets(seed)
    lo, hi = r.band
    return samples([lo, r.frequency_ghz, hi], [0.4, 0.3, 0.4])
