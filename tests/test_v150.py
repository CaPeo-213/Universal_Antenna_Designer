import csv, json, unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch, MagicMock
import numpy as np
from scipy import signal
from simulation import filters as rf, sweep
from simulation.optimization import Settings
from designs.automatic import Requirements
from designs.design_manager import DesignManager as DM
from results.data import samples
from tests.qt_support import application, create_test_window, dispose_window
from tests.test_stability import config
from gui.filters import FilterDialog
from gui.sweep import SweepDialog

ROOT = Path(__file__).resolve().parents[1] / "assets/demo/v150"


def verify(self, low, high, kind):
    for family in rf.FAMILIES:
        p = dict(kind=kind, low=low, high=high, n=5, z0=75, family=family, ripple=0.5)
        stages = rf.design(**p)
        f = rf.grid(**p)
        a, t, b = rf.response(f, stages, 75)
        ref = {"LP": high, "HP": low, "BP": np.array([low, high])}[kind]
        btype = {"BP": "bandpass", "HP": "highpass", "LP": "lowpass"}[kind]
        kwargs = dict(btype=btype, analog=True, output="zpk")
        zpk = (
            signal.butter(5, ref, **kwargs)
            if family == "Butterworth"
            else signal.cheby1(5, 0.5, ref, **kwargs)
        )
        expected = signal.freqs_zpk(*zpk, worN=f)[1]
        np.testing.assert_allclose(abs(t), abs(expected), atol=1e-9)
        np.testing.assert_allclose(abs(t) ** 2 + abs(a) ** 2, 1, atol=1e-9)
        np.testing.assert_allclose(abs(t) ** 2 + abs(b) ** 2, 1, atol=1e-9)
    q = ROOT / f"{low}-{high}" / kind
    setup = json.loads((q / "filter.json").read_text())
    self.assertEqual(setup["parameters"]["kind"], kind)
    d = np.loadtxt(q / "filter.s2p")
    self.assertEqual(d.shape[1], 9)
    np.testing.assert_allclose(d[:, 3:5], d[:, 5:7])
    for edge in np.atleast_1d(ref):
        row = d[np.searchsorted(d[:, 0], edge)]
        self.assertAlmostEqual(abs(complex(*row[3:5])), 2**-0.5, places=7)


class FilterTests(unittest.TestCase):
    def test_invalid(self):
        for kwargs in [
            dict(n=0),
            dict(n=2, family="Chebyshev I"),
            dict(low=788),
            dict(high=-1),
            dict(z0=0),
        ]:
            with self.assertRaises(ValueError):
                rf.design(**kwargs)

    def test_netlist(self):
        stages = rf.design()
        rows = list(rf.parts(stages))
        self.assertEqual(
            [(x[-2], x[-1]) for x in rows],
            [(1, 2), (2, 3), (3, 0), (3, 0), (3, 4), (4, 5)],
        )
        self.assertIn("Rload 5 0 50", (ROOT / "758-788/BP/filter.cir").read_text())

    def test_ui(self):
        app = application()
        d = FilterDialog()
        try:
            self.assertEqual(d.band.count(), 13)
            d.band.setCurrentIndex(12)
            self.assertEqual(d.p["high"], 5850)
            d.w["kind"].setCurrentIndex(1)
            self.assertFalse(d.w["low"].isEnabled())
            d.table.item(0, 1).setText("2,2")
            self.assertFalse(d.save.isEnabled())
            d.manual()
            self.assertEqual(d.stages[0][1], 2.2)
            with TemporaryDirectory() as t:
                with patch(
                    "gui.filters.QFileDialog.getExistingDirectory", return_value=t
                ):
                    d.export()
                path = Path(t) / "Filter_LP/filter.json"
                self.assertTrue(path.is_file(), d.status.text())
                d.band.setCurrentIndex(5)
                with patch(
                    "gui.filters.QFileDialog.getOpenFileName",
                    return_value=(str(path), ""),
                ):
                    d.restore()
                self.assertEqual(d.stages[0][1], 2.2)
                self.assertEqual(d.p["high"], 5850)
        finally:
            d.close()


for low, high in rf.BANDS:
    for kind in rf.KINDS:
        setattr(
            FilterTests,
            f"test_{kind}_{low}_{high}",
            lambda self, a=low, b=high, k=kind: verify(self, a, b, k),
        )


