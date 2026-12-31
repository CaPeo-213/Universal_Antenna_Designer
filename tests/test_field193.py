"""Analytic checks plus synthetic fixtures. No CST installation needed."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from PIL import Image
from radiation import analysis as ra
from results.mimo import touchstone
from gui.field_analyzer import DEMO,Analyzer,EXAMPLES
from tests.qt_support import application,create_test_window,dispose_window


class Analysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=ra.spheres(DEMO/'P45.ffs')
        cls.t=ra.spheres(DEMO/'M45.ffs')
        cls.net=touchstone(DEMO/'panel.s2p')

    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/'data.csv'

    def test_planes(self):
        f=ra.field_file(DEMO/'E.csv')
        for k,n in [('XY',441),('XZ',231),('YZ',231)]:
            xy,mag,v,z=f.section(k,0)
            self.assertEqual(v.shape,(n,2))
            self.assertEqual(xy.shape,(n,2))
            self.assertGreater(mag.max(),0)

    def test_all_fields(self):
        for label,key in EXAMPLES.items():
            f=ra.field_file(DEMO/(key+'.csv'))
            self.assertEqual(f.vector,key!='Loss')
            self.assertEqual(f.phasor,key not in ('Loss','Flow'))
            if not f.phasor:
                with self.assertRaises(ValueError): f.section('XY',0,90)

    def test_phase(self):
        f=ra.field_file(DEMO/'J.csv')
        v=[f.section('XY',0,p)[2] for p in (0,90,180)]
        np.testing.assert_allclose(v[0],-v[2],atol=1e-10)
        self.assertFalse(np.allclose(v[0],v[1]))

    def test_header(self):
        self.path.write_text('x [mm] y [mm] z [mm] Ex ...\n---------\n0 0 0 1 2 3 4 5 6\n1 0 0 1 2 3 4 5 6\n1 1 0 1 2 3 4 5 6\n')
        self.assertEqual(ra.field_file(self.path,'ReXYZ').data[0,0],1+4j)
        self.assertEqual(ra.field_file(self.path).data[0,0],1+2j)

    def test_invalid(self):
        for raw in ['0 0 0 1\n'*3,'1 2 3 4 5\n','0 0 0 nan\n1 1 1 4\n2 2 2 4']:
            self.path.write_text(raw)
            with self.assertRaises(ValueError): ra.field_file(self.path)

    def test_beam(self):
        p=np.maximum(0,np.cos(np.deg2rad(np.arange(360)-4)))**2
        b=ra.beam_metrics(p)
        self.assertEqual(b['angle'],4)
        self.assertAlmostEqual(b['width'],90,places=6)
        self.assertIsNone(ra.beam_metrics(np.ones(40))['width'])

    def test_sidelobes(self):
        x=abs((np.arange(360)+180)%360-180)
        p=np.interp(x,[0,20,40,55,85,180],[1,.5,0,.1,0,.01])
        b=ra.beam_metrics(p)
        self.assertAlmostEqual(b['fbr'],20)
        self.assertAlmostEqual(b['sll'],-10)
        self.assertEqual(b['fnbw'],80)
        self.assertEqual((b['left'],b['right']),(-40,40))

    def test_ffs(self):
        self.assertEqual(len(self.s),3)
        x=self.s[1].metrics(45)
        self.assertAlmostEqual(x['total_pct'],63)
        self.assertAlmostEqual(x['radiation_pct'],65.625)
        self.assertAlmostEqual(x['XPD'],-20*np.log10(.06),places=5)
        self.assertAlmostEqual(x['AR'],-20*np.log10(.06),places=5)
        self.assertAlmostEqual(x['AZ_HPBW'],62,delta=.1)

    def test_power_partition(self):
        s=self.s[1]
        for k,l in [('RHCP','LHCP'),('Co-pol','Cross-pol')]:
            np.testing.assert_allclose(s.values(k,45)+s.values(l,45),s.values('Gain',45),rtol=1e-8)

    def test_squint(self):
        self.assertEqual(self.s[-1].metrics(45)['squint'],4)
        self.assertEqual(self.t[-1].metrics(-45)['squint'],-4)

    def test_status(self):
        r=[ra.assess(s,45,0,self.net,ra.DEFAULT) for s in self.s]
        self.assertEqual([i['status'] for i in r],['PASS','PASS','FAIL'])
        self.assertEqual(set(r[-1]['failed'].split()),{'squint','S21'})
        self.assertEqual(ra.assess(self.s[1],45,0,None,ra.DEFAULT)['status'],'N/A')
        self.assertEqual(ra.assess(self.s[1],45,0,None,dict(ra.DEFAULT,low=3.9))['status'],'OUT')

    def test_compare(self):
        rows=[ra.assess(s,p,0,self.net,ra.DEFAULT) for group,p in [(self.s,45),(self.t,-45)] for s in group]
        diff=ra.compare(rows,DEMO/'reference_example.csv')
        self.assertLess(max(abs(v['delta']) for v in diff),.02)
        ra.save_csv(self.path,rows)
        self.assertTrue(all(abs(v['delta'])<1e-9 for v in ra.compare(rows,self.path) if v['delta'] is not None))

    def test_gui(self):
        app=application()
        w=create_test_window(dict(default_project_dir=str(self.path.parent),cst_install_dir=str(self.path.parent),python_api_paths=[]))
        self.addCleanup(dispose_window,w)
        d=Analyzer(w)
        self.addCleanup(d.reject)
        d.demo()
        self.assertEqual(d.table.rowCount(),6)
        d.tabs.setCurrentIndex(1)
        for i in (0,1,2):
            d.style.setCurrentIndex(i)
            d.render()
        d.tabs.setCurrentIndex(0)
        d.sample_field()
        path=self.path.with_suffix('.gif')
        self.assertTrue(d.encode(path,3,5))
        with Image.open(path) as img: self.assertEqual(img.n_frames,3)
        d.clear()
        self.assertFalse(d.rows)
