"""UAD 1.9.4. Right-handed Cartesian mm, GHz, real ohms and degrees."""
from dataclasses import dataclass,asdict,field,replace
import math,re,json
from pathlib import Path
import numpy as np
from shapely.geometry import Point,Polygon,box
from simulation.control import write

TYPES=('Discrete','Waveguide','Coaxial Feed','Differential','Floquet','Multi-mode')
DRIVES=('All','Selected','Single','Simultaneous','Differential','Port Group')
AXES=('Xmin','Xmax','Ymin','Ymax','Zmin','Zmax')
WALLS=('open','expanded open','electric','magnetic','periodic','unit cell')
EPS=1e-5


@dataclass
class Port:
    name:str='P1'
    kind:str='Discrete'
    a:tuple=(0.,0.,0.)
    b:tuple=(0.,0.,1.)
    side:str='Zmax'
    w:float=4.
    h:float=4.
    z:float=50.
    modes:int=1
    ref:float=0.
    remove:float=0.
    er:float=1.
    group:str='G1'
    enabled:bool=True
    amp:float=1.
    phase:float=0.

    def area(self):
        axis=AXES.index(self.side)//2
        dims=iter((self.w,self.h))
        return [(x,x) if j==axis else (x-(s:=next(dims))/2,x+s/2) for j,x in enumerate(self.a)]


