"""Simulation history in mm, GHz and ohms."""

import json
import math
from dataclasses import dataclass
from pathlib import Path
from core.model_contract import validate_record, validate_history

from antennas.dipole.model import TEMPLATES, endpoints
from antennas.fractal.model import TEMPLATES as FRACTALS
from antennas.slotted.model import TEMPLATES as SLOTS
from antennas.monopole import model as monopole


def positive(n):
    if isinstance(n, bool) or not math.isfinite(float(n)) or float(n) <= 0:
        raise ValueError("Expected a finite positive number")
    return float(n)


class HistoryBlocks:
    def blocks(self):
        boundaries = "\n".join(
            f'    .{side} "expanded open"'
            for side in ("Xmin", "Xmax", "Ymin", "Ymax", "Zmin", "Zmax")
        )
        result = [
            ("Time Domain", 'ChangeSolverType "HF Time Domain"'),
            (
                "Band GHz",
                f'Solver.FrequencyRange "{self.low:.12g}", "{self.high:.12g}"',
            ),
            ("Radiation boundaries", f"With Boundary\n{boundaries}\nEnd With"),
            (
                "Discrete port 1",
                f"""With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "{self.impedance:.10g}"
    .Voltage "1"
    .Current "1"
    {self.port_lines()}
    .Create
End With""",
            ),
        ]
        if self.mesh:
            result.append(("Update default mesh", "Mesh.Update"))
        return result


@dataclass(frozen=True)
class Plan(HistoryBlocks):
    kind: str
    low: float
    high: float
    target: float
    impedance: float
    x: float
    h: float
    mesh: bool

    def port_lines(self):
        if self.kind in SLOTS:
            return f'.SetP1 "False", "{self.x:.7f}", "0", "0"\n    .SetP2 "False", "{self.x:.7f}", "0", "{self.h:.6f}"'
        return f'.SetP1 "False", "{self.x:.6f}", "0", "0"\n    .SetP2 "False", "{self.x:.6f}", "0", "{self.h:.6f}"'


@dataclass(frozen=True)
class AxialPlan(HistoryBlocks):
    kind: str
    low: float
    high: float
    target: float
    impedance: float
    axis: str
    p1: tuple
    p2: tuple
    mesh: bool

    def port_lines(self):
        def line(i, xyz):
            return f'.SetP{i} "False", ' + ", ".join(f'"{v:.7f}"' for v in xyz)

        return line(1, self.p1) + "\n    " + line(2, self.p2)


class DipolePlan(AxialPlan):
    """Port between two arms."""


class MonopolePlan(AxialPlan):
    """Port from the top face of the ground to the lower end of the rod."""


def plan(kind, d, low, high, impedance=50, offset=0.35, mesh=False):
    if kind == "pdf_planar":
        low, high, target, impedance = map(
            positive, (low, high, d["frequency_ghz"], impedance)
        )
        if not low < target < high or "pdf_port" not in d:
            raise ValueError("Check band and select the PDF port.")
        a, b = d["pdf_port"]
        axis = next(axis for axis, i, j in zip("XYZ", a, b) if i != j)
        return AxialPlan(kind, low, high, target, impedance, axis, a, b, bool(mesh))
    if (
        kind in FRACTALS
        or kind == "yagi"
        or kind in TEMPLATES
        or kind in monopole.TEMPLATES
    ):
        low, high, target, impedance = map(
            positive, (low, high, d["frequency_ghz"], impedance)
        )
        if not low < target < high:
            raise ValueError("Require 0 < Fmin < target < Fmax (GHz)")
        if kind in monopole.TEMPLATES:
            if d["axis"] != "Z" or positive(d["gap_mm"]) < 0.0001:
                raise ValueError("Invalid monopole axis or gap")
            return MonopolePlan(
                kind,
                low,
                high,
                target,
                impedance,
                "Z",
                *monopole.endpoints(d),
                bool(mesh),
            )
        if d["axis"] not in ("X", "Y", "Z") or positive(d["gap_mm"]) < 0.0001:
            raise ValueError("Invalid dipole axis or gap")
        return DipolePlan(
            kind, low, high, target, impedance, d["axis"], *endpoints(d), bool(mesh)
        )
    low, high, target, impedance, h = map(
        positive, (low, high, d["frequency_ghz"], impedance, d["substrate_height_mm"])
    )
    if not low < target < high:
        raise ValueError("Require 0 < Fmin < target < Fmax (GHz)")
    h = round(h, 6)
    if h <= 0 or round(positive(d["copper_thickness_mm"]), 6) <= 0:
        raise ValueError("Layer thickness below VBA precision")
    if kind in SLOTS:
        x = -positive(d["ground_length_mm"]) / 2
        if (
            positive(d["feed_width_mm"]) >= positive(d["slot_width_mm"])
            or not x < d["feed_end_mm"] < 0
        ):
            raise ValueError("Invalid inset feed")
    elif kind == "rectangular":
        x = round(-positive(d["ground_length_mm"]) / 2, 6)
        if (
            x >= round(-positive(d["patch_length_mm"]) / 2, 6)
            or round(positive(d["feed_width_mm"]) / 2, 6) == 0
        ):
            raise ValueError("Feed line has zero width or length")
    elif kind == "circular":
        radius = positive(d["patch_radius_mm"])
        x = round(positive(offset) * radius, 6)
        if not 0 < x < round(radius, 6):
            raise ValueError("Port must lie inside the patch, away from center")
    else:
        raise ValueError("Unsupported patch")
    return Plan(kind, low, high, target, impedance, x, h, bool(mesh))


