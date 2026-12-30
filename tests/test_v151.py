import json, unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from dataclasses import replace
import numpy as np
from simulation import filter_pro as pro, filters as rf
from tests.qt_support import application
from gui.filters import FilterDialog
from gui.filter_pro import ProDialog

ROOT = Path(__file__).resolve().parents[1] / "assets"
DEMO = ROOT / "filter151"


def check_old(self, folder):
    d = json.loads((folder / "filter.json").read_text())
    p, s = d["parameters"], d["stages"]
    for series in ("E12", "E96"):
        parts = pro.defaults(s, series)
        data = pro.analyze(p, s, parts)
        self.assertTrue(np.all(abs(data["a"]) ** 2 + abs(data["t"]) ** 2 <= 1 + 1e-10))
        np.testing.assert_allclose(data["t0"], rf.response(data["f"], s, p["z0"])[1])
        self.assertTrue(np.isfinite(data["b"]).all())


class ProTests(unittest.TestCase):
    def setUp(self):
        self.p = dict(
            kind="LP", low=2400, high=2485, z0=50, n=3, family="Butterworth", ripple=0.5
        )
        self.s = rf.design(**self.p)
        self.items = pro.select(self.s, pro.catalog())

    def test_series(self):
        for name, values in pro.SERIES.items():
            self.assertEqual(len(values), int(name[1:]))
            for v in values:
                self.assertAlmostEqual(pro.nearest(v / 1000, name), v / 1000)
        self.assertEqual(pro.nearest(0.099, "E6"), 0.1)
        self.assertEqual(pro.nearest(2.62, "E24"), 2.7)
        self.assertEqual(pro.nearest(9.9, "E12"), 10)

    def test_catalog(self):
        items = pro.catalog()
        self.assertEqual(len(items), 38)
        self.assertEqual([p.value for p in self.items], [3.3, 2.7, 3.3])
        self.assertTrue(all(x.model == "LC" for x in pro.select(self.s, items, 0)))

    def test_srf(self):
        for item in pro.catalog():
            z = item.impedance(2 * np.pi * item.srf_mhz * 1e6)
            self.assertLess(abs(z.imag) / abs(z), 1e-9)
            low = item.impedance(np.pi * item.srf_mhz * 1e6)
            high = item.impedance(4 * np.pi * item.srf_mhz * 1e6)
            self.assertLess(low.imag * high.imag, 0)
            self.assertEqual(low.imag > 0, item.kind == "L")

    def test_loss(self):
        for item in self.items:
            v, r, p, q = item.equivalent()
            self.assertGreater(r, 0)
            self.assertGreater(p, 0)
            np.testing.assert_allclose(
                replace(item, loss_mode="ESR", loss=r).equivalent(),
                replace(item, loss_mode="Q", loss=q).equivalent(),
            )

    def test_no_parasitics_limit(self):
        parts = [
            replace(x, loss_mode="Q", loss=1e10, srf_mhz=1e12)
            for x in pro.defaults(self.s)
        ]
        f = [100, 1000, 2400, 2485]
        np.testing.assert_allclose(
            pro.response(f, self.s, parts, 50), rf.response(f, self.s, 50), atol=1e-8
        )

    def test_invalid(self):
        for changes in [
            dict(value=0),
            dict(loss=-1),
            dict(srf_mhz=1),
            dict(loss_mode="unknown"),
            dict(ref_mhz=np.nan),
            dict(model="=x"),
        ]:
            with self.assertRaises(ValueError):
                replace(self.items[0], **changes).equivalent()
        with self.assertRaises(ValueError):
            pro.validate(self.s, self.items[:-1])

    def test_import(self):
        with TemporaryDirectory() as t:
            p = Path(t) / "x.csv"
            header = "kind,model,value,loss_mode,loss,ref_mhz,srf_mhz\n"
            row = "C,myC,1.2,ESR,0.1,1000,7500\n"
            p.write_text(header + row)
            self.assertEqual(pro.catalog(p)[0].model, "myC")
            p.write_text(header + row + row)
            with self.assertRaises(ValueError):
                pro.catalog(p)

    def test_stat(self):
        data = pro.analyze(self.p, self.s, self.items, 0, 5)
        for y in data["mc"]:
            np.testing.assert_allclose(y, rf.db(data["t"]))
        a = pro.analyze(self.p, self.s, self.items, 5, 20)["mc"]
        np.testing.assert_array_equal(
            a, pro.analyze(self.p, self.s, self.items, 5, 20)["mc"]
        )
        self.assertTrue(np.all(a[0] <= a[1]))

    def test_roundtrip(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "run"
            pro.save(p, self.p, self.s, self.items, 3, 20)
            args = pro.load(p / "filter_pro.json")
            self.assertEqual(args[2], self.items)
            self.assertEqual(args[3:], (3, 20))
            with self.assertRaises(FileExistsError):
                pro.save(p, *args)

    def test_netlists(self):
        for file in DEMO.glob("*/*/filter_pro.cir"):
            lines = file.read_text().splitlines()
            z0 = float(lines[2].split()[-1])
            out = next(x.split()[1] for x in lines if x.startswith("Rload"))
            branches = [x.split() for x in lines[3:] if x[0] in "RLC"]
            nodes = sorted({n for _, x, y, _ in branches for n in [x, y]} - {"0"})
            mat = np.eye(len(nodes))
            vec = dict(zip(nodes, mat))
            vec["0"] = np.zeros(len(nodes))
            for sample in np.loadtxt(file.with_suffix(".s2p"))[::30]:
                w = 2j * np.pi * sample[0] * 1e6
                Y = np.outer(vec["1"], vec["1"]).astype(complex) / z0
                for name, x, y, v in branches:
                    val = float(v)
                    g = {"R": 1 / val, "L": 1 / (w * val), "C": w * val}[name[0]]
                    Y += g * np.outer(vec[x] - vec[y], vec[x] - vec[y])
                voltage = np.linalg.solve(Y, 2 * vec["1"] / z0)
                np.testing.assert_allclose(
                    [voltage[nodes.index("1")] - 1, voltage[nodes.index(out)]],
                    [complex(*sample[1:3]), complex(*sample[3:5])],
                    atol=1e-8,
                )

    def test_ui(self):
        app = application()
        w = FilterDialog()
        d = ProDialog(w, self.p, self.s)
        try:
            with patch("gui.filter_pro.ProDialog.exec", return_value=0) as run:
                w.pro_button.click()
                run.assert_called_once()
            d.set_parts(self.items)
            self.assertTrue(d.save.isEnabled(), d.status.text())
            d.table.cellWidget(0, 5).setCurrentText("ESR")
            d.table.item(0, 7).setText("0,3")
            self.assertFalse(d.save.isEnabled())
            d.calculate()
            self.assertEqual(d.parts[0].loss, 0.3)
            with patch(
                "gui.filter_pro.QFileDialog.getOpenFileName",
                return_value=(str(DEMO / "3600-3800/BP/filter_pro.json"), ""),
            ):
                d.restore()
            self.assertEqual(d.table.rowCount(), 6)
            self.assertEqual(d.runs.value(), 100)
            self.assertTrue(d.save.isEnabled(), d.status.text())
            d.table.item(2, 9).setText("0")
            d.calculate()
            self.assertFalse(d.save.isEnabled())
        finally:
            d.close()
            w.close()


for a, b in rf.BANDS:
    for kind in rf.KINDS:
        path = ROOT / "demo/v150" / f"{a}-{b}" / kind
        setattr(
            ProTests, f"test_{kind}_{a}_{b}", lambda self, p=path: check_old(self, p)
        )
