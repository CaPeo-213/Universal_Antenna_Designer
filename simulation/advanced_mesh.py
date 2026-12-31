"""Mesh planning and convergence. Geometry in mm, frequency in GHz."""
from dataclasses import dataclass, asdict
from pathlib import Path
import math, re, csv, sys
import numpy as np
from simulation import control, mesh_budget

PRESETS={'Preview':(8,1,2),'Fast':(12,2,2),'Balanced':(20,3,3),
         'Accurate':(28,4,4),'Verification':(40,5,5)}
FEATURES={'gap','feed_gap','gap_mm','port_gap','slot','slot_w','kerf','trace1','trace2',
          'line','via','clearance','pcb','pad','h','substrate_height_mm','feed_width_mm',
          'spacing_mm','trace_width','slot_width_mm','width_mm','tongue','joint','fold'}

@dataclass
class Plan:
    kind:str='Hex'
    density:int=20
    passes:int=3
    divisions:int=3
    fmax:float=4
    er:float=4.3
    xmin:float=.01
    xmax:float=10
    limit:int=15000000
    x:float=100
    y:float=100
    z:float=50
    ram:float=8
    vram:float=4
    gpu:bool=False
    seconds:float=60
    growth:float=1.25
    reference:int=0

    def check(self):
        if self.kind not in ('Hex','Tet') or type(self.gpu)!=bool:
            raise ValueError('Kiểu lưới hoặc GPU không hợp lệ.')
        for k,v in asdict(self).items():
            if k in ('kind','gpu'): continue
            if type(v) not in (float,int) or not math.isfinite(v) or v<0 or (not v and k not in ('vram','reference','ram')):
                raise ValueError('Giá trị không hợp lệ • '+k)
        for value,a,b in [(self.density,6,100),(self.passes,1,12),(self.divisions,1,20),
                          (self.limit,1,2000000000),(self.reference,0,2000000000)]:
            if type(value)!=int or not a<=value<=b: raise ValueError('Kiểm tra giới hạn lưới.')
        if self.xmin>self.xmax or self.er<1 or not 1.01<=self.growth<=2:
            raise ValueError('Cần bước nhỏ nhất ≤ bước lớn nhất, εr ≥ 1 và hệ số tăng 1,01–2.')
        return self

    def levels(self):
        self.check()
        d=self.effective(self.density)
        for i in range(self.passes):
            yield d
            if d==100: break
            d=min(100,math.ceil(d*self.growth))

    def effective(self,d):
        return max(d,math.ceil(299.792458/self.fmax/self.xmax))

    def step(self,d):
        return 299.792458/self.fmax/math.sqrt(self.er)/self.effective(d)

    def budget(self,n):
        mb=256 if self.kind=='Hex' else 768
        ram=.5+n*mb/2**30
        vram=.5+n*192/2**30 if self.gpu else 0
        reasons=[]
        if n>self.limit: reasons.append('vượt số ô')
        if ram>self.ram: reasons.append('RAM')
        if vram>self.vram: reasons.append('VRAM')
        return dict(cells=n,ram=ram,vram=vram,seconds=self.seconds*(n/1e6)**(4/3 if self.kind=='Hex' else 1.5),
                    reason=', '.join(reasons))

    def prediction(self,d):
        step=self.step(d)
        scale=max(step,self.xmin)
        if self.reference:
            n=math.ceil(self.reference*(max(self.step(self.density),self.xmin)/scale)**3)
        else:
            n=math.prod(math.ceil(v/scale) for v in (self.x,self.y,self.z))*(1 if self.kind=='Hex' else 6)
        row=self.budget(n)
        if self.effective(d)>100: row['reason']='cần >100 ô/λ'
        if step<self.xmin: row['reason']='bước dưới min'
        return dict(density=d,step=step,**row)

    def recommend(self):
        self.check()
        return next((d for d in range(100,5,-1) if not self.prediction(d)['reason']),None)

    def code(self,d):
        self.check()
        if d not in self.levels() or self.step(d)<self.xmin:
            raise ValueError('Mức lưới không hợp lệ hoặc bước dưới min.')
        # Use at least the selected density even when the maximum step binds.
        effective=self.effective(d)
        if effective>100: raise ValueError('Bước tối đa yêu cầu trên 100 ô/λ. Hãy tăng bước tối đa.')
        if self.kind=='Hex': return mesh_budget.density_code(effective)
        return f'With MeshSettings\n .SetMeshType "Tet"\n .Set "StepsPerWave", "{effective}"\nEnd With'