class Run:
    def __init__(self, controller):
        self.controller = controller
        self.project = None
        self.state = "new"
        self.step = ""
        self.path = None

    @classmethod
    def adopt(cls, controller):
        """Use the current saved project; caller must review solver/ports first."""
        run = cls(controller)
        if controller.project is None or not controller.project_path:
            raise RuntimeError("Cần mở dự án CST đã lưu.")
        run.path = Path(controller.project_path).resolve()
        if not run.path.is_file() or run.path.suffix.lower() != ".cst":
            raise FileNotFoundError(str(run.path))
        run.project = controller.project
        run.state = "submitted"
        return run

    def prepare(self, path, geometry, simulation, record):
        if self.state != "new":
            raise RuntimeError("Use a fresh project for each attempt")
        path = Path(path).resolve()
        if path.suffix.lower() != ".cst" or path.exists():
            raise FileExistsError("Choose a new .cst file")
        log = path.with_suffix(".setup.json")
        commands = (
            geometry
            if simulation.kind == "pdf_planar"
            else [
                (
                    (
                        "Fractal geometry"
                        if simulation.kind in FRACTALS
                        else (
                            "Yagi-Uda geometry"
                            if simulation.kind == "yagi"
                            else (
                                "Monopole geometry"
                                if simulation.kind in monopole.TEMPLATES
                                else (
                                    "Dipole geometry"
                                    if simulation.kind in TEMPLATES
                                    else "Patch geometry"
                                )
                            )
                        )
                    ),
                    geometry,
                )
            ]
        ) + simulation.blocks()
        validate_record(record)
        validate_history(commands)
        data = dict(
            design=record,
            simulation=vars(simulation),
            project=str(path),
            history=commands,
            status="planned",
        )
        with log.open("x", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, allow_nan=False)
        self.path = path
        self.state = "preparing"
        self.step = "Create project"
        c = self.controller
        try:
            c.new_project(str(path))
            self.project = c.project
            for self.step, code in commands:
                if c.project is not self.project:
                    raise RuntimeError("Active project changed")
                if c.execute_vba("UAD | " + self.step, code) is False:
                    raise RuntimeError("History command rejected")
            self.step = "Save project"
            c.save_project()
            self.state = "submitted"
        except Exception:
            self.state = "failed"
            raise
        finally:
            data.update(status=self.state, last_step=self.step)
            temp = log.with_suffix(".tmp")
            with temp.open("x", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2, allow_nan=False)
            temp.replace(log)

    def solve(self, gpu_count=0):
        if self.state != "submitted" or self.controller.project is not self.project:
            raise RuntimeError("Prepare and review the same project first")
        model = getattr(self.project, "model3d", None)
        if model is None:
            model = getattr(self.project, "modeler", None)
        method = getattr(model, "run_solver", None)
        if not callable(method):
            raise RuntimeError("run_solver unavailable. Start the solver in CST.")
        if type(gpu_count) is not int or not 0 <= gpu_count <= 16:
            raise ValueError("Số GPU không hợp lệ")
        self.state = "running"
        try:
            from simulation.telemetry import measured
            if gpu_count:
                from simulation.acceleration import configure_session_gpu, append_event
                log = self.path.with_suffix(".gpu.jsonl")
                append_event(log, "requested", method="api-session", gpu_count=gpu_count, gpu_verified=False)
                configure_session_gpu(self.controller, gpu_count)
                self.controller.save_project()
            with measured(self.controller, "CST Simulation", self.path,
                          "api-gpu-request" if gpu_count else "api-default", gpu_count):
                if method() is False:
                    raise RuntimeError("Solver returned False. Check CST Messages.")
                self.state = "returned"
                self.controller.save_project()
            if gpu_count:
                append_event(log, "returned", method="api-session", gpu_count=gpu_count, gpu_verified=False)
        except Exception as exc:
            self.state = "solver error"
            if gpu_count:
                try:
                    append_event(self.path.with_suffix(".gpu.jsonl"), "error", method="api-session", detail=str(exc), gpu_verified=False)
                except OSError:
                    pass
            raise


def model_history(kind, params):
    if kind == "pdf_planar":
        from cst_engine.pdf_generation import plan as build_pdf

        built = build_pdf(params, merge=True)
        d = built.record["calculated_dimensions"]
        if "pdf_port" not in d:
            raise ValueError(
                "Open Research → Open reconstruction and choose a feed via Optimize in CST."
            )
        return d, built.steps
    from antennas.catalog import REGISTRY

    return REGISTRY.generate(kind, params)
