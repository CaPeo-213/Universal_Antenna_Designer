from unittest import TestCase
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
from shapely import affinity
from antennas.arrays import balun_xy as xy,output,feed,model
from antennas.arrays.station import Station,SHAPES


class TestFit1871(TestCase):
    def test_xy(self):
        for n in (1,8):
            arr=model.build(dict(nx=n,dx=48,unit='mm'),2)
            for shape in SHAPES:
                for t,c,g,straight in ((.8,.035,.08,False),(.762,.018,0,True),(1.6,.07,.1,False)):
                    d=Station(shape,pcb=t,foil=c,clearance=g,straight=straight,
                              auto_cut=True,tongue=.8 if t>1 else 1.6,reflector_x=436)
                    e=d.element()
                    job=output.project(arr,e)
                    self.assertEqual(len(job.balun_rows),4*n)
                    self.assertLess(max(max(row[-3:-1]) for row in job.balun_rows),1e-7)
                    byname=dict(job.steps)
                    for i in range(1,n+1):
                        for j in range(5,13):
                            key=f'E{i}_B{j}'
                            codes=[byname[key]]
                            codes.extend(v for k,v in job.steps if k.startswith(key+'_Slice'))
                            volume=0
                            for k,code in enumerate(codes):
                                poly,lo,hi=xy._read(code)
                                volume+=poly.area*(hi-lo)
                                if k:
                                    self.assertIn('Solid.Add "UAD_Array:'+key+'"',code)
                            self.assertAlmostEqual(volume,e.parts[j].profile.area*e.parts[j].height,places=6)

    def test_reject_shift(self):
        arr=model.build(dict(nx=1,dx=48,unit='mm'),2)
        e=Station(auto_cut=True).element()
        job=output.project(arr,e)
        for key in ('E1_B5','E1_B9','E1_B13','E1_B16','E1_B0_C0'):
            steps=[(k,v.replace('.Origin "0",','.Origin "0.8",') if k==key else v) for k,v in job.steps]
            with self.assertRaises(ValueError):
                xy.audit(steps,arr,e)
        e.parts[13].profile=affinity.translate(e.parts[13].profile,xoff=.8)
        with self.assertRaises(ValueError):
            xy.validate(e)

    def test_no_tab(self):
        arr=model.build(dict(nx=1,dx=48,unit='mm'),2)
        job=output.project(arr,Station().element())
        self.assertEqual(job.balun_rows,[])
        self.assertIn('E1_B9_Slice1',dict(job.steps))

    def test_feed(self):
        a,_=feed.default()
        e=Station(auto_cut=True,reflector_x=436).element()
        with TemporaryDirectory() as tmp:
            root=Path(tmp)/'export'
            feed.export(root,a,e,feed.Feed())
            with (root/'balun_fit.csv').open(encoding='utf-8-sig') as f:
                self.assertEqual(len(list(csv.DictReader(f))),32)
            text=(root/'feed.bas').read_text()
            self.assertEqual(text.count('With DiscretePort'),2)
            self.assertIn('Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B16"',text)
