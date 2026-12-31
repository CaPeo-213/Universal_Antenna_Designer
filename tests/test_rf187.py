import json,re
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import MagicMock
import numpy as np
from shapely import Polygon
from antennas.arrays import output,model
from antennas.arrays.station import Station,SHAPES
from simulation.rf_circuit import Ladder,PRESETS,macro
from simulation.coupler import save
from cst_engine.pdf_generation import submit
from results.mimo import touchstone


class Test187(TestCase):
    def test_analytic(self):
        for k,expected in [('SR',.5),('PR',2/3)]:
            net=Ladder([(k,100 if k=='SR' else 50,0)],include_pads=False).simulate()
            np.testing.assert_allclose(net.s[:,1,0],expected)
        pi=Ladder(list(PRESETS.values())[3],include_pads=False).simulate()
        np.testing.assert_allclose(20*np.log10(abs(pi.s[:,1,0])),-6,atol=.002)
        self.assertLess(abs(pi.s[:,0,0]).max(),.001)

    def test_passivity(self):
        for rows in PRESETS.values():
            d=Ladder(rows)
            s=d.simulate().s
            np.testing.assert_allclose(s[:,1,0],s[:,0,1])
            self.assertLessEqual(np.linalg.svd(s,compute_uv=False).max(),1.00000001)
            board,polys,seq=d.layout()
            self.assertEqual(len(polys),1+sum(k.startswith('S') for k,*_ in rows))
            self.assertTrue(all(board.contains(p) for p in polys))
            text=macro(d.plan())
            self.assertEqual(text.count('With DiscretePort'),2)
            self.assertEqual(text.count('With LumpedElement'),sum(k!='TL' for k,*_ in rows))

    def test_material_and_units(self):
        d=Ladder([('SL',2,0),('PC',3,0)],metal='Silver')
        text=macro(d.plan())
        for token in ['.SetC "3e-12"','.SetL "2e-09"','Silver']:
            self.assertIn(token,text)
        lossless=Ladder([('TL',15,0)],metal='PEC',loss=0)
        np.testing.assert_allclose(abs(lossless.simulate().s[:,1,0]),1,atol=1e-10)
        self.assertLess(abs(Ladder(lossless.rows).simulate().s[-1,1,0]),.9999)

    def test_export(self):
        with TemporaryDirectory() as tmp:
            for i,rows in enumerate(PRESETS.values()):
                d=Ladder(rows)
                folder=d.export(Path(tmp)/str(i))
                reload=Ladder(**json.loads((folder/'rf.json').read_text())['design'])
                np.testing.assert_allclose(reload.simulate().s,touchstone(folder/'rf.s2p').s)
                engine=MagicMock()
                project=engine.controller.require_connection.return_value.new_mws.return_value
                project.save.side_effect=lambda p,**kw:Path(p).write_text('mock')
                submit(engine,d.plan(),folder/'test.cst',tmp,save_record=save)
                self.assertTrue((folder/'test.cst').is_file())

    def test_reject(self):
        for d in [Ladder([]),Ladder([('SC',0,0)]),Ladder([('TL',1,0)],low=7),Ladder([('X',1,0)])]:
            with self.assertRaises(ValueError):
                d.plan()

    def test_cst_tab_centers(self):
        def xy(code):
            def vals(s):
                return np.array([float(x) for x in re.findall('"([^"]+)"',s)])
            origin=vals(next(s for s in code.splitlines() if '.Origin' in s))
            return Polygon([vals(s)+origin[:2] for s in code.splitlines() if '.Point ' in s or '.LineTo ' in s])
        for n in (1,8):
            arr=model.build(dict(nx=n,dx=48,unit='mm'),2)
            for shape in SHAPES:
                for t,g in ((.8,.08),(.762,0)):
                    d=Station(shape,auto_cut=True,reflector_x=436,pcb=t,clearance=g)
                    e=d.element()
                    steps=dict(output.project(arr,e).steps)
                    for i in range(1,n+1):
                        holes=[xy(steps[f'E{i}_B0_C{j}']) for j in range(4)]
                        for j in range(13,17):
                            tab=xy(steps[f'E{i}_B{j}'])
                            hole=min(holes,key=lambda h:h.centroid.distance(tab.centroid))
                            holes.remove(hole)
                            self.assertLess(tab.centroid.distance(hole.centroid),1e-7)
                            self.assertLess(tab.buffer(g,join_style=2).symmetric_difference(hole).area,1e-7)
                            part=e.parts[5 if j<15 else 9]
                            center=np.r_[np.array(tab.centroid.coords[0])-arr.xyz[i-1,:2],d.height]
                            local=part.basis.T@center
                            self.assertAlmostEqual(local[2],0,places=7)
                            self.assertAlmostEqual(abs(local[0]),d.pcb/2+d.foil+.08+d.wing/2,places=7)

    def test_gui(self):
        from gui.rf_circuit import Designer
        from tests.qt_support import application,create_test_window,dispose_window
        app=application()
        with TemporaryDirectory() as tmp:
            w=create_test_window(dict(default_project_dir=tmp,cst_install_dir=tmp,python_api_paths=[]))
            d=Designer(w)
            try:
                for rows in PRESETS.values():
                    d.restore(Ladder(rows))
                    self.assertTrue(d.actions[-1].isEnabled(),d.status.text())
                    self.assertEqual(d.rows(),rows)
                d.add(('SC',2,0))
                d.move(-1)
                self.assertEqual(d.rows()[-2][0],'SC')
                d.move(0)
                self.assertEqual(d.rows(),rows)
                d.fields['low'].setValue(8)
                self.assertFalse(d.actions[-1].isEnabled())
            finally:
                d.close()
                dispose_window(w)
