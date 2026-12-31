from pathlib import Path
import json
import unittest
from tempfile import TemporaryDirectory
from types import SimpleNamespace as NS
from unittest.mock import Mock,patch
import numpy as np
from simulation import study as st,control
from simulation.advanced_mesh import Sweep
from gui.study import Study,ROOT
from tests.qt_support import application,create_test_window,dispose_window


class StudyTests(unittest.TestCase):
    def setUp(self):
        t=TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.base=Path(t.name)
        self.data=json.loads((ROOT/'assets/demo/rf187/lowpass/rf.json').read_text())
        self.a=st.variable('L',3.3,'design.rows.0.1','nH',False)
        self.b=st.variable('C',2.7,'design.rows.1.1','pF',False)
        self.cfg=dict(variables=[self.a,self.b],method='Grid',samples=12,seed=123,backend='RF',
                      rules='',stop_error=True,reuse=True,quota=64,
                      settings=dict(GHz=2.,gpu=False,unit='GHz',far=False,tag='test',pol=45,az=0))

    def new(self,mode='Linear'):
        self.cfg['method']=mode
        if mode in ('Linear','Custom','Log'): self.b['locked']=True
        return st.create(self.base,self.cfg,self.data)

    def test_methods(self):
        for mode,n in zip(st.MODES,[5,12,3,25,12,12,5,9]):
            self.cfg['method']=mode
            self.b['locked']=mode in ('Linear','Log','Custom')
            self.a['custom']='1 2 3' if mode=='Custom' else ''
            plan=st.cases(self.cfg)
            self.assertEqual(len(plan),n,mode)
            self.assertEqual(plan,st.cases(self.cfg))

    def test_lhs(self):
        self.cfg['method']='Latin Hypercube'
        vals=[(r['values']['C']-self.b['low'])/(self.b['high']-self.b['low']) for r in st.cases(self.cfg)]
        self.assertEqual(sorted(int(v*12) for v in vals),list(range(12)))

    def test_rules(self):
        self.b['formula']='sqrt(L*L)+1'
        self.cfg['rules']='C < 4.3'
        cases=st.cases(self.cfg)
        self.assertEqual(len(cases),5)
        self.assertEqual(sum(bool(c['blocked']) for c in cases),3)
        self.b['formula']='C+1'
        with self.assertRaises(ValueError): st.cases(self.cfg)

    def test_no_script(self):
        for text in ['__import__("os")','L.real','[L]','f(L)']:
            with self.assertRaises(ValueError): st.expression(text,lambda n:1.)
        with self.assertRaises(ValueError): st.change_code({'a"':1.})

    def test_limits(self):
        self.a['step']=1e-9
        with self.assertRaises(ValueError): st.cases(self.cfg)
        self.a.update(step=1,low=-1)
        self.b['locked']=True
        self.cfg['method']='Log'
        with self.assertRaises(ValueError): st.cases(self.cfg)

    def test_cache(self):
        self.a['custom']='2,2,3'
        root=self.new('Custom')
        r=st.run(root,st.Solver())
        self.assertEqual([v['state'] for v in r],['solved','cached','solved'])
        self.assertIsNotNone(r[0]['metrics']['S21_dB'])
        none=Mock(side_effect=AssertionError('unexpected solve'))
        st.run(root,none)
        r2=st.run(self.new('Custom'),none)
        self.assertTrue(all(v['state']=='cached' for v in r2))
        none.assert_not_called()
        self.cfg['settings']['tag']='mesh2'
        self.assertEqual(st.run(self.new('Custom'),st.Solver())[0]['state'],'solved')

    def test_resume(self):
        root=self.new()
        result=st.run(root,st.Solver(),lambda r:(root/'pause').touch())
        self.assertEqual(len(result),1)
        (root/'pause').unlink()
        solve=Mock(wraps=st.Solver())
        self.assertEqual(len(st.run(root,solve)),5)
        self.assertEqual(solve.call_count,4)
        self.assertEqual(st.run(root,solve)[0]['state'],'solved')
        self.assertEqual(solve.call_count,4)

    def test_corruption(self):
        root=self.new()
        r=st.run(root,st.Solver())
        (root/r[0]['trace']).write_text('bad')
        (self.base/'cache194'/(r[0]['key']+'.json')).write_text('bad')
        solve=Mock(wraps=st.Solver())
        st.run(root,solve)
        self.assertEqual(solve.call_count,1)
        (root/'source.json').write_text('{}')
        with self.assertRaises(ValueError): st.read(root)

    def test_retry(self):
        root=self.new()
        rows=st.run(root,Mock(side_effect=RuntimeError('CST failed')))
        self.assertEqual(rows[0]['state'],'error')
        self.assertEqual(len(rows),1)
        self.assertTrue(all(r['state']=='solved' for r in st.run(root,st.Solver())))

    def test_trim(self):
        root=self.new()
        st.run(root,st.Solver())
        cache=root.parent/'cache194'
        safe=cache/'other.json'
        safe.touch()
        st.trim(cache,0)
        self.assertTrue(safe.exists())
        self.assertFalse(st.cache_files(cache))
        self.assertEqual(len(st.completed(root)),5)

    def test_sensitivity(self):
        rows=st.run(self.new('Grid'),st.Solver())
        out=st.sensitivity(rows,['L','C'],'S21_dB')
        self.assertEqual(out[0]['name'],'C')
        self.assertEqual(st.sensitivity(rows+rows,['L','C'],'S21_dB'),out)
        self.assertFalse(st.sensitivity(rows,['L'],'Gain_dBi'))

    def test_metrics(self):
        s=Sweep([1,2,3],{'1,1':[1,.1,1],'2,1':[.3,.5,.2]},'test')
        v=st.measures(s,2)
        self.assertEqual(v['f0_GHz'],2)
        self.assertAlmostEqual(v['S11_dB'],-20)
        self.assertAlmostEqual(v['BW_MHz'],1000)
        self.assertIsNone(st.measures(s,4)['S21_dB'])

    def test_far(self):
        v=st.far_metrics(ROOT/'docs/field193/P45.ffs',3.8,45,0)
        self.assertAlmostEqual(v['HPBW_deg'],62,delta=.1)
        self.assertAlmostEqual(v['Efficiency_pct'],65.625)

    def test_geometry(self):
        for name in ['demo','fit1871/1x1/array','microstrip152/Hairpin/microstrip']:
            source=json.loads((ROOT/'assets/demo'/(name+'.json')).read_text())
            for v in st.inputs(source): st.lookup(source,v['target'],v['base'])
            control.write(self.base/'mock.json',source)
            self.assertTrue(control.build(self.base/'mock.json').steps)

    def test_cst_copy(self):
        source=self.base/'design.cst'
        source.write_bytes(b'example')
        self.cfg['backend']='CST'
        self.a['target']='x'
        self.b['target']='y'
        self.a['custom']='2'
        self.cfg['method']='Custom'
        self.b['locked']=True
        root=st.create(self.base,self.cfg,source)
        solver=st.Solver()
        c=Mock()
        solver.c=c
        c.project.model3d.is_solver_running.return_value=False
        sw=Sweep([1,2,3],{'1,1':[1,.2,1]},'mock')
        with patch('simulation.advanced_mesh.load',return_value=sw),patch('simulation.control.execute') as run:
            r=st.run(root,solver)
        self.assertEqual(r[0]['state'],'solved',r)
        self.assertNotEqual(source,c.open_project.call_args.args[0])
        self.assertIn('StoreParameter "x", "2"',c.project.schematic.execute_vba_code.call_args.args[0])
        self.assertEqual(source.read_bytes(),b'example')
        run.assert_called_once()

    def test_ui(self):
        app=application()
        w=create_test_window(dict(default_project_dir=str(self.base),cst_install_dir=str(self.base),python_api_paths=[]))
        self.addCleanup(dispose_window,w)
        d=Study(w)
        self.addCleanup(d.reject)
        d.preview()
        self.assertEqual(d.plan_table.rowCount(),25)
        d.save()
        st.run(d.root,st.Solver())
        d.refresh()
        self.assertEqual(d.ranking()[0]['name'],'C1')
        for i in range(7):
            d.plot_type.setCurrentIndex(i)
            d.plot()

    def test_frozen_points(self):
        root=self.new('Latin Hypercube')
        plan=st.points(root,st.read(root))
        with patch.object(st,'cases',side_effect=AssertionError('resampling')):
            r=st.run(root,st.Solver())
        self.assertEqual([p['values'] for p in plan],[x['values'] for x in r])
        (root/'points.json').write_text('[]')
        with self.assertRaises(ValueError): st.run(root,st.Solver())
