"""Backplane corporate feeds for the two interleaved station port families."""
import csv
import json
import math
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from uuid import uuid4

import numpy as np
from shapely import Polygon, box, union_all
from shapely.geometry.polygon import orient

from antennas.arrays import model, output
from antennas.arrays.station import Station, KEY
from cst_engine.pdf_generation import material
from materials.metals import metal_block
from simulation.microstrip import line, synth, Spec
from simulation.setup import AxialPlan


@dataclass(frozen=True)
class Feed:
    f: float=4.2
    z: float=50
    er: float=3.55
    loss: float=.0027
    h: float=.508
    t: float=.035
    board_x: float=400
    board_y: float=96
    inlet: float=8
    spacing: float=11
    end: float=10
    pin: float=.4
    gap: float=.45
    pad: float=1.6
    width: float=0
    narrow: float=0
    transformer: float=0

    metal: str="Copper"

    def dimensions(self):
        if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=2000 for k,x in asdict(self).items() if k!="metal"):
            raise ValueError("Thông số mạng cấp không hợp lệ.")
        if not (3.2<=self.f<=5.2 and 10<=self.z<=150 and 1<=self.er<=30 and self.loss<1 and
                min(self.h,self.t,self.inlet,self.spacing,self.end,self.pin,self.gap,self.pad)>.001):
            raise ValueError("Kiểm tra vật liệu, kích thước, Z và f₀ (3,2–5,2 GHz).")
        spec=Spec(er=self.er,h=self.h,t=self.t)
        w=self.width or synth(self.z,self.f*1000,spec)[0]
        q=self.narrow or synth(self.z*math.sqrt(2),self.f*1000,spec)[0]
        z0,ee=line(w,self.er,self.h,self.t)
        zq,eq=line(q,self.er,self.h,self.t)
        length=self.transformer or 299.792458/(4*self.f*math.sqrt(eq))
        return w,q,length,z0,zq,ee,eq


def default():
    return model.build(dict(nx=8,ny=1,unit='mm',dx=48,frequency=4.2),2),Station(reflector_x=436).element()


