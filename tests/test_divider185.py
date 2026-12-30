from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import MagicMock
import numpy as np
from simulation.divider import Divider,macro,save
from results.mimo import touchstone
from antennas.arrays import feed,model,output
from antennas.arrays.station import Station,SHAPES
from cst_engine.pdf_generation import submit

ASSETS=Path(__file__).resolve().parents[1]/'assets/demo'

class Tests(TestCase):
    def test_split(self):
        for share in (20,30,40,50,60,70,75,80):
            d=Divider(share=share)
            d.layout()
            f,s=d.response()
            np.testing.assert_allclose(s,s.transpose(0,2,1),atol=2e-12)
            self.assertAlmostEqual(f[140],4.2)
            self.assertAlmostEqual(abs(s[140,1,0])**2,share/100)
            self.assertAlmostEqual(abs(s[140,2,0])**2,1-share/100)
            self.assertLess(abs(s[140,1,2]),1e-10)
            self.assertLess(np.max(abs(s[140].diagonal())),1e-10)
            self.assertLessEqual(np.linalg.svd(s,compute_uv=False).max(),1+1e-10)

    def test_manual(self):
        d=Divider(w2=.55,l2=10,resistor=110)
        sec,r=d.design()
        self.assertEqual(r,110)
        self.assertAlmostEqual(sec[1]['width'],.55)
        self.assertAlmostEqual(sec[1]['length'],10)
        self.assertGreater(abs(d.response()[1][140,0,0]),.001)

    def test_reject(self):
        for kw in [dict(share=100),dict(h=0),dict(pitch=.1),dict(l2=1),dict(share=90),dict(er=float('nan'))]:
            with self.assertRaises(ValueError):
                Divider(**kw).plan()

    def test_touchstone(self):
        with TemporaryDirectory() as tmp:
            d=Divider(share=70)
            path=d.export(Path(tmp)/'w')
            net=touchstone(path/'ideal.s3p')
            self.assertEqual(net.n,3)
            np.testing.assert_allclose(net.s,d.response()[1],atol=1e-13)
            text=(path/'divider.bas').read_text()
            self.assertEqual(text.count('With DiscretePort'),3)
            self.assertEqual(text.count('With LumpedElement'),1)

    def test_submit(self):
        engine=MagicMock()
        env=engine.controller.require_connection.return_value
        project=env.new_mws.return_value
        project.save.side_effect=lambda path,**kwargs:Path(path).write_text('mock')
        with TemporaryDirectory() as tmp:
            job=Divider().plan()
            self.assertIn('.SetR "100"',macro(job))
            out=submit(engine,job,Path(tmp)/'w.cst',tmp,save_record=save)
            self.assertTrue(Path(out['record']).exists())
            self.assertEqual(project.model3d.add_to_history.call_count,len(job.steps))

    def test_tabs(self):
        for shape in SHAPES:
            d=Station(shape,auto_cut=True,reflector_x=436)
            e=d.element()
            self.assertEqual(len(e.parts[0].profile.interiors),4)
            self.assertTrue(all(list(p.faces()) for p in e.parts))
            for n in [1,8]:
                a=model.build(dict(nx=n,dx=48,unit='mm'),2)
                text=macro(output.project(a,e))
                self.assertEqual(text.count('Solid.Subtract "UAD_Array:E'),8*n)
            self.assertEqual(macro(feed.plan(a,e,feed.Feed())).count('With DiscretePort'),2)
        for kw in [dict(clearance=3),dict(tongue=4)]:
            with self.assertRaises(ValueError):
                Station(auto_cut=True,**kw).element()

    def test_old(self):
        arr,e=output.load(ASSETS/'station183/1x8/array.json')
        self.assertFalse(e.snapshot['auto_cut'])
        self.assertFalse(e.parts[0].profile.interiors)
        self.assertEqual(len(arr.xyz),8)

    def test_gui(self):
        from tests.qt_support import application,create_test_window,dispose_window
        from gui.divider import Designer
        app=application()
        with TemporaryDirectory() as tmp:
            w=create_test_window(dict(default_project_dir=tmp,cst_install_dir=tmp,python_api_paths=[]))
            try:
                d=Designer(w)
                d.preset(70)
                self.assertTrue(d.send.isEnabled(),d.status.text())
                self.assertIn('70.000%',d.info.text())
                for c in d.canvases:
                    c.draw()
                d.fields['pitch'].setValue(.1)
                self.assertFalse(d.send.isEnabled())
                d.close()
            finally:
                dispose_window(w)
