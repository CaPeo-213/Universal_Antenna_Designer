"""One geometry adapter shared by array preview and CST export."""

from dataclasses import dataclass
from functools import cached_property
import numpy as np
from shapely import box, Point, Polygon, union_all
from antennas import library
from antennas.catalog import REGISTRY
from research.sketch_geometry import shape, polygons
from research.reconstruction import design
from research.pdf_port import endpoints
from research.vector_export import mesh
from simulation.setup import plan


@dataclass
class Prism:
    profile: Polygon
    z: float
    height: float
    dielectric: bool = False
    basis: object = None
    offset: object = None

    def __post_init__(self):
        if self.basis is None:
            self.basis = np.eye(3)
        if self.offset is None:
            self.offset = np.zeros(3)

    @cached_property
    def vertices(self):
        v = np.asarray(self.profile.exterior.coords)
        return (
            np.vstack(
                [
                    np.column_stack((v, np.full(len(v), h)))
                    for h in (self.z, self.z + self.height)
                ]
            )
            @ self.basis.T
            + self.offset
        )

    def faces(self):
        rings = [
            dict(xy=list(r.coords)[:-1])
            for r in (self.profile.exterior, *self.profile.interiors)
        ]
        for face in mesh(
            dict(rings=rings, area_mm2=self.profile.area), self.z, self.height
        ):
            yield np.array(face) @ self.basis.T + self.offset


@dataclass
class Element:
    key: str
    parts: list
    ports: np.ndarray
    data: dict
    metal: str
    snapshot: object = None

    @cached_property
    def bounds(self):
        v = np.vstack([s.vertices for s in self.parts])
        return v.min(0), v.max(0)

    @property
    def frequency(self):
        return self.data["frequency_ghz"]


def slanted(freq):
    # Separate the two axes vertically so their feed conductors cannot short.
    length = 0.475 * 299.792458 / freq
    gap = 0.018 * length
    radius = 0.008 * length
    parts = []
    ports = []
    for sign in (1, -1):
        axis = np.array([1, sign, 0]) / np.sqrt(2)
        u = np.array([0, 0, 1])
        basis = np.column_stack([u, np.cross(axis, u), axis])
        center = u * sign * 2 * radius
        for low in (-length / 2, gap / 2):
            parts.append(
                Prism(
                    Point(0, 0).buffer(radius, quad_segs=8),
                    low,
                    (length - gap) / 2,
                    False,
                    basis,
                    center,
                )
            )
        ports.append([center - axis * gap / 2, center + axis * gap / 2])
    return Element(
        library.CROSS, parts, np.array(ports), dict(frequency_ghz=freq), "PEC"
    )


def planar(key, snapshot):
    p = design(snapshot if snapshot is not None else library.planar(key))["parameters"]
    if key in library.FRACTALS:
        if (
            p.get("fractal_recipe", {}).get("kind")
            != library.FRACTALS[key].name.split()[0]
        ):
            raise ValueError("Sai mẫu fractal.")
    elif p.get("library_id") != key:
        raise ValueError("Sai mã mẫu.")
    if not p.get("edited_mm"):
        raise ValueError("Không có đồng.")
    x = p["pattern_x_mm"] / 2 + p["padding_mm"]
    y = p["pattern_y_mm"] / 2 + p["padding_mm"]
    h, t = p["substrate_height_mm"], p["copper_thickness_mm"]
    base = box(-x, -y, x, y)
    parts = [Prism(base, 0, h, True)]
    if p["full_ground"]:
        parts.append(Prism(base, -t, t))
    for q in p["edited_mm"]:
        parts.append(Prism(shape(q), h if q["layer"] == "top" else -t, t))
    if "feed_px" not in p:
        points = [[110, 120], [130, 120]] if "printed_dipole" in key else [[120, 235]]
        p = design(dict(p, feed_px=points))["parameters"]
    return Element(key, parts, np.array([endpoints(p)]), p, p["material"], p)


