import json
import time
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as NS
from unittest.mock import Mock,patch
from simulation import control as ctl
from simulation.job_queue import Queue
from tests.qt_support import application,create_test_window,dispose_window
from PySide6.QtWidgets import QMessageBox
from gui.control_center import ControlCenter


class Control(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.path=self.root/'test.cst'
        self.path.write_bytes(b'example')
        self.snap=NS(timestamp=time.time(),ram_available_gib=8,gpus=[NS(free_gib=5)])
        self.info={'run_solver':True,'ports':2}
        self.profile=ctl.Profile('td','gpu')
        self.logs=['Using 1 GPU']
        self.model=NS(run_solver=Mock(return_value=True),add_to_history=Mock(return_value=True),
                      is_solver_running=lambda:False)
        self.project=NS(model3d=self.model,save=Mock(),get_messages=lambda:self.logs)
        self.env=NS(get_open_project=Mock(return_value=self.project),pid=54)
        self.api=NS(DesignEnvironment=NS(connect=Mock(return_value=self.env)))

    def test_models(self):
        for name,n in [('demo',1),('fit1871/1x1/array',2),('fit1871/1x8/array',16),
                       ('fit1871/feed/feed',2),('rf187/lowpass/rf',2),
                       ('microstrip152/Hairpin/microstrip',2),('divider185/50/divider',3),
                       ('coupler186/ring/circuit',4)]:
            with self.subTest(name=name):
                job=ctl.build(Path(__file__).resolve().parents[1]/'assets/demo'/(name+'.json'))
                self.assertEqual(ctl.describe(job)['ports'],n)

    def test_profile(self):
        p=self.root/'settings.json'
        self.profile.save(p)
        self.assertEqual(self.profile,ctl.Profile.load(p))
        for bad in [dict(override=True,low=5),dict(gpu_count=0),dict(device='cuda'),
                    dict(min_ram=float('nan')),dict(solver='other')]:
            with self.assertRaises(ValueError):
                ctl.Profile(**bad).check()

    def test_guard(self):
        for info in [dict(ports=0),dict(running=True),dict(licenses=[]),dict(GHz=[4,2])]:
            with self.assertRaises((RuntimeError,ValueError)):
                ctl.plan_run(self.profile,dict(self.info,**info),self.snap)
        self.snap.gpus=[]
        with self.assertRaises(ValueError):
            ctl.plan_run(self.profile,self.info,self.snap)
        steps,why=ctl.plan_run(ctl.Profile('td','gpu',fallback=True),self.info,self.snap)
        self.assertTrue(why)
        self.assertEqual(steps[-1][0],'CPU')

    def run_mock(self):
        steps,_=ctl.plan_run(self.profile,self.info,self.snap)
        return ctl.attached_run(self.api,54,self.path,str(self.root),self.profile,steps,self.root)

    def test_pid(self):
        self.model.run_solver.side_effect=lambda:self.logs.append('Using 1 GPU')
        report=self.run_mock()
        self.api.DesignEnvironment.connect.assert_called_once_with(54)
        self.env.get_open_project.assert_called_once_with(str(self.path))
        self.assertEqual(self.project.save.call_count,2)
        self.assertEqual(report['gpu'],'positive')
        self.assertEqual(report['steps'],['Solver','GPU'])

    def test_gpu_log(self):
        self.assertEqual(self.run_mock()['gpu'],'unknown')
        self.assertEqual(ctl.evidence('Using GPU\nGPU not available')[0],'negative')
        self.assertEqual(ctl.evidence('Requested GPU')[0],'unknown')

    def test_no_retry(self):
        self.model.run_solver.return_value=False
        with self.assertRaises(RuntimeError):
            self.run_mock()
        self.model.run_solver.assert_called_once()
        self.assertEqual(json.loads((self.root/'run.json').read_text())['status'],'failed')

    def test_priority(self):
        q=Queue(self.root,self.root)
        a=q.add(self.path,0)
        other=self.root/'b.cst'
        other.write_bytes(b'example2')
        b=q.add(other,1)
        q.prioritize(b.id,1)
        self.assertEqual(Queue(self.root,self.root).next().id,b.id)
        b.status='running'
        q.save()
        recovered=Queue(self.root,self.root)
        self.assertEqual(recovered.find(b.id).status,'unresolved')
        self.assertEqual(recovered.next().id,a.id)
        with self.assertRaises(RuntimeError):
            recovered.start()

    def test_dialog(self):
        app=application()
        w=create_test_window(dict(default_project_dir=str(self.root),cst_install_dir=str(self.root),python_api_paths=[]))
        self.addCleanup(dispose_window,w)
        self.assertEqual([w.groups.tabText(i) for i in (3,4,5)],['Thiết kế','RF Workbench','Mô phỏng'])
        d=ControlCenter(w)
        self.addCleanup(d.shutdown)
        d.restore(self.profile)
        self.assertEqual(d.profile(),self.profile)
        d.c.connection.connected=True
        d.c.connection.design_environment=self.env
        d.c.project=self.project
        d.c.project_path=self.path
        d.snapshot=self.snap
        with patch.object(QMessageBox,'question',return_value=QMessageBox.Yes):
            d.launch()
        self.model.run_solver.assert_called_once()
        self.assertFalse(d.direct)
        self.assertTrue((d.last_folder/'run.json').exists())
        d.c.connection.connected=False

    def test_generate_and_solve(self):
        app=application()
        w=create_test_window(dict(default_project_dir=str(self.root),cst_install_dir=str(self.root),python_api_paths=[]))
        self.addCleanup(dispose_window,w)
        d=ControlCenter(w)
        self.addCleanup(d.shutdown)
        d.c.connection.connected=True
        d.c.connection.design_environment=self.env
        def save(path,allow_overwrite):
            Path(path).write_bytes(b'mock')
        self.env.new_mws=lambda:NS(model3d=self.model,save=save)
        for name in ('demo','rf187/lowpass/rf'):
            src=Path(__file__).resolve().parents[1]/'assets/demo'/(name+'.json')
            dest=self.root/(src.stem+'.cst')
            with patch('gui.control_center.QFileDialog.getOpenFileName',return_value=(str(src),'')),patch('gui.control_center.QFileDialog.getSaveFileName',return_value=(str(dest),'')):
                d.generate()
            self.assertEqual(d.c.project_path,dest)
            d.snapshot=self.snap
            with patch.object(QMessageBox,'question',return_value=QMessageBox.Yes):
                d.launch()
            self.assertEqual(json.loads((d.last_folder/'run.json').read_text())['status'],'returned')
        self.assertEqual(self.model.run_solver.call_count,2)
        d.c.connection.connected=False
