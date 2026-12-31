"""Planar three/four port templates. Lengths in mm, f in GHz."""
from dataclasses import dataclass,asdict
import math,json
from pathlib import Path
from uuid import uuid4
import numpy as np
from shapely import LineString,Point,box,union_all
from shapely.geometry.polygon import orient
from antennas.arrays.output import extrude,macro,xyzstr
from cst_engine.pdf_generation import material,BuildPlan
from simulation.microstrip import Spec,synth,line
from simulation.setup import AxialPlan
from materials.metals import metal_block

KINDS={'branch':'Coupler • Branch-line 90°','ring':'Coupler • Rat-race 180°',
       'edge':'Coupler • Ghép cạnh','hybrid':'Balun • Rat-race có tải',
       'tee':'Balun • Chữ T và đường trễ','wilkinson':'Balun • Wilkinson và đường trễ'}


@dataclass(frozen=True)
class Circuit:
    kind:str='branch'
    f:float=4.2
    z:float=50
    er:float=3.55
    loss:float=.0027
    h:float=.508
    t:float=.035
    metal:str='Copper'
    lead:float=6
    margin:float=3
    width:float=0
    arm:float=0
    length:float=0
    span:float=0
    gap:float=.25
    delay:float=0
    resistance:float=0

    def layout(self):
        if self.kind not in KINDS or any(type(v) not in (int,float) or not math.isfinite(v) or not 0<=v<=5000
                for k,v in asdict(self).items() if k not in ('kind','metal')):
            raise ValueError("Thông số không hợp lệ.")
        if not (.1<=self.f<=60 and 10<=self.z<=150 and 1<=self.er<=1000 and self.loss<1 and min(self.h,self.t,self.lead,self.margin)>0):
            raise ValueError("Kiểm tra vật liệu, kích thước và tần số.")
        kind=self.kind
        spec=Spec(er=self.er,h=self.h,t=self.t)
        def size(z,manual):
            width=manual or synth(z,self.f*1000,spec)[0]
            actual,eff=line(width,self.er,self.h,self.t)
            return width,actual,299.792458/(4*self.f*math.sqrt(eff))
        w,z,q=size(self.z,self.width)
        factor={'branch':1/math.sqrt(2),'edge':1}.get(kind,math.sqrt(2))
        a,za,qa=size(self.z*factor,self.arm)
        L=self.length or qa
        D=self.lead
        M=max(a,w)
        if min(D,L)<=M:
            raise ValueError("Tăng đoạn cổng hoặc chiều dài nhánh.")
        dims=dict(W_port_mm=w,Z_port_ohm=z,W_arm_mm=a,Z_arm_single_ohm=za,L_quarter_mm=L)
        tracks=[]
        ports=[]
        resistor=None
        def route(points,width):
            tracks.append(LineString(points).buffer(width/2,cap_style=2,join_style=2))
        def port(x,y,dx,dy):
            end=(x+D*dx,y+D*dy)
            route([(x,y),end],w)
            ports.append(end)
        if kind=='branch':
            H=self.span or q
            if H<=M:
                raise ValueError("Nhánh đứng quá ngắn.")
            dims['H_mm']=H
            for y in (0,H):
                route([(0,y),(L,y)],a)
            for x in (0,L):
                route([(x,0),(x,H)],w)
            port(0,H,-1,0)
            port(L,H,1,0)
            port(L,0,1,0)
            port(0,0,-1,0)
        elif kind in ('ring','hybrid'):
            radius=3*L/math.pi
            if radius<1.6*M:
                raise ValueError("Tăng bán kính vòng hoặc giảm bề rộng.")
            dims['radius_mm']=radius
            tracks.append(Point(0,0).buffer(radius+a/2,quad_segs=32).difference(
                Point(0,0).buffer(radius-a/2,quad_segs=32)))
            for i in [0,1,3,2]:
                angle=math.pi*(i/3+.25)
                x,y=math.cos(angle),math.sin(angle)
                if kind=='hybrid' and i==2:
                    pos=(radius*x,radius*y)
                    resistor=(*[(*pos,h) for h in (0,self.h)],self.resistance or self.z)
                else:
                    port(radius*x,radius*y,x,y)
        elif kind=='edge':
            if self.gap<=0:
                raise ValueError("Khe ghép phải dương.")
            dims['gap_mm']=self.gap
            for sign in (1,-1):
                y=sign*(a+self.gap)/2
                route([(0,y),(L,y)],a)
                for x in (0,L):
                    port(x,y,0,sign)
            # P1 left top, P2 right top, P3 left bottom, P4 right bottom
        else:
            dy=(self.span or max(3*w,2*a))/2
            delta=self.delay or 2*q
            if dy<=M/2 or L-dy<=M or delta<=2*w:
                raise ValueError("Kiểm tra khoảng cách nhánh, chiều dài và đường trễ.")
            x=L-dy
            extension=max(D,4*w)
            port(0,0,-1,0)
            for sign in (1,-1):
                y=dy*sign
                route([(0,0),(0,y),(x,y)],a)
                path=[(x,y)]
                if sign<0:
                    b=x+extension/4
                    c=x+3*extension/4
                    path.extend([(b,y),(b,y-delta/2),(c,y-delta/2),(c,y)])
                path.append((x+extension,y))
                route(path,w)
                ports.append(path[-1])
            if kind=='wilkinson':
                resistor=((x,dy,self.h+self.t),(x,-dy,self.h+self.t),self.resistance or 2*self.z)
            dims.update(spacing_mm=2*dy,extra_delay_mm=delta,output_lead_mm=extension)
        cu=union_all(tracks).simplify(1e-8,preserve_topology=True)
        parts=list(cu.geoms) if cu.geom_type=='MultiPolygon' else [cu]
        if (not cu.is_valid or len(parts)!=(2 if kind=='edge' else 1)
            or sum(len(p.interiors) for p in parts)!=(1 if kind in ('branch','ring','hybrid') else 0)
            or any(cu.distance(Point(p))>1e-7 for p in ports)):
            raise ValueError("Đường đồng chạm nhau hoặc bị đứt. Chỉnh W, L và khoảng cách.")
        if resistor:
            dims['R_ohm']=resistor[-1]
        x,y,u,v=cu.bounds
        m=self.margin
        board=box(x-m,y-m,u+m,v+m)
        dims.update(board_X_mm=u-x+2*m,board_Y_mm=v-y+2*m)
        return board,parts,ports,resistor,dims

    def record(self):
        return dict(format='uad-coupler-186',design=asdict(self))

    def plan(self):
        board,cu,ports,resistor,_=self.layout()
        metal,block=metal_block("RF186",self.metal)
        steps=[("RF materials",material(dict(epsilon_r=self.er,tan_delta=self.loss,frequency_ghz=self.f))+'\n'+block)]
        def solid(name,poly,z,h,medium):
            poly=orient(poly,sign=1)
            steps.append((name,extrude(name,poly.exterior,[0,0,z],np.eye(3),h,medium)))
            for i,ring in enumerate(poly.interiors):
                tool=f"{name}_hole{i}"
                code=extrude(tool,ring.reverse(),[0,0,z-h*.1],np.eye(3),1.2*h,medium)
                steps.append((tool,code+f'\nSolid.Subtract "UAD_Array:{name}", "UAD_Array:{tool}"'))
        solid("Ground",board,-self.t,self.t,metal)
        solid("PCB",board,0,self.h,"UAD_PDF_Dielectric")
        for j,p in enumerate(cu):
            solid(f"RFtrace{j}",p,self.h,self.t,metal)
        for i,(x,y) in enumerate(ports,1):
            base=AxialPlan('coupler',.65*self.f,1.35*self.f,self.f,self.z,'Z',(x,y,0),(x,y,self.h),False)
            if i==1:
                steps.extend(base.blocks()[:3])
            steps.append((f'Port {i}',base.blocks()[3][1].replace('.PortNumber "1"',f'.PortNumber "{i}"')))
        if resistor:
            a,b,r=resistor
            steps.append(('R',f'''With LumpedElement
 .Reset
 .SetName "R186"
 .SetType "RLCSerial"
 .SetR "{r:.12g}"
 .SetL "0"
 .SetC "0"
 .SetP1 "False", {xyzstr(a)}
 .SetP2 "False", {xyzstr(b)}
 .SetRadius "0"
 .Create
End With'''))
        steps.append(('All ports','With Solver\n .CalculationType "TD-S"\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
        return BuildPlan(self.record(),steps,len(cu),0,False)

    def export(self,folder):
        job=self.plan()
        _,_,ports,_,dims=self.layout()
        root=Path(folder)
        root.mkdir(parents=True,exist_ok=False)
        (root/'circuit.json').write_text(json.dumps(job.record,indent=2),encoding='utf8')
        (root/'circuit.bas').write_text(macro(job),encoding='utf8')
        (root/'dimensions.json').write_text(json.dumps(dims,indent=2),encoding='utf8')
        np.savetxt(root/'ports.csv',[(i,x,y,self.h) for i,(x,y) in enumerate(ports,1)],delimiter=',',header='port,x_mm,y_mm,z_mm',comments='')
        return root


def save(directory,data):
    root=Path(directory)
    root.mkdir(parents=True,exist_ok=True)
    path=root/('circuit_'+uuid4().hex[:10]+'.json')
    path.write_text(json.dumps(data,indent=2),encoding='utf8')
    return path


def metrics(net,kind):
    if net.n!=(4 if kind in ('branch','edge','ring') else 3):
        raise ValueError("Số cổng không khớp thiết kế.")
    s=net.s
    x,y=s[:,1,0],s[:,2,0]
    valid=(abs(x)>1e-12)&(abs(y)>1e-12)
    phase=np.where(valid,np.angle(y*x.conj(),deg=True),np.nan)
    diff=np.where(valid,20*np.log10(np.maximum(abs(x),1e-12)/np.maximum(abs(y),1e-12)),np.nan)
    return phase,diff
