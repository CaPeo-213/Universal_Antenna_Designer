import math
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class GeometrySolid:
    name: str
    role: str
    shape: str

    # xmin, xmax, ymin, ymax, zmin, zmax
    bounds: Tuple[float, float, float, float, float, float]

    def __post_init__(self):

        if self.shape not in ("box", "cylinder"):
            raise ValueError("Unsupported geometry shape.")

        if len(self.bounds) != 6:
            raise ValueError("Invalid geometry bounds.")

        if not all(math.isfinite(value) for value in self.bounds):
            raise ValueError("Invalid geometry coordinates.")

        xmin, xmax, ymin, ymax, zmin, zmax = self.bounds

        if not (xmin < xmax and ymin < ymax and zmin < zmax):
            raise ValueError(f"Invalid dimensions: {self.name}")

    @property
    def width(self):
        return self.bounds[1] - self.bounds[0]

    @property
    def depth(self):
        return self.bounds[3] - self.bounds[2]

    @property
    def height(self):
        return self.bounds[5] - self.bounds[4]


def build_rectangular_geometry(dimensions):

    d = dimensions

    length = float(d["patch_length_mm"])
    width = float(d["patch_width_mm"])

    ground_length = float(d["ground_length_mm"])
    ground_width = float(d["ground_width_mm"])

    h = float(d["substrate_height_mm"])
    tc = float(d["copper_thickness_mm"])
    feed_width = float(d["feed_width_mm"])

    if not (
        0 < length < ground_length
        and 0 < width < ground_width
        and 0 < feed_width <= width
        and h > 0
        and tc > 0
    ):
        raise ValueError("Invalid rectangular patch dimensions.")

    board_x = ground_length / 2
    board_y = ground_width / 2

    patch_x = length / 2
    patch_y = width / 2

    return [
        GeometrySolid(
            name="Ground",
            role="ground",
            shape="box",
            bounds=(-board_x, board_x, -board_y, board_y, -tc, 0.0),
        ),
        GeometrySolid(
            name="Substrate",
            role="substrate",
            shape="box",
            bounds=(-board_x, board_x, -board_y, board_y, 0.0, h),
        ),
        GeometrySolid(
            name="Patch",
            role="radiator",
            shape="box",
            bounds=(-patch_x, patch_x, -patch_y, patch_y, h, h + tc),
        ),
        GeometrySolid(
            name="Feed_Line",
            role="feed",
            shape="box",
            bounds=(-board_x, -patch_x, -feed_width / 2, feed_width / 2, h, h + tc),
        ),
    ]


def build_circular_geometry(dimensions):

    d = dimensions

    radius = float(d["patch_radius_mm"])

    ground_radius = float(d["ground_radius_mm"])

    h = float(d["substrate_height_mm"])

    tc = float(d["copper_thickness_mm"])

    if not (0 < radius < ground_radius and h > 0 and tc > 0):
        raise ValueError("Invalid circular patch dimensions.")

    r = radius
    rg = ground_radius

    return [
        GeometrySolid(
            name="Circular_Ground",
            role="ground",
            shape="cylinder",
            bounds=(-rg, rg, -rg, rg, -tc, 0.0),
        ),
        GeometrySolid(
            name="Circular_Substrate",
            role="substrate",
            shape="cylinder",
            bounds=(-rg, rg, -rg, rg, 0.0, h),
        ),
        GeometrySolid(
            name="Circular_Patch",
            role="radiator",
            shape="cylinder",
            bounds=(-r, r, -r, r, h, h + tc),
        ),
    ]


def build_patch_geometry(antenna_type, dimensions):

    antenna_type = antenna_type.lower().strip()

    if antenna_type == "rectangular":
        return build_rectangular_geometry(dimensions)

    if antenna_type == "circular":
        return build_circular_geometry(dimensions)

    raise ValueError(f"Geometry preview not supported: {antenna_type}")


def geometry_bounds(solids):

    if not solids:
        raise ValueError("Geometry is empty.")

    return (
        min(s.bounds[0] for s in solids),
        max(s.bounds[1] for s in solids),
        min(s.bounds[2] for s in solids),
        max(s.bounds[3] for s in solids),
        min(s.bounds[4] for s in solids),
        max(s.bounds[5] for s in solids),
    )
