"""Ludwig-3 projection, signed XZ cut with boresight along +Z."""
import numpy as np
from farfield.engine import read_ffs


def analyze(x,co,cross):
    if not (np.isfinite([x,co,cross]).all() and np.all(np.diff(x)>0)
            and np.allclose([x[0],x[-1]],[-180,180])):
        raise ValueError("Cần lát cắt từ −180 đến 180 độ.")
    front=np.flatnonzero(abs(x)<=90)
    peak=front[np.argmax(co[front])]
    level=co[peak]-10*np.log10(2)
    def edge(step):
        for k in range(peak+step,len(x) if step>0 else -1,step):
            if co[k]<=level:
                return np.interp(level,[co[k],co[k-step]],[x[k],x[k-step]])
        return np.nan
    return dict(peak_deg=x[peak],HPBW_deg=edge(1)-edge(-1),
                FB_dB=co[peak]-np.interp(x[peak]-np.sign(x[peak] or 1)*180,x,co),
                **{f'XPD_{a}_dB':np.interp(a,x,co-cross) for a in (-60,0,60)})


def cut(rows,angle):
    sides=[]
    for phi in (180,0):
        s=rows[np.isclose((rows[:,0]-phi+180)%360,180,atol=1e-5,rtol=0)]
        if not len(s):
            raise ValueError("FFS cần có φ = 0° và 180°.")
        s=s[np.argsort(s[:,1])]
        t,p=s[:,2]+1j*s[:,3],s[:,4]+1j*s[:,5]
        a=np.deg2rad(angle-phi)
        sides.append(np.array([s[:,1],abs(t*np.cos(a)+p*np.sin(a)),abs(p*np.cos(a)-t*np.sin(a))]))
    sides[0][0]*=-1
    x,c,b=np.hstack([sides[0][:,:0:-1],sides[1]])
    ref=c.max()
    if ref<=0:
        raise ValueError("Không có co-pol trong mặt phẳng XZ.")
    co,cross=20*np.log10(np.maximum(np.array([c,b])/ref,1e-12))
    return (x,co,cross),analyze(x,co,cross)


def pair(plus,minus):
    channels=[]
    for path,angle in [(plus,45),(minus,-45)]:
        channel={}
        def add(r,rows):
            if r.GHz in channel:
                raise ValueError("Trùng tần số FFS.")
            channel[r.GHz]=cut(rows,angle)
        read_ffs(path,capture=add)
        channels.append(channel)
    if not channels[0] or channels[0].keys()!=channels[1].keys():
        raise ValueError("Hai cổng cần cùng danh sách tần số.")
    return {f:[ch[f] for ch in channels] for f in sorted(channels[0])}
