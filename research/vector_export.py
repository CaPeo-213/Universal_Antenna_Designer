"""Use the same vector model for OBJ, previews and machine-readable output."""

import json
import numpy as np
from mapbox_earcut import triangulate_float64
from .vector_geometry import model, polygon, stats


def mesh(part, z, t):
    rings = part["rings"]
    points = np.array([v for r in rings for v in r["xy"]], dtype=float)
    end = np.cumsum([len(r["xy"]) for r in rings], dtype=np.uint32)
    faces = triangulate_float64(points, end).reshape(-1, 3).astype(int)
    a, b, c = points[faces].transpose(1, 0, 2)
    area = (
        abs(
            (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1])
            - (c[:, 0] - a[:, 0]) * (b[:, 1] - a[:, 1])
        ).sum()
        / 2
    )
    if not np.isclose(area, part["area_mm2"], rtol=1e-7):
        raise ValueError("Invalid triangulation")
    for f in faces:
        face = [(float(x), float(y), z + t) for x, y in points[f]]
        yield face
        yield [(x, y, z) for x, y, _ in reversed(face)]
    for i, ring in enumerate(rings):
        xy = ring["xy"]
        if polygon([ring]).exterior.is_ccw != (i == 0):
            xy = xy[::-1]
        for (x, y), (u, v) in zip(xy, xy[1:] + xy[:1]):
            yield [(x, y, z), (u, v, z), (u, v, z + t), (x, y, z + t)]


def scene(p):
    from .reconstruction import solids
    from .reconstruction_export import vertices, FACES

    faces = {}
    for role, *box in solids(p):
        if role == "Pattern" or (role == "Ground" and p.get("back_tiles_px")):
            continue
        pts = vertices(box)
        faces[role] = [[pts[i] for i in f] for f in FACES]
    for part in model(p):
        t = p["copper_thickness_mm"]
        z = p["substrate_height_mm"] if part["layer"] == "top" else -t
        faces.setdefault(part["role"], []).extend(mesh(part, z, t))
    return faces


def write(p, folder):
    parts = model(p)
    (folder / "contours.dxf").write_text(dxf(parts), encoding="ascii")
    (folder / "contours.json").write_text(
        json.dumps(
            dict(
                units="mm",
                origin="centre",
                y="up",
                stats=stats(parts),
                conductors=parts,
            ),
            allow_nan=False,
            indent=2,
        ),
        encoding="utf8",
    )
    with (folder / "model.obj").open("w", encoding="ascii") as fp:
        ids = {}
        for role, faces in scene(p).items():
            fp.write("o " + role + "\n")
            for face in faces:
                line = []
                for point in face:
                    key = (role, *point)
                    if key not in ids:
                        ids[key] = len(ids) + 1
                        fp.write("v %.12g %.12g %.12g\n" % point)
                    line.append(str(ids[key]))
                fp.write("f " + " ".join(line) + "\n")
    (folder / "README.txt").write_text(
        "Vector reconstruction in mm. Open design.json via Research > Open reconstruction. Verify the two metal layers, scale and ports. The geometry macro requires a new empty CST project. Full circles use cylinders. Partial arcs are sampled. No solver run.\n",
        encoding="ascii",
    )


def dxf(parts):
    """DXF planar layers in mm with analytic ARC and CIRCLE entities."""
    import math

    fields = [
        0,
        "SECTION",
        2,
        "HEADER",
        9,
        "$INSUNITS",
        70,
        4,
        0,
        "ENDSEC",
        0,
        "SECTION",
        2,
        "ENTITIES",
    ]
    for part in parts:
        for j, r in enumerate(part["rings"]):
            layer = part["layer"].upper() + ("_SLOT" if j else "_METAL")
            if r["kind"] == "circle":
                x, y = r["center"]
                fields.extend(
                    [0, "CIRCLE", 8, layer, 10, x, 20, y, 30, 0, 40, r["radius"]]
                )
                continue
            arcs = {a["start"]: a for a in r["arcs"]}
            pts = r["xy"]
            i = 0
            while i < len(pts):
                x, y = pts[i]
                if i in arcs:
                    a = arcs[i]
                    cx, cy = a["center"]
                    start = math.degrees(math.atan2(y - cy, x - cx))
                    end = start + math.degrees(a["sweep"])
                    if a["sweep"] < 0:
                        start, end = end, start
                    fields.extend(
                        [
                            0,
                            "ARC",
                            8,
                            layer,
                            10,
                            cx,
                            20,
                            cy,
                            30,
                            0,
                            40,
                            a["radius"],
                            50,
                            start % 360,
                            51,
                            end % 360,
                        ]
                    )
                    i = a["end"]
                else:
                    u, v = pts[(i + 1) % len(pts)]
                    fields.extend(
                        [0, "LINE", 8, layer, 10, x, 20, y, 30, 0, 11, u, 21, v, 31, 0]
                    )
                    i += 1
    return "\n".join(map(str, fields + [0, "ENDSEC", 0, "EOF", ""]))
