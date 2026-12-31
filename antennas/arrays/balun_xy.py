"""Compile upright U/Z laminates as connected stacks of XY sections.

All outlines (board, copper, tongues, cutter) are now in the radiator plane.
No CST local normal for a vertical profile, rotation or half-board translation.
"""
from dataclasses import dataclass
from math import isclose
from shapely import Polygon, LineString, box, union_all
from shapely.geometry.polygon import orient
from .autocut import footprint


@dataclass(frozen=True)
class Section:
    low: float
    high: float
    left: float
    right: float
    xy: Polygon

    def adjacent(self,other):
        return ((self.high==other.low or self.low==other.high)
                and min(self.right,other.right)>max(self.left,other.left)+1e-10)


def sections(part):
    """Exact sweep of rectilinear profiles. Each new piece shares a full face patch."""
    poly=part.profile
    rings=[poly.exterior,*poly.interiors]
    levels=sorted({z for ring in rings for x,z in ring.coords})
    for ring in rings:
        pts=list(ring.coords)
        if any(abs(x-u)>1e-10 and abs(y-v)>1e-10
               for (x,y),(u,v) in zip(pts,pts[1:])):
            raise ValueError("Biên dạng balun có cạnh xiên trong mặt phẳng đứng.")
    a,_,b,_=poly.bounds
    pieces=[]
    for lo,hi in zip(levels,levels[1:]):
        mid=(lo+hi)/2
        cut=poly.intersection(LineString([(a-1,mid),(b+1,mid)]))
        for segment in getattr(cut,'geoms',[cut]):
            left,_,right,_=segment.bounds
            xy=footprint(part.basis,left,right,part.z,part.z+part.height)
            pieces.append(Section(lo,hi,left,right,orient(xy,sign=1)))
    rebuilt=union_all([box(p.left,p.low,p.right,p.high) for p in pieces])
    if rebuilt.symmetric_difference(poly).area>1e-8:
        raise ValueError("Mặt cắt không bảo toàn biên dạng balun.")
    # Grow from the widest piece rather than attempting to unite disjoint legs.
    pieces.sort(key=lambda p:p.right-p.left)
    ordered=[pieces.pop()]
    while pieces:
        for i,p in enumerate(pieces):
            if any(p.adjacent(q) for q in ordered):
                ordered.append(pieces.pop(i))
                break
        else:
            raise ValueError("Có phần balun rời, không thể ghép khối.")
    return ordered


def validate(e):
    """Check the physical sections, not just the point used to place a tongue."""
    stacks={i:sections(e.parts[i]) for i in range(5,13)}
    for j in range(5,9):
        for k in range(9,13):
            for p in stacks[j]:
                for q in stacks[k]:
                    if min(p.high,q.high)-max(p.low,q.low)>1e-9 and p.xy.intersection(q.xy).area>1e-9:
                        raise ValueError(f"Balun B{j} và B{k} chồng thể tích. Kiểm tra khe và đường đồng.")
    if e.snapshot['auto_cut']:
        holes=[Polygon(r) for r in e.parts[0].profile.interiors]
        if len(holes)!=4 or len(e.parts)!=17:
            raise ValueError("Cần đúng bốn tai và bốn lỗ.")
        for i in range(13,17):
            tab=e.parts[i]
            parent=5 if i<15 else 9
            top=union_all([p.xy for p in stacks[parent] if isclose(p.high,tab.z,abs_tol=1e-10)])
            if tab.profile.difference(top).area>1e-9:
                raise ValueError(f"Tai B{i} nằm ngoài thân B{parent}.")
            hole=min(holes,key=lambda p:p.centroid.distance(tab.profile.centroid))
            holes.remove(hole)
            mask=tab.profile.buffer(e.snapshot['clearance'],join_style=2)
            if hole.symmetric_difference(mask).area>1e-9:
                raise ValueError(f"Khe B{i} lệch khỏi tai balun.")
    return stacks