def make(arr,e,p):
    if e.key!=KEY or arr.settings['layout']!='Linear' or len(arr.xyz)!=8:
        raise ValueError("Chọn mảng trạm gốc ±45° tuyến tính 1×8.")
    output.guard(arr,e)
    d=Station(**e.snapshot)
    w,q,l,*_=p.dimensions()
    pitch=arr.xyz[1,0]-arr.xyz[0,0]
    if p.board_x>d.reflector_x or p.board_y>d.reflector_y:
        raise ValueError("PCB mạng cấp vượt reflector. Giảm kích thước PCB hoặc tăng reflector.")
    if p.pin>d.line or p.pad<=math.sqrt(2)*p.pin or p.gap>=d.pcb:
        raise ValueError("Kiểm tra chân tiếp xúc, pad và khe cách điện.")
    if (max(w,q,p.pad)>=min(p.spacing,p.end,p.inlet,pitch/2) or
            not max(q,w)<l<pitch/2-max(w,q)):
        raise ValueError("Đoạn biến áp hoặc bề rộng không vừa. Kiểm tra bước mảng và khoảng cách tầng.")
    board=box(-p.board_x/2,-p.board_y/2,p.board_x/2,p.board_y/2)
    nets=[]
    holes=[]
    for ch,s in enumerate((1,-1)):
        u=np.array([1.,s])/math.sqrt(2)
        n=np.array([s,-1.])/math.sqrt(2)
        # Square pins touch the bottom edge of the U-feed, outside the balun laminate.
        pts=arr.xyz[:,:2]+e.ports[ch,0,:2]+n*(p.pin-d.foil)/2
        if s*pts[0,1]<max(p.pad/2,p.pin+p.gap):
            raise ValueError("Chân xuyên gần trục giao PCB.")
        posts=[]
        copper=[]
        for xy in pts:
            post=Polygon([xy+p.pin/2*(a*u+b*n) for a,b in ((1,1),(1,-1),(-1,-1),(-1,1))])
            clearance=post.buffer(p.gap,join_style=2)
            if any(guard.intersects(clearance) for guard in holes) or not board.contains(clearance):
                raise ValueError("Lỗ cách điện chạm nhau hoặc ra khỏi PCB.")
            holes.append(clearance)
            posts.append(post)
            copper.append(box(*(xy-p.pad/2),*(xy+p.pad/2)))
        y=pts[0,1]+s*(p.end+2*p.spacing)
        top=np.array([pts[:,0].mean(),y+s*p.inlet])
        copper.append(box(top[0]-w/2,min(y,top[1]),top[0]+w/2,max(y,top[1])))
        paths=np.full(8,p.inlet,dtype=float)
        for level in range(3):
            size=8>>level
            y0=y-level*s*p.spacing
            y1=y0-s*(p.spacing if level<2 else p.end)
            for k in range(0,8,size):
                mid=pts[k:k+size,0].mean()
                for start in (k,k+size//2):
                    subset=slice(start,start+size//2)
                    x=pts[subset,0].mean()
                    end=mid+math.copysign(l,x-mid)
                    copper.append(box(min(mid,end),y0-q/2,max(mid,end),y0+q/2))
                    copper.append(box(min(end,x),y0-w/2,max(end,x),y0+w/2))
                    copper.append(box(x-w/2,min(y0,y1)-w/2,x+w/2,max(y0,y1)+w/2))
                    paths[subset]+=abs(x-mid)+abs(y1-y0)
        trace=union_all(copper).simplify(1e-8,preserve_topology=True)
        if trace.geom_type!='Polygon' or not trace.is_valid or len(trace.interiors) or not all(trace.covers(v) for v in posts):
            raise ValueError("Mạch bị hở, tạo vòng hoặc mất tiếp xúc chân.")
        if not board.contains(trace) or board.boundary.distance(trace)<.1:
            raise ValueError("Đường cấp vượt PCB. Tăng kích thước PCB hoặc giảm khoảng cách tầng.")
        if not np.allclose(paths,paths[0]):
            raise ValueError("Các nhánh không cân bằng.")
        nets.append(dict(name=['P45','M45'][ch],xy=pts,posts=posts,trace=trace,top=top,paths=paths))
    if nets[0]['trace'].distance(nets[1]['trace'])<.1:
        raise ValueError("Hai đường phân cực quá gần nhau.")
    return board,nets,holes


def record(arr,e,p):
    return dict(format="uad-feed-184",array=output.recipe(arr,e),feed=asdict(p))


def load(path):
    data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
    if data.get('format')=='uad-array-1':
        arr,e=output.load(path)
        return arr,e,Feed(f=arr.settings['frequency'],z=arr.settings['ohms'])
    if data.get('format')!='uad-feed-184':
        raise ValueError("Chọn feed.json hoặc array.json.")
    a=data['array']
    if a['element']!=KEY:
        raise ValueError("Sai mẫu anten.")
    return model.build(a['settings'],2,a['weights']),Station.from_record(a['source']).element(),Feed(**data['feed'])


def save(directory,data):
    root=Path(directory)
    root.mkdir(parents=True,exist_ok=True)
    path=root/('feed_'+uuid4().hex[:10]+'.json')
    path.write_text(json.dumps(data,indent=2),encoding='utf8')
    return path


def plan(arr,e,p):
    board,nets,holes=make(arr,e,p)
    d=Station(**e.snapshot)
    job=output.project(arr,e)
    job.record=record(arr,e,p)
    old=[x for x in job.steps if not x[0].startswith('Port ')]
    pivot=next(i for i,(key,_) in enumerate(old) if key=='Time Domain')
    steps=old[:pivot]
    metal,block=metal_block("Feed",p.metal)
    setup=material(dict(epsilon_r=p.er,tan_delta=p.loss,frequency_ghz=p.f)).replace("UAD_PDF_Dielectric","FeedLaminate")
    steps.append(("Feed materials",setup+'\n'+block))
    g=-d.thickness
    z=g-p.h
    def solid(key,poly,base,h,medium,remove=None):
        body=output.extrude(key,orient(poly,sign=1).exterior,[0,0,base],np.eye(3),h,medium)
        if remove:
            body+=f'\nSolid.Subtract "UAD_Array:{remove}", "UAD_Array:{key}"'
        steps.append((key,body))
    solid('FeedPCB',board,z,p.h,'FeedLaminate')
    for ch,net in enumerate(nets):
        name=net['name']
        solid('Tree_'+name,net['trace'],z-p.t,p.t,metal)
        for i,post in enumerate(net['posts']):
            key=f'{name}_{i+1}'
            solid('Clear_'+key,holes[8*ch+i],g-.01,d.thickness+.02,'PEC','Reflector_0')
            solid('Drill_'+key,post,z-.01,p.h+.02,'PEC','FeedPCB')
            solid('Pin_'+key,post,z,d.port_gap-z,metal)
    steps.extend(old[pivot:pivot+3])
    for idx,net in enumerate(nets,1):
        x,y=net['top']
        port=AxialPlan('feed',3.2,5.2,p.f,p.z,'Z',(x,y,g),(x,y,z),False)
        code=port.blocks()[3][1].replace('.PortNumber "1"',f'.PortNumber "{idx}"')
        steps.append((f"Input {idx} {net['name']}",code))
    job.steps=steps+old[pivot+3:]
    return job


def response(arr,p):
    """Lossless recursion with identical, real matched loads and ideal T junctions."""
    w,q,l,z0,zq,ee,eq=p.dimensions()
    f=np.linspace(3.2,5.2,401)
    pitch=arr.xyz[1,0]-arr.xyz[0,0]
    def tl(load,zc,eff,mm):
        theta=2*np.pi*f*math.sqrt(eff)*mm/299.792458
        c,s=np.cos(theta),1j*np.sin(theta)
        return zc*(load*c+zc*s)/(zc*c+load*s)
    zin=p.z
    for mult,dy in ((.5,p.end),(1,p.spacing),(2,p.spacing)):
        zin=tl(zin,z0,ee,mult*pitch-l+dy)
        zin=tl(zin,zq,eq,l)/2
    zin=tl(zin,z0,ee,p.inlet)
    return f,20*np.log10(np.maximum(abs((zin-p.z)/(zin+p.z)),1e-12))


def export(root,arr,e,p):
    job=plan(arr,e,p)
    _,nets,_=make(arr,e,p)
    root=Path(root)
    root.mkdir(parents=True,exist_ok=False)
    from .balun_xy import save_audit
    save_audit(root,job)
    (root/'feed.json').write_text(json.dumps(job.record,indent=2),encoding='utf8')
    (root/'feed.bas').write_text(output.macro(job),encoding='utf8')
    (root/'dimensions.json').write_text(json.dumps(dict(zip(
        ['W_mm','Wq_mm','Lq_mm','Z_ohm','Zq_ohm','eps_eff','eps_eff_q'],p.dimensions())),indent=2),encoding='utf8')
    with (root/'routes.csv').open('w',newline='',encoding='utf-8-sig') as out:
        writer=csv.writer(out)
        writer.writerow(['input','pol','element','old_port','x_mm','y_mm','path_mm'])
        for ch,net in enumerate(nets):
            for i,xy in enumerate(net['xy']):
                writer.writerow([ch+1,net['name'],i+1,2*i+1+ch,*xy,net['paths'][i]])
    np.savetxt(root/'ideal.csv',np.column_stack(response(arr,p)),delimiter=',',header='GHz,ideal_matched_load_S11_dB',comments='')
    return root
