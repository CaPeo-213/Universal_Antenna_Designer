"""Reconstruct one calibrated planar layer. Geometry is kept on the source pixel grid."""

import math
from pathlib import Path
import re

import numpy as np
from PIL import Image

KIND = "pdf_planar"
TEMPLATES = {KIND: ("PDF planar model",)}
LIMIT = 4096
DEFAULTS = dict(
    substrate="FR4",
    epsilon_r=4.3,
    tan_delta=0.02,
    substrate_height_mm=1.6,
    copper_thickness_mm=0.035,
    frequency_ghz=3.8,
)
NUMERIC = {
    "epsilon_r": (1, 1000),
    "tan_delta": (0, 1),
    "substrate_height_mm": (0.001, 500),
    "copper_thickness_mm": (0.0001, 5),
    "frequency_ghz": (0.0001, 1000),
    "padding_mm": (0, 1000),
    "px_per_mm": (0.001, 100000),
}
ROLES = {"Patch", "Feed", "Arm", "Ground"}


def tiles(mask):
    """Coalesce equal horizontal spans vertically without filling holes."""
    out, active = [], {}
    for y, row in enumerate(mask):
        edges = np.flatnonzero(np.diff(np.pad(row.astype(np.int8), 1)))
        current = {}
        for x0, x1 in edges.reshape(-1, 2).tolist():
            key = x0, x1
            rect = active.get(key)
            if rect is None:
                rect = [x0, y, x1, y + 1]
                out.append(rect)
                if len(out) > LIMIT:
                    raise ValueError(
                        "Too many fragments. Choose a cleaner planar figure."
                    )
            rect[3] = y + 1
            current[key] = rect
        active = current
    return out


def selected(data, index, out):
    """Take a snapshot of the current scale, including a manual correction."""
    if type(index) is not int or not 0 <= index < len(data["dimensions"]["figures"]):
        raise ValueError("Choose a calibrated drawing.")
    d = data["dimensions"]["figures"][index]
    g = data["geometry"]["figures"][index]
    if any(d[k] != g[k] for k in ("source", "page", "figure", "analysis_size_px")):
        raise ValueError("Geometry and calibration refer to different figures.")
    if not d["px_per_mm"] or not g.get("mask"):
        raise ValueError("Calibrate a segmented drawing in Dimension Mapping first.")
    if (
        d["status"] == "Manual"
        and d.get("automatic", {}).get("status") == "Not to scale"
    ):
        raise ValueError("The caption identifies this figure as not to scale.")
    name = g["mask"]
    if not re.fullmatch(r"p\d+_figure_\d+_mask\.png", name):
        raise ValueError("Unexpected region mask name.")
    with Image.open(Path(out) / name) as src:
        if src.mode != "P" or list(src.size) != g["analysis_size_px"]:
            raise ValueError("Invalid mask format or resolution.")
        ids = np.asarray(src).copy()
    if set(np.unique(ids)) - {0} != {p["id"] for p in g["parts"]}:
        raise ValueError("Region labels do not match geometry.")
    metal = [p for p in g["parts"] if p["role"] in ROLES]
    roles = {p["role"] for p in metal}
    if not roles or ("Ground" in roles and len(roles) > 1):
        raise ValueError("Select a single conductor layer.")
    ink = np.isin(ids, [p["id"] for p in metal])
    yy, xx = np.nonzero(ink)
    box = [int(xx.min()), int(yy.min()), int(xx.max()) + 1, int(yy.max()) + 1]
    board = next((p["box"] for p in g["parts"] if p["role"] == "Board"), None)
    if board:
        box = [
            min(board[0], box[0]),
            min(board[1], box[1]),
            max(board[2], box[2]),
            max(board[3], box[3]),
        ]
    x, y, r, b = box
    regions = tiles(ink[y:b, x:r])
    options = {}
    stage = g.get("stage", {})
    rear = stage.get("back") or g.get("back")
    if rear:
        filename = rear["image"]
        if not re.fullmatch(r"p\d+_figure_\d+_back.png", filename):
            raise ValueError("Invalid back mask")
        with Image.open(Path(out) / filename) as pic:
            if pic.size != (r - x, b - y):
                raise ValueError("DGS size mismatch")
            options["back_tiles_px"] = tiles(np.asarray(pic.convert("L")) < 128)
    if stage:
        from .stages import parse_text

        info = parse_text(data["pages"])
        match = re.search(
            r"loss\s+tangent.{0,20}?\b(0\.\d+)",
            " ".join(p["text"] for p in data["pages"]),
            re.I,
        )
        if match and 0 < float(match[1]) < 1:
            options["tan_delta"] = float(match[1])
    return dict(
        source_sha256=data["sha256"],
        source_page=g["page"],
        source_figure=g["figure"],
        scale_status=d["status"],
        px_per_mm=d["px_per_mm"],
        crop_px=box,
        board_detected=bool(board),
        padding_mm=0.0 if board else 3.0,
        layer="bottom" if roles == {"Ground"} else "top",
        full_ground=bool(
            stage
            and info["full"]
            and "optim" not in stage["caption"].lower()
            and not stage.get("back")
        ),
        material="PEC",
        tiles_px=regions,
        slot_count=sum(p["role"] == "Slot" for p in g["parts"]),
        **{**DEFAULTS, **options},
    )


