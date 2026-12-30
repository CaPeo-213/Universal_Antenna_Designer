"""Bounded coordinate search. All measurements come from the supplied evaluator."""

import csv
import json
import math
import time
from dataclasses import dataclass
from pathlib import Path

from antennas.patch.patch_parameters import GEOMETRY_FIELDS
from antennas.yagi.model import SIZES
from antennas.dipole.model import TEMPLATES as DIPOLES
from antennas.monopole.model import TEMPLATES as MONOPOLES
from antennas.fractal.model import TEMPLATES as FRACTALS
from antennas.slotted.model import TEMPLATES as SLOTS, PATTERNS
from designs.automatic import Requirements, envelope
from designs.design_manager import DesignManager

AXES = {
    "rectangular": ("patch_length_mm", "patch_width_mm", "feed_width_mm"),
    "circular": ("patch_radius_mm",),
    "dipole": ("arm_length_mm", "radius_mm"),
    "monopole": ("rod_length_mm", "radius_mm"),
    "yagi": (
        "driven_mm",
        "director_mm",
        "first_spacing_mm",
        "reflector_mm",
        "rear_spacing_mm",
    ),
}


AXES.update({k: AXES["dipole"] for k in DIPOLES})
AXES.update({k: AXES["monopole"] for k in MONOPOLES})
AXES.update({k: ("step_mm", "width_mm", "gap_mm") for k in FRACTALS})
for kind in SLOTS:
    AXES[kind] = ("patch_length_mm", "slot_depth_mm", "feed_width_mm", "slot_width_mm")
    if kind in PATTERNS:
        AXES[kind] += ("pattern_ratio",)
    elif kind == "slot_patch_2":
        AXES[kind] += (
            "child_width_mm",
            "child_depth_mm",
            "tip_width_mm",
            "tip_depth_mm",
        )
AXES["pdf_planar"] = ("pattern_x_mm", "pattern_y_mm")


@dataclass(frozen=True)
class Settings:
    runs: int = 9
    step_pct: float = 3
    bound_pct: float = 12
    vswr: float = 2
    cells_per_wave: int = 0
    max_cells: int = 0
    minutes: int = 0
    gpu: bool = False
    gpu_count: int = 1
    gpu_mode: str = "batch"
    update_mesh: bool = False
    port_ohm: float = 50
    feed_offset: float = 0.35
    monitors: str = ""
    variables: tuple = ()

    def validate(self):
        if not (
            0.001 <= self.port_ohm <= 10000
            and 0.001 <= self.feed_offset <= 0.999
            and isinstance(self.monitors, str)
        ):
            raise ValueError("Invalid port or monitor settings")
        if (
            type(self.gpu) is not bool
            or type(self.update_mesh) is not bool
            or type(self.gpu_count) is not int
            or not 1 <= self.gpu_count <= 16
            or self.gpu_mode not in ("batch", "session")
        ):
            raise ValueError("Invalid GPU or mesh setting")
        for value, minimum, maximum in (
            (self.cells_per_wave, 6, 100),
            (self.max_cells, 1, 2_000_000_000),
            (self.minutes, 1, 10080),
        ):
            if type(value) is not int or (value and not minimum <= value <= maximum):
                raise ValueError(
                    f"Giá trị phải bằng 0 hoặc từ {minimum} đến {maximum}."
                )
        if type(self.runs) is not int or not 1 <= self.runs <= 100:
            raise ValueError("Choose 1–100 simulations")
        if not (0.1 <= self.step_pct <= self.bound_pct <= 30 and 1 < self.vswr <= 20):
            raise ValueError("Cần 0,1 ≤ bước ≤ giới hạn ≤ 30% và 1 < VSWR ≤ 20.")


def write_json(path, value):
    path = Path(path)
    temp = path.with_suffix(".tmp")
    temp.write_text(
        json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False),
        encoding="utf8",
    )
    temp.replace(path)


