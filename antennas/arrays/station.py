"""Parametric engineering approximation based on the supplied drawing."""
from dataclasses import dataclass, asdict, replace
import math
import numpy as np
from shapely import box, Point, Polygon, LineString
from shapely.affinity import scale
from .element import Element, Prism
from . import model

KEY='station183'
SHAPES=('E-slot','Bowtie','Loop')
BANDS=((3.43,3.75),(4.13,4.30),(4.80,4.95))
SINGLE=((3.60,3.75),(4.10,4.25),(4.82,4.95))


@dataclass(frozen=True)
class Station:
    shape: str='E-slot'
    width: float=36
    depth: float=32
    gap: float=1
    corner: float=2.8
    slot_w: float=4
    slot_h: float=6
    kerf: float=.5
    stem: float=5
    rim: float=2
    board: float=31.5
    height: float=23.5
    pcb: float=.8
    foil: float=.035
    er: float=4.3
    loss: float=.02
    wing: float=8
    tab: float=3
    slot: float=0
    span1: float=9.9
    span2: float=8.85
    trace1: float=.8
    trace2: float=.7
    line: float=1.3
    port_gap: float=.7
    reflector_x: float=100
    reflector_y: float=100
    thickness: float=1
    wall: float=0

    auto_cut: bool=False
    tongue: float=1.6
    clearance: float=.08
    protrude: float=.5

    fit:float=0
    joint:float=3.75
    metal:str='PEC'
    balun_metal:str='PEC'
    reflector_metal:str='PEC'
    balun_substrate:str=''

    straight:bool=False

    @property
    def slit(self):
        return self.slot or self.pcb+self.foil+2*self.fit

    @classmethod
    def from_record(cls,values):
        data=dict(values)
        if 'joint' not in data and data.get('slot')==1.1:
            data['slot']=0
        return cls(**data)

    def plate(self):
        x,y,g=self.width/2,self.depth/2,self.gap/2
        a=box(g,g,x,y)
        if self.corner:
            a=a.difference(Point(x,y).buffer(self.corner,quad_segs=8))
        if self.shape=='E-slot':
            w,h,k=self.slot_w,self.slot_h,self.kerf
            u=g+self.stem/math.sqrt(2)
            v=u+h/2
            if min(w,h/2)<=k or u+w+k>=x or v+h/2+k>=y:
                raise ValueError("Khe E vượt mép cánh hoặc quá rộng.")
            cut=LineString([(u,v-h/2),(u+w,v-h/2),(u+w,v+h/2),(u,v+h/2)]).buffer(k/2,cap_style=2,join_style=2)
            cut=cut.union(LineString([(g,g),(u,v),(u+w,v)]).buffer(k/2,join_style=2))
            a=a.difference(cut)
        elif self.shape=='Bowtie':
            a=a.intersection(Polygon([(g,g),(g+3,g),(x,y*.46),(x,y),(x*.46,y),(g,g+3)]))
        elif self.shape=='Loop':
            inside=a.buffer(-self.rim)
            if inside.is_empty:
                raise ValueError("Vành vòng quá lớn.")
            a=a.difference(inside)
        if a.geom_type!='Polygon' or not a.is_valid or a.is_empty:
            raise ValueError("Radiator bị tách rời. Kiểm tra kích thước.")
        return a

    def element(self):
        if self.shape not in SHAPES or any(type(v) not in (int,float) or not math.isfinite(v)
            or v>2000 or v<0 or (v==0 and k not in ('corner','wall','loss','clearance','protrude','slot','fit'))
            for k,v in asdict(self).items() if k not in ('shape','straight','auto_cut','metal','balun_metal','reflector_metal','balun_substrate')):
            raise ValueError("Kiểm tra các kích thước và vật liệu.")
        b,h,t,c=self.board/2,self.height,self.pcb,self.foil
        half=self.slit/2
        q=max(half+c/2,t/2+c+.08)
        stop=h-self.joint
        if not 2+self.trace1/2<self.joint<5.5-self.trace2/2:
            raise ValueError("Mép ghép phải nằm giữa hai đường U.")
        if not (self.slit>=t+c-1e-9 and self.er>=1 and self.loss<1 and h>9 and b>q+self.wing
                and self.tab<self.wing and self.port_gap<h-8 and self.gap<min(self.width,self.depth)/3):
            raise ValueError("Cần khe lắp ít nhất bằng PCB + lớp đường cấp. Kiểm tra balun và đế.")
        a=self.plate()
        parts=[Prism(box(-self.width/2,-self.depth/2,self.width/2,self.depth/2),h+c,t,True)]
        plates=[scale(a,xfact=i,yfact=j,origin=(0,0)) for i in (1,-1) for j in (1,-1)]
        parts.extend(Prism(p,h,c) for p in plates)
        ports=[]
        tools=[]
        contacts=[]
        if type(self.auto_cut)!=bool or self.auto_cut and self.tongue>=self.tab:
            raise ValueError("Tai PCB phải hẹp hơn tai đồng.")
        from .autocut import footprint,cut
        for i,sign in enumerate((1,-1)):
            u=np.array([1,sign,0])/math.sqrt(2)
            z=np.array([0.,0.,1.])
            n=np.cross(u,z)
            basis=np.column_stack([u,z,n])
            def add(poly,start,d,die=False):
                parts.append(Prism(poly,start,d,die,basis))
            # Opposite PCB normal projects onto -U for P45 and +U for M45.
            if self.straight or self.slot:
                mid=-sign*c/2
                notch=box(mid-half,-1,mid+half,stop) if i==0 else box(mid-half,stop,mid+half,h+1)
            else:
                # Opposite U trace fills the extra foil width only at its crossbar.
                r=t/2+self.fit
                notch=box(-r,-1,r,stop) if i==0 else box(-r,stop,r,h+1)
                zcross=h-(5.5 if i==0 else 2)
                dz=(self.trace2 if i==0 else self.trace1)/2+self.fit
                if abs(zcross-stop)<=dz:
                    raise ValueError("Hốc đồng vượt mép ghép. Giảm dung sai hoặc chỉnh độ sâu.")
                notch=notch.union(box(0,zcross-dz,-sign*(r+c),zcross+dz))
            substrate=box(-b,0,b,h).difference(notch)
            if self.auto_cut:
                for sign_x in (-1,1):
                    center=sign_x*(q+self.wing/2)
                    left,right=center-self.tongue/2,center+self.tongue/2
                    upper=h+c+t+self.protrude
                    # Extrude the tongue in XY from the same polygon as its socket.
                    tools.append((footprint(basis,left,right,-t/2,t/2),h,upper))
            add(substrate,-t/2,t,True)
            for s in (-1,1):
                arm=box(q,0,q+self.wing,h-1.5).union(box(q+self.wing/2-self.tab/2,h-1.5,q+self.wing/2+self.tab/2,h))
                add(scale(arm,xfact=s,origin=(0,0)),-t/2-c,c)
                def tip(x,y):
                    return (u*s*x-n*y)[:2]
                pad=Polygon([tip(q+self.wing/2+dx*self.tab/2,t/2+dc*c) for dx,dc in [(-1,0),(1,0),(1,1),(-1,1)]])
                contacts.append(pad)
                if not any(p.intersection(pad).area>1e-6 for p in plates):
                    raise ValueError("Tai balun không chạm radiator. Chỉnh khe, cánh hoặc tai.")
            w=(self.trace1,self.trace2)[i]
            x=(self.span1,self.span2)[i]/2
            y=h-(2 if i==0 else 5.5)
            if x-max(w,self.line)/2<=q or x+max(w,self.line)/2>=b or w>=2.8:
                raise ValueError("Kiểm tra đường cấp chữ U và khe lắp.")
            low=min((9,7.8)[i],y-1)
            if self.port_gap>=low:
                raise ValueError("Khe cổng vượt đoạn cấp.")
            trace=LineString([(x,low),(x,y),(-x,y),(-x,max(1,y-11.5))]).buffer(w/2,cap_style=2,join_style=2)
            trace=trace.union(box(x-self.line/2,self.port_gap,x+self.line/2,low+.1))
            if not trace.disjoint(notch) or trace.geom_type!='Polygon':
                raise ValueError("Đường cấp đi qua khe lắp PCB.")
            add(trace,t/2,c)
            base=u*x+n*(t+c)/2
            ports.append([base,base+z*self.port_gap])
        if tools:
            cut(parts[:5],tools,self.clearance)
            # B13..B16 start on the top face of the two balun boards.
            # Use the radiator frame for both solids and cuts, including M45.
            for poly,lo,hi in tools:
                mask=poly.buffer(self.clearance,join_style=2)
                if not any(Polygon(r).symmetric_difference(mask).area<1e-9
                           for r in parts[0].profile.interiors):
                    raise ValueError("Tâm tai và lỗ radiator không khớp.")
                parts.append(Prism(poly,lo,hi-lo,True))
            for pad in contacts:
                if sum(p.profile.intersection(pad).area for p in parts[1:5])<1e-5:
                    raise ValueError("Khe cắt mất tiếp xúc điện của tai balun.")
        return Element(KEY,parts,np.array(ports),dict(frequency_ghz=4.2,epsilon_r=self.er,tan_delta=self.loss),self.metal,asdict(self))

    def ground(self,arr,e):
        if not np.allclose(arr.frames,np.eye(3)):
            raise ValueError("Reflector phẳng cần mảng đồng phẳng.")
        x,y=self.reflector_x/2,self.reflector_y/2
        margin=self.thickness if self.wall else 0
        if np.any(abs(arr.xyz[:,:2]).max(axis=0)+e.bounds[1][:2]+margin>np.array([x,y])):
            raise ValueError("Reflector quá nhỏ. Tăng chiều dài hoặc rộng.")
        parts=[Prism(box(-x,-y,x,y),-self.thickness,self.thickness)]
        if self.wall:
            for s in (1,-1):
                parts.append(Prism(scale(box(-x,y-margin,x,y),yfact=s,origin=(0,0)),0,self.wall))
        return parts


def sweep(arr,channel):
    angles=np.linspace(-90,90,721)
    dirs=model.direction(angles,arr.settings['cut'])
    rows=[]
    for low,high in (SINGLE if len(arr.xyz)==1 else BANDS):
        for f in (low,(low+high)/2,high):
            other=replace(arr,wavelength=299.792458/f)
            levels=other.db(dirs,channel)
            rows.append((f,*model.metrics(angles,levels,arr.settings['theta']),levels))
    return angles,rows