@dataclass
class Setup:
    ports:list=field(default_factory=list)
    walls:list=field(default_factory=lambda:['expanded open']*6)
    space:list=field(default_factory=lambda:[0.]*6)
    symmetry:list=field(default_factory=lambda:['none']*3)
    drive:str='All'
    single:int=1
    group:str='P45'
    znew:float=50.
    manual_space:bool=False

    @classmethod
    def settings(cls,data):
        fields=dict(data)
        fields['ports']=[Port(**p) for p in fields['ports']]
        return cls(**fields).check()

    def check(self):
        if not 1<=len(self.ports)<=256: raise ValueError('Cần 1–256 cổng.')
        if (len(self.walls)!=6 or len(self.space)!=6 or len(self.symmetry)!=3 or
            any(x not in WALLS for x in self.walls) or self.drive not in DRIVES or
            any(x not in ('none','electric','magnetic') for x in self.symmetry)):
            raise ValueError('Biên hoặc kích thích không hợp lệ.')
        def finite(v): return type(v) in (float,int) and math.isfinite(v) and abs(v)<=1e9
        if (type(self.manual_space)!=bool or not finite(self.znew) or self.znew<=0 or
            not all(finite(x) and x>=0 for x in self.space) or type(self.single)!=int):
            raise ValueError('Kiểm tra Z, airbox và số cổng.')
        for i in range(3):
            u,v=self.walls[2*i:2*i+2]
            if {u,v}.intersection(('periodic','unit cell')) and (u!=v or self.symmetry[i]!='none'):
                raise ValueError('Cặp biên tuần hoàn phải đồng nhất và không dùng đối xứng cùng trục.')
        if self.manual_space and any(s and w!='open' for s,w in zip(self.space,self.walls)):
            raise ValueError('Airbox thủ công chỉ đặt khoảng cách khác 0 trên mặt Open.')
        names=set()
        floquet=set()
        for i,p in enumerate(self.ports,1):
            if (not isinstance(p.name,str) or not re.fullmatch(r'[\w .+-]{1,64}',p.name) or
                not isinstance(p.group,str) or not re.fullmatch(r'[\w .+-]{1,64}',p.group) or
                p.name.lower() in names or p.kind not in TYPES or p.side not in AXES):
                raise ValueError(f'P{i} • Kiểm tra tên duy nhất, nhóm, loại và hướng.')
            names.add(p.name.lower())
            if (len(p.a)!=3 or len(p.b)!=3 or not all(finite(v) for v in (*p.a,*p.b,p.z,p.w,p.h,p.er,p.amp,p.phase,p.ref,p.remove))
                or min(p.z,p.w,p.h)<=0 or p.er<1 or p.amp<0 or type(p.enabled)!=bool or type(p.modes)!=int or not 1<=p.modes<=64):
                raise ValueError(f'P{i} • Giá trị không hợp lệ.')
            if p.kind in ('Discrete','Differential','Coaxial Feed'):
                if math.dist(p.a,p.b)<EPS: raise ValueError(f'P{i} • Hai đầu trùng nhau.')
                if p.ref: raise ValueError('Reference plane CST chỉ dùng cho Waveguide và Multi-mode.')
            if p.kind=='Coaxial Feed' and p.w>=p.h: raise ValueError('Coax cần bán kính trong < ngoài.')
            if p.kind=='Coaxial Feed':
                axis=AXES.index(p.side)//2
                if any(abs(p.b[j]-p.a[j])>EPS for j in range(3) if j!=axis):
                    raise ValueError('Coax cần A và B cùng trục được chọn.')
            if p.kind in ('Discrete','Coaxial Feed','Differential','Waveguide') and p.modes!=1:
                raise ValueError('Chọn Multi-mode để đặt nhiều mode.')
            if p.kind=='Multi-mode' and p.modes<2: raise ValueError('Multi-mode cần ít nhất hai mode.')
            if p.kind=='Floquet':
                if (self.walls[:4]!=['unit cell']*4 or p.side not in ('Zmin','Zmax') or
                    self.walls[AXES.index(p.side)]!='open' or p.side in floquet or p.ref):
                    raise ValueError('Floquet cần Unit Cell X/Y, Open theo Z, mỗi mặt một cổng, ref = 0.')
                floquet.add(p.side)
            if p.kind in ('Waveguide','Multi-mode') and self.walls[AXES.index(p.side)] in ('periodic','unit cell','electric','magnetic'):
                raise ValueError(f'P{i} • Xung đột với biên {p.side}.')
            for q in self.ports[:i-1]:
                if p.kind in TYPES[:1]+('Coaxial Feed','Differential') and q.kind in ('Discrete','Coaxial Feed','Differential'):
                    if any(max(math.dist(p.a,x),math.dist(p.b,y))<EPS for x,y in ((q.a,q.b),(q.b,q.a))):
                        raise ValueError(f'P{i} trùng cổng {q.name}.')
                if p.kind in ('Waveguide','Multi-mode') and q.kind in ('Waveguide','Multi-mode'):
                    axis=AXES.index(p.side)//2
                    if (axis==AXES.index(q.side)//2 and abs(p.a[axis]-q.a[axis])<EPS and
                        all(min(b,d)-max(a,c)>EPS for j,((a,b),(c,d)) in enumerate(zip(p.area(),q.area())) if j!=axis)):
                        raise ValueError(f'P{i} chồng mặt cổng {q.name}.')
        if floquet and len(floquet)!=len(self.ports): raise ValueError('Tách bài toán Floquet khỏi cổng đánh số.')
        if self.drive=='Single' and not 1<=self.single<=len(self.ports): raise ValueError('Số cổng ngoài phạm vi.')
        self.weights()
        return self

    def weights(self):
        a=np.zeros(len(self.ports),complex)
        for i,p in enumerate(self.ports):
            use=p.enabled
            if self.drive=='Single': use=use and self.single==i+1
            if self.drive=='Port Group': use=use and p.group==self.group
            if use: a[i]=p.amp*np.exp(1j*np.deg2rad(p.phase))
        ids=np.flatnonzero(a)
        if not len(ids): raise ValueError('Không có cổng bật với biên độ khác 0.')
        if self.drive=='Differential':
            if len(ids)!=2: raise ValueError('Chọn đúng 2 cổng bật cho vi sai.')
            a[ids[1]]=-a[ids[0]]
        return a

    def save(self,path):
        write(path,dict(format='uad-ports-192',settings=asdict(self.check())))

    @classmethod
    def load(cls,path):
        data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        if data['format']!='uad-ports-192': raise ValueError('Chọn cấu hình cổng từ v1.9.2.')
        return cls.settings(data['settings'])


def values(body,key):
    match=re.search(r'(?im)^\s*\.'+key+r'\s+([^\n]+)',body)
    return re.findall(r'"([^"]*)"',match[1]) if match else []