def metrics(points, gain, req, vswr):
    """Worst return and VSWR on sampled band, with linear magnitude at band edges."""
    low, high = req.band
    if not math.isfinite(gain) or len(points) < 3:
        raise ValueError("Missing finite gain or insufficient S11 samples")
    data = [(p.f, abs(p.s)) for p in points]
    if any(not math.isfinite(f) or not math.isfinite(m) for f, m in data) or any(
        a[0] >= b[0] for a, b in zip(data, data[1:])
    ):
        raise ValueError("Invalid S11 sweep")
    if data[0][0] > low + 1e-9 or data[-1][0] < high - 1e-9:
        raise ValueError("S11 does not cover the requested band")
    band = [(f, m) for f, m in data if low < f < high]
    if not band:
        raise ValueError("Need samples inside the requested band")
    for edge in (low, high):
        for (a, x), (b, y) in zip(data, data[1:]):
            if a - 1e-9 <= edge <= b + 1e-9:
                band.append((edge, x + (y - x) * min(1, max(0, (edge - a) / (b - a)))))
                break
    freq, m = max(band, key=lambda pair: pair[1])
    if not 0 <= m < 1:
        raise ValueError("Invalid passive S11 or infinite VSWR")
    db = 20 * math.log10(max(m, 1e-15))
    ratio = (1 + m) / (1 - m)
    # Both matching limits constrain the same reflection magnitude.
    limit = min(10 ** (req.s11_db / 20), (vswr - 1) / (vswr + 1))
    mismatch = max(0, db - 20 * math.log10(limit))
    deficit = max(0, req.gain_dbi - gain)
    score = math.hypot(mismatch, deficit)
    return dict(
        s11_db=db,
        vswr=ratio,
        gain_dbi=gain,
        worst_ghz=freq,
        score=score,
        passed=score < 1e-9,
    )


def variant(seed, changes, req, features=None, realized=None):
    k = seed["antenna_type"]
    p = dict(seed["parameters"])
    d = seed["calculated_dimensions"]
    if k == "pdf_planar" and ("library_id" in p or "fractal_recipe" in p) and "edited_mm" in p:
        if "parametric" in p or set(changes)-set(AXES[k]):
            raise ValueError("Chỉ hỗ trợ co giãn toàn mẫu Pro chưa gắn ràng buộc.")
        # The port mask follows the board automatically. Scale exact mm rings too.
        sx,sy=(changes.get(key,p[key])/p[key] for key in AXES[k])
        p["edited_mm"]=[dict(layer=q["layer"],rings=[
            [[x*sx,y*sy] for x,y in ring] for ring in q["rings"]
        ]) for q in p["edited_mm"]]
        p.update(changes)
    elif k in GEOMETRY_FIELDS:
        p["geometry_overrides"] = {
            key: changes.get(key, d[key]) for key in GEOMETRY_FIELDS[k]
        }
    elif k == "pdf_planar" and set(changes) - set(AXES[k]):
        from research.local_features import edit

        p, actual = edit(p, changes, features)
        if realized is not None:
            realized.update(actual)
    elif k in SLOTS or k == "pdf_planar":
        p.update(changes)
    else:
        p["geometry_mode"] = "manual"
        if k in FRACTALS:
            p["step_mm"] = d["step_mm"]
        elif k in DIPOLES:
            p["arm_length_mm"] = d["arm_length_mm"]
        elif k in MONOPOLES:
            p["rod_length_mm"] = d["rod_length_mm"]
        if k == "yagi":
            p.update({key: d[key] for key in SIZES})
        p.update(changes)
    rec = DesignManager.create_design(k, p, seed["material_name"])
    dim = rec["calculated_dimensions"]
    xyz = envelope(k, dim)
    if k == "yagi":
        xyz = (
            *xyz[:2],
            max(dim[x] for x in ("reflector_mm", "driven_mm", "director_mm")),
        )
    if any(
        limit and actual > limit + 1e-9
        for actual, limit in zip(xyz, (req.max_x_mm, req.max_y_mm, req.max_z_mm))
    ):
        raise ValueError("Outside mechanical limits")
    return rec


