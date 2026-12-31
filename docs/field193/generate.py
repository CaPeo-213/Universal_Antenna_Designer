"""Deterministic synthetic data. Not CST results."""
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
for pol in (45,-45):
    with (root/('P45.ffs' if pol>0 else 'M45.ffs')).open('w') as f:
        f.write('// Synthetic demo\n// Version:\n3.0\n// Data Type\nFarfield\n// #Frequencies\n3\n// Position\n0 0 0\n// zAxis\n0 0 1\n// xAxis\n1 0 0\n// Radiated/Accepted/Stimulated Power , Frequency\n')
        for freq in [3.6,3.8,4.0]:
            f.write(f'0.63\n0.96\n1\n{freq}e9\n')
        for offset in [-2,0,4]:
            f.write('// >> Total #phi samples, total #theta samples\n37 91\n// >> Phi, Theta, Re(E_Theta), Im(E_Theta), Re(E_Phi), Im(E_Phi)\n')
            for ph in range(0,361,10):
                phi=np.deg2rad(ph)
                a=np.deg2rad(pol-ph)
                t=np.deg2rad(np.arange(0,181,2))
                d=np.deg2rad(offset*np.sign(pol))
                u=np.cos(t)*np.cos(d)+np.sin(t)*np.cos(phi)*np.sin(d)
                v=np.sqrt(np.clip(u,0,1)**4.5+.003*np.clip(-u,0,1)**2+.007*np.exp(-((u-.16)/.06)**2))
                for th,amp in enumerate(v):
                    et=amp*(np.cos(a)-.06j*np.sin(a))
                    ep=amp*(np.sin(a)+.06j*np.cos(a))
                    f.write(f'{ph} {th*2} {et.real:.9g} {et.imag:.9g} {ep.real:.9g} {ep.imag:.9g}\n')
with (root/'panel.s2p').open('w') as f:
    f.write('! Synthetic\n# GHz S DB R 50\n')
    for freq in [3.6,3.8,4]:
        iso=-19 if freq==4 else -25
        f.write(f'{freq} -20 0 {iso} 20 {iso} 20 -19 0\n')
x,y,z=np.mgrid[-10:11,-10:11,-5:6].reshape(3,-1)
r=np.sqrt(1+x*x+y*y+z*z)
for key in ['E','H','Js','J','Flow','Loss']:
    env=np.exp(-r/6)*np.exp(-.5j*r)
    p=np.stack([-y,x,np.cos(r)],1)*env[:,None]
    if key in ('H','Js'): p=p[:,[1,0,2]]*[1,-1,0]
    v=np.column_stack([x,y,z,p.real[:,0],p.imag[:,0],p.real[:,1],p.imag[:,1],p.real[:,2],p.imag[:,2]])
    if key=='Js': v=v[z==0]
    if key=='Flow': v=np.column_stack([x,y,z,x/r**2,y/r**2,z/r**2])
    if key=='Loss': v=np.column_stack([x,y,z,abs(env)**2])
    np.savetxt(root/(key+'.csv'),v,fmt='%.6g',delimiter=',',header={4:'x,y,z,loss',6:'x,y,z,Vx,Vy,Vz',9:'x,y,z,Xre,Xim,Yre,Yim,Zre,Zim'}[v.shape[1]])
