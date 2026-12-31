from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import MagicMock
import numpy as np
from shapely import LineString, Point
from antennas.arrays.station import Station, SHAPES
from cst_engine.pdf_generation import submit
from results.mimo import Network
from simulation.coupler import Circuit, KINDS, macro, metrics, save


class RF186(TestCase):
    def test_cross_sections(self):
        for shape in SHAPES:
            for t,c,g in [(.8,.035,0),(.762,.018,.04),(1.6,.07,.1)]:
                d=Station(shape=shape,pcb=t,foil=c,fit=g,auto_cut=True,tongue=.8)
                parts=d.element().parts
                for j,sign,drop in [(5,-1,5.5),(9,1,2)]:
                    for z,extra in [(d.height-d.joint+sign*.5,0),(d.height-drop,c)]:
                        void=LineString([(-2,z),(2,z)]).difference(parts[j].profile)
                        self.assertAlmostEqual(void.length,t+2*g+extra)
                        self.assertAlmostEqual(void.centroid.x,sign*extra/2)

    def test_templates(self):
        for k in KINDS:
            d=Circuit(k)
            board,cu,ports,r,_=d.layout()
            n=4 if k in ('edge','branch','ring') else 3
            self.assertEqual(len(set(ports)),n)
            self.assertTrue(all(board.contains(p) for p in cu))
            if k=='edge':
                self.assertAlmostEqual(cu[0].distance(cu[1]),d.gap)
            if r:
                for x,y,_ in r[:2]:
                    self.assertTrue(cu[0].contains(Point(x,y)))
            v=macro(d.plan())
            self.assertEqual(v.count('With DiscretePort'),n)
            self.assertEqual(v.count('With LumpedElement'),int(k in ('wilkinson','hybrid')))
            self.assertEqual(v.count('Solid.Subtract'),int(k in ('ring','branch','hybrid')))

    def test_custom(self):
        d=Circuit('wilkinson',metal='Silver',delay=23,length=13,width=.9,arm=.6,resistance=120)
        self.assertEqual(d.layout()[-1]['extra_delay_mm'],23)
        code=macro(d.plan())
        self.assertIn('Silver',code)
        self.assertIn('.SetR "120"',code)

    def test_invalid(self):
        for d in (Circuit('edge',gap=0),Circuit(h=0),Circuit('tee',delay=.1),Circuit(span=.01)):
            with self.assertRaises(ValueError):
                d.plan()

    def test_submit(self):
        engine=MagicMock()
        env=engine.controller.require_connection.return_value
        def new_project():
            project=MagicMock()
            project.save.side_effect=lambda path,**kw:Path(path).write_text("mock")
            return project
        env.new_mws.side_effect=new_project
        with TemporaryDirectory() as tmp:
            for k in KINDS:
                path=Path(tmp)/(k+'.cst')
                submit(engine,Circuit(k).plan(),path,tmp,save_record=save)
                self.assertTrue(path.exists())
        self.assertEqual(env.new_mws.call_count,len(KINDS))

    def test_gui_network(self):
        from gui.coupler import Designer
        from tests.qt_support import application,create_test_window,dispose_window
        app=application()
        with TemporaryDirectory() as tmp:
            w=create_test_window(dict(default_project_dir=tmp,cst_install_dir=tmp,python_api_paths=[]))
            d=Designer(w)
            try:
                for k in KINDS:
                    d.restore(Circuit(k))
                    self.assertTrue(d.send.isEnabled(),d.status.text())
                    n=len(d.active.layout()[2])
                    s=np.zeros((2,n,n),complex)
                    s[0,1,0],s[0,2,0]=.5,.25j
                    net=Network([4,5],s,'mock',50)
                    d.inspect_network(net)
                    phase,diff=metrics(net,k)
                    self.assertAlmostEqual(phase[0],90)
                    self.assertAlmostEqual(diff[0],20*np.log10(2))
                    self.assertTrue(np.isnan(phase[1]))
                    self.assertEqual(d.tabs.currentIndex(),1)
            finally:
                d.close()
                dispose_window(w)
