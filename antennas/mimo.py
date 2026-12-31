"""Independent single-port elements, in-plane rigid transforms and CST export."""
from dataclasses import dataclass,asdict
from itertools import combinations
import csv,json,math
from pathlib import Path
from uuid import uuid4
import numpy as np
from antennas.arrays import model,output
from antennas.arrays.element import element,slanted
from antennas import library,pro

KINDS={"rectangular":"Patch chữ nhật","circular":"Patch tròn","dipole":"Dipole trục X","monopole":"Monopole trục Z"}
CATALOG={k:KINDS.get(k,v.name) for k,v in library.ENTRIES.items()}
LAYOUTS=("Tuyến tính","Hai hàng","Vòng tròn","Tùy chỉnh")
FORMAT="uad-mimo-1"


@dataclass(frozen=True)
class Design:
    kind:str="rectangular"
    count:int=4
    layout:str="Hai hàng"
    center:float=3.8
    low:float=3.6
    high:float=4.0
    pitch:float=60
    ohms:float=50
    alternate:bool=True
    positions:tuple=()
    snapshot:object=None

    metal: str=""
    substrate: str=""

    def radiator(self):
        from materials.rf import apply
        return apply(self._radiator(),self.substrate,self.metal)

    def _radiator(self):
        if self.kind==library.CROSS:
            return slanted(self.center)
        if self.snapshot is not None:
            e=element(self.kind,self.snapshot)
            if abs(e.frequency-self.center)>1e-6:
                raise ValueError("f₀ khác mẫu đã nhập. Chọn lại mẫu thư viện để đổi tần số.")
            return e
        if self.kind in library.FRACTALS:
            from antennas.fractal.pro import build
            source=build(dict(kind=library.FRACTALS[self.kind].name.split()[0],frequency_ghz=self.center))
        elif self.kind in library.EXTRA:
            source=pro.build(self.kind,frequency_ghz=self.center)
        else:
            source=dict(frequency_ghz=self.center,**({"axis":"X"} if self.kind=="dipole" else {}))
        return element(self.kind,source)


    def coords(self):
        n=self.count
        if type(n)!=int or not 2<=n<=16 or self.kind not in CATALOG or self.layout not in LAYOUTS:
            raise ValueError("Chọn mẫu và số cổng từ 2 đến 16.")
        if any(type(v) not in (int,float) or not math.isfinite(v) for v in (self.center,self.low,self.high,self.pitch,self.ohms)):
            raise ValueError("Thông số không hợp lệ.")
        if not .1<=self.low<self.center<self.high<=60 or not .01<=self.pitch<=10000 or not 1<=self.ohms<=1000 or type(self.alternate)!=bool:
            raise ValueError("Cần 0,1 ≤ fmin < f₀ < fmax ≤ 60 GHz, bước và trở kháng hợp lệ.")
        if self.layout==LAYOUTS[3]:
            if len(self.positions)!=n or any(len(row)!=3 or any(type(x) not in (int,float) or not math.isfinite(x) or abs(x)>10000 for x in row) or abs(row[2])>360 for row in self.positions):
                raise ValueError("Mỗi cổng cần X, Y trong ±10000 mm và góc trong ±360°.")
            return np.asarray(self.positions,float)
        rows=[]
        for i in range(n):
            a=90*(i%2) if self.alternate else 0
            x,y=i-(n-1)/2,0
            if self.layout==LAYOUTS[1]:
                k=(n+1)//2
                x,y=i%k-((k if i<k else n-k)-1)/2,i//k-.5
            if self.layout==LAYOUTS[2]:
                r=.5/math.sin(math.pi/n)
                x,y=r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)
            rows.append([self.pitch*x,self.pitch*y,a])
        return np.asarray(rows)

    def build(self):
        rows=self.coords()
        e=self.radiator()
        arr=model.build(dict(nx=self.count,frequency=self.center,ohms=self.ohms),len(e.ports))
        arr.xyz=np.column_stack([rows[:,:2],np.zeros(self.count)])
        for i,t in enumerate(np.deg2rad(rows[:,2])):
            c,s=np.cos(t),np.sin(t)
            arr.frames[i]=[[c,-s,0],[s,c,0],[0,0,1]]
        return arr,e

    def record(self):
        return dict(format=FORMAT,version="1.9.4",design=asdict(self))

    def plan(self):
        arr,e=self.build()
        hit=collisions(arr,e)
        if hit:
            raise ValueError(f"Bao hình học P{hit[0][0]} và P{hit[0][1]} chạm hoặc chồng. Tăng khoảng cách.")
        job=output.project(arr,e)
        job.record=self.record()
        job.steps=[(name,f'Solver.FrequencyRange "{self.low:.12g}", "{self.high:.12g}"' if name=="Band GHz" else body) for name,body in job.steps]
        job.steps.append(("MIMO independent excitations",'With Solver\n .CalculationType "TD-S"\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
        return job

    def export(self,folder):
        job=self.plan()
        arr,e=self.build()
        root=Path(folder)
        root.mkdir(parents=True,exist_ok=False)
        (root/'mimo.json').write_text(json.dumps(self.record(),ensure_ascii=False,indent=2),encoding="utf8")
        (root/'mimo.bas').write_text(output.macro(job),encoding="utf8")
        with (root/'ports.csv').open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f)
            w.writerow(['port','element','channel','x_mm','y_mm','rotation_deg','Z_ohm','x1_mm','y1_mm','z1_mm','x2_mm','y2_mm','z2_mm'])
            for p,i,c,ends in output.ports(arr,e):
                w.writerow([p,i+1,("+45","-45")[c] if len(e.ports)==2 else "A",*self.coords()[i],self.ohms,*ends.ravel()])
        with (root/'pairs.csv').open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f)
            w.writerow(['port_i','port_j','distance_mm','distance_lambda0','Sij','Sji'])
            for i,j in combinations(range(self.count*len(e.ports)),2):
                d=np.linalg.norm(arr.xyz[i//len(e.ports)]-arr.xyz[j//len(e.ports)])
                w.writerow([i+1,j+1,d,d*self.center/299.792458,f'S{i+1},{j+1}',f'S{j+1},{i+1}'])
        return root


def collisions(arr,e):
    # All MIMO rotations are about Z. Test XY oriented boxes on both local bases.
    lo,hi=e.bounds
    half=(hi-lo)/2
    centers=arr.xyz+arr.frames@((hi+lo)/2)
    hits=[]
    for i,j in combinations(range(len(centers)),2):
        a,b=arr.frames[i],arr.frames[j]
        axes=np.vstack((a.T,b.T))
        if np.all(abs(axes@(centers[i]-centers[j]))<=abs(axes@a)@half+abs(axes@b)@half+1e-7):
            hits.append((i+1,j+1))
    return hits


def load(path):
    raw=json.loads(Path(path).read_text(encoding='utf-8-sig'))
    if raw.get("format")!=FORMAT:
        raise ValueError("Chọn đúng file mimo.json.")
    d=Design(**raw["design"])
    d.coords()
    return d


def save_record(directory,record):
    root=Path(directory)
    root.mkdir(parents=True,exist_ok=True)
    path=root/('mimo_'+uuid4().hex[:10]+'.json')
    path.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding="utf8")
    return path
