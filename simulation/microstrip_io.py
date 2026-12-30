"""Use one layout for DXF, CST and dimensional records."""

from pathlib import Path
from dataclasses import asdict
import csv, json
import numpy as np
from shapely import box
from cst_engine.pdf_generation import material, brick
from materials.metals import metal_block
from simulation.setup import AxialPlan
from simulation.microstrip import Spec, build, transmission, rf


def dxf(d):
    out = []

    def emit(*pairs):
        for k, v in zip(pairs[::2], pairs[1::2]):
            out.extend((str(k), f"{v:.10f}" if isinstance(v, float) else str(v)))

    emit(
        0,
        "SECTION",
        2,
        "HEADER",
        9,
        "$ACADVER",
        1,
        "AC1015",
        9,
        "$INSUNITS",
        70,
        4,
        0,
        "ENDSEC",
    )
    layers = {"0": 7, "BOARD": 3, "TOP": 2, "GND": 5, "VIA": 1, "PORT": 6}
    emit(
        0,
        "SECTION",
        2,
        "TABLES",
        0,
        "TABLE",
        2,
        "LAYER",
        5,
        "2",
        330,
        "0",
        100,
        "AcDbSymbolTable",
        70,
        len(layers),
    )
    for name, color in layers.items():
        emit(
            0,
            "LAYER",
            100,
            "AcDbSymbolTableRecord",
            100,
            "AcDbLayerTableRecord",
            2,
            name,
            70,
            0,
            62,
            color,
            6,
            "CONTINUOUS",
        )
    emit(0, "ENDTAB", 0, "ENDSEC", 0, "SECTION", 2, "ENTITIES")

    def poly(layer, ring):
        pts = list(ring.coords)[:-1]
        emit(
            0,
            "LWPOLYLINE",
            100,
            "AcDbEntity",
            8,
            layer,
            100,
            "AcDbPolyline",
            90,
            len(pts),
            70,
            1,
        )
        for x, y in pts:
            emit(10, x, 20, y)

    a, b, c, e = d["board"]
    for layer in ("BOARD", "GND"):
        poly(layer, box(a, c, b, e).exterior)
    for island in d["islands"]:
        for ring in (island.exterior, *island.interiors):
            poly("TOP", ring)
    for x, y in d["vias"]:
        emit(
            0,
            "CIRCLE",
            100,
            "AcDbEntity",
            8,
            "VIA",
            100,
            "AcDbCircle",
            10,
            x,
            20,
            y,
            30,
            0.0,
            40,
            d["s"].via / 2,
        )
    for x, y in d["ports"]:
        emit(
            0,
            "POINT",
            100,
            "AcDbEntity",
            8,
            "PORT",
            100,
            "AcDbPoint",
            10,
            x,
            20,
            y,
            30,
            0.0,
        )
    emit(0, "ENDSEC", 0, "EOF")
    return "\n".join(out) + "\n"


def macro(d):
    s = d["s"]
    h, t = s.h, s.t
    cu, metal = metal_block("MS", "Copper")
    base = material(
        dict(epsilon_r=s.er, tan_delta=s.loss, frequency_ghz=d["f0"] / 1000)
    )
    items = [
        base,
        metal,
        brick("Board", ("Substrate", *d["board"], 0, h)),
        brick("Ground", ("Cu", *d["board"], -t, 0), cu),
    ]
    for name, x1, x2, y1, y2 in d["rects"]:
        items.append(brick(name, ("Cu", x1, x2, y1, y2, h, h + t), cu))
    for i, (x, y) in enumerate(d["vias"], 1):

        def pin(name):
            return f"""With Cylinder
 .Reset
 .Name "{name}{i}"
 .Component "UAD_MS"
 .Material "{cu}"
 .Axis "z"
 .OuterRadius "{s.via/2:.10f}"
 .InnerRadius "0"
 .Xcenter "{x:.10f}"
 .Ycenter "{y:.10f}"
 .Zrange "0", "{h:.10f}"
 .Segments "0"
 .Create
End With"""

        items.extend(
            [
                pin("Tool"),
                f'Solid.Subtract "UAD_MS:Board", "UAD_MS:Tool{i}"',
                pin("Via"),
            ]
        )
    lo, hi = d["band"]
    for i, (x, y) in enumerate(d["ports"], 1):
        plan = AxialPlan(
            "microstrip",
            lo * 0.8 / 1000,
            hi * 1.2 / 1000,
            d["f0"] / 1000,
            d["p"]["z0"],
            "Z",
            (x, y, 0),
            (x, y, h),
            False,
        )
        blocks = plan.blocks()
        if i == 1:
            items.extend(body for _, body in blocks[:3])
        items.append(blocks[3][1].replace('.PortNumber "1"', f'.PortNumber "{i}"'))
    return ("Sub Main()\n" + "\n".join(items) + "\nEnd Sub\n").replace(
        "UAD_PDF", "UAD_MS"
    )


def load(path):
    obj = json.loads(Path(path).read_text(encoding="utf8"))
    if obj.get("format") != "uad-ms-1":
        raise ValueError("Chọn microstrip.json.")
    return build(obj["filter"], Spec(**obj["pcb"]), obj["lc"])


def save(path, d):
    root = Path(path)
    root.mkdir(parents=True, exist_ok=False)
    obj = dict(
        format="uad-ms-1",
        filter=d["p"],
        pcb=asdict(d["s"]),
        lc=d["lc"],
        bounds_mm=d["board"],
        f0_MHz=d["f0"],
        notes=d["notes"],
        targets=d["coupling"],
    )
    (root / "microstrip.json").write_text(
        json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2), encoding="utf8"
    )
    (root / "layout.dxf").write_text(dxf(d), encoding="ascii")
    (root / "microstrip.bas").write_text(macro(d), encoding="ascii")
    for name, headers, rows in [
        (
            "dimensions",
            ["section", "Z_ohm", "W_mm", "length_mm", "angle_deg"],
            d["rows"],
        ),
        ("copper", ["section", "xmin_mm", "xmax_mm", "ymin_mm", "ymax_mm"], d["rects"]),
        (
            "ports",
            ["number", "X_mm", "Y_mm", "Z1_mm", "Z2_mm"],
            [(i, x, y, 0, d["s"].h) for i, (x, y) in enumerate(d["ports"], 1)],
        ),
        (
            "vias",
            ["X_mm", "Y_mm", "diameter_mm"],
            [(x, y, d["s"].via) for x, y in d["vias"]],
        ),
    ]:
        with (root / (name + ".csv")).open(
            "w", encoding="utf-8-sig", newline=""
        ) as stream:
            w = csv.writer(stream)
            w.writerow(headers)
            w.writerows(rows)
    result = transmission(d)
    if result is not None:
        f, a, t, b = result
        np.savetxt(
            root / "line_estimate.s2p",
            np.c_[f, a.real, a.imag, t.real, t.imag, t.real, t.imag, b.real, b.imag],
            header=f"! Ideal uncoupled transmission lines, no EM solver\n# MHz S RI R {d['p']['z0']}",
            comments="",
        )
        np.savetxt(
            root / "line_estimate.csv",
            np.c_[f, rf.db(a), rf.db(t)],
            header="MHz,S11_dB,S21_dB",
            delimiter=",",
            comments="",
        )
