"""Planar starting geometries, with exact mm contours and raster masks for port picking."""

from dataclasses import dataclass
import hashlib
import math
import numpy as np
from shapely import box, Point, Polygon, LineString, contains_xy
from shapely.affinity import scale, translate
from antennas.patch.patch_calculator import calculate_rectangular_patch
from research.new_sketch import board
from research.reconstruction import tiles, design
from research.sketch_geometry import records

GROUPS = {
    "Slot Patch": (
        "U H C L T Cross X Twin Diagonal Dumbbell Square Round",
        "Khe trên patch, ground đặc.",
    ),
    "Contour Patch": (
        "E Notched Butterfly Truncated Octagon Hexagon Ellipse Stadium",
        "Biến đổi biên patch, ground đặc.",
    ),
    "Printed Monopole": (
        "Disc Ellipse Triangle Diamond Hexagon Trapezoid Spade Fork Ring Crescent",
        "Đường cấp in phía trên, ground ngắn phía sau.",
    ),
    "Printed Dipole": (
        "Strip Bowtie Stepped Paddle Flared Cap",
        "Cấp cân bằng qua khe giữa hai nhánh.",
    ),
    "DGS Patch": (
        "Dumbbell Cross H U Twin Round",
        "Khe trên ground. Xem ở tab BOTTOM.",
    ),
}
GRID = 240


@dataclass(frozen=True)
class Template:
    family: str
    shape: str
    description: str

    @property
    def key(self):
        return ("pro_" + self.family + "_" + self.shape).lower().replace(" ", "_")

    @property
    def name(self):
        return self.shape + " • " + self.family

    def matches(self, text, family):
        fields = (self.name + " " + self.key + " " + self.description).casefold()
        return family in (None, self.family) and all(
            w in fields for w in text.casefold().split()
        )


TEMPLATES = {}
for family, (names, desc) in GROUPS.items():
    for name in names.split():
        spec = Template(family, name, desc)
        TEMPLATES[spec.key] = spec


def path(*pts):
    return LineString(pts).buffer(0.055, cap_style=2, join_style=2)


def disc(x=0, y=0, r=1):
    return Point(x, y).buffer(r, quad_segs=20)


def slot(name):
    a, b = 0.48, 0.50
    hor = box(-0.64, -0.06, 0.64, 0.06)
    bar = box(-0.06, -0.54, 0.06, 0.54)
    pair = translate(bar, -a) | translate(bar, a)
    slant = path((-a, -b), (a, b))
    return {
        "U": path((-a, b), (-a, -b), (a, -b), (a, b)),
        "H": pair | box(-a, -0.06, a, 0.06),
        "C": path((a, b), (-a, b), (-a, -b), (a, -b)),
        "L": path((-a, b), (-a, -b), (a, -b)),
        "T": translate(hor, 0, b) | box(-0.06, -0.61, 0.06, b),
        "Cross": hor | box(-0.06, -0.66, 0.06, 0.66),
        "X": slant | scale(slant, -1, 1, origin=(0, 0)),
        "Twin": pair,
        "Diagonal": slant,
        "Dumbbell": disc(-a, 0, 0.22) | disc(a, 0, 0.22) | box(-a, -0.055, a, 0.055),
        "Square": box(-0.4, -0.4, 0.4, 0.4),
        "Round": disc(r=0.42),
    }[name]


def contour(name):
    full = box(-1, -1, 1, 1)
    if name == "E":
        return full - box(-0.56, -0.13, -0.36, 1.1) - box(0.36, -0.13, 0.56, 1.1)
    if name == "Notched":
        return full - box(-0.18, 0.34, 0.18, 1.1)
    if name == "Butterfly":
        return Polygon([(-1, -1), (1, -1), (0.55, 0), (1, 1), (-1, 1), (-0.55, 0)])
    if name == "Truncated":
        return Polygon([(-1, -0.6), (-0.6, -1), (1, -1), (1, 0.6), (0.6, 1), (-1, 1)])
    if name == "Octagon":
        return Polygon(
            [
                (-0.6, -1),
                (0.6, -1),
                (1, -0.6),
                (1, 0.6),
                (0.6, 1),
                (-0.6, 1),
                (-1, 0.6),
                (-1, -0.6),
            ]
        )
    if name == "Hexagon":
        return Polygon(
            [(-0.52, -1), (0.52, -1), (1, 0), (0.52, 1), (-0.52, 1), (-1, 0)]
        )
    if name == "Ellipse":
        return disc()
    if name == "Stadium":
        return box(-0.6, -0.6, 0.6, 0.6).buffer(0.4)
    raise ValueError(name)


def monopole(name):
    if name == "Disc":
        return disc()
    if name == "Ellipse":
        return scale(disc(), 0.68, 1)
    if name == "Triangle":
        return Polygon([(0, -1), (-1, 1), (1, 1)])
    if name == "Diamond":
        return Polygon([(0, -1), (-1, 0), (0, 1), (1, 0)])
    if name == "Hexagon":
        return contour(name)
    if name == "Trapezoid":
        return Polygon([(-0.32, -1), (0.32, -1), (1, 1), (-1, 1)])
    if name == "Spade":
        return disc(0, 0.22, 0.78).union(Point(0, -1)).convex_hull
    if name == "Fork":
        return box(-0.78, -1, 0.78, 1) - box(-0.46, -0.56, 0.46, 1.1)
    if name == "Ring":
        return disc() - disc(r=0.63)
    if name == "Crescent":
        return disc() - disc(0, 0.49, 0.77)
    raise ValueError(name)


