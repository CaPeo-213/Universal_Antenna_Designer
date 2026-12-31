"""Lossless 3-port Wilkinson with two output impedance transformers."""
import json
import math
from dataclasses import dataclass,asdict
from pathlib import Path
from uuid import uuid4

import numpy as np
from shapely import box, LineString, union_all
from shapely.geometry.polygon import orient
from antennas.arrays.output import extrude,macro,xyzstr
from cst_engine.pdf_generation import material,BuildPlan
from materials.metals import metal_block
from simulation.microstrip import Spec,line,synth
from simulation.setup import AxialPlan


@dataclass(frozen=True)
class Divider:
    f:float=4.2
    share:float=50
    z:float=50
    er:float=3.55
    loss:float=.0027
    h:float=.508
    t:float=.035
    lead:float=5
    pitch:float=4
    margin:float=3
    resistor:float=0
    w2:float=0
    l2:float=0
    w3:float=0
    l3:float=0
    wm2:float=0
    lm2:float=0
    wm3:float=0
    lm3:float=0

    metal: str="Copper"

    def design(self):
        if any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=5000 for k,x in asdict(self).items() if k!="metal"):
            raise ValueError("Thông số không hợp lệ.")
        if not (0.1<=self.f<=60 and 5<=self.share<=95 and 10<=self.z<=150 and 1<=self.er<=30
                and self.loss<1 and min(self.lead,self.h,self.t,self.pitch,self.margin)>.001):
            raise ValueError("Kiểm tra f, Z, vật liệu và công suất P2 từ 5 đến 95%.")
        k=math.sqrt((100-self.share)/self.share)
        res=self.resistor or self.z*(k+1/k)
        spec=Spec(er=self.er,h=self.h,t=self.t)
        def section(target,w=0,length=0):
            w=w or synth(target,self.f*1000,spec)[0]
            z,ee=line(w,self.er,self.h,self.t)
            return dict(width=w,length=length or 299.792458/(4*self.f*math.sqrt(ee)),z=z,eff=ee)
        sections=[section(self.z,length=self.lead)]
        for factor,w,l,wm,lm in [(k,self.w2,self.l2,self.wm2,self.lm2),(1/k,self.w3,self.l3,self.wm3,self.lm3)]:
            sections.extend([section(self.z*math.sqrt(factor*(1+factor**2)),w,l),
                             section(self.z*math.sqrt(factor),wm,lm)])
        return sections,res

    def layout(self):
        sections,res=self.design()
        w=sections[0]['width']
        dy=self.pitch/2
        widest=max(s['width'] for s in sections)
        if dy<=widest*.55 or self.lead<=widest or self.margin<.1:
            raise ValueError("Tăng khoảng cách hai nhánh, chiều dài đầu cổng hoặc lề.")
        pieces=[box(-self.lead,-w/2,0,w/2)]
        pads=[]
        ports=[(-self.lead,0)]
        for s,j in [(1,1),(-1,3)]:
            a,b=sections[j:j+2]
            x=a['length']-dy
            y=s*dy
            end=x+b['length']
            if min(x,b['length'])<=widest:
                raise ValueError("Nhánh quá ngắn cho góc gấp. Giảm khoảng cách hoặc tăng chiều dài.")
            pieces.extend([LineString([(0,0),(0,y),(x,y)]).buffer(a['width']/2,cap_style=2,join_style=2),
                box(x,y-b['width']/2,end,y+b['width']/2),
                box(end,y-w/2,end+self.lead,y+w/2)])
            pads.append((x,y))
            ports.append((end+self.lead,y))
        copper=union_all(pieces).simplify(1e-9,preserve_topology=True)
        if copper.geom_type!='Polygon' or not copper.is_valid or copper.interiors:
            raise ValueError("Đường cấp chồng hoặc bị hở.")
        x0,y0,x1,y1=copper.bounds
        board=box(x0-self.margin,y0-self.margin,x1+self.margin,y1+self.margin)
        return board,copper,pads,ports

    def response(self):
        # ABCD equations with a current unknown at the output end of each line.
        # Nodes 0..2 external ports, 3 tee, 4/5 resistor, 6/7 end of transformers.
        sections,r=self.design()
        edges=[(0,3,0),(3,4,1),(4,6,2),(3,5,3),(5,7,4),(6,1,0),(7,2,0)]
        f=np.linspace(.65,1.35,281)*self.f
        A=np.zeros((len(f),15,15),complex)
        B=np.zeros((len(f),15,3),complex)
        for i in range(3):
            A[:,i,i]=1/self.z
            B[:,i,i]=2/self.z
        for i,j in [(4,5),(5,4)]:
            A[:,i,i]+=1/r
            A[:,i,j]-=1/r
        for m,(i,j,key) in enumerate(edges,8):
            d=sections[key]
            angle=2*np.pi*f*d['length']*math.sqrt(d['eff'])/299.792458
            c,s=np.cos(angle),1j*np.sin(angle)
            A[:,m,i]=1
            A[:,m,j]=-c
            A[:,m,m]=-s*d['z']
            A[:,i,j]+=s/d['z']
            A[:,i,m]+=c
            A[:,j,m]-=1
        return f,np.linalg.solve(A,B)[:,:3,:]-np.eye(3)

    def record(self):
        return dict(format='uad-wilkinson-185',design=asdict(self))

    def plan(self):
        board,copper,pads,ports=self.layout()
        _,res=self.design()
        metal,block=metal_block("Wilkinson",self.metal)
        steps=[("Materials",material(dict(epsilon_r=self.er,tan_delta=self.loss,frequency_ghz=self.f))+'\n'+block)]
        for name,poly,z,height,medium in [('Ground',board,-self.t,self.t,metal),
                ('Board',board,0,self.h,'UAD_PDF_Dielectric'),('Divider',copper,self.h,self.t,metal)]:
            steps.append((name,extrude(name,orient(poly,sign=1).exterior,[0,0,z],np.eye(3),height,medium)))
        for i,(x,y) in enumerate(ports,1):
            plan=AxialPlan('divider',.65*self.f,1.35*self.f,self.f,self.z,'Z',(x,y,0),(x,y,self.h),False)
            if i==1:
                steps.extend(plan.blocks()[:3])
            steps.append((f'P{i}',plan.blocks()[3][1].replace('.PortNumber "1"',f'.PortNumber "{i}"')))
        a,b=[xyzstr([x,y,self.h+self.t]) for x,y in pads]
        steps.append(('Riso',f'''With LumpedElement
 .Reset
 .SetName "Riso"
 .SetType "RLCSerial"
 .SetR "{res:.12g}"
 .SetL "0"
 .SetC "0"
 .SetP1 "False", {a}
 .SetP2 "False", {b}
 .SetRadius "0"
 .Create
End With'''))
        steps.append(('All ports','With Solver\n .CalculationType "TD-S"\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
        return BuildPlan(self.record(),steps,1,0,False)

    def export(self,folder):
        job=self.plan()
        f,s=self.response()
        sections,res=self.design()
        folder=Path(folder)
        folder.mkdir(parents=True,exist_ok=False)
        (folder/'divider.json').write_text(json.dumps(self.record(),indent=2),encoding='utf8')
        (folder/'divider.bas').write_text(macro(job),encoding='utf8')
        (folder/'dimensions.json').write_text(json.dumps(dict(R_ohm=res,sections=dict(zip(
            ['lead','arm2','match2','arm3','match3'],sections))),indent=2),encoding='utf8')
        with (folder/'ideal.s3p').open('w',encoding='ascii') as out:
            print('# GHz S RI R',self.z,file=out)
            for freq,matrix in zip(f,s):
                for i,row in enumerate(matrix):
                    print(freq if not i else '',*[v for x in row for v in (x.real,x.imag)],file=out)
        return folder


def save(directory,data):
    root=Path(directory)
    root.mkdir(parents=True,exist_ok=True)
    path=root/('divider_'+uuid4().hex[:10]+'.json')
    path.write_text(json.dumps(data,indent=2),encoding='utf8')
    return path
