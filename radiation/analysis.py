"""Full-sphere FFS, Cartesian field slices and dual-polarized panel checks."""
import csv
import math
import re
from dataclasses import dataclass
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
from farfield.engine import read_ffs
from radiation.pattern import Pattern

FIELDS={'E-field':'V/m','H-field':'A/m','Surface current':'A/m',
        'Current density':'A/m²','Power flow':'W/m²','Power loss':'W/m³'}
QUANTITIES=('Gain','Realized gain','Directivity','Co-pol','Cross-pol','RHCP','LHCP','Axial ratio')
PLANES={'XY':(0,1,2),'XZ':(0,2,1),'YZ':(1,2,0)}
DEFAULT=dict(low=3.6,high=4.,S11=-15.,S22=-15.,S21=-20.,gain_min=8.,gain_max=9.,
             az_min=60.,az_max=65.,FBR=20.,XPD=20.,squint=3.)
KEYS=['GHz','pol','gain','realized','directivity','radiation_pct','total_pct','theta','phi',
      'AZ_HPBW','EL_HPBW','AZ_FNBW','EL_FNBW','FBR','SLL','XPD','XPD_m60','XPD_p60',
      'squint','downtilt','null_L','null_R','AR','S11','S22','S21']


def db(p):
    return 10*np.log10(np.maximum(p,1e-30))


@dataclass
class Field:
    xyz:np.ndarray
    data:np.ndarray
    name:str
    phasor:bool

    @property
    def vector(self): return self.data.shape[1]==3

    def levels(self,plane):
        return np.unique(self.xyz[:,PLANES[plane][2]])

    def section(self,plane,index,phase=None):
        i,j,k=PLANES[plane]
        value=self.levels(plane)[index]
        mask=self.xyz[:,k]==value
        pos=self.xyz[mask][:,[i,j]]
        if len(pos)<3 or np.linalg.matrix_rank(pos-pos.mean(0))<2:
            raise ValueError('Mặt cắt không đủ điểm 2D. Đổi mặt hoặc xuất lưới thể tích.')
        v=self.data[mask]
        if phase is not None:
            if not self.phasor: raise ValueError('Cần trường phức để quét pha.')
            v=(v*np.exp(1j*np.deg2rad(phase))).real
        mag=np.linalg.norm(v,axis=1) if self.vector else v[:,0].real
        return pos,mag,v[:,[i,j]].real if self.vector else None,value


def field_file(path,layout='ReIm'):
    rows=[]
    with Path(path).open(encoding='utf-8-sig',errors='replace') as f:
        for line,n in enumerate(f,1):
            s=n.strip()
            if not s or s.startswith(('#','//','!','%')) or set(s)<=set('-= '): continue
            parts=re.split(r'[,;\s]+',s)
            try: row=[float(v.replace('D','E').replace('d','e')) for v in parts]
            except ValueError:
                if rows or re.match(r'^[+-]?[.\d]',s): raise ValueError(f'Dòng {line} không hợp lệ.')
                continue
            if len(row) not in (4,6,9) or (rows and len(row)!=len(rows[0])):
                raise ValueError('Cần x y z và 1, 3 hoặc 6 cột dữ liệu.')
            rows.append(row)
    m=np.array(rows,float)
    if len(rows)<3 or not np.isfinite(m).all(): raise ValueError('Tệp trống hoặc có giá trị không hữu hạn.')
    if len(np.unique(m[:,:3],axis=0))!=len(m): raise ValueError('Trùng tọa độ. Chọn một tần số và một lượt.')
    v=m[:,3:]
    complex_data=v.shape[1]==6
    if complex_data:
        if layout=='ReIm': v=v[:,0::2]+1j*v[:,1::2]
        elif layout=='ReXYZ': v=v[:,:3]+1j*v[:,3:]
        else: raise ValueError('Kiểm tra thứ tự cột.')
    return Field(m[:,:3],v,Path(path).name,complex_data)