def imported(job):
    code='\n'.join(v for _,v in job.steps)
    out={}
    dual=job.record.get('element')=='station183'
    for part in re.findall(r'With DiscretePort\b(.*?)End With',code,re.I|re.S):
        n=int(values(part,'PortNumber')[0])
        def xyz(k): return tuple(map(float,values(part,k)[-3:]))
        a,b=xyz('SetP1'),xyz('SetP2')
        delta=np.subtract(b,a)
        j=int(np.argmax(abs(delta)))
        group=('P45' if n%2 else 'M45') if dual else 'G1'
        name=f'E{(n+1)//2}_{group}' if dual else f'P{n}'
        out[n]=Port(name=name,a=a,b=b,side=AXES[2*j+int(delta[j]>0)],z=float(values(part,'Impedance')[0]),group=group)
    if sorted(out)!=list(range(1,len(out)+1)): raise ValueError('Số cổng không liên tiếp.')
    return Setup([out[i] for i in sorted(out)]).check()


class Solid:
    def __init__(self,kind,body):
        def get(k): return values(body,k)[0]
        def vec(k): return np.array(values(body,k),float)
        self.name=get('Component')+':'+get('Name')
        self.metal=bool(re.search('pec|copper|metal|alum|brass|silver|gold|steel',get('Material'),re.I))
        if kind.lower()=='brick':
            x,y,z=[sorted(vec(a+'range')) for a in 'XYZ']
            self.shape=box(x[0],y[0],x[1],y[1])
            self.base=np.array([0,0,z[0]])
            self.frame=np.eye(3)
            self.height=z[1]-z[0]
        else:
            self.base=vec('Origin')
            u,v=vec('Uvector'),vec('Vvector')
            self.frame=np.array([u,v,np.cross(u,v)])
            self.height=float(get('Height'))
            self.shape=Polygon([tuple(map(float,p)) for p in re.findall(r'\.(?:Point|LineTo)\s+"([^"]+)",\s*"([^"]+)"',body,re.I)])
        self.cuts=[]
        coords=np.array(self.shape.exterior.coords)
        pts=np.vstack([np.column_stack((coords,np.full(len(coords),z)))@self.frame+self.base for z in (0,self.height)])
        self.lo,self.hi=pts.min(0),pts.max(0)

    def contains(self,point,tol=EPS):
        if np.any(point<self.lo-tol) or np.any(point>self.hi+tol): return False
        x,y,z=self.frame@(point-self.base)
        return (min(0,self.height)-tol<=z<=max(0,self.height)+tol and self.shape.buffer(tol).covers(Point(x,y))
                and not any(c.contains(point,-EPS) for c in self.cuts))

    def face(self,upper):
        xy=self.shape.centroid
        if not self.shape.covers(xy): xy=self.shape.representative_point()
        point=np.array([xy.x,xy.y,self.height if upper else 0])@self.frame+self.base
        if not self.contains(point): raise ValueError('Tâm mặt nằm trong khe cắt. Nhập tọa độ thủ công.')
        return tuple(point.tolist())


def solids(job):
    code='\n'.join(x for _,x in job.steps)
    items={}
    for kind,part in re.findall(r'With (Brick|Extrude)\b(.*?)End With',code,re.I|re.S):
        try: s=Solid(kind,part)
        except (ValueError,IndexError,TypeError): continue
        items[s.name]=s
    for a,b in re.findall(r'Solid\.Subtract\s+"([^"]+)",\s*"([^"]+)"',code,re.I):
        if a in items and b in items and a!=b: items[a].cuts.append(items.pop(b))
    return list(items.values())


def audit(plan,items):
    plan.check()
    notes=[]
    if not items: notes.append('Thiếu hình học UAD • chưa kiểm tra tiếp xúc và bao mô hình.')
    else:
        lo=np.min([s.lo for s in items],0)
        hi=np.max([s.hi for s in items],0)
    for i,p in enumerate(plan.ports,1):
        if p.kind=='Floquet': continue
        a,b=np.array(p.a),np.array(p.b)
        line=p.kind in ('Discrete','Differential','Coaxial Feed')
        axis=AXES.index(p.side)//2
        if line and (b[axis]-a[axis])*(1 if p.side.endswith('max') else -1)<=0:
            notes.append(f'P{i} • chiều A→B ngược hoặc vuông góc hướng đã khai báo.')
        if not items: continue
        if any(np.any(x<lo-EPS) or np.any(x>hi+EPS) for x in ([a,b] if line else [a])):
            notes.append(f'P{i} • ngoài bao mô hình.')
        if not line: continue
        ends=[{s.name for s in items if s.metal and s.contains(x)} for x in (a,b)]
        if not all(ends): notes.append(f'P{i} • chưa thấy tiếp xúc kim loại tại '+('/'.join(k for k,e in zip('AB',ends) if not e)))
        if ends[0]&ends[1]: notes.append(f'P{i} • hai đầu cùng khối dẫn, nguy cơ ngắn mạch.')
    return notes


