"""Two independent linear polarizations. All lengths in mm."""
from dataclasses import dataclass, asdict
from pathlib import Path
import json
import math
import numpy as np
from shapely import box
from shapely.affinity import rotate
from antennas.arrays.element import Element, Prism, slanted
from antennas.arrays.model import Array
from antennas.arrays import output


@dataclass(frozen=True)
class Dual:
    patch: bool = False
    low: float = 3.6
    f: float = 3.8
    high: float = 4.
    side: float = 90
    wall: float = 12
    lift: float = 19.7
    scale: float = 1.
    er: float = 4.3
    h: float = .762
    loss: float = .02
    feed: float = .18
    z: float = 50
    load: float = 75
    effective: float = 2.7

    metal: str="PEC"
    reflector_metal: str="PEC"

    def build(self):
        if not all(math.isfinite(x) for k,x in asdict(self).items() if k not in ("metal","reflector_metal")) or not (
                0 < self.low < self.f < self.high and min(self.side,self.lift,self.h,self.z,self.load,self.scale)>0
                and self.wall>=0 and self.er>=1 and self.effective>=1 and 0<=self.loss<1 and 0<self.feed<.5):
            raise ValueError("Kiểm tra kích thước, vật liệu và dải tần.")
        r=self.side/2
        parts=[Prism(box(-r,-r,r,r),-.5,.5)]
        if self.wall:
            for k in range(4):
                parts.append(Prism(rotate(box(-r,-r,r-.5,-r+.5),90*k,origin=(0,0)),0,self.wall))
        ground_count=len(parts)
        if self.patch:
            # Fixed-point estimate for a square resonator including edge extension.
            length=299.792458/(2*self.f*np.sqrt(self.er))
            for _ in range(12):
                u=length/self.h
                if u<=0:
                    raise ValueError("Đế quá dày cho mẫu patch.")
                ee=(self.er+1)/2+(self.er-1)/2/np.sqrt(1+12/u)
                dl=.412*self.h*(ee+.3)*(u+.264)/((ee-.258)*(u+.8))
                length=299.792458/(2*self.f*np.sqrt(ee))-2*dl
            length*=self.scale
            if length<=0 or r<=.5+length/np.sqrt(2):
                raise ValueError("Kiểm tra độ dày đế hoặc tăng cạnh mặt đất.")
            parts.extend([Prism(box(.5-r,.5-r,r-.5,r-.5),0,self.h,True),
                          Prism(rotate(box(-length/2,-length/2,length/2,length/2),45,origin=(0,0)),self.h,.035)])
            d=length*self.feed/np.sqrt(2)
            ports=np.array([[[d,y,0],[d,y,self.h]] for y in (d,-d)])
        else:
            dip=slanted(self.f/self.scale)
            for p in dip.parts:
                p.offset=p.offset+np.array([0,0,self.lift])
            ports=dip.ports+[0,0,self.lift]
            parts.extend(dip.parts)
            v=np.vstack([p.vertices for p in dip.parts])
            if abs(v[:,:2]).max()>=r-.5 or v[:,2].min()<=0:
                raise ValueError("Tăng kích thước reflector hoặc chiều cao dipole.")
        return Element('dual182',parts,ports,dict(frequency_ghz=self.f,epsilon_r=self.er,tan_delta=self.loss,ground_count=ground_count,reflector_metal=self.reflector_metal),self.metal)

    def match(self):
        return math.sqrt(self.z*self.load),299.792458/(4*self.f*math.sqrt(self.effective))

    def plan(self):
        e=self.build()
        a=Array(dict(frequency=self.f,ohms=self.z),np.zeros((1,3)),np.eye(3)[None],np.ones((1,2,2)),299.792458/self.f)
        job=output.project(a,e)
        job.record=dict(format='dual182',design=asdict(self))
        job.steps=[(k,f'Solver.FrequencyRange "{self.low}", "{self.high}"' if k=='Band GHz' else v) for k,v in job.steps]
        job.steps.append(('P45 and M45','With Solver\n .CalculationType "TD-S"\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
        from simulation.setup import AxialPlan
        from farfield.engine import Plan
        base=AxialPlan("dual",self.low,self.high,self.f,self.z,"Z",*e.ports[0],False)
        job.steps.append(Plan(base,"").blocks()[4])
        return job

    def export(self,path):
        job=self.plan()
        path=Path(path)
        path.mkdir(parents=True,exist_ok=False)
        (path/'dual.json').write_text(json.dumps(job.record,indent=2),encoding='utf8')
        (path/'dual.bas').write_text(output.macro(job),encoding='utf8')
        np.savetxt(path/'ports.csv',self.build().ports.reshape(2,6),delimiter=',',header='x1,y1,z1,x2,y2,z2',comments='')
        return path
