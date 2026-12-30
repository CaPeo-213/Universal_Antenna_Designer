"""Single-mode, power-normalized N-port data. Array axes are frequency, output, input."""
from pathlib import Path
from dataclasses import dataclass
import csv, json, re, sys
import numpy as np


@dataclass
class Network:
    f: np.ndarray
    s: np.ndarray
    source: str
    z: float

    def __post_init__(self):
        self.f=np.asarray(self.f,float)
        self.s=np.asarray(self.s,complex)
        if self.f.ndim!=1 or not len(self.f) or not np.all(np.isfinite(self.f)) or np.any(self.f<0) or np.any(np.diff(self.f)<=0):
            raise ValueError("Tần số phải tăng dần và không âm.")
        if self.s.ndim!=3 or self.s.shape!=(len(self.f),self.s.shape[1],self.s.shape[1]) or not 2<=self.s.shape[1]<=32 or not np.isfinite(self.s).all():
            raise ValueError("Cần ma trận S phức đầy đủ từ 2 đến 32 cổng.")
        if not np.isfinite(self.z) or self.z<=0:
            raise ValueError("Z tham chiếu không hợp lệ.")

    @property
    def n(self):
        return self.s.shape[1]


def touchstone(path):
    from skrf.io.touchstone import Touchstone
    path=Path(path)
    if not re.fullmatch(r'\.(s(?:[2-9]|[12]\d|3[0-2])p|ts)',path.suffix.lower()):
        raise ValueError("Chọn .s2p đến .s32p hoặc .ts")
    with path.open(encoding='utf-8-sig',errors='replace') as stream:
        for line in stream:
            head=line.partition('!')[0].strip().lower()
            if head.startswith('[mixed-mode order]'):
                raise ValueError("Cần S-parameter single-ended, chưa hỗ trợ mixed-mode.")
            if head.startswith('#') and set(head[1:].split()) & {'z','y','g','h'}:
                raise ValueError("Chỉ nhận dữ liệu S.")
    obj=Touchstone(str(path))
    z=np.asarray(obj.z0)
    if obj.parameter.lower()!='s' or not z.size or not np.allclose(z,z.flat[0].real):
        raise ValueError("Cần cùng trở kháng thực ở mọi cổng và tần số.")
    return Network(obj.f/1e9,obj.s,str(path),float(z.flat[0].real))


def cst(path,unit='GHz',run=None,z=50,api=None):
    if api is None:
        from core.config import load_yaml
        for folder in load_yaml("cst_config.yaml")["python_api_paths"]:
            if folder not in sys.path:
                sys.path.insert(0,folder)
        import cst.results as api
    project=api.ProjectFile(str(Path(path).resolve()),allow_interactive=True)
    model=project.get_3d()
    names={}
    for key in model.get_tree_items():
        name=str(key).replace('/',chr(92)).replace(' ','').lower()
        if 's-parameters'+chr(92) not in name:
            continue
        leaf=name.split(chr(92))[-1]
        m=re.fullmatch(r's(\d+)(?:\(1\))?,(\d+)(?:\(1\))?',leaf)
        if m:
            pair=tuple(map(int,m.groups()))
            if pair in names and names[pair]!=key:
                raise ValueError(f"Nhiều trace cho S{pair}. Xuất Touchstone của một lượt cụ thể.")
            names[pair]=key
        elif re.fullmatch(r's\d+(?:\(\d+\))?,\d+(?:\(\d+\))?',leaf):
            raise ValueError("CST có nhiều mode. Xuất bộ S một mode mỗi cổng.")
    if not names:
        raise ValueError("Không tìm thấy 1D Results / S-Parameters. Lưu kết quả CST hoặc dùng Touchstone.")
    n=max(max(k) for k in names)
    if not 2<=n<=32 or min(min(k) for k in names)<1:
        raise ValueError("Cần 2–32 cổng đánh số liên tiếp từ 1.")
    missing=[f'S{i},{j}' for i in range(1,n+1) for j in range(1,n+1) if (i,j) not in names]
    if missing:
        raise ValueError("Thiếu "+', '.join(missing[:6])+". Chạy đủ các cổng, lưu dự án và đọc lại.")
    factor=dict(Hz=1e-9,kHz=1e-6,MHz=1e-3,GHz=1)[unit]
    f=None
    for (i,j),key in names.items():
        obj=model.get_result_item(key) if run is None else model.get_result_item(key,run)
        x=np.asarray(obj.get_xdata(),float)*factor
        y=np.asarray(obj.get_ydata(),complex)
        if x.ndim!=1 or x.shape!=y.shape:
            raise ValueError(f"S{i},{j} không đủ dữ liệu.")
        if f is None:
            f=x
            s=np.empty((len(f),n,n),complex)
        if f.shape!=x.shape or not np.allclose(f,x,rtol=1e-10,atol=1e-12):
            raise ValueError("Các trace khác lưới tần số. Xuất cùng lưới từ CST.")
        s[:,i-1,j-1]=y
    return Network(f,s,f"{path} | CST {unit} | run {run if run is not None else 'default'}",z)


def db(v):
    return 20*np.log10(np.maximum(abs(v),1e-15))


def evaluate(net,phases=None):
    n=net.n
    p=np.zeros(n) if phases is None else np.asarray(phases,float)
    if p.shape!=(n,) or not np.isfinite(p).all():
        raise ValueError(f"Nhập {n} góc pha (độ), phân cách bằng dấu phẩy.")
    a=np.exp(1j*np.deg2rad(p))
    tarc=db(np.linalg.norm(net.s@a,axis=1)/np.sqrt(n))
    g=np.eye(n)-net.s.conj().transpose(0,2,1)@net.s
    bad=np.linalg.eigvalsh(g)[:,0]<-1e-7
    power=np.diagonal(g,axis1=1,axis2=2).real.copy()
    power[bad]=np.nan
    power[power<=1e-12]=np.nan
    ecc=np.clip(abs(g)**2/(power[:,:,None]*power[:,None,:]),0,1)
    dg=10*np.sqrt(1-ecc**2)
    return dict(ecc=ecc,dg=dg,tarc=tarc,meg=10*np.log10(power/2),bad=bad,phase=p)


def export(net,r,folder):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=False)
    n=net.n
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
    with (folder/'metrics.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['GHz','TARC_dB','nonpassive',*[f'MEG_{i+1}_dB' for i in range(n)],*[f'{k}_{i+1}_{j+1}' for i,j in pairs for k in ('ECC','DG_dB')]])
        for t,freq in enumerate(net.f):
            w.writerow([freq,r['tarc'][t],int(r['bad'][t]),*r['meg'][t],*[r[k][t,i,j] for i,j in pairs for k in ('ecc','dg')]])
    (folder/'settings.json').write_text(json.dumps(dict(source=net.source,z_ohm=net.z,ports=n,phases_deg=r['phase'].tolist(),model="lossless S approximation, isotropic unpolarized, equal incident amplitudes",db_floor=-300),indent=2,ensure_ascii=False),encoding='utf8')
    with (folder/f'network.s{n}p').open('w',encoding='ascii') as f:
        print('# GHz S RI R',net.z,file=f)
        for freq,s in zip(net.f,net.s):
            rows=s.T.reshape(1,4) if n==2 else s
            first=True
            for row in rows:
                for j in range(0,len(row),4):
                    print(freq if first else '',*[v for x in row[j:j+4] for v in (x.real,x.imag)],file=f)
                    first=False
    return folder
