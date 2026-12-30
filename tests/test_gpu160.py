import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
from contextlib import nullcontext
import numpy as np

from simulation import backend, filters, filter_pro, rlc, matching, microstrip, filter_tune
from simulation import microstrip_io as io
from antennas.arrays.model import build, direction
from cst_engine.cst_controller import CSTController
from core.config import DEMO_DIR
from core.model_contract import validate_history, validate_record
from tests.test_filter_tune153 import data


def kernels():
    p = dict(kind="BP", low=2400, high=2485, n=3, z0=50, family="Butterworth", ripple=0.5)
    stages = filters.design(**p)
    f = filters.grid(**p)
    parts = filter_pro.defaults(stages)
    branches = rlc.convert(stages, parts)
    ms = microstrip.build(dict(p, kind="LP"), microstrip.Spec(kind="Stepped Impedance LP"))
    arr = build(dict(nx=8))
    return [
        lambda: filters.response(f, stages, 50),
        lambda: filter_pro.response(f, stages, parts, 50),
        lambda: filter_pro.analyze(p, stages, parts, tol=5, runs=12)["mc"],
        lambda: rlc.response(p, branches),
        lambda: matching.transform(np.linspace(2, 3, 200), 25+10j, [("S", "L", 1.2)]),
        lambda: microstrip.transmission(ms),
        lambda: arr.db(direction(np.linspace(-90, 90, 361), 0)),
    ]


class BackendTests(unittest.TestCase):
    def setUp(self):
        backend.configure()
        self.addCleanup(backend.configure)

    def test_cpu_kernels(self):
        for run in kernels():
            result = run()
            for array in result if isinstance(result, tuple) else (result,):
                self.assertIsInstance(array, np.ndarray)
                self.assertTrue(np.isfinite(array).all())
            self.assertEqual(backend.last_status().backend, "CPU")
        self.assertEqual(backend.last_status().requested, "cpu")

    def test_auto_and_strict(self):
        run = kernels()[0]
        with patch.object(backend, "probe", return_value=(None, "test no GPU")):
            expected = run()
            backend.configure("auto")
            np.testing.assert_allclose(run(), expected)
            self.assertEqual(backend.last_status().backend, "CPU")
            self.assertEqual(backend.last_status().detail, "test no GPU")
            backend.configure("gpu")
            with self.assertRaisesRegex(RuntimeError, "CUDA"):
                run()
            self.assertEqual(backend.last_status().backend, "error")

    def test_dispatch_emulated(self):
        # Test data transfer/control flow without claiming physical CUDA execution.
        class Fake:
            cuda = Mock()
            ndarray = np.ndarray
            asnumpy = staticmethod(np.asarray)

            def __getattr__(self, name):
                return getattr(np, name)

        fake = Fake()
        fake.cuda.Device.return_value = nullcontext()
        for run in kernels():
            backend.configure()
            expected = run()
            backend.configure("gpu")
            with patch.object(backend, "probe", return_value=(fake, "emulated")):
                result = run()
                values = result if isinstance(result, tuple) else (result,)
                reference = expected if isinstance(expected, tuple) else (expected,)
                for a, b in zip(values, reference):
                    np.testing.assert_allclose(a, b)
                self.assertEqual(backend.last_status().backend, "CUDA")

    def test_monte_carlo_equivalence(self):
        p = dict(kind="BP", low=2400, high=2485, n=5, z0=50,
                 family="Butterworth", ripple=0.5)
        stages = filters.design(**p)
        f = filters.grid(**p)
        items = filter_pro.defaults(stages)
        rng = np.random.default_rng(151)
        curves = [filters.db(filter_pro.response(
            f, stages, items, 50, rng.uniform(.95, 1.05, len(items)))[1])
            for _ in range(300)]
        serial = np.percentile(curves, [5, 95], axis=0)
        batched = filter_pro.analyze(p, stages, items, 5, 300)["mc"]
        np.testing.assert_allclose(serial, batched, atol=1e-12, rtol=1e-12)

    def test_real_cuda(self):
        cp, detail = backend.probe(0, refresh=True)
        if cp is None:
            self.skipTest("No CUDA: " + detail)
        for run in kernels():
            backend.configure()
            expected = run()
            backend.configure("gpu")
            result = run()
            for a, b in zip(result if isinstance(result, tuple) else (result,),
                            expected if isinstance(expected, tuple) else (expected,)):
                np.testing.assert_allclose(a, b, rtol=1e-7, atol=1e-7)
            self.assertEqual(backend.last_status().backend, "CUDA")

    def test_policy(self):
        for mode, device in [("wrong",0), ("gpu",-1), ("cpu",True)]:
            with self.assertRaises(ValueError):
                backend.configure(mode, device)

    def test_history_and_data(self):
        for record in [[], {"x":float("nan")}, {"x":float("inf")}]:
            with self.assertRaises(ValueError):
                validate_record(record)
        for history in [[], [("x","")], ["bad"], [("hello", "x\0")]]:
            with self.assertRaises(ValueError):
                validate_history(history)


