import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from copy import deepcopy
import numpy as np
from tests.test_vector83 import read
from research.vector_edit import Editor
from research.vector_geometry import model
from research.reconstruction import design, macro
from research.parametric import parameters, solve, sweep, measure
from designs.design_manager import DesignManager


def spec():
    return dict(
        base=Editor(read()).data,
        rules=[
            dict(type=t, at=[0, 1, 0], value=v, name=n)
            for t, v, n in [("width", 7.5, "W"), ("height", 13, "L")]
        ],
    )


class TestParameters(unittest.TestCase):
    def test_size(self):
        s = spec()
        data, expr, vals = solve(s)
        self.assertEqual(vals, {"W": 7.5, "L": 13})
        for r in s["rules"]:
            self.assertAlmostEqual(measure(data, r), r["value"])
        self.assertIn("*W", expr[0, 1, 0, 0])

    def test_shared(self):
        s = spec()
        s["rules"].append(dict(type="width", at=[0, 2, 0], name="W", value=7.5))
        p = parameters(read(), s)
        self.assertEqual(macro(p).count('StoreDoubleParameter "W"'), 1)
        self.assertAlmostEqual(measure(p["edited_mm"], s["rules"][-1]), 7.5)

    def test_length(self):
        s = spec()
        s["rules"] = [dict(type="length", at=[0, 0, 0], name="W1", value=27)]
        p = parameters(read(), s)
        self.assertAlmostEqual(measure(p["edited_mm"], s["rules"][0]), 27)
        self.assertIn("*W1", macro(p))

    def test_gap(self):
        s = spec()
        s["rules"] = [
            dict(type="gap_x", at=[0, 2, 0], ref=[0, 1, 0], name="Gap", value=4)
        ]
        p = parameters(read(), s)
        model(p)
        self.assertAlmostEqual(measure(p["edited_mm"], s["rules"][0]), 4)

    def test_conflict(self):
        s = spec()
        s["rules"].append(dict(type="width", name="W2", at=[0, 1, 0], value=7.6))
        with self.assertRaises(ValueError):
            solve(s)

    def test_bad_inputs(self):
        for change in [
            dict(value=float("nan")),
            dict(name='A"\nEnd Sub'),
            dict(at=[0, -1, 0]),
            dict(name="1W"),
        ]:
            s = spec()
            s["rules"][0].update(change)
            with self.assertRaises(ValueError):
                solve(s)

    def test_direction(self):
        for t in ["parallel", "normal"]:
            s = dict(
                base=[dict(layer="top", rings=[[[0, 0], [5, 1], [4, 5], [1, 4]]])],
                rules=[dict(type=t, ref=[0, 0, 0], at=[0, 0, 2])],
            )
            xy = np.array(solve(s)[0][0]["rings"][0])
            a, b = xy[1] - xy[0], xy[3] - xy[2]
            self.assertGreater(np.linalg.norm(b), 0)
            self.assertAlmostEqual(
                np.dot(a, b) if t == "normal" else np.linalg.det([a, b]), 0
            )

    def test_symmetry(self):
        s = spec()
        s["rules"] = [dict(type="mirror_y", ref=[0, 0, 0], at=[0, 0, 1])]
        xy = solve(s)[0][0]["rings"][0]
        self.assertAlmostEqual(xy[0][0], -xy[1][0])
        self.assertAlmostEqual(xy[0][1], xy[1][1])

    def test_sweep(self):
        rows = list(sweep(parameters(read(), spec()), "W", 7.5, 50, 5))
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0][2], "OK")
        self.assertNotEqual(rows[-1][2], "OK")

    def test_export(self):
        from research.reconstruction_export import write_bundle
        from cst_engine.pdf_generation import plan

        p = parameters(read(), spec())
        with TemporaryDirectory() as td:
            path = write_bundle(p, Path(td) / "demo")
            self.assertTrue((path / "parameters.json").exists())
            q = DesignManager.load_design(path / "design.json")["parameters"]
            self.assertEqual(q["parametric"], p["parametric"])
            self.assertEqual(macro(q), (path / "geometry.bas").read_text())
            self.assertIn('DoesParameterExist("W")', plan(q).steps[0][1])
            self.assertIn("*L", macro(q))
            q["parametric"]["rules"][0]["value"] = 8
            self.assertAlmostEqual(
                measure(
                    design(q)["parameters"]["edited_mm"], q["parametric"]["rules"][0]
                ),
                8,
            )


