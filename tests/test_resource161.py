"""Resource monitor and queue tests. No CST or physical CUDA required."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from simulation import resources as r, backend
from simulation.job_queue import Queue, batch_command
from simulation.telemetry import Ledger, measured
from tools.benchmark_compute import run


def sample(**kw):
    fields = dict(timestamp=100, cpu_pct=42, ram_total_gib=24, ram_available_gib=12,
                  ram_pct=50, cpu_temp_c=None,
                  gpus=(r.GPU(0, "RTX", 60, 1024, 6144, 60),),
                  processes=())
    fields.update(kw)
    return r.Snapshot(**fields)


class ResourceTests(unittest.TestCase):
    def test_csv(self):
        g, h = r.parse_nvidia_smi('0, NVIDIA RTX, 55, 2048, 6144, 70\n1, other, [N/A], [N/A], 8192, N/A\n')
        self.assertEqual(g.free_gib, 4)
        self.assertEqual(g.utilization, 55)
        self.assertIsNone(h.utilization)
        self.assertIsNone(h.free_gib)
        self.assertIsNone(h.temp_c)

    def test_invalid_csv(self):
        with self.assertRaises(ValueError):
            r.parse_nvidia_smi('invalid')
        g, = r.parse_nvidia_smi('0, A, 120, 500, 300, 900')
        self.assertIsNone(g.utilization)
        self.assertIsNone(g.temp_c)
        self.assertIsNone(g.free_gib)

    def test_no_nvidia(self):
        with patch.object(r, 'nvidia_smi_path', return_value=None):
            g, reason = r.query_gpus()
        self.assertEqual(g, ())
        self.assertIn('nvidia-smi', reason)

    def test_guard(self):
        self.assertFalse(r.guard(sample(), 1, now=101))
        self.assertTrue(r.guard(sample(), 2, now=101))
        self.assertTrue(r.guard(sample(), 1, min_vram=6, now=101))
        self.assertTrue(r.guard(sample(), 0, min_ram=20, now=101))
        self.assertTrue(r.guard(sample(), 0, now=109))
        self.assertTrue(r.guard(sample(ram_available_gib=None), 0, now=101))
        self.assertFalse(r.guard(sample(gpus=()), 0, now=101))
        self.assertTrue(r.guard(sample(gpus=()), 1, now=101))

    def test_warning(self):
        s = sample(cpu_temp_c=95, ram_available_gib=1,
                   gpus=(r.GPU(0, 'A', 10, 5500, 6144, 86),))
        self.assertEqual(len(r.warnings(s)), 4)

    def test_estimate(self):
        lo, hi = r.estimate(1000000)
        self.assertAlmostEqual(lo, .5+96000000/r.GIB)
        self.assertAlmostEqual(hi, .5+256000000/r.GIB)
        with self.assertRaises(ValueError):
            r.estimate(0)

    def test_mesh_json(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)/'mesh.json'
            p.write_text(json.dumps(dict(accepted=True, attempts=[dict(mesh_cells=123)])))
            self.assertEqual(r.read_mesh_cells(p), 123)
            p.write_text(json.dumps(dict(accepted=False, attempts=[dict(mesh_cells=123)])))
            with self.assertRaises(ValueError):
                r.read_mesh_cells(p)

    def test_processes(self):
        self.assertIn('CST', r.process_kind('CST Design Environment.exe', []))
        self.assertEqual(r.process_kind('python.exe', ['python','-m','simulation.filter_tune']), 'UAD worker')
        self.assertIsNone(r.process_kind('python.exe', ['python','script.py']))

    def test_real_cpu(self):
        s = r.collect()
        self.assertIsNotNone(s.cpu_pct, s.host_error)
        self.assertGreater(s.ram_total_gib, 0)
        json.dumps(s.to_dict(), allow_nan=False)


class LedgerTests(unittest.TestCase):
    def test_history(self):
        with TemporaryDirectory() as d:
            ledger = Ledger(d)
            key = ledger.begin('test','a.cst','batch',1)
            ledger.set_pid(key, 456)
            ledger.finish(key,'returned',.5,0)
            row, = Ledger(d).rows()
            self.assertEqual(row['status'],'returned')
            self.assertEqual(row['pid'],456)
            self.assertEqual(row['gpu_verified'],0)
            self.assertEqual(row['elapsed'],.5)

    def test_context(self):
        with TemporaryDirectory() as d:
            c = SimpleNamespace(resource_root=d, resource_source='worker')
            with measured(c,'api','a.cst'):
                pass
            with self.assertRaises(ValueError):
                with measured(c,'api','b.cst'):
                    raise ValueError('solver')
            a, b = Ledger(d).rows()
            self.assertEqual((a['status'],b['status']),('failed','returned'))
            self.assertEqual(a['source'],'worker')


class QueueTests(unittest.TestCase):
    def setUp(self):
        td = TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.root = Path(td.name)
        self.logdir = self.root/'jobs'
        self.exe = self.root/'CST Design Environment.exe'
        self.exe.touch()
        self.a, self.b = [self.root/f'{s}.cst' for s in ('a','b')]
        self.a.write_bytes(b'model')
        self.b.write_bytes(b'model')
        self.proc = Mock(pid=123456789)
        self.proc.poll.return_value = None
        self.spawn = Mock(return_value=self.proc)
        self.q = Queue(self.logdir, self.root, spawn=self.spawn)
        self.addCleanup(self.close)

    def close(self):
        if self.q.active:
            self.proc.poll.return_value = 0
            self.q.pause()
            self.q.tick()

    def test_commands(self):
        self.assertEqual(batch_command(self.root,self.a,0),[str(self.exe),'-m','-r',str(self.a)])
        self.assertEqual(batch_command(self.root,self.a,1)[3],'-withgpu=1')

    def test_gate_and_sequential(self):
        a = self.q.add(self.a,0)
        b = self.q.add(self.b,1)
        self.q.start()
        self.q.tick(lambda job:'hold')
        self.spawn.assert_not_called()
        self.q.tick()
        self.assertEqual(a.status,'running')
        self.q.tick()
        self.assertEqual(b.status,'queued')
        self.assertEqual(self.spawn.call_count,1)
        self.proc.poll.return_value=0
        self.q.tick()
        self.assertEqual(a.status,'returned')
        self.assertEqual(b.status,'queued')
        self.q.tick()
        self.q.tick()
        self.assertEqual(b.status,'returned')
        self.assertEqual(self.spawn.call_count,2)
        self.assertEqual(len(Ledger(self.logdir).rows()),2)

    def test_pause_on_failure(self):
        a = self.q.add(self.a,1)
        b = self.q.add(self.b,1)
        self.q.start()
        self.q.tick()
        self.proc.poll.return_value=3
        self.q.tick()
        self.assertEqual(a.status,'failed')
        self.assertFalse(self.q.enabled)
        self.assertEqual(b.status,'queued')

    def test_order_and_dedup(self):
        a,b=self.q.add(self.a,0),self.q.add(self.b,1)
        with self.assertRaises(ValueError):
            self.q.add(self.a,1)
        self.q.move_up(b.id)
        self.assertEqual(self.q.next(),b)
        self.q.cancel(b.id)
        self.assertEqual(self.q.next(),a)
        self.q.start()
        with self.assertRaises(RuntimeError):
            self.q.cancel(a.id)

    def test_hardlink(self):
        alias=self.root/'alias.cst'
        os.link(self.a, alias)
        with self.assertRaises(ValueError):
            self.q.add_pair(self.a,alias)
        self.q.add(self.a,1)
        with self.assertRaises(ValueError):
            self.q.add(alias,1)

    def test_changed_file(self):
        a=self.q.add(self.a,1)
        self.a.write_bytes(b'modified file')
        self.q.start()
        self.q.tick()
        self.assertEqual(a.status,'failed')
        self.spawn.assert_not_called()

    def test_crash_recovery(self):
        a=self.q.add(self.a,1)
        self.q.start()
        self.q.tick()
        q2=Queue(self.logdir,self.root,spawn=self.spawn)
        recovered=q2.jobs[0]
        self.assertEqual(recovered.status,'unresolved')
        self.assertFalse(q2.enabled)
        with self.assertRaises(RuntimeError):
            q2.start()
        with patch('psutil.pid_exists',return_value=True):
            with self.assertRaises(RuntimeError):
                q2.acknowledge(a.id)
        with patch('psutil.pid_exists',return_value=False):
            q2.acknowledge(a.id)
        self.assertEqual(recovered.status,'acknowledged')
        self.assertEqual(Ledger(self.logdir).rows()[0]['status'],'interrupted')
        self.assertIsNone(Ledger(self.logdir).rows()[0]['elapsed'])

    def test_pair(self):
        pair=self.q.add_pair(self.a,self.b)
        self.q.start()
        self.proc.poll.return_value=0
        for _ in range(5):
            self.q.tick()
        p, a, b, ratio = self.q.comparisons()[0]
        self.assertEqual(p,pair)
        self.assertAlmostEqual(ratio,a/b)
        self.assertTrue(all(j.status=='returned' for j in self.q.jobs))

    def test_pair_requires_identical_bytes(self):
        self.b.write_bytes(b'other')
        with self.assertRaises(ValueError):
            self.q.add_pair(self.a,self.b)
        self.assertFalse(self.q.jobs)

    def test_real_child_and_log(self):
        # Execute a harmless stub, not a CST solver, to verify Popen and logging.
        import subprocess, sys
        def stub(argv, **kwargs):
            return subprocess.Popen([sys.executable, '-c', 'print("solver stub")'], **kwargs)
        q=Queue(self.root/'stubjobs', self.root, spawn=stub)
        job=q.add(self.a,1)
        q.start()
        q.tick()
        child=q.process
        self.assertIsNotNone(child)
        try:
            child.wait(timeout=10)
            q.tick()
            self.assertEqual(job.status,'returned')
            self.assertIn('solver stub',(q.directory/(job.id+'.log')).read_text())
            self.assertEqual(Ledger(q.directory).rows()[0]['gpu_verified'],0)
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()
            if q.active:
                q.pause()
                q.tick()

    def test_spawn_error(self):
        a=self.q.add(self.a,1)
        self.spawn.side_effect=OSError('cannot launch')
        self.q.start()
        self.q.tick()
        self.assertEqual(a.status,'failed')
        self.assertFalse(self.q.enabled)
        self.assertEqual(Ledger(self.logdir).rows()[0]['status'],'failed')


class BenchmarkTests(unittest.TestCase):
    def test_emulated_cuda_comparison(self):
        # Verify comparison path using a NumPy stand-in, not physical CUDA.
        import numpy as np
        from contextlib import nullcontext
        class Fake:
            cuda = Mock()
            ndarray = np.ndarray
            asnumpy = staticmethod(np.asarray)
            def __getattr__(self, name):
                return getattr(np, name)
        cp=Fake()
        cp.cuda.Device.return_value=nullcontext()
        with patch.object(backend,'probe',return_value=(cp,'emulated')):
            result=run(1001,2)
        self.assertEqual(result['status'],'matched')
        self.assertEqual(result['max_abs_error'],0)
        self.assertGreater(result['speedup'],0)

    def test_cpu_only(self):
        prior=backend.policy()
        with patch.object(backend,'probe',return_value=(None,'no CUDA')):
            result=run(1001,2)
        self.assertEqual(result['status'],'cpu_only')
        self.assertGreater(result['cpu_s'],0)
        self.assertIsNone(result['gpu_s'])
        self.assertIsNone(result['speedup'])
        self.assertEqual(backend.policy(),prior)


class MonitorTests(unittest.TestCase):
    def test_dialog(self):
        os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
        from PySide6.QtWidgets import QApplication, QWidget
        from gui.resources import ResourceDialog
        app=QApplication.instance() or QApplication([])
        with TemporaryDirectory() as tmp:
            host=QWidget()
            host.project_dir=Path(tmp)
            host.controller=SimpleNamespace(connection=SimpleNamespace(install_dir=tmp),project_path=None)
            dialog=ResourceDialog(host, sampler=lambda _: sample(timestamp=time.time()))
            try:
                self.assertEqual(dialog.tabs.count(),5)
                for _ in range(100):
                    app.processEvents()
                    dialog.tick()
                    if dialog.snapshot:
                        break
                    time.sleep(.01)
                self.assertIsNotNone(dialog.snapshot)
                self.assertEqual(dialog.gpus.rowCount(),1)
                with self.assertRaises(RuntimeError):
                    ResourceDialog(host)
            finally:
                dialog.reject()
            self.assertTrue(dialog.closed)


if __name__ == '__main__':
    unittest.main()