def boundary(s):
    s.check()
    lines=['With Boundary']+[f' .{a} "{b}"' for a,b in zip(AXES,s.walls)]
    lines.extend(f' .{a}symmetry "{b}"' for a,b in zip('XYZ',s.symmetry))
    lines.append('End With')
    if s.manual_space:
        lines+=['With Background',' .ApplyInAllDirections "False"']
        lines.extend(f' .{k}space "{v:.12g}"' for k,v in zip(AXES,s.space))
        lines.append('End With')
    return '\n'.join(lines)


def coax(i,p):
    axis=AXES.index(p.side)//2
    k='XYZ'[axis]
    u,v=sorted((p.a[axis],p.b[axis]))
    center='\n'.join(f' .{a}center "{p.a[j]:.12g}"' for j,a in enumerate('XYZ') if j!=axis)
    parts=[]
    for label,inner,outer in [('Pin',0,p.w),('Shield',p.h,p.h+.1)]:
        parts.append(f"""With Cylinder
 .Reset
 .Name "{label}_{i}"
 .Component "UAD_Coax"
 .Material "PEC"
 .Axis "{k.lower()}"
 .OuterRadius "{outer:.12g}"
 .InnerRadius "{inner:.12g}"
{center}
 .{k}range "{u:.12g}", "{v:.12g}"
 .Segments "0"
 .Create
End With""")
    a,b=list(p.a),list(p.a)
    a[(axis+1)%3]+=p.h
    b[(axis+1)%3]+=p.w
    return '\n'.join(parts),replace(p,a=a,b=b)


def history(s):
    blocks=[('Boundary',boundary(s))]
    for i,p in enumerate(s.ports,1):
        if p.kind=='Floquet':
            text=f'''With FloquetPort
 .Port "{p.side}"
 .SetNumberOfModesConsidered "{p.modes}"
End With'''
        elif p.kind in ('Waveguide','Multi-mode'):
            ranges='\n'.join(f' .{k}range "{u:.12g}", "{v:.12g}"' for k,(u,v) in zip('XYZ',p.area()))
            text=f'''With Port
 .Reset
 .PortNumber "{i}"
 .Label "{p.name}"
 .NumberOfModes "{p.modes}"
 .ReferencePlaneDistance "{p.ref:.12g}"
 .Coordinates "Free"
 .Orientation "{p.side.lower()}"
{ranges}
 .Create
End With'''
        else:
            if p.kind=='Coaxial Feed':
                cylinders,p=coax(i,p)
                blocks.append((f'Coax {i}',cylinders))
            def xyz(x): return ', '.join(f'"{v:.12g}"' for v in x)
            text=f'''With DiscretePort
 .Reset
 .PortNumber "{i}"
 .Label "{p.name}"
 .Type "SParameter"
 .Impedance "{p.z:.12g}"
 .Voltage "1"
 .Current "1"
 .SetP1 "False", {xyz(p.a)}
 .SetP2 "False", {xyz(p.b)}
 .Create
End With'''
        blocks.append((f'P{i} {p.name}',text))
    return blocks


def excitation(s):
    s.check()
    ids=np.flatnonzero(s.weights())+1
    if s.ports[0].kind=='Floquet': return []
    # Independent sources need separate solver runs. Coherent combinations use full S.
    if s.drive in ('Differential','Simultaneous') or len(ids)==len(s.ports):
        ids=['All']
    return [(str(n),f'With Solver\n .StimulationPort "{n}"\n .StimulationMode "All"\nEnd With') for n in ids]