def features(obj,prefix=''):
    found=[]
    if isinstance(obj,dict):
        for k,v in obj.items():
            key=prefix+k
            if k.lower() in FEATURES and type(v) in (float,int) and 0<v<1e5:
                found.append((key,v))
            elif isinstance(v,(dict,list)): found+=features(v,key+'.')
    elif isinstance(obj,list):
        for i,v in enumerate(obj):
            if isinstance(v,dict): found+=features(v,prefix+str(i)+'.')
    return sorted(found,key=lambda r:r[1])


def inspect(job):
    meta=control.describe(job)
    code='\n'.join(body for _,body in job.steps)
    er=max([1.]+[float(x) for x in re.findall(r'\.Epsilon\s+"([\d.]+)"',code,re.I)])
    names=[]
    for part in re.findall(r'With\s+(?:Brick|Extrude|Cylinder)\b(.*?)End With',code,re.I|re.S):
        n=re.search(r'\.Name\s+"([^"]+)"',part,re.I)
        c=re.search(r'\.Component\s+"([^"]+)"',part,re.I)
        if n and c: names.append(c[1]+':'+n[1])
    consumed=set(re.findall(r'Solid\.(?:Subtract|Add)\s+"[^"]+",\s*"([^"]+)"',code,re.I))
    return meta['GHz'][1],er,features(job.record),sorted(set(names)-consumed)


def local_code(template,regions,plan):
    """Use trusted History text recorded for this installed CST service pack."""
    parts=[]
    for name,step in regions:
        if '{solid}' not in template or '{step}' not in template:
            raise ValueError('Cần mẫu History có {solid} và {step} để áp dụng lưới cục bộ.')
        if not re.fullmatch(r'[\w .:+-]+',name) or ':' not in name or not plan.xmin<=step<=plan.xmax:
            raise ValueError('Kiểm tra component:solid và bước cục bộ.')
        parts.append(template.replace('{solid}',name).replace('{step}',format(step,'.12g')))
    return '\n'.join(parts)


def apply(controller,folder,p,d,index,extra=''):
    m=control.model(controller.project)
    if m is None or control.probe([m],['is_solver_running']) is True:
        raise RuntimeError('Thiếu mô hình hoặc solver đang bận.')
    code=p.code(d)+'\n'+extra
    if controller.execute_vba('UAD 191 mesh '+str(d),code) is False:
        raise RuntimeError('CST từ chối lệnh mesh.')
    n=mesh_budget.measure(controller.project,Path(folder),index)
    report=p.budget(n)
    control.write(Path(folder)/f'mesh_{index}.json',dict(density=d,history=code,**report))
    return report


@dataclass
class Sweep:
    f:object
    s:object
    source:str
    gain:object=None
    efficiency:object=None

    def __post_init__(self):
        self.f=np.asarray(self.f,float)
        self.s={k:np.asarray(v,complex) for k,v in self.s.items()}
        if (self.f.ndim!=1 or len(self.f)<3 or not np.isfinite(self.f).all() or self.f[0]<0
            or min(np.diff(self.f))<=0 or '1,1' not in self.s or
            any(v.shape!=self.f.shape or not np.isfinite(v).all() for v in self.s.values())):
            raise ValueError('Cần S11, ít nhất 3 điểm hợp lệ và tần số tăng dần.')
        if self.gain is not None and not math.isfinite(self.gain): raise ValueError('Gain không hợp lệ.')
        if self.efficiency is not None and not 0<=self.efficiency<=100: raise ValueError('Hiệu suất ngoài 0–100%.')

    def summary(self):
        from results.data import samples,bands
        pts=samples(self.f,self.s['1,1'])
        i=int(np.argmin(abs(self.s['1,1'])))
        center=pts[i].f if 0<i<len(pts)-1 and abs(pts[i].s)<max(abs(self.s['1,1'])) else None
        bw=next((b-a for a,b,_ in bands(pts) if a is not None and b is not None and center is not None and a<=center<=b),None)
        return dict(f0=center,bw=bw,gain=self.gain,efficiency=self.efficiency)

    def save(self,path):
        fields=['GHz']+[k+'_'+a for k in self.s for a in ('re','im')]+['gain_dBi','eff_pct']
        with open(path,'w',newline='',encoding='utf8') as fp:
            out=csv.writer(fp)
            out.writerow(fields)
            for i,f in enumerate(self.f):
                out.writerow([f]+[a for v in self.s.values() for a in (v[i].real,v[i].imag)]+[self.gain,self.efficiency])


