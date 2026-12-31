"""Direct submission of one reviewed planar design to a fresh CST MWS project."""

from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path
import math

from research.reconstruction import design, solids
from designs.design_manager import DesignManager

CHUNK = 40


def groups(tiles):
    """BFS by face contact on the original integer grid. No corner-only joins."""
    edges = defaultdict(lambda: ([], []))
    for idx, (l, t, r, b) in enumerate(tiles):
        edges["x", l][0].append((t, b, idx))
        edges["x", r][1].append((t, b, idx))
        edges["y", t][0].append((l, r, idx))
        edges["y", b][1].append((l, r, idx))
    neighbors = [set() for _ in tiles]
    for side_a, side_b in edges.values():
        side_a.sort()
        side_b.sort()
        i = j = 0
        while i < len(side_a) and j < len(side_b):
            start, stop, a = side_a[i]
            lo, hi, b = side_b[j]
            if max(start, lo) < min(stop, hi):
                neighbors[a].add(b)
                neighbors[b].add(a)
            if stop <= hi:
                i += 1
            if hi <= stop:
                j += 1
    seen = set()
    result = []
    for idx in range(len(tiles)):
        if idx in seen:
            continue
        queue = deque([idx])
        seen.add(idx)
        component = []
        while queue:
            node = queue.popleft()
            component.append(node)
            for other in sorted(neighbors[node]):
                if other not in seen:
                    seen.add(other)
                    queue.append(other)
        result.append(component)
    return result


def material(p):
    # No PDF text, user-supplied names or filenames reach the history code.
    return """With Units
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
 .Mue "1.0"
 .Kappa "0.0"
 .TanD "%.12g"
 .TanDFreq "%.12g"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With""" % (p["epsilon_r"], p["tan_delta"], p["frequency_ghz"])


def brick(name, solid, conductor="PEC"):
    role, *box = solid
    medium = "UAD_PDF_Dielectric" if role == "Substrate" else conductor
    lines = [
        "With Brick",
        " .Reset",
        f' .Name "{name}"',
        ' .Component "UAD_PDF"',
        f' .Material "{medium}"',
    ]
    for k, axis in enumerate("XYZ"):
        lo, hi = box[2 * k : 2 * k + 2]
        if not (
            math.isfinite(lo) and math.isfinite(hi) and round(lo, 9) < round(hi, 9)
        ):
            raise ValueError("Invalid solid extent on " + axis)
        lines.append(f' .{axis}range "{lo:.9f}", "{hi:.9f}"')
    return "\n".join(lines + [" .Create", "End With"])


@dataclass
class BuildPlan:
    record: dict
    steps: list
    islands: int
    joins: int
    merge: bool


def plan(params, merge=True):
    record = design(params)
    p = record["parameters"]
    from materials.metals import metal_block

    conductor, block = metal_block("PDF", p["material"])
    layers, metal = [material(p)], []
    if block:
        layers.append(block)
    if "vector_tol" in p:
        from .vector_plan import build

        return build(record, conductor, layers)
    rear = []
    for solid in solids(p):
        if solid[0] == "Ground" and p.get("back_tiles_px"):
            rear.append(solid)
            continue
        if solid[0] == "Pattern":
            metal.append(solid)
        else:
            layers.append(brick(solid[0], solid, conductor))
    islands = groups(p["tiles_px"])
    steps = [("UAD PDF - units and layers", "\n".join(layers))]
    instructions = []
    joins = 0
    for component in islands:
        root = component[0]
        for idx in component:
            block = brick(f"Metal_{idx}", metal[idx], conductor)
            if merge and idx != root:
                block += f'\nSolid.Add "UAD_PDF:Metal_{root}", "UAD_PDF:Metal_{idx}"'
                joins += 1
            instructions.append(block)
    ground_groups = groups(p["back_tiles_px"]) if rear else []
    for island in ground_groups:
        root = island[0]
        for idx in island:
            block = brick(f"DGS_{idx}", rear[idx], conductor)
            if merge and idx != root:
                block += f'\nSolid.Add "UAD_PDF:DGS_{root}", "UAD_PDF:DGS_{idx}"'
                joins += 1
            instructions.append(block)
    for offset in range(0, len(instructions), CHUNK):
        steps.append(
            (
                f"UAD PDF - pattern {offset//CHUNK + 1}",
                "\n".join(instructions[offset : offset + CHUNK]),
            )
        )
    return BuildPlan(record, steps, len(islands) + len(ground_groups), joins, merge)


def new_path(path):
    target = Path(path).expanduser().absolute()
    if target.suffix.lower() != ".cst":
        target = target.with_suffix(".cst")
    for candidate in (target, target.with_suffix("")):
        if candidate.exists() or candidate.is_symlink():
            raise FileExistsError(
                f"Choose a new project name. Already exists: {candidate}"
            )
    return target


class SubmissionError(RuntimeError):
    pass


def submit(engine, build, destination, record_dir, progress=None, save_record=None):
    """All calls run on the thread that owns the existing DesignEnvironment."""
    controller = engine.controller
    connection = controller.connection
    target = new_path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    previous = controller.project
    stage = "Connect CST"
    completed = 0
    created = False
    total = len(build.steps)

    def report(message):
        if progress:
            progress(message)

    try:
        report(stage)
        if not connection.connected:
            connection.connect()
        env = controller.require_connection()
        stage = "Create new MWS project"
        report(stage)
        project = env.new_mws()
        if project is None or project is previous:
            raise RuntimeError("CST did not return a new project.")
        created = True
        if hasattr(project, "activate"):
            project.activate()
        add = getattr(getattr(project, "model3d", None), "add_to_history", None)
        if not callable(add):
            raise RuntimeError("CST model3d.add_to_history unavailable.")
        for title, code in build.steps:
            stage = f"{title} ({completed+1}/{total})"
            report(stage)
            if add(title, code) is False:
                raise RuntimeError("CST rejected the history entry.")
            completed += 1
            engine.history_count += 1
        stage = "Save new CST project"
        report(stage)
        new_path(target)
        if project.save(str(target), allow_overwrite=False) is False:
            raise RuntimeError("CST rejected the save request.")
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError("Saved project file could not be verified.")
    except Exception as exc:
        state = (
            "A new CST window may contain a partial model. Inspect it before retrying."
            if created
            else "No geometry submitted."
        )
        raise SubmissionError(
            f"{stage}: {exc}\nHistory entries accepted: {completed}/{total}. "
            f"{state}\nUAD kept the previous project reference."
        ) from exc

    controller.project = project
    controller.project_path = target
    controller.last_build = (project, build)
    # A separate JSON save failure must never cause a second geometry submission.
    result = dict(project=target, history=completed, record=None, warning="")
    try:
        record = dict(build.record, status="vba_submitted", project_path=str(target))
        result["record"] = (save_record or DesignManager.save_unique)(record_dir, record)
    except Exception as exc:
        result["warning"] = "CST file saved. Could not save the JSON record: " + str(
            exc
        )
    return result
