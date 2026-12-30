import json, tempfile, unittest
from pathlib import Path
from unittest.mock import Mock, patch
from dataclasses import replace
import numpy as np
from simulation import filter_tune as ft, microstrip_io as io, microstrip as ms
from tests.qt_support import application
from core.config import DEMO_DIR


def data(r=-18, t=-1):
    f = np.linspace(2000, 3000, 1001)

    def curve(v):
        return f, 1j * np.full(len(f), 10 ** (v / 20))

    return curve(r), curve(t)


class Tune(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.d = io.load(DEMO_DIR / "microstrip152/Hairpin/microstrip.json")
        self.j = ft.defaults(self.d)

    def test_coupling(self):
        for k in ms.BP:
            s = ms.Spec(kind=k, gap=0.21, feed_gap=0.47)
            d = ms.build(self.d["p"], s)
            polys = sorted(d["islands"], key=lambda p: p.centroid.x)
            np.testing.assert_allclose(
                [a.distance(b) for a, b in zip(polys, polys[1:])],
                [0.47, 0.21, 0.21, 0.47],
                atol=1e-6,
            )

    def test_all_templates(self):
        for f in (DEMO_DIR / "microstrip152").glob("*/microstrip.json"):
            d = io.load(f)
            ft.check(d, ft.defaults(d))
            self.assertEqual(d["rects"], ms.build(d["p"], ft.seed(d), d["lc"])["rects"])

    def test_gates(self):
        self.assertTrue(ft.analyze(data(-15, -2), self.j)["passed"])
        pair = data()
        pair[0][1][485] = 0.1
        pair[1][1][400] = 10 ** (-4 / 20)
        result = ft.analyze(pair, self.j)
        self.assertAlmostEqual(result["loss"], 4)
        pair[0][1][450] = 1
        self.assertAlmostEqual(ft.analyze(pair, self.j)["loss"], 229)

    def test_stopbands(self):
        j = dict(
            self.j, weights=[1, 2, 3], stops=[[2100, 2200, -20], [2700, 2900, -15]]
        )
        self.assertAlmostEqual(
            ft.analyze(data(-13, -3), j)["loss"], 4 + 2 + 3 * (17**2 + 12**2)
        )

    def test_invalid_input(self):
        for changed in [
            dict(budget=0),
            dict(bounds={}),
            dict(bounds={"gap": [0.01, 0.3]}),
            dict(stops=[[2450, 2550, -10]]),
            dict(weights=[0, 1, 1]),
        ]:
            with self.assertRaises(ValueError):
                ft.check(self.d, dict(self.j, **changed))
        d = ms.build(self.d["p"], replace(self.d["s"], gap=0.07))
        with self.assertRaises(ValueError):
            ft.feasible(d)

    def test_bad_data(self):
        for x in [
            np.arange(20),
            np.array([2000, 2400, 3000]),
            np.array([2000, 2500, 2300, 3000]),
            np.array([1, 2, np.nan]),
        ]:
            with self.assertRaises(ValueError):
                ft.analyze((data()[0], (x, x)), self.j)

    def test_search(self):
        rows = []

        def solve(folder, d, j):
            s = d["s"]
            return data(
                -17 + 150 * abs(s.scale - 1.05), -1 + (-30) * abs(s.gap - 0.31688)
            )

        best = ft.search(self.d, self.j, self.root, solve, rows.append)
        self.assertTrue(best["passed"])
        self.assertGreater(len(rows), 2)
        self.assertLess(len(rows), 25)
        self.assertEqual(json.loads((self.root / "best.json").read_text()), best)
        self.assertEqual(
            io.load(self.root / best["folder"] / "microstrip.json")["s"].scale, 1.05
        )
        self.assertEqual(
            len((self.root / "history.csv").read_text().splitlines()), 1 + len(rows)
        )

    def test_stop(self):
        rows = []

        def solve(*a):
            (self.root / "STOP").touch()
            return data(-7, -10)

        ft.search(self.d, self.j, self.root, solve, rows.append)
        self.assertEqual(len(rows), 1)
        self.assertEqual(
            json.loads((self.root / "status.json").read_text())["reason"], "stopped"
        )

    def test_budget(self):
        rows = []
        ft.search(
            self.d,
            dict(self.j, budget=3),
            self.root,
            lambda *a: data(-9, -10),
            rows.append,
        )
        self.assertEqual(len(rows), 3)
        self.assertEqual(json.loads((self.root / "best.json").read_text())["index"], 1)

    def test_solver(self):
        ctrl = Mock(project=None)
        project = Mock()
        ctrl.new_project.side_effect = lambda p: setattr(ctrl, "project", project)
        j = dict(self.j, stops=[[2050, 2150, -10], [2750, 2900, -20]])
        reader = Mock(return_value=data())
        ft.evaluate(ctrl, self.root, self.d, j, reader)
        body = ctrl.execute_vba.call_args[0][1]
        self.assertNotIn("Sub Main", body)
        self.assertIn('Solver.FrequencyRange "1.9475", "3.045"', body)
        self.assertIn('.PortNumber "2"', body)
        project.model3d.run_solver.assert_called_once()
        ctrl.close_project.assert_called_once_with(save=False)
        reader.assert_called_once_with(self.root / "filter.cst")

    def test_failure(self):
        ctrl = Mock(project=None)
        p = Mock()
        ctrl.new_project.side_effect = lambda path: setattr(ctrl, "project", p)
        p.model3d.run_solver.return_value = False
        read = Mock()
        with self.assertRaises(RuntimeError):
            ft.evaluate(ctrl, self.root, self.d, self.j, read)
        read.assert_not_called()
        ctrl.close_project.assert_called_once()

    def test_reader(self):
        api = Mock()
        m = api.ProjectFile.return_value.get_3d.return_value
        pair = data()
        names = ["1D Results/S-Parameters/S1,1", "1D Results/S-Parameters/S2(1),1(1)"]
        m.get_tree_items.return_value = names

        def get(key):
            x, y = pair[names.index(key)]
            item = Mock()
            item.get_xdata.return_value = x / 1000
            item.get_ydata.return_value = y
            return item

        m.get_result_item.side_effect = get
        result = ft.read_pair(self.root / "filter.cst", api)
        self.assertAlmostEqual(ft.analyze(result, self.j)["s21"], -1)
        names.pop()
        with self.assertRaisesRegex(RuntimeError, "S2,1"):
            ft.read_pair(self.root / "filter.cst", api)

    def test_gui(self):
        app = application()
        from gui.microstrip import MicrostripDialog
        from gui.filter_tune import TuneDialog

        parent = MicrostripDialog(None, self.d["p"], None)
        dialog = TuneDialog(parent, parent.d)
        dialog.root = self.root
        dialog.current = dialog.job()
        dialog.set_busy(True)
        self.assertFalse(dialog.apply_btn.isEnabled())
        ft.search(
            self.d, dialog.current, self.root, lambda *args: data(), dialog.record
        )
        dialog.finish(0)
        self.assertTrue(dialog.apply_btn.isEnabled())
        dialog.apply_best()
        parent.load_design(dialog.chosen)
        self.assertAlmostEqual(parent.fields["feed_gap"].value(), 0.25)
        parent.close()