def arm(name):
    strip = box(0, -0.12, 1, 0.12)
    if name == "Strip":
        return strip
    if name == "Bowtie":
        return Polygon([(0, -0.085), (1, -0.94), (1, 0.94), (0, 0.085)])
    if name == "Stepped":
        return strip | box(0.40, -0.26, 0.72, 0.26) | box(0.71, -0.46, 1, 0.46)
    if name == "Paddle":
        return strip | disc(0.7, 0, 0.30)
    if name == "Flared":
        return Polygon(
            [(0, -0.08), (0.35, -0.08), (1, -0.67), (1, 0.67), (0.35, 0.08), (0, 0.08)]
        )
    if name == "Cap":
        return strip | box(0.85, -0.66, 1, 0.66)
    raise ValueError(name)


def picking_mask(geometry, w, h):
    a = (np.arange(GRID) + 0.5) / GRID - 0.5
    return tiles(contains_xy(geometry, a[None, :] * w, -a[:, None] * h))


def build(
    key,
    frequency_ghz=3.8,
    epsilon_r=4.3,
    substrate_height_mm=1.6,
    tan_delta=0.02,
    substrate="FR4",
    size=1.0,
):
    """Return validated inputs for the shared CAD and CST paths."""
    t = TEMPLATES[key]
    f, er, h = frequency_ghz, epsilon_r, substrate_height_mm
    for value, lo, hi in [
        (f, 0.1, 60),
        (er, 1.05, 25),
        (h, 0.01, 10),
        (size, 0.5, 2),
        (tan_delta, 0, 1),
    ]:
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError("Thông số mẫu nằm ngoài giới hạn.")
    d = calculate_rectangular_patch(f, er, h, tan_delta=tan_delta)
    guided = 299.792458 / f / math.sqrt((er + 1) / 2)
    ground = None
    full = False
    name = t.shape
    if t.family == "Printed Dipole":
        length = 0.235 * guided * size
        w = 2.35 * length
        height = 1.23 * length
        right = translate(
            scale(arm(name), length, length * 0.49, origin=(0, 0)), 4 * w / GRID
        )
        metal = right | scale(right, -1, 1, origin=(0, 0))
    else:
        feed = d["feed_width_mm"]
        if t.family == "Printed Monopole":
            radius = guided * 0.123 * size
            w, height = 3.1 * radius, 4 * radius
            if feed >= 1.35 * radius:
                raise ValueError("Đường cấp quá rộng. Giảm h hoặc tăng kích thước.")
            body = translate(
                scale(monopole(name), radius, radius, origin=(0, 0)), 0, 0.59 * radius
            )
            metal = body | box(-feed / 2, -height / 2, feed / 2, -0.33 * radius)
            ground = box(-w / 2, -height / 2, w / 2, -0.53 * radius)
        else:
            a, b = d["patch_width_mm"] * 0.5 * size, d["patch_length_mm"] * 0.5 * size
            if b <= 0 or feed >= a:
                raise ValueError("Giảm độ dày nền hoặc tăng kích thước patch.")
            margin = max(4 * h, 0.42 * a)
            w, height = 2 * (a + margin), 2 * (b + margin)
            body = box(-1, -1, 1, 1)
            # Keep round/square apertures isotropic even on a wide patch.
            if t.family in ("Slot Patch", "DGS Patch"):
                aperture = slot(name)
                if name in ("Square", "Round"):
                    aperture = scale(
                        aperture, min(a, b) / a, min(a, b) / b, origin=(0, 0)
                    )
            if t.family == "Slot Patch":
                body = body - aperture
            if t.family == "Contour Patch":
                body = contour(name)
            metal = scale(body, a, b, origin=(0, 0)) | box(
                -feed / 2, -height / 2, feed / 2, -0.92 * b
            )
            if t.family == "DGS Patch":
                ground = box(-w / 2, -height / 2, w / 2, height / 2) - scale(
                    aperture, a, b, origin=(0, 0)
                )
            else:
                full = True
    if not metal.is_valid or (
        t.family != "Printed Dipole" and metal.geom_type != "Polygon"
    ):
        raise ValueError("Kiểm tra tiếp xúc đường cấp.")
    p = board(w, height, w, height, ground=full)
    p.update(
        frequency_ghz=f,
        epsilon_r=er,
        substrate_height_mm=h,
        tan_delta=tan_delta,
        substrate=substrate,
        crop_px=[0, 0, GRID, GRID],
        px_per_mm=GRID / w,
        source_sha256=hashlib.sha256(
            repr((key, w, height, er, h)).encode()
        ).hexdigest(),
        tiles_px=picking_mask(metal, w, height),
        edited_mm=records(metal, "top"),
        library_id=key,
        library_scale=size,
    )
    if ground is not None:
        p["back_tiles_px"] = picking_mask(ground, w, height)
        p["edited_mm"].extend(records(ground, "bottom"))
    p["slot_count"] = sum(len(q["rings"]) - 1 for q in p["edited_mm"])
    return design(p)["parameters"]
