"""Reciprocal two-port ladder, GHz/mm, nH and pF. Layout and EM share one route."""
from dataclasses import dataclass, asdict
from pathlib import Path
import json
import numpy as np
from shapely import box,union_all
from shapely.geometry.polygon import orient
from antennas.arrays.output import extrude,macro,xyzstr
from cst_engine.pdf_generation import material,BuildPlan
from materials.metals import METALS,metal_block
from results.mimo import Network,db
from simulation.microstrip import Spec,synth,line
from simulation.setup import AxialPlan

LABELS={'SR':'R nối tiếp · Ω','SL':'L nối tiếp · nH','SC':'C nối tiếp · pF',
        'PR':'R xuống mass · Ω','PL':'L xuống mass · nH','PC':'C xuống mass · pF',
        'TL':'Microstrip · mm'}
PRESETS={
    'Thông thấp LC':[('SL',3.3,0),('PC',2.7,0),('SL',3.3,0)],
    'Thông cao LC':[('SC',1.3,0),('PL',1.8,0),('SC',1.3,0)],
    'Thông dải LC':[('SL',4,0),('SC',1.1,0),('PL',2,0),('PC',2.2,0)],
    'Suy hao π ≈ 6 dB • 50 Ω':[('PR',150.476,0),('SR',37.352,0),('PR',150.476,0)],
    'Phối hợp chữ L':[('SL',2.2,0),('PC',1,0)],
    'Đường vi dải':[('TL',20,0)],
    'Lọc trở kháng bậc thang':[('TL',6,.35),('TL',5,3),('TL',6,.35)]
}


