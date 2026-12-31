"""N-port analysis. Indexing is [frequency, response, excitation], in GHz."""
import csv
import json
from pathlib import Path
import numpy as np
from results.mimo import Network, db


def demo(n=16):
    """Synthetic reciprocal array. Adjacent port numbers form one dual-pol pair."""
    f=np.linspace(3.6,4,101)
    x=(f-3.8)/.2
    s=np.zeros((len(f),n,n),complex)
    for i in range(n):
        for j in range(i+1):
            if i==j:
                a=(.055+.003*i+.19j*x)
            elif i//2==j//2:
                a=.047*(1+.25*x)
            else:
                distance=abs(i//2-j//2)
                a=(.094 if i%2==j%2 else .021)*(1-.25*x)/distance**2
            s[:,i,j]=s[:,j,i]=a*np.exp(-2j*np.pi*f*(.4+.08*abs(i-j)))
    return Network(f,s,'Demo 1×8 • dữ liệu tổng hợp',50)


def renorm(net,z):
    if not np.isfinite(z) or z<=0:
        raise ValueError("Z tham chiếu phải dương.")
    if z==net.z:
        return net
    r=(net.z-z)/(net.z+z)
    eye=np.eye(net.n)
    try:
        s=np.linalg.solve(eye+r*net.s,net.s+r*eye)
    except np.linalg.LinAlgError as exc:
        raise ValueError("Không thể đổi Z tại một số tần số.") from exc
    return Network(net.f,s,net.source,z)


def matrix(net,k,kind):
    s=net.s[k]
    if kind=='S':
        return s
    if kind not in ('Z','Y'):
        raise ValueError('Chọn S, Z hoặc Y.')
    eye=np.eye(net.n)
    den,num,factor=(eye-s,eye+s,net.z) if kind=='Z' else (eye+s,eye-s,1/net.z)
    if np.linalg.cond(den)>1e12:
        raise ValueError(f"Ma trận {kind} suy biến tại {net.f[k]:g} GHz.")
    return factor*np.linalg.solve(den,num)


def trace(net,i,j):
    s=net.s[:,i,j]
    phase=np.full(len(s),np.nan)
    delay=phase.copy()
    valid=np.flatnonzero(abs(s)>1e-12)
    for segment in np.split(valid,np.where(np.diff(valid)>1)[0]+1):
        if not len(segment):
            continue
        angle=np.unwrap(np.angle(s[segment]))
        phase[segment]=np.degrees(angle)
        if len(segment)>1:
            delay[segment]=-np.gradient(angle,net.f[segment])/(2*np.pi)
    return db(s),phase,delay


def vswr(gamma):
    a=np.abs(gamma)
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(a<=1,(1+a)/(1-a),np.nan)


def band(net,lo,hi):
    mask=(net.f>=lo)&(net.f<=hi)
    if not mask.any():
        raise ValueError('Dải tần không chứa điểm dữ liệu.')
    return Network(net.f[mask],net.s[mask],net.source,net.z)


def summary(net):
    """Worst return loss, VSWR and strongest outgoing off-diagonal path per drive."""
    sigma=np.linalg.svd(net.s,compute_uv=False)[:,0]
    err=np.max(abs(net.s-net.s.transpose(0,2,1)),axis=(1,2))
    rows=[]
    for j in range(net.n):
        mag=abs(net.s[:,:,j])
        k=int(mag[:,j].argmax())
        r=mag[k,j]
        mag[:,j]=-1
        t,i=np.unravel_index(mag.argmax(),mag.shape)
        rows.append((j+1,net.f[k],-db(r),float(vswr(r)),i+1,net.f[t],db(mag[t,i])))
    return rows,sigma,err


def pair(net,j,i,load=None):
    """Retain ports j,i in this order. All hidden ports see one resistive load."""
    if j==i or not 0<=min(i,j)<=max(i,j)<net.n:
        raise ValueError('Chọn hai cổng khác nhau.')
    if load is None:
        load=net.z
    if not np.isfinite(load) or load<0:
        raise ValueError('Tải phải là điện trở không âm.')
    keep=[j,i]
    rest=[x for x in range(net.n) if x not in keep]
    s=net.s[:,keep][:,:,keep]
    if rest and load!=net.z:
        g=(load-net.z)/(load+net.z)
        other=net.s[:,rest]
        den=np.eye(len(rest))-g*other[:,:,rest]
        try:
            waves=np.linalg.solve(den,other[:,:,keep])
        except np.linalg.LinAlgError as exc:
            raise ValueError('Mạng tải suy biến tại một số tần số.') from exc
        s=s+g*net.s[:,keep][:,:,rest]@waves
    return Network(net.f,s,f'P{j+1} → P{i+1}, R={load:g} Ω',net.z)


def write_snp(net,path):
    with Path(path).open('w',encoding='ascii') as out:
        out.write(f'# GHz S RI R {net.z:.15g}\n')
        for f,s in zip(net.f,net.s):
            if net.n==2:
                s=s.T.reshape(1,4)
            prefix=f'{f:.15g} '
            for row in s:
                for k in range(0,len(row),4):
                    out.write(prefix+' '.join(f'{x.real:.15g} {x.imag:.15g}' for x in row[k:k+4])+'\n')
                    prefix='  '


def export(root,net,k,i,j,load=None):
    root=Path(root)
    reduced=pair(net,j,i,load) if i!=j else None
    rows,sigma,err=summary(net)
    root.mkdir(parents=True,exist_ok=False)
    (root/'analysis.json').write_text(json.dumps(dict(source=net.source,z_ohm=net.z,
        marker_GHz=float(net.f[k]),drive=j+1,response=i+1,other_load_ohm=load,
        points=len(net.f),ports=net.n),ensure_ascii=False,indent=2),encoding='utf8')
    with (root/'ports.csv').open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.writer(f)
        writer.writerow('drive,reflection_GHz,min_RL_dB,max_VSWR,strongest_out,transfer_GHz,max_transfer_dB'.split(','))
        writer.writerows(rows)
    with (root/'matrix.csv').open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.writer(f)
        writer.writerow('GHz,out,in,S_real,S_imag,S_dB,phase_deg'.split(','))
        for a,b in np.ndindex(net.n,net.n):
            v=net.s[k,a,b]
            writer.writerow([net.f[k],a+1,b+1,v.real,v.imag,db(v),np.angle(v,deg=True) if abs(v)>1e-12 else np.nan])
    for name,unit in [('Z','ohm'),('Y','siemens')]:
        try:
            mat=matrix(net,k,name)
        except ValueError as exc:
            (root/(name+'_warning.txt')).write_text(str(exc),encoding='utf8')
            continue
        with (root/(name+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
            writer=csv.writer(f)
            writer.writerow(['GHz','out','in','real_'+unit,'imag_'+unit])
            for a,b in np.ndindex(mat.shape):
                writer.writerow([net.f[k],a+1,b+1,mat[a,b].real,mat[a,b].imag])
    np.savetxt(root/'trace.csv',np.column_stack([net.f,*trace(net,i,j),sigma,err]),delimiter=',',
               header='GHz,S_dB,phase_unwrapped_deg,delay_ns,sigma_max,max_abs_S_minus_ST',comments='')
    write_snp(net,root/f'network.s{net.n}p')
    if reduced is not None:
        write_snp(reduced,root/'pair.s2p')
    return root
