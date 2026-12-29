"""Render and export the same calibrated set of solids as used by the design file."""

import argparse
import json
from pathlib import Path
import shutil

from matplotlib.collections import PolyCollection
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from .reconstruction import KIND, design, macro, selected, solids
from .dielectrics import patch_inputs
from .paper_parameters import candidates

COLORS = {"Substrate": "#188c83", "Pattern": "#ffb347", "Ground": "#546785"}
FACES = [
    (3, 2, 1, 0),
    (4, 5, 6, 7),
    (0, 1, 5, 4),
    (1, 2, 6, 5),
    (2, 3, 7, 6),
    (3, 0, 4, 7),
]


def settings(data, p):
    """Offer page-local unambiguous suggestions. Leave all other defaults visible."""
    options = []
    for item in data.get("dielectrics", {}).get("records", []):
        if len(item["materials"]) == 1 and item["status"] in ("Complete", "Partial"):
            options.append(
                (item, dict(substrate=item["materials"][0], **patch_inputs(item)))
            )
    local = [values for record, values in options if record["page"] == p["source_page"]]
    hints = local[0].copy() if len(local) == 1 else {}
    hits = candidates(data)
    for key in ("frequency_ghz", "copper_thickness_mm"):
        values = {v for k, v, page, *_ in hits if k == key and page == p["source_page"]}
        if len(values) == 1:
            hints[key] = values.pop()
    return hints, options


def vertices(box):
    x, r, y, b, z, t = box
    return [(i, j, k) for k in (z, t) for i, j in ((x, y), (r, y), (r, b), (x, b))]


def render(p, three=False, figure=None, rear=False):
    fig = figure if figure is not None else Figure(figsize=(7.2, 5), dpi=110)
    fig.clear()
    fig.set_facecolor("#f5f8fa")
    ax = fig.add_subplot(111, projection="3d" if three else None)
    ax.set_facecolor("#f5f8fa")
    blocks = list(solids(p))
    _, x, r, y, b, _, h = blocks[0]
    t = p["copper_thickness_mm"]
    mesh = None
    if "vector_tol" in p:
        from .vector_export import scene

        mesh = scene(p)
    if not three:
        for role in ("Substrate", "Ground" if rear else "Pattern"):
            polys = [vertices(box)[:4] for name, *box in blocks if name == role]
            if mesh is not None:
                polys = [
                    face
                    for face in mesh.get(role, [])
                    if len(set(v[2] for v in face)) == 1
                ]
            ax.add_collection(
                PolyCollection(
                    [[v[:2] for v in poly] for poly in polys],
                    facecolors=COLORS[role],
                    edgecolors="none",
                    antialiaseds=False,
                )
            )
        ax.set_aspect("equal")
        ax.set_xlim(x * 1.12, r * 1.12)
        ax.set_ylim(y * 1.12, b * 1.12)
        ax.spines[["top", "right"]].set_visible(False)
        fig.subplots_adjust(left=0.13, right=0.95, top=0.86, bottom=0.16)
    else:
        # Sort whole planar layers by height. Face-centre depth sorting of
        # one mixed collection would hide small tiles under the large substrate.
        ax.computed_zorder = False
        layers = {}
        for role in COLORS:
            faces = []
            for name, *box in blocks:
                if role == name:
                    verts = vertices(box)
                    faces.extend([[verts[i] for i in f] for f in FACES])
            if mesh is not None:
                faces = mesh.get(role, [])
            if not faces:
                continue
            colors = [
                (
                    COLORS[role]
                    if len(set(v[2] for v in faces[i])) == 1
                    else {
                        "Substrate": "#0d5d58",
                        "Pattern": "#ffb347",
                        "Ground": "#3d5066",
                    }[role]
                )
                for i in range(len(faces))
            ]
            collection = Poly3DCollection(
                faces, facecolors=colors, edgecolors="none", antialiaseds=False
            )
            collection.set_gid(role)
            ax.add_collection3d(collection)
            layers[role] = collection

        def reorder(event=None):
            side = 1 if ax.elev >= 0 else -1
            for role, artist in layers.items():
                level = (
                    0
                    if role == "Substrate"
                    else (1 if role == "Pattern" and p["layer"] == "top" else -1)
                )
                artist.set_zorder(3 + level * side)

        if hasattr(fig, "_uad_motion"):
            fig.canvas.mpl_disconnect(fig._uad_motion)
        fig._uad_motion = fig.canvas.mpl_connect("motion_notify_event", reorder)
        ax.set_xlim(x, r)
        ax.set_ylim(y, b)
        ax.set_zlim(-t, h + t)
        ax.set_box_aspect((r - x, b - y, h + 2 * t))
        ax.set_zticks([])
        ax.view_init(elev=-36 if p["layer"] == "bottom" else 36, azim=-66)
        reorder()
        fig.subplots_adjust(left=0.02, right=0.98, top=0.92, bottom=0.08)
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm)")
    ax.tick_params(labelsize=8)
    fig.suptitle(
        (
            "Rear metal • top coordinates"
            if rear
            else ("3D stack" if three else "2D pattern") + "  /  " + p["layer"].upper()
        ),
        x=0.05,
        ha="left",
        fontsize=13,
        fontweight="bold",
        color="#18384b",
    )
    fig.text(
        0.05,
        0.022,
        f"Board {r-x:.3f} × {b-y:.3f} mm   |   h {h:g} mm   |   {p['material']} {t:g} mm"
        + ("   |   Full back ground" if p["full_ground"] else ""),
        fontsize=9,
        color="#315664",
    )
    return fig