class CSTFilterGPU(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.d = io.load(DEMO_DIR / "microstrip152/Hairpin/microstrip.json")
        self.j = filter_tune.defaults(self.d)
        self.j["solver"] = dict(gpu=True, gpu_count=1)
        self.env = Mock()
        self.env.connected = True
        self.env.install_dir = self.root
        (self.root / "CST Design Environment.exe").touch()
        self.control = CSTController(self.env)
        self.project = self.env.design_environment.new_mws.return_value
        self.project.save.side_effect = lambda path, **_: Path(path).touch()

    def test_batch_success(self):
        with patch("simulation.acceleration.subprocess.Popen") as spawn:
            spawn.return_value.wait.return_value = 0
            reader = Mock(return_value=data())
            result = filter_tune.evaluate(self.control, self.root, self.d, self.j, reader)
            self.assertEqual(len(result), 2)
            self.assertIn("-withgpu=1", spawn.call_args.args[0])
            spawn.return_value.wait.assert_called_once()
            self.project.model3d.run_solver.assert_not_called()
            self.project.close.assert_called_once()
            reader.assert_called_once_with(self.root / "filter.cst")
            logs = [json.loads(line) for line in (self.root/"filter.gpu.jsonl").read_text().splitlines()]
            self.assertEqual(logs[0]["status"], "requested")
            self.assertEqual(logs[-1]["returncode"], 0)
            self.assertFalse(logs[-1]["gpu_verified"])

    def test_batch_failure(self):
        with patch("simulation.acceleration.subprocess.Popen") as spawn:
            spawn.return_value.wait.return_value = 4
            reader = Mock()
            with self.assertRaisesRegex(RuntimeError, "code 4"):
                filter_tune.evaluate(self.control, self.root, self.d, self.j, reader)
            reader.assert_not_called()
            self.project.model3d.run_solver.assert_not_called()

    def test_old_job(self):
        self.j.pop("solver")
        self.assertFalse(filter_tune.solver_settings(self.j).gpu)
        self.j["solver"] = {"gpu_count": 0}
        with self.assertRaises(ValueError):
            filter_tune.check(self.d, self.j)


class GPUUI(unittest.TestCase):
    def test_preferences(self):
        from tests.qt_support import application, create_test_window, dispose_window
        from gui.compute import ComputeDialog
        from gui.microstrip import MicrostripDialog
        from gui.filter_tune import TuneDialog
        from simulation.workflow import Setup

        app = application()
        with TemporaryDirectory() as t:
            cfg = dict(default_project_dir=t, cst_install_dir=t, python_api_paths=[])
            host = create_test_window(cfg)
            try:
                settings = ComputeDialog(host)
                settings.mode.setCurrentIndex(settings.mode.findData("auto"))
                settings.cst.setChecked(True)
                settings.count.setValue(2)
                settings.save()
                self.assertEqual(backend.policy().mode, "auto")
                self.assertTrue(Setup(host).gpu.isChecked())
                d = io.load(DEMO_DIR / "microstrip152/Hairpin/microstrip.json")
                with patch.object(backend, "probe", return_value=(None,"no CUDA")):
                    parent = MicrostripDialog(host, d["p"], None)
                    tune = TuneDialog(parent, parent.d)
                    self.assertTrue(tune.job()["solver"]["gpu"])
                    self.assertEqual(tune.job()["solver"]["gpu_count"], 2)
                    tune.close()
                    parent.close()
                settings.close()
            finally:
                backend.configure()
                dispose_window(host)
