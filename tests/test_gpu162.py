"""Offline CST interface doubles and numerical checks for v1.6.2."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch
import json
import numpy as np
from cst_engine.cst_connection import CSTConnection
from cst_engine.cst_controller import CSTController
from simulation import filter_tune as ft, microstrip_io as io, backend
from simulation import filter_pro, filters
from simulation.acceleration import Batch, ensure_connected, session_gpu_code
from simulation.setup import Run
from simulation.optimization import Settings
from simulation.opt_worker import evaluate
from core.config import DEMO_DIR
from designs.automatic import Requirements, recommend
from tests.test_optimization import sweep
from tests.test_filter_tune153 import data
from antennas.arrays.model import build, direction


class Session(TestCase):
    def setUp(self):
        t=TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.c=CSTConnection(self.root)
        self.api=self.c.interface=Mock()
        self.pids=[8]
        self.api.running_design_environments.side_effect=lambda: list(self.pids)
        self.env=Mock(pid=11)
        self.env.list_open_projects.return_value=[]
        self.env.close.side_effect=lambda: self.pids.remove(11)
        def create():
            if 11 not in self.pids:
                self.pids.append(11)
            return self.env
        self.api.DesignEnvironment.side_effect=create
        self.c.connect()
        self.ctrl=CSTController(self.c)
        self.proj=self.env.new_mws.return_value
        self.proj.save.side_effect=lambda p,**k: Path(p).touch()
        self.d=io.load(DEMO_DIR/'microstrip152/Hairpin/microstrip.json')
        self.j=ft.defaults(self.d)
        self.j['solver'].update(gpu=True,gpu_mode='session')

    def test_close_owned_idle(self):
        self.assertEqual(self.c.release_idle()['status'],'closed')
        self.assertEqual(self.pids,[8])
        ensure_connected(self.ctrl)
        self.assertTrue(self.c.connected)

    def test_foreign(self):
        self.c.disconnect()
        self.c.connect()
        self.assertEqual(self.c.release_idle()['status'],'retained')
        self.env.close.assert_not_called()

    def test_busy(self):
        self.env.list_open_projects.return_value=['other.cst']
        self.assertEqual(self.c.release_idle()['status'],'retained')
        self.env.close.assert_not_called()

    def test_unknown(self):
        self.api.running_design_environments.side_effect=RuntimeError('unsupported')
        self.assertEqual(self.c.release_idle()['status'],'retained')
        self.env.close.assert_not_called()

    def test_timeout(self):
        self.env.close.side_effect=None
        with self.assertRaises(RuntimeError):
            self.c.release_idle(timeout=0)

    def test_batch_closed_first(self):
        (self.root/'CST Design Environment.exe').touch()
        self.ctrl.new_project(self.root/'a.cst')
        def start(*a,**kw):
            self.assertEqual(self.pids,[8])
            return Mock(pid=99)
        with patch('simulation.acceleration.subprocess.Popen',side_effect=start):
            self.assertEqual(Batch(Run.adopt(self.ctrl),1).launch(),99)

    def test_session_filter_two_trials(self):
        with patch('simulation.acceleration.subprocess.Popen') as spawn:
            for name in ('x','y'):
                path=self.root/name
                path.mkdir()
                ft.evaluate(self.ctrl,path,self.d,self.j,Mock(return_value=data()))
                code=(path/'microstrip.bas').read_text()
                self.assertIn('.PortNumber "2"',code)
                self.assertIn('.StimulationPort "1"',code)
                self.assertEqual(json.loads((path/'performance.json').read_text())['mode'],'gpu-session')
            spawn.assert_not_called()
        self.assertEqual(self.api.DesignEnvironment.call_count,1)
        self.assertEqual(self.proj.model3d.run_solver.call_count,2)
        self.env.open_project.assert_not_called()

    def test_full_ports(self):
        self.j['port1_only']=False
        ft.evaluate(self.ctrl,self.root,self.d,self.j,Mock(return_value=data()))
        self.assertNotIn('.StimulationPort',(self.root/'microstrip.bas').read_text())

    def test_session_antenna(self):
        req=Requirements()
        seed=recommend(req)['candidates'][0]['design']
        with patch('simulation.acceleration.subprocess.Popen') as spawn, patch('simulation.opt_worker.read_project',return_value=(sweep(.1),'S11')), patch('simulation.opt_worker.read_gain',return_value=7):
            pts,gain=evaluate(self.ctrl,self.root,seed,req,Settings(gpu=True,gpu_mode='session'))
            self.assertEqual(gain,7)
            spawn.assert_not_called()
            self.proj.model3d.run_solver.assert_called_once()
            self.env.open_project.assert_not_called()

    def test_rejected_gpu(self):
        self.ctrl.new_project(self.root/'f.cst')
        self.proj.model3d.add_to_history.return_value=False
        with patch('simulation.acceleration.subprocess.Popen') as spawn, self.assertRaises(RuntimeError):
            Run.adopt(self.ctrl).solve(1)
        spawn.assert_not_called()
        self.proj.model3d.run_solver.assert_not_called()

    def test_validation(self):
        for count in (0,True,17):
            with self.assertRaises(ValueError):
                session_gpu_code(count)
        with self.assertRaises(ValueError):
            Settings(gpu_mode='x').validate()

    def test_filter_budget(self):
        self.j['minutes']=1
        with patch('simulation.filter_tune.time.monotonic',side_effect=[0,61,62,63,64,65]):
            solve=Mock()
            ft.search(self.d,self.j,self.root,solve)
            solve.assert_not_called()
        self.assertEqual(json.loads((self.root/'status.json').read_text())['reason'],'time')


class TinyDevice:
    cuda=Mock()
    cuda.runtime.memGetInfo.return_value=(100000,100000)
    def __getattr__(self,key):
        return getattr(np,key)


class Tiles(TestCase):
    def test_array(self):
        a=build(dict(nx=12))
        dirs=direction(np.linspace(-90,90,1201),0)
        calc=a.db.__wrapped__
        np.testing.assert_allclose(calc(a,dirs,xp=TinyDevice()),calc(a,dirs,xp=np),atol=1e-10)

    def test_tolerance(self):
        stages=filters.design(kind='BP',low=2400,high=2485,n=3)
        items=filter_pro.defaults(stages)
        f=np.linspace(2100,2800,151)
        scales=np.random.default_rng(5).uniform(.95,1.05,(20,len(items)))
        reference=np.percentile([filters.db(filter_pro._response(f,stages,items,50,s,xp=np)[1]) for s in scales],[5,95],axis=0)
        result=filter_pro.monte_carlo.__wrapped__(f,stages,items,50,scales,xp=TinyDevice())
        np.testing.assert_allclose(result,reference,atol=1e-10)

    def test_minimum_tile(self):
        self.assertEqual(backend.tile_length(TinyDevice(),1000,9999999),1)


class DialogTests(TestCase):
    def test_session_choice_and_close(self):
        from tests.qt_support import application,create_test_window,dispose_window
        from gui.compute import ComputeDialog, ExistingGPUDialog
        from gui.filter_tune import TuneDialog
        from gui.microstrip import MicrostripDialog
        from simulation.workflow import Setup
        app=application()
        with TemporaryDirectory() as t:
            w=create_test_window(dict(default_project_dir=t,cst_install_dir=t,python_api_paths=[]))
            try:
                c=ComputeDialog(w)
                c.cst.setChecked(True)
                c.gpu_mode.setCurrentIndex(1)
                c.save()
                a=Setup(w)
                b=ExistingGPUDialog(w)
                m=MicrostripDialog(w,io.load(DEMO_DIR/'microstrip152/Hairpin/microstrip.json')['p'],None)
                f=TuneDialog(m,m.d)
                self.assertEqual(a.controls.values()['gpu_mode'],'session')
                self.assertEqual(b.gpu_mode.currentData(),'session')
                self.assertEqual(f.job()['solver']['gpu_mode'],'session')
                self.assertTrue(f.job()['port1_only'])
                for dlg in (a,b,f):
                    dlg.show()
                    app.processEvents()
                    self.assertTrue(dlg.close())
                m.close()
            finally:
                dispose_window(w)