def optimize(seed, req, settings, root, evaluate, notify=lambda row: None):
    req.validate(library=True)
    settings.validate()
    root = Path(root)
    available = AXES[seed["antenna_type"]]
    axes = tuple(settings.variables) or available
    local = seed["antenna_type"] == "pdf_planar" and bool(set(axes) - set(available))
    features = None
    dims = seed["calculated_dimensions"]
    if local:
        from research.local_features import detect, sizes, keys
        from research.pdf_port import pitch

        features = detect(seed["parameters"])
        dims = sizes(features)
        available = tuple(dims)
        stride = {
            key: 100 / (f["box"][i + 2] - f["box"][i])
            for f in features
            for i, key in enumerate(keys(f))
        }
    if not set(axes).issubset(available) or len(axes) != len(set(axes)):
        raise ValueError("Unknown or repeated optimization variable")
    if (
        seed["antenna_type"] == "pdf_planar"
        and "pdf_port" not in seed["calculated_dimensions"]
    ):
        raise ValueError("Select a PDF feed before optimizing")
    origin = {a: dims[a] for a in axes}
    if local:
        if any(stride[a] > settings.bound_pct + 1e-9 for a in axes):
            raise ValueError(
                "Giới hạn nhỏ hơn một pixel. Tăng giới hạn hoặc bỏ biến quá nhỏ."
            )
        write_json(
            root / "features.json",
            dict(
                features=features,
                selected=axes,
                pitch_mm=pitch(seed["parameters"]),
                origin=origin,
            ),
        )
    attempted = set()
    if abs(seed["calculated_dimensions"]["frequency_ghz"] - req.frequency_ghz) > 1e-6:
        raise ValueError("Design frequency differs from job")
    started = time.monotonic()
    seen = set()
    best = None
    best_pos = None
    step = settings.step_pct
    status = "budget"
    with (root / "history.csv").open("x", encoding="utf-8-sig", newline="") as file:
        writer = None

        def attempt(pos):
            nonlocal writer, best, best_pos
            if (root / "STOP").exists():
                return "stopped"
            if settings.minutes and time.monotonic() - started >= settings.minutes * 60:
                return "time"
            if len(seen) >= settings.runs:
                return "budget"
            values = {k: round(origin[k] * (1 + v / 100), 6) for k, v in pos.items()}
            actual = {}
            if local:
                coord = tuple(round(pos[a] / stride[a]) for a in axes)
                if coord in attempted:
                    return None
                attempted.add(coord)
                values = {a: origin[a] * (1 + pos[a] / 100) for a in axes}
            try:
                if not seen:
                    design = seed
                    actual = origin
                elif local:
                    design = variant(seed, values, req, features, actual)
                else:
                    design = variant(seed, values, req)
                    actual = {k: design["calculated_dimensions"][k] for k in axes}
            except ValueError as exc:
                if local:
                    with (root / "rejected.jsonl").open("a", encoding="utf8") as log:
                        print(
                            json.dumps(
                                dict(mm=values, reason=str(exc)), ensure_ascii=False
                            ),
                            file=log,
                        )
                return None
            key = coord if local else tuple(round(x, 6) for x in actual.values())
            if key in seen:
                return None
            seen.add(key)
            folder = root / f"run_{len(seen):03d}"
            folder.mkdir()
            DesignManager.save_design(folder / "design.json", design)
            tick = time.monotonic()
            samples, gain = evaluate(folder, design, req)
            elapsed = round(time.monotonic() - tick, 3)
            mesh = {}
            if settings.cells_per_wave or settings.max_cells:
                record = json.loads((folder / "mesh.json").read_text(encoding="utf8"))
                mesh = record["attempts"][-1]
                if not record["accepted"] or (
                    settings.max_cells and mesh["mesh_cells"] > settings.max_cells
                ):
                    raise RuntimeError("Unverified mesh")

            row = dict(
                run=len(seen),
                gpu_requested=settings.gpu,
                gpu_count=settings.gpu_count if settings.gpu else 0,
                mesh_cells=mesh.get("mesh_cells"),
                cells_per_wave=mesh.get("cells_per_wave"),
                elapsed_s=elapsed,
                **metrics(samples, gain, req, settings.vswr),
                **actual,
            )
            if writer is None:
                writer = csv.DictWriter(file, fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row)
            file.flush()
            write_json(folder / "metrics.json", row)
            if best is None or row["score"] < best["score"]:
                best = row
                best_pos = pos
                write_json(root / "best_design.json", design)
                write_json(root / "best.json", dict(row, folder=folder.name))
            notify(row)
            if row["passed"]:
                return "target"
            return None

        status = attempt(dict.fromkeys(axes, 0.0))
        while not status and step >= 0.05:
            previous = best
            for axis in axes:
                center = best_pos
                for sign in (-1, 1):
                    delta = round(center[axis] + sign * step, 8)
                    if local:
                        unit = stride[axis]
                        limit = math.floor(settings.bound_pct / unit + 1e-9)
                        index = round(center[axis] / unit) + sign * max(
                            1, round(step / unit)
                        )
                        delta = max(-limit, min(limit, index)) * unit
                    if abs(delta) > settings.bound_pct + 1e-9:
                        continue
                    status = attempt(dict(center, **{axis: delta}))
                    if status:
                        break
                if status:
                    break
            if previous is best:
                step /= 2
    result = dict(
        state=status or ("no_change" if local and len(seen) == 1 else "converged"),
        count=len(seen),
        best=best,
        elapsed_s=round(time.monotonic() - started, 3),
    )
    write_json(root / "summary.json", result)
    return result