from materials.metals import METALS, metal_block


def normalize(kind, p):
    if kind != KIND or not isinstance(p, dict):
        raise ValueError("Expected a reconstructed planar design.")
    q = {}
    if "fractal_recipe" in p:
        from antennas.fractal.pro import options
        if "edited_mm" not in p or p.get("layer") != "top" or "back_tiles_px" in p:
            raise ValueError("Invalid fractal profile.")
        q["fractal_recipe"]=options(p["fractal_recipe"])
    if "library_id" in p:
        from antennas.pro import TEMPLATES as pro
        key = p["library_id"]
        size = p.get("library_scale", 1)
        if (not isinstance(key, str) or key not in pro or
                type(size) not in (int,float) or not .5 <= size <= 2):
            raise ValueError("Invalid Pro template")
        q.update(library_id=key, library_scale=size)
    for k, (lo, hi) in NUMERIC.items():
        v = p.get(k)
        if type(v) not in (float, int) or not lo <= v <= hi:
            raise ValueError(f"Invalid {k}. Expected {lo} to {hi}.")
        q[k] = float(v)
    for key in ("source_page", "source_figure", "slot_count"):
        v = p.get(key)
        if type(v) is not int or not (0 if key == "slot_count" else 1) <= v <= 1000000:
            raise ValueError("Invalid " + key)
        q[key] = v
    sha = p.get("source_sha256")
    if not isinstance(sha, str) or not re.fullmatch("[a-f0-9]{64}", sha):
        raise ValueError("Invalid PDF fingerprint.")
    q["source_sha256"] = sha
    if p.get("scale_status") not in (
        "Consistent",
        "Single reference",
        "Manual",
        "Auto • OCR",
        "Auto • Table",
    ):
        raise ValueError("Missing valid calibration.")
    if p.get("material") not in METALS or p.get("layer") not in ("top", "bottom"):
        raise ValueError("Invalid conductor or layer.")
    if (
        not isinstance(p.get("substrate"), str)
        or not 1 <= len(p["substrate"].strip()) <= 120
    ):
        raise ValueError("Enter a substrate name.")
    for k in ("board_detected", "full_ground"):
        if type(p.get(k)) is not bool:
            raise ValueError("Invalid board option.")
    if p["layer"] == "bottom" and p["full_ground"]:
        raise ValueError("Cannot cover a reconstructed ground with a second ground.")
    for k in (
        "substrate",
        "full_ground",
        "layer",
        "board_detected",
        "material",
        "scale_status",
    ):
        q[k] = p[k]

    def valid_box(v, width, height):
        if not (
            isinstance(v, list)
            and len(v) == 4
            and all(type(n) is int for n in v)
            and 0 <= v[0] < v[2] <= width
            and 0 <= v[1] < v[3] <= height
        ):
            raise ValueError("Invalid tile coordinates.")
        return list(v)

    x, y, r, b = q["crop_px"] = valid_box(p.get("crop_px"), 800, 800)
    rects = p.get("tiles_px")
    if not isinstance(rects, list) or not 1 <= len(rects) <= LIMIT:
        raise ValueError("Invalid number of metal tiles.")
    occupied = np.zeros((b - y, r - x), bool)
    q["tiles_px"] = []
    for raw in rects:
        a, c, u, v = rect = valid_box(raw, r - x, b - y)
        if occupied[c:v, a:u].any():
            raise ValueError("Overlapping metal tiles.")
        occupied[c:v, a:u] = True
        q["tiles_px"].append(rect)
    if "back_tiles_px" in p:
        back = p["back_tiles_px"]
        if (
            p["layer"] != "top"
            or p["full_ground"]
            or not isinstance(back, list)
            or not 1 <= len(back) <= LIMIT
        ):
            raise ValueError("Invalid back layer or duplicate ground")
        occupied.fill(False)
        q["back_tiles_px"] = []
        for raw in back:
            a, c, u, v = rect = valid_box(raw, r - x, b - y)
            if occupied[c:v, a:u].any():
                raise ValueError("Overlapping DGS tiles")
            occupied[c:v, a:u] = True
            q["back_tiles_px"].append(rect)
    for key in ("pattern_x_mm", "pattern_y_mm"):
        if key in p:
            if type(p[key]) not in (float, int) or not 0.0001 <= p[key] <= 1e7:
                raise ValueError("Invalid pattern extent")
            q[key] = float(p[key])
    if "vector_tol" in p:
        value = p["vector_tol"]
        if type(value) not in (int, float) or not 0 <= value <= 2:
            raise ValueError("Vector tolerance outside 0–2 px")
        q["vector_tol"] = float(value)
    if "edited_mm" in p:
        from .vector_edit import checked
        if "vector_tol" not in q:
            raise ValueError("Chỉnh sửa hình học cần chế độ Vector.")
        if p.get("blank_top") is True:
            q["blank_top"] = True
        q["edited_mm"] = checked(p["edited_mm"], allow_empty=True)
    if "parametric" in p:
        from .parametric import parameters
        if "vector_tol" not in q:
            raise ValueError("Tham số cần chế độ Vector.")
        q = parameters(q, p["parametric"])
    if "feed_px" in p:
        from research.pdf_port import endpoints

        q["feed_px"] = p["feed_px"]
        endpoints(q)
        q["feed_px"] = [point.copy() for point in p["feed_px"]]
    return q


