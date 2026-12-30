"""Cut perpendicular through-tabs using their projected footprint in the host plane."""
from shapely import Polygon
from shapely.ops import unary_union
import numpy as np


def footprint(basis, start, end, a, b):
    return Polygon([(basis @ np.array([x,0,y]))[:2]
                    for x,y in ((start,a),(end,a),(end,b),(start,b))])


def cut(parts, tools, clearance):
    # tools contain the XY section and the actual Z span of each vertical tab
    if not np.isfinite(clearance) or clearance<0:
        raise ValueError("Dung sai khe không hợp lệ.")
    masks=[poly.buffer(clearance,join_style=2) for poly,_,_ in tools]
    for i,m in enumerate(masks):
        if not parts[0].profile.contains(m) or any(m.intersects(n) for n in masks[:i]):
            raise ValueError("Khe vượt đế hoặc giao khe khác.")
    for p in parts:
        active=[mask for mask,(_,lo,hi) in zip(masks,tools)
                if lo<p.z+p.height-1e-9 and hi>p.z+1e-9 and mask.intersects(p.profile)]
        if not active:
            continue
        if not np.allclose(p.basis,np.eye(3)) or np.any(p.offset):
            raise ValueError("Auto Cut cần tấm nhận nằm ngang.")
        poly=p.profile.difference(unary_union(active))
        if poly.is_empty or poly.geom_type!='Polygon' or not poly.is_valid:
            raise ValueError("Khe làm tách cánh bức xạ. Giảm tai hoặc dung sai.")
        p.profile=poly
        p.__dict__.pop("vertices",None)