@dataclass
class Ladder:
    rows:list
    low:float=.1
    high:float=6
    points:int=601
    z:float=50
    er:float=3.55
    loss:float=.0027
    h:float=.508
    t:float=.035
    metal:str='Copper'
    width:float=0
    lead:float=3
    pad:float=1
    gap:float=.6
    margin:float=3
    include_pads:bool=True

    def route(self):
        if not (1<=len(self.rows)<=64 and type(self.points)==int and 3<=self.points<=5001
                and .001<=self.low<self.high<=100 and 1<=self.er<=1000 and 0<=self.loss<1
                and 1<=self.z<=500 and self.metal in METALS and type(self.include_pads)==bool
                and 0<=self.width<=100 and all(.001<=v<=100 for v in
                (self.h,self.t,self.lead,self.pad,self.gap,self.margin))):
            raise ValueError("Kiểm tra dải quét, vật liệu và số phần tử (1–64).")
        w=self.width or synth(self.z,500*(self.low+self.high),Spec(er=self.er,h=self.h,t=self.t))[0]
        seq=[]
        x=0.
        def push(kind,val,length,width):
            nonlocal x
            seq.append((kind,val,x,x+length,width))
            x+=length
        push('pad',0,self.lead,w)
        for kind,val,wide in self.rows:
            if kind not in LABELS or not 0<val<=1e6 or not 0<=wide<=100:
                raise ValueError("Giá trị linh kiện phải dương và W không âm.")
            if kind=='TL':
                if val>2000:
                    raise ValueError("Đường truyền vượt 2000 mm.")
                push(kind,val,val,wide or w)
            else:
                push('pad',0,self.pad,w)
                push(kind,val,self.gap if kind[0]=='S' else 0,w)
                push('pad',0,self.pad,w)
        push('pad',0,self.lead,w)
        return seq

    def simulate(self):
        seq=self.route()
        f=np.linspace(self.low,self.high,self.points)
        omega=2*np.pi*f*1e9
        sigma=METALS[self.metal]
        # Cascade reciprocal scattering matrices, avoiding long ABCD products.
        a,b,c=0j,1+0j,0j
        for kind,val,x,y,w in seq:
            if kind=='pad' and not self.include_pads:
                continue
            if kind in ('TL','pad'):
                z,eff=line(w,self.er,self.h,self.t)
                beta=omega*np.sqrt(eff)/299792458
                rs=np.sqrt(np.pi*f*1e9*4e-7*np.pi/sigma) if sigma else 0
                alpha=beta*self.loss/2+rs/(z*w*.001)
                p=np.exp(-(alpha+1j*beta)*(y-x)*.001)
                r=(z-self.z)/(z+self.z)
                den=1-r*r*p*p
                u=r*(1-p*p)/den
                v=(1-r*r)*p/den
            else:
                z={'L':1j*omega*val*1e-9,'C':1/(1j*omega*val*1e-12),'R':val}[kind[1]]
                q=z/self.z if kind[0]=='S' else self.z/z
                v=2/(2+q)
                u=(1-v) if kind[0]=='S' else (v-1)
            den=1-c*u
            a,b,c=a+b*b*u/den,b*v/den,u+v*v*c/den
        s=np.empty((len(f),2,2),complex)
        s[:,0,0],s[:,1,0],s[:,0,1],s[:,1,1]=a,b,b,c
        return Network(f,s,'UAD 1.9.4',self.z)

    def record(self):
        return dict(format='uad-rf-187',design=asdict(self))

    def layout(self):
        seq=self.route()
        tracks=union_all([box(x,-w/2,y,w/2) for k,_,x,y,w in seq if k in ('TL','pad')])
        polys=list(tracks.geoms) if tracks.geom_type=='MultiPolygon' else [tracks]
        board=box(-self.margin,tracks.bounds[1]-self.margin,
                                            seq[-1][3]+self.margin,tracks.bounds[3]+self.margin)
        return board,polys,seq

    def plan(self):
        board,polys,seq=self.layout()
        # Validate the copper shapes used for extrusion, before any CST calls.
        from shapely.geometry import Point
        def pad(x):
            matches=[i for i,poly in enumerate(polys) if poly.covers(Point(x,0))]
            if len(matches)!=1:
                raise ValueError(f'Đầu nối tại x={x:g} mm thiếu pad hoặc trùng vùng đồng.')
            return matches[0]
        pad(0)
        pad(seq[-1][3])
        for k,_,x,y,_ in seq:
            if k.startswith('S') and pad(x)==pad(y):
                raise ValueError(f'{k} bị nối tắt qua đường đồng.')
            if k.startswith('P'):
                pad(y)
                if x!=y or not board.covers(Point(x,0)):
                    raise ValueError(f'{k} không nối thẳng xuống mass.')
        metal,block=metal_block("Circuit187",self.metal)
        steps=[('Materials',material(dict(epsilon_r=self.er,tan_delta=self.loss,
               frequency_ghz=(self.low+self.high)/2))+'\n'+block)]
        def solid(name,p,z,thickness,medium):
            ring=orient(p.simplify(1e-10),sign=1).exterior
            steps.append((name,extrude(name,ring,[0,0,z],np.eye(3),thickness,medium)))
        solid('Ground',board,-self.t,self.t,metal)
        solid('Laminate',board,0,self.h,'UAD_PDF_Dielectric')
        for i,p in enumerate(polys):
            solid('Trace'+str(i+1),p,self.h,self.t,metal)
        i=0
        for k,val,x,y,w in seq:
            if k in ('TL','pad'):
                continue
            i+=1
            name=k+str(i)
            r,l,c=(val if k[1]=='R' else 0,val*1e-9 if k[1]=='L' else 0,val*1e-12 if k[1]=='C' else 0)
            start=(x,0,self.h if k[0]=='S' else 0)
            end=(y,0,self.h)
            steps.append((name,f'''With LumpedElement
 .Reset
 .SetName "{name}"
 .SetType "RLCSerial"
 .SetR "{r:.12g}"
 .SetL "{l:.12g}"
 .SetC "{c:.12g}"
 .SetP1 "False", {xyzstr(start)}
 .SetP2 "False", {xyzstr(end)}
 .SetRadius "0"
 .Create
End With'''))
        for i,x in enumerate((0,seq[-1][3]),1):
            blocks=AxialPlan('rf',self.low,self.high,(self.low+self.high)/2,self.z,'Z',
                             (x,0,0),(x,0,self.h),False).blocks()
            if i==1:
                steps.extend(blocks[:3])
            steps.append((f'Port {i}',blocks[3][1].replace('.PortNumber "1"',f'.PortNumber "{i}"')))
        steps.append(('All ports','With Solver\n .CalculationType "TD-S"\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
        return BuildPlan(self.record(),steps,len(polys),0,False)

    def export(self,root):
        net=self.simulate()
        code=macro(self.plan())
        root=Path(root)
        root.mkdir(parents=True,exist_ok=False)
        (root/'rf.json').write_text(json.dumps(self.record(),indent=2),encoding='utf8')
        (root/'rf.bas').write_text(code,encoding='utf8')
        cols=[net.f]
        for i,j in [(0,0),(1,0),(0,1),(1,1)]:
            s=net.s[:,i,j]
            cols.extend([s.real,s.imag])
        np.savetxt(root/'rf.s2p',np.column_stack(cols),header=f'# GHz S RI R {self.z:g}',comments='')
        np.savetxt(root/'rf.csv',np.column_stack([net.f,db(net.s[:,0,0]),db(net.s[:,1,0]),
            db(net.s[:,1,1]),np.angle(net.s[:,1,0],deg=True)]),delimiter=',',
            header='GHz,S11_dB,S21_dB,S22_dB,phase21_deg',comments='')
        return root