def write_bundle(p, destination):
    """Create a new folder. Never replace an existing export."""
    from designs.design_manager import DesignManager

    obj = design(p)
    p = obj["parameters"]
    folder = Path(destination)
    folder.mkdir(parents=True, exist_ok=False)
    try:
        DesignManager.save_design(folder / "design.json", obj)
        for three, name in (
            (False, "top_view.png" if p["layer"] == "top" else "bottom_view.png"),
            (True, "stack_3d.png"),
        ):
            fig = render(p, three)
            FigureCanvasAgg(fig).print_png(str(folder / name))
            fig.clear()
        if p.get("back_tiles_px"):
            fig = render(p, rear=True)
            FigureCanvasAgg(fig).print_png(str(folder / "bottom_view.png"))
            fig.clear()
        (folder / "geometry.bas").write_text(macro(p), encoding="ascii")
        if "vector_tol" in p:
            from .vector_export import write

            write(p, folder)
            from .vector_review import export_review

            export_review(p, folder)
            if "parametric" in p:
                import json
                from .parametric import solve
                _,_,values=solve(p["parametric"])
                (folder/"parameters.json").write_text(json.dumps(dict(units="mm",values=values,rules=p["parametric"]["rules"]),indent=2),encoding="utf8")
            return folder
        with (folder / "model.obj").open("w", encoding="ascii") as stream:
            stream.write(
                "# UAD planar stack. Coordinates in mm. Separate closed boxes.\n"
            )
            for i, (role, *box) in enumerate(solids(p)):
                stream.write(f"o {role}_{i}\n")
                for v in vertices(box):
                    stream.write("v %.9f %.9f %.9f\n" % v)
                for face in FACES:
                    stream.write(
                        "f " + " ".join(str(8 * i + k + 1) for k in face) + "\n"
                    )
        (folder / "README.txt").write_text(
            "Open design.json via Research > Open reconstruction. Units are mm.\n"
            "Review material inputs, contour, calibration and layer assumptions.\n"
            "Conductor tiles are separate adjacent bodies. The OBJ is a visual assembly.\n"
            "geometry.bas is an unverified CST geometry macro for a new empty project.\n"
            "No ports, solver, frequency sweep or excitation are created.\n",
            encoding="utf8",
        )
    except Exception:
        shutil.rmtree(folder, ignore_errors=True)
        raise
    return folder


def main():
    parser = argparse.ArgumentParser(
        description="Reconstruct a figure from a UAD extraction directory."
    )
    parser.add_argument("extraction", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--page", type=int, default=1)
    parser.add_argument("--figure", type=int, default=1)
    parser.add_argument("--full-ground", action="store_true")
    parser.add_argument("--substrate")
    for key in (
        "frequency_ghz",
        "substrate_height_mm",
        "copper_thickness_mm",
        "epsilon_r",
        "tan_delta",
        "padding_mm",
    ):
        parser.add_argument("--" + key.replace("_", "-"), type=float)
    args = parser.parse_args()
    data = json.loads((args.extraction / "extraction.json").read_text(encoding="utf8"))
    idx = next(
        (
            i
            for i, f in enumerate(data["dimensions"]["figures"])
            if (f["page"], f["figure"]) == (args.page, args.figure)
        ),
        None,
    )
    p = selected(data, idx, args.extraction)
    hints, _ = settings(data, p)
    p.update(hints)
    p.update({k: v for k, v in vars(args).items() if k in p and v is not None})
    print("Review these settings before CST use:")
    print(
        {
            k: p[k]
            for k in (
                "substrate",
                "frequency_ghz",
                "epsilon_r",
                "tan_delta",
                "substrate_height_mm",
                "copper_thickness_mm",
                "full_ground",
                "padding_mm",
            )
        }
    )
    print(write_bundle(p, args.destination))


if __name__ == "__main__":
    main()
