import unittest
from unittest.mock import Mock,patch
from types import SimpleNamespace as NS
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from simulation import advanced_mesh as am, control
from tests.qt_support import application,create_test_window,dispose_window
from gui.mesh_designer import Designer,QMessageBox

ROOT=Path(__file__).resolve().parents[1]


class Mesh(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.a=am.Sweep([3,3.5,4],{'1,1':[.5,.1,.5],'2,1':[0,.8,0]},'a')

    def test_presets(self):
        for d,n,k in am.PRESETS.values():
            p=am.Plan(density=d,passes=n,divisions=k)
            self.assertEqual(len(list(p.levels())),n)
            self.assertIn(str(d),p.code(d))
        self.assertIn('"Tet"',am.Plan(kind='Tet').code(20))

    def test_limits(self):
        for args in [dict(density=5),dict(xmin=6,xmax=5),dict(growth=1),dict(limit=0),dict(ram=np.nan)]:
            with self.assertRaises(ValueError): am.Plan(**args).check()
        self.assertIsNone(am.Plan(gpu=True,vram=0).recommend())
        self.assertEqual(list(am.Plan(density=99).levels()),[99,100])
        self.assertTrue(am.Plan(xmin=3).prediction(20)['reason'])
        self.assertTrue(am.Plan(limit=1).prediction(20)['reason'])

    def test_calibration(self):
        p=am.Plan(reference=12345)
        self.assertEqual(p.prediction(40)['cells'],8*12345)
        self.assertAlmostEqual(p.budget(1000000)['seconds'],60)
        self.assertGreater(p.prediction(30)['ram'],p.prediction(20)['ram'])

    def test_features(self):
        for rel,feature in [('fit1871/1x8/array','source.clearance'),('demo','parameters.substrate_height_mm'),
                            ('microstrip152/Hairpin/microstrip','pcb.gap'),('rf187/lowpass/rf','design.gap')]:
            f,e,items,names=am.inspect(control.build(ROOT/'assets/demo'/(rel+'.json')))
            self.assertIn(feature,dict(items))
            self.assertTrue(names and f>0 and e>1)

    def test_local(self):
        self.assertEqual(am.local_code('{solid} {step}',[('A:B',.12)],am.Plan()),'A:B 0.12')
        for n in ['a','a:b"','a:b\na']:
            with self.assertRaises(ValueError): am.local_code('{solid} {step}',[(n,.12)],am.Plan())
        with self.assertRaises(ValueError): am.local_code('',[('A:B',1)],am.Plan())

    def test_compare(self):
        b=am.Sweep([3,3.25,3.5,4],{'1,1':[.5,.3,.1,.5],'2,1':[0,.4,.8,0]},'b')
        self.assertTrue(am.compare(self.a,b,{'s':.001})['passed'])
        b.s['2,1'][2]*=-1
        self.assertFalse(am.compare(self.a,b,{'s':.1})['passed'])
        self.assertFalse(am.compare(self.a,b,{'gain':1})['passed'])
        self.a.gain=b.gain=7.
        self.a.efficiency=95.
        b.efficiency=94.8
        self.assertTrue(am.compare(self.a,b,{'gain':.01,'efficiency':.25})['passed'])
        b.f[-1]=5
        with self.assertRaises(ValueError): am.compare(self.a,b,{'s':.1})

    def test_metrics(self):
        m=self.a.summary()
        self.assertEqual(m['f0'],3.5)
        self.assertAlmostEqual(m['bw'],10/(20+20*np.log10(.5)))
        b=am.Sweep([3,4,5],{'1,1':[.1,.2,.3]},'edge')
        self.assertIsNone(b.summary()['bw'])
        self.assertIsNone(b.summary()['f0'])

    def test_csv(self):
        p=self.root/'data.csv'
        self.a.save(p)
        self.assertTrue(am.compare(self.a,am.load(p),{'s':0})['passed'])

    def test_touchstone(self):
        p=self.root/'example.s1p'
        p.write_text('# GHz S RI R 50\n3 0.5 0\n3.5 0.1 0\n4 0.5 0\n')
        self.assertEqual(am.load(p).summary()['f0'],3.5)

    def test_cst(self):
        trace=NS(get_xdata=lambda:[3000,3500,4000],get_ydata=lambda:[.5,.1,.5])
        api=Mock()
        model=api.ProjectFile.return_value.get_3d.return_value
        model.get_tree_items.return_value=['1D Results/S-Parameters/S1,1']
        model.get_result_item.return_value=trace
        self.assertEqual(am.load('a.cst','MHz',api).summary()['f0'],3.5)

    def dialog(self):
        self.app=application()
        w=create_test_window(dict(default_project_dir=str(self.root),cst_install_dir=str(self.root),python_api_paths=[]))
        self.addCleanup(dispose_window,w)
        d=Designer(w)
        self.addCleanup(d.reject)
        d.c.connection.connected=True
        self.addCleanup(setattr,d.c.connection,'connected',False)
        d.c.project_path=self.root/'test.cst'
        d.c.project_path.touch()
        d.c.project=NS(model3d=NS(run_solver=Mock(return_value=True),add_to_history=Mock(return_value=True)),save=Mock())
        d.auto.setChecked(True)
        return d

    def test_convergence(self):
        d=self.dialog()
        with patch.object(QMessageBox,'question',return_value=QMessageBox.Yes),patch.object(am.mesh_budget,'measure',side_effect=[100000,200000]),patch.object(am,'load',side_effect=[self.a,am.Sweep(self.a.f,self.a.s,'b')]):
            d.start(True)
        self.assertEqual(d.c.project.model3d.run_solver.call_count,2)
        self.assertEqual(d.analyze()['first_pass'],'25')
        self.assertTrue(list(self.root.rglob('convergence.json')))

    def test_hard_stop(self):
        d=self.dialog()
        with patch.object(QMessageBox,'question',return_value=QMessageBox.Yes),patch.object(am.mesh_budget,'measure',return_value=16000000):
            with self.assertRaises(RuntimeError): d.start(True)
        d.c.project.model3d.run_solver.assert_not_called()
        self.assertFalse(d.busy)

    def test_no_refinement(self):
        d=self.dialog()
        with patch.object(QMessageBox,'question',return_value=QMessageBox.Yes),patch.object(am.mesh_budget,'measure',return_value=100000),patch.object(am,'load',return_value=self.a):
            with self.assertRaises(RuntimeError): d.start(True)
        d.c.project.model3d.run_solver.assert_called_once()

    def test_demo(self):
        data=[am.load(ROOT/'docs/mesh191'/f'demo_{i}.csv') for i in (1,2,3)]
        self.assertFalse(am.compare(*data[:2],am.DEFAULT)['passed'])
        self.assertTrue(am.compare(*data[1:],am.DEFAULT)['passed'])
