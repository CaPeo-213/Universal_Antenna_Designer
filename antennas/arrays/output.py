"""Portable array recipes, element drives, AF cuts and CST history."""

import csv, json
from pathlib import Path
from uuid import uuid4
import numpy as np
from shapely.geometry.polygon import orient
from .element import element, overlap
from .model import build, analyze
from cst_engine.pdf_generation import material, BuildPlan
from materials.metals import metal_block
from simulation.setup import AxialPlan


def recipe(arr, e):
    return dict(
        format="uad-array-1",
        version="1.9.4",
        element=e.key,
        source=e.snapshot,
        materials=getattr(e,"rf_choice",{}),
        settings=arr.settings,
        weights=arr.weights.tolist(),
    )


def load(path):
    raw = json.loads(Path(path).read_text(encoding="utf8"))
    if not isinstance(raw, dict) or raw.get("format") != "uad-array-1":
        raise ValueError("Chọn array.json.")
    e = element(raw["element"], raw["source"])
    if raw.get("materials"):
        from materials.rf import apply
        e=apply(e,**raw["materials"])
    arr = build(raw["settings"], len(e.ports), raw["weights"])
    return arr, e


def save_record(directory, record):
    root = Path(directory)
    root.mkdir(parents=True, exist_ok=True)
    target = root / ("array_" + uuid4().hex[:10] + ".json")
    with target.open("x", encoding="utf8") as out:
        json.dump(record, out, indent=2, allow_nan=False)
    return target


def ports(arr, e):
    for i, (xyz, R) in enumerate(zip(arr.xyz, arr.frames)):
        for c, ends in enumerate(e.ports):
            yield i * len(e.ports) + c + 1, i, c, ends @ R.T + xyz


def xyzstr(pos):
    return ", ".join(f'"{value:.12g}"' for value in pos)


def extrude(name, ring, origin, basis, height, medium):
    lines = [
        "With Extrude",
        " .Reset",
        f' .Name "{name}"',
        ' .Component "UAD_Array"',
        f' .Material "{medium}"',
        ' .Mode "Pointlist"',
        f' .Height "{height:.12g}"',
        ' .Twist "0"',
        ' .Taper "0"',
        " .Origin " + xyzstr(origin),
        " .Uvector " + xyzstr(basis[:, 0]),
        " .Vvector " + xyzstr(basis[:, 1]),
    ]
    for i, point in enumerate(ring.coords):
        lines.append((" .LineTo " if i else " .Point ") + xyzstr(point))
    return "\n".join(lines + [" .Create", "End With"])


def guard(arr, e):
    if e.key=="station183":
        from .station import Station
        Station(**e.snapshot).ground(arr,e)
    hit = overlap(arr, e)
    if hit:
        raise ValueError(
            f"Bao hình học E{hit[0]} và E{hit[1]} chạm hoặc chồng. Tăng khoảng cách hoặc bán kính."
        )
    points = sum(
        len(r.coords)
        for part in e.parts
        for r in [part.profile.exterior, *part.profile.interiors]
    )
    if len(arr.xyz) * points > 500000:
        raise ValueError("Mảng vượt 500.000 điểm CST. Giảm số phần tử hoặc cấp lặp.")


def project(arr, e):
    guard(arr, e)
    f = arr.settings["frequency"]
    ohms = arr.settings["ohms"]
    metal, block = metal_block("Array", e.metal)
    units = 'With Units\n .Geometry "mm"\n .Frequency "GHz"\n .Time "ns"\nEnd With'
    setup = (
        material(dict(e.data, frequency_ghz=f))
        if any(s.dielectric for s in e.parts)
        else units
    )
    steps = [("Array materials", setup + "\n" + block)]
    stacks={}
    reflector=metal
    if e.key=="station183":
        from .balun_xy import validate,emit
        stacks=validate(e)
        from materials.rf import dielectric
        reflector,gblock=metal_block("Reflector",e.snapshot['reflector_metal'])
        balun,bblock=metal_block("Balun",e.snapshot['balun_metal'])
        balun_base="UAD_PDF_Dielectric"
        for label,code in [('Reflector metal',gblock),('Balun metal',bblock)]:
            if code:
                steps.append((label,code))
        if e.snapshot['balun_substrate']:
            er,loss=dielectric(e.snapshot['balun_substrate'])
            balun_base="UAD_Balun_Substrate"
            steps.append(("Balun laminate",material(dict(frequency_ghz=f,epsilon_r=er,tan_delta=loss)).replace("UAD_PDF_Dielectric",balun_base)))
    if e.key=="dual182":
        reflector,gblock=metal_block("DualGround",e.data['reflector_metal'])
        if gblock:
            steps.append(("Reflector metal",gblock))
    for i, (center, R) in enumerate(zip(arr.xyz, arr.frames), 1):
        for j, s in enumerate(e.parts):
            basis = R @ s.basis
            origin = center + R @ s.offset + s.z * basis[:, 2]
            poly = orient(s.profile, sign=1)
            name = f"E{i}_B{j}"
            medium = "UAD_PDF_Dielectric" if s.dielectric else metal
            if e.key=="station183" and j>=5:
                medium=balun_base if s.dielectric else balun
            if e.key=="dual182" and j<e.data["ground_count"]:
                medium=reflector
            if j in stacks:
                steps.extend(emit(name,stacks[j],center,medium,extrude))
                continue
            body=extrude(name,poly.exterior,origin,basis,s.height,medium)
            if stacks and 13<=j<=16:
                parent=5 if j<15 else 9
                body+=f'\nSolid.Add "UAD_Array:E{i}_B{parent}", "UAD_Array:{name}"'
            steps.append((name,body))
            for k, ring in enumerate(poly.interiors):
                tool = f"{name}_C{k}"
                code = extrude(
                    tool,
                    ring if ring.is_ccw else ring.reverse(),
                    origin - 0.1 * s.height * basis[:, 2],
                    basis,
                    1.2 * s.height,
                    medium,
                )
                steps.append(
                    (
                        tool,
                        code
                        + f'\nSolid.Subtract "UAD_Array:{name}", "UAD_Array:{tool}"',
                    )
                )
    if e.key=="station183":
        from .station import Station, BANDS, SINGLE
        from farfield.engine import Plan
        for idx,part in enumerate(Station(**e.snapshot).ground(arr,e)):
            name="Reflector_"+str(idx)
            steps.append((name,extrude(name,orient(part.profile,sign=1).exterior,
                [0,0,part.z],np.eye(3),part.height,reflector)))
    for num, i, c, (a, b) in ports(arr, e):
        plan = AxialPlan("array", 0.8 * f, 1.2 * f, f, ohms, "Z", a, b, False)
        if num == 1:
            steps.extend(plan.blocks()[:3])
        code = plan.blocks()[3][1].replace('.PortNumber "1"', f'.PortNumber "{num}"')
        steps.append((f"Port {num} / E{i+1}", code))
    if e.key=="station183":
        bands=SINGLE if len(arr.xyz)==1 else BANDS
        base=AxialPlan("station",3.2,5.2,4.2,ohms,"Z",a,b,False)
        steps=[base.blocks()[1] if k=="Band GHz" else (k,v) for k,v in steps]
        steps.extend(Plan(base,",".join(str((l+r)/2) for l,r in bands)).blocks()[4:])
        steps.append(("All ports",'With Solver\n .CalculationType "TD-S"\n .StimulationPort "All"\n .StimulationMode "All"\nEnd With'))
    job=BuildPlan(recipe(arr, e), steps, len(arr.xyz), 0, False)
    if stacks:
        from .balun_xy import audit
        job.balun_rows=audit(steps,arr,e)
    return job