class SweepTests(unittest.TestCase):
    def setUp(self):
        t = TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.seed = DM.load_design(ROOT / "design.json")
        self.axes = {"patch_length_mm": [18, 19, 0.5]}
        self.req = Requirements()

    def execute(self, **kw):
        return sweep.execute(
            self.root, self.seed, self.req, Settings(), self.axes, **kw
        )

    def test_decimal(self):
        self.assertEqual(
            len(sweep.grid(self.seed, {"patch_length_mm": [17.1, 17.4, 0.1]})), 4
        )

    def test_invalid(self):
        for axes in [
            {},
            {"x": [1, 2, 1]},
            {"patch_length_mm": [1, 300, 1]},
            {"patch_length_mm": [1, 2, 0]},
        ]:
            with self.assertRaises(ValueError):
                sweep.grid(self.seed, axes)

    def test_offline(self):
        self.axes["patch_width_mm"] = [23, 25, 1]
        with patch("simulation.sweep.evaluate") as solve:
            info = self.execute()
            solve.assert_not_called()
        self.assertEqual(info["counts"]["planned"], 9)
        self.assertIsNone(info["best"])
        self.assertEqual(
            DM.load_design(self.root / "case_009/design.json")["calculated_dimensions"][
                "patch_width_mm"
            ],
            25,
        )

    def test_rank(self):
        def solver(folder, rec, *_):
            x = rec["calculated_dimensions"]["patch_length_mm"]
            if x == 18:
                raise RuntimeError("invalid CST result")
            return samples([3.75, 3.8, 3.85], [0.1, 0.08, 0.12]), 7, 70 + x, ""

        info = self.execute(solver=solver, objective="efficiency")
        self.assertEqual(info["best"]["run"], 3)
        self.assertEqual(info["counts"]["error"], 1)
        self.assertEqual(
            DM.load_design(self.root / "best_design.json")["calculated_dimensions"][
                "patch_length_mm"
            ],
            19,
        )
        with (self.root / "sweep.csv").open(encoding="utf-8-sig") as f:
            self.assertEqual(len(list(csv.DictReader(f))), 3)

    def test_missing(self):
        def solve(*args):
            return (
                samples([3.75, 3.8, 3.85], [0.1, 0.08, 0.12]),
                None,
                None,
                "missing monitor",
            )

        info = self.execute(solver=solve)
        self.assertIsNone(info["best"])
        r = json.loads((self.root / "case_001/result.json").read_text())
        self.assertIsNone(r["score"])
        self.assertIsNone(r["gain_dbi"])
        self.assertIsNotNone(sweep.rank(r, "s11"))

    def test_stop(self):
        info = self.execute(notify=lambda row: (self.root / "STOP").touch())
        self.assertEqual(info["state"], "stopped")
        self.assertEqual(info["processed"], 1)

    def test_worker(self):
        from dataclasses import asdict

        DM.save_design(self.root / "seed.json", self.seed)
        sweep.write_json(
            self.root / "job.json",
            dict(
                cst=True,
                requirements=asdict(self.req),
                settings=asdict(Settings()),
                axes=self.axes,
                objective="targets",
            ),
        )
        with patch("cst_engine.cst_connection.CSTConnection") as connection, patch(
            "simulation.opt_worker.read_project",
            return_value=(samples([3.75, 3.8, 3.85], [0.1, 0.08, 0.12]), "S11"),
        ):
            project = connection.return_value.design_environment.new_mws.return_value

            def vba(code):
                filename = code.split('Open "')[1].split('"')[0]
                Path(filename).write_text("6" if '.SetPlotMode "gain"' in code else "7")

            project.schematic.execute_vba_code.side_effect = vba
            info = sweep.main(self.root)
            self.assertEqual(info["counts"]["solved"], 3)
            self.assertAlmostEqual(info["best"]["efficiency_pct"], 100 * 10 ** (-0.1))
            self.assertEqual(project.close.call_count, 3)
            connection.return_value.disconnect.assert_called_once()

    def test_library(self):
        app = application()
        w = create_test_window(config(str(self.root)))
        try:
            l = w.show_library()
            l.search.setText("rectangular")
            with patch("gui.sweep.launch") as fn:
                l.sweep_button.click()
                fn.assert_called_once()
            l.search.setText("cross45")
            self.assertFalse(l.sweep_button.isEnabled())
            with patch("gui.filters.FilterDialog.exec") as entry:
                w.open_filters()
                entry.assert_called_once()
        finally:
            dispose_window(w)

    def test_ui(self):
        app = application()
        d = SweepDialog(None, self.seed, self.root)
        try:
            d.params["patch_width_mm"][0].setChecked(True)
            self.assertEqual(len(sweep.grid(self.seed, d.axes())), 9)
            d.start(False)
            self.assertTrue(d.proc.waitForFinished(30000))
            app.processEvents()
            self.assertEqual(len(d.rows), 9, d.status.text())
            self.assertTrue(all(r["state"] == "planned" for r in d.rows))
        finally:
            d.close()