def load(path,unit='GHz',api=None):
    path=Path(path)
    if path.suffix.lower()=='.csv':
        with path.open(encoding='utf-8-sig',newline='') as fp: rows=list(csv.DictReader(fp))
        if not rows: raise ValueError('CSV rỗng.')
        keys=[k[:-3] for k in rows[0] if k.endswith('_re')]
        def scalar(k):
            values=set(float(r[k]) for r in rows if r.get(k))
            if len(values)>1: raise ValueError('Mỗi mức chỉ dùng một giá trị Gain và hiệu suất tham chiếu.')
            return next(iter(values),None)
        return Sweep([float(r['GHz']) for r in rows],
                     {k:[complex(float(r[k+'_re']),float(r[k+'_im'])) for r in rows] for k in keys},
                     str(path),scalar('gain_dBi'),scalar('eff_pct'))
    if path.suffix.lower()=='.cst':
        from results.data import UNITS
        if api is None:
            from core.config import load_yaml
            for folder in load_yaml('cst_config.yaml')['python_api_paths']:
                if folder not in sys.path: sys.path.insert(0,folder)
            import cst.results as api
        project=api.ProjectFile(str(path.resolve()),allow_interactive=True)
        model=project.get_3d()
        f=None
        data={}
        for name in model.get_tree_items():
            norm=str(name).replace(chr(92),'/').replace(' ','').lower()
            match=re.search(r'/s-parameters/s(\d+)(?:\(1\))?,(\d+)(?:\(1\))?$',norm)
            if not match: continue
            key=','.join(match.groups())
            if key in data: raise ValueError('Trùng trace S'+key)
            item=model.get_result_item(name)
            x=np.asarray(item.get_xdata())*UNITS[unit]
            if f is not None and not np.array_equal(x,f): raise ValueError('Các trace cần chung trục tần số.')
            f=x
            data[key]=item.get_ydata()
        return Sweep(f,data,str(path))
    from skrf.io.touchstone import Touchstone
    t=Touchstone(str(path))
    if t.parameter.lower()!='s' or not np.allclose(t.z0,50):
        raise ValueError('Chỉ nhận Touchstone S chuẩn 50 Ω.')
    return Sweep(t.f/1e9,{f'{i+1},{j+1}':t.s[:,i,j] for i,j in np.ndindex(t.s.shape[1:])},str(path))


DEFAULT={'s':.02,'f0':5.,'bw':10.,'gain':.2,'efficiency':1.}

def compare(a,b,tol):
    if set(a.s)!=set(b.s) or not np.allclose(a.f[[0,-1]],b.f[[0,-1]],rtol=1e-8,atol=1e-12):
        raise ValueError('Cần cùng dải tần và cùng tập S-parameters.')
    f=np.union1d(a.f,b.f)
    delta={'s':float(max(np.max(abs(np.interp(f,a.f,a.s[k])-np.interp(f,b.f,b.s[k]))) for k in a.s))}
    x,y=a.summary(),b.summary()
    for k in x:
        delta[k]=None if x[k] is None or y[k] is None else abs(x[k]-y[k])*(1000 if k in ('f0','bw') else 1)
    if not tol or any(k not in DEFAULT or not math.isfinite(v) or v<0 for k,v in tol.items()):
        raise ValueError('Chọn ít nhất một chỉ tiêu hợp lệ.')
    return dict(delta=delta,passed=all(delta[k] is not None and delta[k]<=v for k,v in tol.items()))