def rebuild(job,s):
    steps=[]
    for title,body in job.steps:
        clean=re.sub(r'(?is)\bWith\s+(DiscretePort|Boundary)\b.*?End With','',body)
        clean=re.sub(r'(?im)^\s*\.Stimulation(?:Port|Mode)\s+[^\n]+','',clean)
        if clean.strip(): steps.append((title,clean))
    steps+=history(s)
    drives=excitation(s)
    if drives:
        steps.append(('Excitation',drives[0][1] if len(drives)==1 else 'With Solver\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
    result=replace(job,record=dict(job.record,port_setup_192=asdict(s)),steps=steps)
    if hasattr(job,'balun_rows'): result.balun_rows=job.balun_rows
    result.original_192=job
    return result


def process(net,s):
    from results.multiport import renorm
    from results.mimo import Network
    s.check()
    if net.n!=len(s.ports) or any(p.kind in ('Floquet','Multi-mode') or p.modes!=1 for p in s.ports):
        raise ValueError('Cần mạng S đầy đủ, một mode mỗi cổng và đúng số cổng.')
    delay=np.array([p.remove*math.sqrt(p.er)/299.792458 for p in s.ports])
    rotate=np.exp(2j*np.pi*net.f[:,None]*delay)
    moved=net.s*rotate[:,:,None]*rotate[:,None,:]
    if net.n==1:
        from types import SimpleNamespace
        r=(net.z-s.znew)/(net.z+s.znew)
        if np.any(abs(1+r*moved)<1e-12): raise ValueError('Điểm kỳ dị khi đổi Z.')
        out=SimpleNamespace(n=1,f=net.f,s=(moved+r)/(1+r*moved),z=s.znew)
    else:
        out=renorm(Network(net.f,moved,net.source,net.z),s.znew)
    a=s.weights()
    if s.drive in ('Simultaneous','Differential'):
        signals=a[:,None]
    else:
        signals=np.diag(a)[:,np.flatnonzero(a)]
    return out,signals,out.s@signals


def independent(controller,s,folder,reader=None):
    """One blocking CST call per independent input. Stop on the first error."""
    from simulation import control
    if s.drive in ('Simultaneous','Differential') or any(p.kind in ('Floquet','Multi-mode') for p in s.ports):
        raise ValueError('Chạy độc lập chỉ dành cho cổng đánh số một mode.')
    blocks=excitation(s)
    if not controller.project_path or not Path(controller.project_path).is_file():
        raise ValueError('Cần dự án đã lưu.')
    root=Path(folder)
    root.mkdir(parents=True,exist_ok=False)
    s.save(root/'ports.json')
    project=controller.project
    for key,body in blocks:
        if controller.project is not project: raise RuntimeError('Dự án đích thay đổi.')
        control.execute(controller,control.Profile(min_ram=0),[('Excite '+key,body)],root/key)
        if reader is not None:
            reader(controller.project_path,key,root)
        else:
            export_column(controller.project_path,key,root,len(s.ports))
    return len(blocks)


def export_column(path,key,root,count,api=None):
    import csv,sys
    if api is None:
        from core.config import load_yaml
        for folder in load_yaml('cst_config.yaml')['python_api_paths']:
            if folder not in sys.path: sys.path.insert(0,folder)
        import cst.results as api
    project=api.ProjectFile(str(path),allow_interactive=True)
    model=project.get_3d()
    cols=set(range(1,count+1)) if key=='All' else {int(key)}
    seen=set()
    with (root/('S_'+key+'.csv')).open('x',encoding='utf8',newline='') as f:
        rows=csv.writer(f)
        rows.writerow(['frequency_CST','response','input','real','imag'])
        for name in model.get_tree_items():
            match=re.search(r'/s-parameters/s(\d+)(?:\(1\))?,(\d+)(?:\(1\))?$',str(name).replace(chr(92),'/').replace(' ','').lower())
            if not match: continue
            i,j=map(int,match.groups())
            if j not in cols: continue
            item=model.get_result_item(name)
            x,y=item.get_xdata(),item.get_ydata()
            if len(x)!=len(y) or len(x)<2 or (i,j) in seen: raise ValueError('Kiểm tra trace '+str(name))
            rows.writerows((u,i,j,v.real,v.imag) for u,v in zip(x,y))
            seen.add((i,j))
    if not all((n,n) in seen for n in cols): raise ValueError('Không đọc đủ hệ số phản xạ từ CST. Dừng để kiểm tra.')
