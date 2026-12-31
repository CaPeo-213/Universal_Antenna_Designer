from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from shapely import LineString
from antennas.arrays import output,model,feed
from antennas.arrays.station import Station,SHAPES
from antennas.mimo import Design
from antennas.dual import Dual
from materials.rf import dielectric
from materials.metals import METALS
from simulation.divider import Divider


class Fit(TestCase):
    def test_interlock(self):
        for shape in SHAPES:
            for t,c,gap in [(.8,.035,0),(.762,.018,.05),(1.6,.07,.1)]:
                d=Station(shape=shape,pcb=t,foil=c,fit=gap,straight=True,auto_cut=True,tongue=.8 if t==1.6 else 1.6)
                e=d.element()
                stop=d.height-d.joint
                for j,sign in [(5,-1),(9,1)]:
                    board=e.parts[j].profile
                    occupied=board.intersection(LineString([(0,0),(0,d.height)]))
                    self.assertAlmostEqual(occupied.length,d.joint if j==5 else stop)
                    z=stop+sign
                    void=LineString([(-2,z),(2,z)]).difference(board)
                    self.assertAlmostEqual(void.length,t+c+2*gap)
                    self.assertAlmostEqual(void.centroid.x,sign*c/2)
                    self.assertEqual(len(e.parts[0].profile.interiors),4)

    def test_legacy(self):
        self.assertAlmostEqual(Station.from_record({'slot':1.1}).slit,.835)
        self.assertEqual(Station.from_record({'slot':1.21}).slit,1.21)
        self.assertEqual(Station.from_record({'slot':1.1,'joint':3.75}).slit,1.1)
        with self.assertRaises(ValueError):
            Station(joint=1).element()

    def test_layers(self):
        a,_=feed.default()
        d=Station(reflector_x=436,metal='Gold',balun_metal='Silver',
                  reflector_metal='Aluminum',balun_substrate='Rogers RO4350B')
        code=dict(feed.plan(a,d.element(),feed.Feed(metal='Brass')).steps)
        for part,name in [('E1_B1','Array_Gold'),('E1_B5','Balun_Substrate'),
                          ('E1_B8','Balun_Silver'),('Reflector_0','Reflector_Aluminum'),
                          ('Tree_P45','Feed_Brass')]:
            self.assertIn('UAD_'+name,code[part])
        self.assertIn('3.48',code['Balun laminate'])
        self.assertIn('4.3',code['Array materials'])

    def test_mimo_and_array(self):
        d=Design(metal='Silver',substrate='Rogers RO4350B')
        self.assertIn('3.48',output.macro(d.plan()))
        a,e=d.build()
        with TemporaryDirectory() as tmp:
            import json
            p=Path(tmp)/'a.json'
            p.write_text(json.dumps(output.recipe(a,e)))
            a,e=output.load(p)
            self.assertEqual(e.metal,'Silver')
            self.assertEqual(e.data['epsilon_r'],3.48)
        self.assertIn('DualGround_Aluminum',output.macro(Dual(reflector_metal='Aluminum').plan()))

    def test_air(self):
        self.assertEqual(dielectric('Air'),(1,0))
        self.assertAlmostEqual(feed.Feed(er=1,loss=0).dimensions()[5],1)
        for m in METALS:
            job=Divider(er=1,loss=0,metal=m).plan()
            self.assertIn(m,dict(job.steps)['Divider'])

    def test_thick_cut(self):
        with self.assertRaisesRegex(ValueError,'tách cánh'):
            Station(pcb=1.6,foil=.07,fit=.1,auto_cut=True).element()