def macro(job):
    # Break long point lists and long runs of calls into VBA procedures.
    subs = []
    calls = []
    for n, (_, body) in enumerate(job.steps):
        lines = body.splitlines()
        if len(lines) > 220 and lines[0] == "With Extrude":
            pts = [x for x in lines if x.startswith(" .LineTo")]
            lines = [x for x in lines if not x.startswith(" .LineTo")]
            index = lines.index(" .Create")
            for i in range(0, len(pts), 180):
                name = f"Pts{n}_{i}"
                subs.extend(
                    [
                        f"Sub {name}()",
                        "With Extrude",
                        *pts[i : i + 180],
                        "End With",
                        "End Sub",
                    ]
                )
                lines.insert(index, "Call " + name)
                index += 1
        subs.extend([f"Sub Item{n}()", *lines, "End Sub"])
        calls.append(f"Call Item{n}")
    main = ["Sub Main()"]
    for i in range(0, len(calls), 200):
        main.append(f"Call Batch{i}")
        subs.extend([f"Sub Batch{i}()", *calls[i : i + 200], "End Sub"])
    return "\n".join([*main, "End Sub", *subs, ""])


def export(folder, arr, e):
    root = Path(folder)
    root.mkdir(parents=True, exist_ok=False)
    (root / "array.json").write_text(
        json.dumps(recipe(arr, e), indent=2, allow_nan=False), encoding="utf8"
    )
    with (root / "ports.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        w = csv.writer(stream)
        w.writerow(
            [
                "port",
                "element",
                "channel",
                "x_mm",
                "y_mm",
                "z_mm",
                "amplitude",
                "phase_deg",
                "x1",
                "y1",
                "z1",
                "x2",
                "y2",
                "z2",
            ]
        )
        for num, i, c, ends in ports(arr, e):
            w.writerow(
                [
                    num,
                    i + 1,
                    ["+45", "-45"][c] if len(e.ports) == 2 else "A",
                    *arr.xyz[i],
                    *arr.weights[i, c],
                    *ends.ravel(),
                ]
            )
    for c in range(len(e.ports)):
        x, y, stats, u, z = analyze(arr, c)
        np.savetxt(
            root / f"cut_{c+1}.csv",
            np.column_stack([x, y]),
            delimiter=",",
            header="theta_deg,normalized_AF_dB",
            comments="",
        )
        (root / f"metrics_{c+1}.json").write_text(
            json.dumps(
                dict(
                    cut_phi_deg=arr.settings["cut"],
                    peak_theta_deg=stats[0],
                    hpbw_deg=stats[1],
                    sll_db=stats[2],
                ),
                indent=2,
            )
        )
    if e.key=="station183":
        from .station import sweep
        with (root/"sweep.csv").open("w",newline="",encoding="utf8") as out:
            writer=csv.writer(out)
            writer.writerow(["pol","GHz","peak_deg","HPBW_deg","SLL_dB"])
            for ch,label in enumerate(["P45","M45"]):
                for freq,peak,hpbw,sll,_ in sweep(arr,ch)[1]:
                    writer.writerow([label,freq,peak,hpbw,sll])
    notice = "CST geometry and independent ports only. Apply amplitude/phase from ports.csv separately. AF assumes isotropic elements and excludes coupling. No solver run."
    try:
        job = project(arr, e)
        from .balun_xy import save_audit
        save_audit(root,job)
        (root / "array.bas").write_text(macro(job), encoding="utf8")
    except ValueError as exc:
        notice = "Không xuất array.bas • " + str(exc)
    (root / "README.txt").write_text(notice, encoding="utf8")
    return notice