def beam_metrics(power):
    """Signed principal-plane cut, first sample at +Z, wrapped through 360 degrees."""
    p=np.asarray(power,float)
    if p.ndim!=1 or len(p)<4 or not np.isfinite(p).all() or np.min(p)<0: raise ValueError('Lát cắt không hợp lệ.')
    n=len(p)
    step=360/n
    ans=dict.fromkeys(('angle','width','fnbw','fbr','sll','left','right'))
    front=np.flatnonzero(abs((np.arange(n)*step+180)%360-180)<=90)
    i=front[p[front].argmax()]
    if p[i]<=0 or np.ptp(p[front])<p[i]*1e-10: return ans
    angle=(i*step+180)%360-180
    ans['angle']=float(angle)
    x=np.arange(-n//2,n//2+1)
    y=p[(i+x)%n]/p[i]
    ans['fbr']=float(-db(y[-1]))
    mid=n//2
    edges=[]
    nulls=[]
    for sign in (-1,1):
        a=y[mid::sign]
        hit=np.flatnonzero(a<=.5)
        if not len(hit): continue
        j=hit[0]
        edges.append((j-1+(.5-a[j-1])/(a[j]-a[j-1]))*step)
        dips=find_peaks(-a,prominence=1e-8)[0]
        dips=dips[dips>=j]
        if len(dips):
            k=int(dips[0])
            nulls.append(sign*k)
            ans['left' if sign<0 else 'right']=float((angle+sign*k*step+180)%360-180)
    if len(edges)==2: ans['width']=float(sum(edges))
    if len(nulls)==2:
        ans['fnbw']=float((nulls[1]-nulls[0])*step)
        peaks=find_peaks(np.tile(p,3))[0]
        offsets=(peaks-i+n//2)%n-n//2
        side=offsets[((offsets<nulls[0])|(offsets>nulls[1])) & (abs(offsets+angle)<=90)]
        if len(side): ans['sll']=float(db(max(y[mid+side])))
    return ans


class Sphere:
    def __init__(self,result,rows):
        self.r=result
        n=round(360/result.Delta_phi_deg)
        m=round(180/result.Delta_theta_deg)+1
        a=rows[np.lexsort((rows[:,1],rows[:,0]))].reshape(-1,m,6)[:n]
        self.phi=a[:,0,0]
        self.et=a[:,:,2]+1j*a[:,:,3]
        self.ep=a[:,:,4]+1j*a[:,:,5]
        self.u=abs(self.et)**2+abs(self.ep)**2
        self.norm=self.u.max()

    def project(self,pol):
        a=np.deg2rad(pol-self.phi[:,None])
        return self.et*np.cos(a)+self.ep*np.sin(a),self.ep*np.cos(a)-self.et*np.sin(a)

    def values(self,kind,pol):
        r=self.r
        if kind in QUANTITIES[:3]:
            return self.u/self.norm*10**(getattr(r,{'Gain':'Gain_peak_dBi','Realized gain':'Realized_peak_dBi',
                                                   'Directivity':'D_peak_dBi'}[kind])/10)
        if kind in ('Co-pol','Cross-pol'):
            e=self.project(pol)[int(kind=='Cross-pol')]
        else:
            right=(self.et+1j*self.ep)/np.sqrt(2)
            left=(self.et-1j*self.ep)/np.sqrt(2)
            if kind=='Axial ratio':
                s=abs(right)+abs(left)
                return np.where(self.u>self.norm*1e-14,(s/np.maximum(abs(abs(right)-abs(left)),1e-15*np.sqrt(self.norm)))**2,np.nan)
            e=right if kind=='RHCP' else left
        return abs(e)**2/self.norm*10**(r.Gain_peak_dBi/10)

    def pattern(self,kind,pol):
        return Pattern(self.r,float(self.phi[0]),self.values(kind,pol))

    def metrics(self,pol,az=0):
        r=self.r
        co=self.pattern('Co-pol',pol).cut(az)
        cross=self.pattern('Cross-pol',pol).cut(az)
        a=beam_metrics(co)
        b=beam_metrics(self.pattern('Co-pol',pol).cut(az+90))
        def xpd(angle):
            k=angle%360/360*len(co)
            u,v=[np.interp(k,np.arange(len(c)),c,period=len(c)) for c in (co,cross)]
            if u<=1e-20: return None
            return float(db(u)-db(v))
        ar=self.values('Axial ratio',pol)[0,0]
        return dict(GHz=r.GHz,pol=pol,gain=r.Gain_peak_dBi,realized=r.Realized_peak_dBi,
                    directivity=r.D_peak_dBi,radiation_pct=r.Radiation_pct,total_pct=r.Total_pct,
                    theta=r.Theta_deg,phi=r.Phi_deg,AZ_HPBW=a['width'],EL_HPBW=b['width'],
                    AZ_FNBW=a['fnbw'],EL_FNBW=b['fnbw'],FBR=a['fbr'],SLL=a['sll'],
                    XPD=xpd(0),XPD_m60=xpd(-60),XPD_p60=xpd(60),squint=a['angle'],
                    downtilt=None if b['angle'] is None else -b['angle'],null_L=a['left'],
                    null_R=a['right'],AR=float(db(ar)) if np.isfinite(ar) else None)


def spheres(path):
    items=[]
    read_ffs(path,lambda r,rows:items.append(Sphere(r,rows)))
    if len({x.r.GHz for x in items})!=len(items): raise ValueError('Trùng tần số FFS.')
    return sorted(items,key=lambda s:s.r.GHz)


def assess(sphere,pol,az,net,limits):
    l=limits
    if not all(math.isfinite(x) for x in l.values()) or not (0<l['low']<l['high'] and
            l['gain_min']<=l['gain_max'] and 0<=l['az_min']<=l['az_max']<=360 and l['squint']>=0):
        raise ValueError('Giới hạn không hợp lệ.')
    m=sphere.metrics(pol,az)
    f=m['GHz']
    for key,i,j in [('S11',0,0),('S22',1,1),('S21',1,0)]:
        m[key]=None
        if net is not None and net.f[0]-1e-10<=f<=net.f[-1]+1e-10:
            m[key]=float(db(abs(np.interp(f,net.f,net.s[:,i,j]))**2))
    checks={'gain':lambda x:l['gain_min']<=x<=l['gain_max'],
            'AZ_HPBW':lambda x:l['az_min']<=x<=l['az_max'],'FBR':lambda x:x>=l['FBR'],
            'XPD':lambda x:x>=l['XPD'],'squint':lambda x:abs(x)<=l['squint']}
    for k in ('S11','S22','S21'): checks[k]=lambda x,k=k:x<=l[k]
    missing=[k for k in checks if m[k] is None]
    fail=[k for k,fn in checks.items() if m[k] is not None and not fn(m[k])]
    status='FAIL' if fail else 'N/A' if missing else 'PASS'
    if not l['low']-1e-10<=f<=l['high']+1e-10: status='OUT'
    return dict(m,status=status,failed=' '.join(fail),missing=' '.join(missing))


def compare(rows,path):
    result=[]
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        for ref in csv.DictReader(f):
            matches=[r for r in rows if abs(r['GHz']-float(ref['GHz']))<1e-8 and r['pol']==float(ref['pol'])]
            if len(matches)!=1: raise ValueError('Không khớp duy nhất tần số và phân cực CST.')
            for k in KEYS[2:]:
                if not ref.get(k): continue
                v=matches[0][k]
                target=float(ref[k])
                if not math.isfinite(target): raise ValueError('Giá trị tham chiếu không hợp lệ.')
                delta=None if v is None else v-target
                if delta is not None and k in ('phi','squint','null_L','null_R'): delta=(delta+180)%360-180
                result.append(dict(GHz=ref['GHz'],pol=ref['pol'],metric=k,UAD=v,CST=target,delta=delta))
    if not result: raise ValueError('Cần cột GHz, pol và ít nhất một chỉ tiêu.')
    return result


def save_csv(path,rows):
    if not rows: raise ValueError('Chưa có kết quả.')
    with Path(path).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