def emit(name,stack,center,medium,extrude):
    import numpy as np
    for k,p in enumerate(stack):
        item=f'{name}_Slice{k}' if k else name
        code=extrude(item,p.xy.exterior,center+np.array([0.,0.,p.low]),np.eye(3),
                     p.high-p.low,medium)
        if k:
            code+=f'\nSolid.Add "UAD_Array:{name}", "UAD_Array:{item}"'
        yield item,code


def _read(code):
    """Recover XY polygons from the serialized CST history, including translation."""
    import re
    def values(s):
        return tuple(float(x) for x in re.findall('"([^"]+)"',s))
    lines=code.splitlines()
    def field(key):
        return values(next(s for s in lines if s.startswith(' .'+key+' ')))
    if field('Uvector')!=(1,0,0) or field('Vvector')!=(0,1,0):
        raise ValueError('Balun không cùng hệ XY với radiator.')
    x,y,z=field('Origin')
    xy=Polygon([(x+u,y+v) for s in lines if s.startswith((' .Point ',' .LineTo '))
                for u,v in [values(s)]])
    return xy,z,z+field('Height')[0]


def audit(steps,arr,e):
    """Verify body centering independently of the tab/cutter source geometry."""
    from math import sqrt
    byname=dict(steps)
    out=[]
    cfg=e.snapshot
    tol=1e-7
    for i,center in enumerate(arr.xyz,1):
        prefix=f'E{i}_B'
        slots=[_read(byname[prefix+'0_C'+str(k)]) for k in range(4)] if cfg['auto_cut'] else []
        for j,sign in [(5,1),(9,-1)]:
            name=prefix+str(j)
            pieces=[_read(byname[name])]
            k=1
            while name+'_Slice'+str(k) in byname:
                pieces.append(_read(byname[name+'_Slice'+str(k)]))
                k+=1
            ztop=center[2]+cfg['height']
            top=union_all([p for p,lo,hi in pieces if abs(hi-ztop)<tol])
            def normal(p):
                return (sign*(p.x-center[0])-(p.y-center[1]))/sqrt(2)
            for p,lo,hi in pieces:
                if abs(normal(p.centroid))>tol or hi<=lo:
                    raise ValueError(f'{name} lệch khỏi mặt trung tâm PCB.')
            if not cfg['auto_cut']:
                continue
            for idx in ([13,14] if j==5 else [15,16]):
                key=prefix+str(idx)
                tab,z0,z1=_read(byname[key])
                hole,low,high=min(slots,key=lambda item:item[0].centroid.distance(tab.centroid))
                slots.remove((hole,low,high))
                lateral=abs(normal(tab.centroid))
                delta=hole.centroid.distance(tab.centroid)
                mask=tab.buffer(cfg['clearance'],join_style=2)
                if (top.is_empty or not top.buffer(tol).covers(tab) or abs(z0-ztop)>tol
                        or z1<ztop+cfg['foil']+cfg['pcb']-tol
                        or low>ztop+cfg['foil'] or high<ztop+cfg['foil']+cfg['pcb']
                        or max(delta,lateral,mask.hausdorff_distance(hole))>tol
                        or f'Solid.Add "UAD_Array:{name}", "UAD_Array:{key}"' not in byname[key]):
                    raise ValueError(f'{key} không khớp thân PCB hoặc lỗ radiator.')
                out.append([i,name,key,tab.centroid.x,tab.centroid.y,z0,z1,
                            hole.centroid.x,hole.centroid.y,lateral,delta,cfg['clearance']])
    return out


def save_audit(root,job):
    import csv
    rows=getattr(job,'balun_rows',None)
    if rows:
        with (root/'balun_fit.csv').open('w',encoding='utf-8-sig',newline='') as stream:
            writer=csv.writer(stream)
            writer.writerow('element body tab x_mm y_mm z_base_mm z_top_mm hole_x_mm hole_y_mm body_delta_mm hole_delta_mm clearance_mm'.split())
            writer.writerows(rows)