def calculate(kind, params):
    p = normalize(kind, params)
    x, y, r, b = p["crop_px"]
    from research.pdf_port import pitch, extents, endpoints

    sx, sy = pitch(p)
    width, height = extents(p)
    port = dict(pdf_port=endpoints(p)) if "feed_px" in p else {}
    extra = 2 * p["padding_mm"]
    vector = {}
    area = sum((u - a) * (v - c) for a, c, u, v in p["tiles_px"]) * sx * sy
    if "vector_tol" in p:
        from .vector_geometry import model, stats

        parts = model(p)
        vector = dict(vector=stats(parts))
        area = sum(q["area_mm2"] for q in parts if q["role"] == "Pattern")
    return dict(
        antenna_type=KIND,
        geometry_mode="reconstructed",
        board_x_mm=width + extra,
        board_y_mm=height + extra,
        pattern_x_mm=width,
        pattern_y_mm=height,
        full_ground=p["full_ground"],
        **port,
        metal_area_mm2=area,
        **vector,
        metal_tiles=len(p["tiles_px"]),
        back_tiles=len(p.get("back_tiles_px", [])),
        **{k: p[k] for k in DEFAULTS},
    )


def solids(params):
    """Yield (layer, xmin, xmax, ymin, ymax, zmin, zmax) in mm, Y up."""
    p = normalize(KIND, params)
    d = calculate(KIND, p)
    x, y = d["board_x_mm"] / 2, d["board_y_mm"] / 2
    h, t = p["substrate_height_mm"], p["copper_thickness_mm"]
    yield "Substrate", -x, x, -y, y, 0.0, h
    if p["full_ground"]:
        yield "Ground", -x, x, -y, y, -t, 0.0
    from research.pdf_port import pitch

    sx, sy = pitch(p)
    margin = p["padding_mm"]
    ox, oy = -x + margin, y - margin
    for a, c, u, v in p.get("back_tiles_px", []):
        yield "Ground", ox + a * sx, ox + u * sx, oy - v * sy, oy - c * sy, -t, 0.0
    z = h if p["layer"] == "top" else -t
    for a, c, u, v in p["tiles_px"]:
        yield "Pattern", ox + a * sx, ox + u * sx, oy - v * sy, oy - c * sy, z, z + t


def design(params):
    from designs.design_manager import DesignManager

    return DesignManager.create_design(KIND, params, name=("Fractal Pro • "+params["fractal_recipe"]["kind"] if "fractal_recipe" in params else params.get("library_id","PDF planar reconstruction")))


def macro(params):
    """CST geometry macro. Only numeric model values reach the VBA body."""
    p = normalize(KIND, params)
    if "vector_tol" in p:
        from cst_engine.vector_plan import macro as vector_macro

        return vector_macro(p)
    blocks = list(solids(p))
    chunks = [blocks[i : i + 64] for i in range(0, len(blocks), 64)]
    lines = ["""' UAD planar reconstruction. Run once in an empty 3D project.
Sub Main()
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
With Material
 .Reset
 .Name "UAD_PDF_Dielectric"
 .Folder ""
 .FrqType "all"
 .Type "Normal"
 .Epsilon "%.12g"
 .Mue "1"
 .Kappa "0"
 .TanD "%.12g"
 .TanDFreq "%.12g"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With""" % (p["epsilon_r"], p["tan_delta"], p["frequency_ghz"])]
    conductor, block = metal_block("PDF", p["material"])
    if block:
        lines.append(block)
    lines.extend("Call BuildLayer%d" % i for i in range(len(chunks)))
    lines.append("End Sub")
    for i, chunk in enumerate(chunks):
        lines.append("Sub BuildLayer%d()" % i)
        for j, (role, *box) in enumerate(chunk):
            mat = "UAD_PDF_Dielectric" if role == "Substrate" else conductor
            lines.extend(
                [
                    "With Brick",
                    " .Reset",
                    f' .Name "{role}_{i*64+j}"',
                    ' .Component "UAD_PDF"',
                    f' .Material "{mat}"',
                ]
            )
            for k, axis in enumerate("XYZ"):
                lines.append(f' .{axis}range "{box[2*k]:.9f}", "{box[2*k+1]:.9f}"')
            lines.extend([" .Create", "End With"])
        lines.append("End Sub")
    return "\n".join(lines) + "\n"