class TestNavigation(unittest.TestCase):
    def setUp(self):
        from tests.qt_support import application

        self.app = application()

    def zoom(self, canvas, ax, pt):
        from matplotlib.backend_bases import MouseEvent

        canvas.draw()
        start = ax.viewLim.get_points().copy()
        pixel = ax.transData.transform(pt)
        for _ in range(3):
            ev = MouseEvent("scroll_event", canvas, *pixel, button="up", step=1)
            self.assertIs(ev.inaxes, ax)
            canvas.callbacks.process("scroll_event", ev)
            canvas.draw()
        self.assertLess(ax.viewLim.width, (start[1, 0] - start[0, 0]) * 0.6)
        drift = np.linalg.norm(ax.transData.transform(pt) - pixel)
        self.assertLess(drift, 1.5)
        ev = MouseEvent("button_press_event", canvas, *pixel, button=2, dblclick=True)
        canvas.callbacks.process("button_press_event", ev)
        canvas.draw()
        np.testing.assert_allclose(ax.viewLim.get_points(), start, atol=1e-8)

    def test_2d_3d(self):
        from research.reconstruction_view import ReconstructionDialog
        from mpl_toolkits.mplot3d.proj3d import proj_transform

        w = ReconstructionDialog(None, read())
        w.show()
        self.app.processEvents()
        for i, canvas in enumerate(w.canvases):
            w.tabs.setCurrentIndex(i)
            self.app.processEvents()
            ax = canvas.figure.axes[0]
            pt = proj_transform(-12, 6, 1.6, ax.get_proj())[:2] if i else (-12, 6)
            self.zoom(canvas, ax, pt)
        w.close()
        w.deleteLater()

    def test_editor(self):
        from research.vector_edit_view import EditDialog

        w = EditDialog(None, read())
        w.show()
        self.app.processEvents()
        self.zoom(w.canvas, w.ax, (-12, 6))
        w.close()
        w.deleteLater()

    def test_dialog(self):
        from research.parametric_view import ParameterDialog

        w = ParameterDialog(None, read())
        w.show()
        self.app.processEvents()
        w.ring.setCurrentIndex(1)
        w.value.setValue(7.5)
        w.add()
        w.control.setValue(8)
        self.assertAlmostEqual(measure(w.data, w.spec["rules"][0]), 8)
        w.control.setValue(100)
        self.assertAlmostEqual(w.control.value(), 8)
        self.zoom(w.canvas, w.ax, (-12, 6))
        w.remove()
        self.assertNotIn("parametric", w.current)
        w.close()
        w.deleteLater()

    def test_zoom_then_edit(self):
        from research.vector_edit_view import EditDialog
        from matplotlib.backend_bases import MouseEvent

        w = EditDialog(None, read())
        w.show()
        self.app.processEvents()
        w.canvas.draw()
        ax = w.ax
        for name, pt in [
            ("scroll_event", w.xy[0]),
            ("button_press_event", w.xy[0]),
            ("motion_notify_event", (3, 13)),
            ("button_release_event", (3, 13)),
        ]:
            px = ax.transData.transform(pt)
            ev = MouseEvent(
                name,
                w.canvas,
                *px,
                button="up" if name == "scroll_event" else 1,
                step=2 if name == "scroll_event" else 0
            )
            w.canvas.callbacks.process(name, ev)
            w.canvas.draw()
            if name == "scroll_event":
                span = ax.viewLim.width
        self.assertAlmostEqual(ax.viewLim.width, span)
        np.testing.assert_allclose(w.xy[0], [3, 13])
        w.close()
        w.deleteLater()

    def test_pan(self):
        from research.reconstruction_view import ReconstructionDialog
        from matplotlib.backend_bases import MouseEvent

        w = ReconstructionDialog(None, read())
        w.show()
        for i, c in enumerate(w.canvases):
            w.tabs.setCurrentIndex(i)
            self.app.processEvents()
            c.draw()
            a = c.figure.axes[0]
            start = a.viewLim.get_points().copy()
            x, y = a.transData.transform((0, 0))
            for name, offset in [
                ("button_press_event", 0),
                ("motion_notify_event", 36),
                ("button_release_event", 36),
            ]:
                ev = MouseEvent(name, c, x + offset, y, button=2)
                c.callbacks.process(name, ev)
            c.draw()
            self.assertAlmostEqual(a.transData.transform((0, 0))[0] - x, 36, places=3)
            ev = MouseEvent("button_press_event", c, x, y, button=2, dblclick=True)
            c.callbacks.process("button_press_event", ev)
            np.testing.assert_allclose(a.viewLim.get_points(), start)
        w.close()
        w.deleteLater()