def element(key, snapshot=None):
    if key == "station183":
        from .station import Station
        return Station.from_record(snapshot or {}).element()
    if key not in library.ENTRIES:
        raise ValueError("Mẫu chưa được cài đặt.")
    if key == library.CROSS:
        return slanted(3.8)
    if key in library.EXTRA:
        return planar(key, snapshot)
    d, _ = REGISTRY.generate(key, snapshot)
    f = d["frequency_ghz"]
    sim = plan(key, d, f * 0.8, f * 1.2)
    parts = []
    if hasattr(sim, "p1"):
        ports = [[sim.p1, sim.p2]]
    else:
        ports = [[(sim.x, 0, 0), (sim.x, 0, sim.h)]]
    if key == "yagi":
        from antennas.yagi.model import rods

        for _, x, z1, z2 in rods(d):
            parts.append(
                Prism(Point(x, 0).buffer(d["radius_mm"], quad_segs=8), z1, z2 - z1)
            )
    elif "dipole" in key:
        for z in (-d["arm_length_mm"] - d["gap_mm"] / 2, d["gap_mm"] / 2):
            parts.append(
                Prism(
                    Point(0, 0).buffer(d["radius_mm"], quad_segs=8),
                    z,
                    d["arm_length_mm"],
                )
            )
        # Cyclic permutations preserve the right-handed extrusion frame.
        for part in parts:
            part.basis = np.roll(np.eye(3), {"X": 1, "Y": 2, "Z": 0}[d["axis"]], axis=0)
    elif "monopole" in key:
        if d["ground_shape"] == "circular":
            ground = Point(0, 0).buffer(d["ground_radius_mm"], quad_segs=32)
        else:
            x, y = d["ground_length_mm"] / 2, d["ground_width_mm"] / 2
            ground = box(-x, -y, x, y)
        t = d["ground_thickness_mm"]
        parts = [
            Prism(ground, -t, t),
            Prism(
                Point(0, 0).buffer(d["radius_mm"], quad_segs=8),
                d["gap_mm"],
                d["rod_length_mm"],
            ),
        ]
    elif key in ("hilbert", "minkowski"):
        from antennas.fractal.model import strips

        t = d["thickness_mm"]
        strips_xy = [box(a, c, b, e) for _, _, (a, b, c, e, _, _) in strips(d)]
        parts = [Prism(g, -t / 2, t) for g in polygons(union_all(strips_xy))]
    else:
        copper = []
        for s in REGISTRY.get(key).preview(d):
            a, b, c, e, z, u = s.bounds
            g = (
                box(a, c, b, e)
                if s.shape == "box"
                else Point((a + b) / 2, (c + e) / 2).buffer((b - a) / 2, quad_segs=32)
            )
            if s.role in ("radiator", "feed"):
                copper.append(g)
            else:
                parts.append(Prism(g, z, u - z, s.role == "substrate"))
        parts.extend(
            Prism(g, d["substrate_height_mm"], d["copper_thickness_mm"])
            for g in polygons(union_all(copper))
        )
    if key == "rectangular":
        edge = parts[0].profile.bounds[0]
        ports = [[(edge, 0, 0), (edge, 0, sim.h)]]
    return Element(
        key,
        parts,
        np.array(ports),
        d,
        d.get("conductor", d.get("material", "PEC")),
        snapshot,
    )


def from_file(path):
    from designs.design_manager import DesignManager

    record = DesignManager.load_design(path)
    k = record["antenna_type"]
    data = record["parameters"]
    if k == "pdf_planar":
        if "fractal_recipe" in data:
            k = "fp_" + data["fractal_recipe"]["kind"].lower()
        else:
            k = data.get("library_id")
    if k not in library.ENTRIES:
        raise ValueError("Hãy chọn thiết kế có mẫu trong Antenna Library.")
    return element(k, data)


def overlap(arr, e):
    # Conservative separating-axis test on oriented element envelopes.
    lo, hi = e.bounds
    half = (hi - lo) / 2
    centers = arr.xyz + arr.frames @ ((lo + hi) / 2)
    for i, R in enumerate(arr.frames[:-1]):
        delta = centers[i + 1 :] - centers[i]
        # All frames rotate around the common Y axis.
        select = (abs(delta[:, 1]) <= 2 * half[1] + 1e-7) & (
            np.linalg.norm(delta, axis=1) <= 2 * np.linalg.norm(half) + 1e-7
        )
        for j in np.flatnonzero(select) + i + 1:
            S = arr.frames[j]
            axes = np.vstack([R.T, S.T])
            spans = abs(axes @ R) @ half + abs(axes @ S) @ half
            if np.all(abs(axes @ (centers[j] - centers[i])) <= spans + 1e-7):
                return i + 1, j + 1
    return None
