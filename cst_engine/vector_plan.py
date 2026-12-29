"""Shared CST history and macro path for planar polygons and circular features."""

from shapely.geometry.polygon import orient
from shapely.geometry import Polygon
from research.vector_geometry import model
from .pdf_generation import BuildPlan, brick, material


def extrusion(name, ring, z, height, medium):
    common = [
        " .Reset",
        f' .Name "{name}"',
        ' .Component "UAD_PDF"',
        f' .Material "{medium}"',
    ]
    if ring["kind"] == "circle":
        x, y = ring["center"]
        lines = [
            "With Cylinder",
            *common,
            ' .Axis "z"',
            f' .OuterRadius "{ring["radius"]:.12g}"',
            ' .InnerRadius "0"',
            f' .Xcenter "{x:.12g}"',
            f' .Ycenter "{y:.12g}"',
            f' .Zrange "{z:.12g}", "{z+height:.12g}"',
            ' .Segments "0"',
        ]
    else:
        pts = list(orient(Polygon(ring["xy"])).exterior.coords)
        lines = [
            "With Extrude",
            *common,
            ' .Mode "Pointlist"',
            f' .Height "{height:.12g}"',
            ' .Twist "0"',
            ' .Taper "0"',
            f' .Origin "0", "0", "{z:.12g}"',
            ' .Uvector "1", "0", "0"',
            ' .Vvector "0", "1", "0"',
        ]
        coordinates = ring.get("expressions", {})
        for i, (x, y) in enumerate(pts):
            cmd = "Point" if not i else "LineTo"
            sx, sy = coordinates.get((x, y), (f"{x:.12g}", f"{y:.12g}"))
            lines.append(f' .{cmd} "{sx}", "{sy}"')
    return "\n".join(lines + [" .Create", "End With"])


def build(record, conductor, setup):
    p = record["parameters"]
    d = record["calculated_dimensions"]
    x, y = d["board_x_mm"] / 2, d["board_y_mm"] / 2
    h, t = p["substrate_height_mm"], p["copper_thickness_mm"]
    setup.append(brick("Substrate", ("Substrate", -x, x, -y, y, 0, h)))
    if p["full_ground"]:
        setup.append(brick("Ground", ("Ground", -x, x, -y, y, -t, 0), conductor))
    steps = [("UAD vector - substrate", "\n".join(setup))]
    parts = model(p)
    if "parametric" in p:
        from research.parametric import solve

        _, expr, values = solve(p["parametric"])
        if values:
            code = "\n".join(
                f'If Not DoesParameterExist("{key}") Then StoreDoubleParameter "{key}", {value:.14g}'
                for key, value in values.items()
            )
            steps.insert(0, ("UAD - parameters (mm)", code))
        for i, part in enumerate(parts):
            for j, r in enumerate(part["rings"]):
                part["rings"][j] = dict(
                    r,
                    expressions={
                        tuple(pt): tuple(
                            expr.get((i, j, k, d), f"{v:.12g}")
                            for d, v in enumerate(pt)
                        )
                        for k, pt in enumerate(r["xy"])
                    },
                )
    for i, part in enumerate(parts):
        name = ("Top" if part["layer"] == "top" else "Back") + f"_{i}"
        z = h if part["layer"] == "top" else -t
        steps.append(
            (f"UAD vector - {name}", extrusion(name, part["rings"][0], z, t, conductor))
        )
        for j, hole in enumerate(part["rings"][1:]):
            tool = f"Cut_{i}_{j}"
            body = extrusion(tool, hole, z - t * 0.1, t * 1.2, conductor)
            steps.append(
                (
                    f"UAD vector - {tool}",
                    body + f'\nSolid.Subtract "UAD_PDF:{name}", "UAD_PDF:{tool}"',
                )
            )
    return BuildPlan(record, steps, len(parts), 0, False)


def macro(p):
    from .pdf_generation import plan

    steps = plan(p).steps
    body = []
    calls = []
    for i, (_, step) in enumerate(steps):
        name = f"UADstep{i}"
        calls.append("Call " + name)
        # Limit the size of each VBA procedure, retaining a single Extrude state.
        lines = step.splitlines()
        if len(lines) > 240 and lines[0] == "With Extrude":
            points = [l for l in lines if l.startswith(" .LineTo")]
            lines = [l for l in lines if not l.startswith(" .LineTo")]
            insert = lines.index(" .Create")
            for j in range(0, len(points), 200):
                helper = f"Points{i}_{j}"
                body.extend(
                    [
                        "Sub " + helper + "()",
                        "With Extrude",
                        *points[j : j + 200],
                        "End With",
                        "End Sub",
                    ]
                )
                lines.insert(insert, "Call " + helper)
                insert += 1
        body.extend(["Sub " + name + "()", *lines, "End Sub"])
    return "\n".join(["Sub Main()", *calls, "End Sub", *body, ""])
