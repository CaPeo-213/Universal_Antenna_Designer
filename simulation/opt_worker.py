"""CST process isolated from the Qt dashboard and any existing project."""

import json
import math
import sys
import traceback
from pathlib import Path

from core.config import load_yaml
from cst_engine.cst_connection import CSTConnection
from cst_engine.cst_controller import CSTController
from designs.automatic import Requirements
from designs.design_manager import DesignManager
from farfield.engine import Plan
from results.data import export, read_project
from simulation.optimization import Settings, optimize, write_json
from simulation.setup import Run, plan, model_history
from simulation.mesh_budget import prepare_mesh
from simulation.acceleration import Batch, ensure_connected, shutdown_worker
from simulation.performance import Profile, mode


def gain_macro(path, frequency):
    target = str(path.resolve())
    if any(x in target for x in ('"', "\n", "\r")):
        raise ValueError("Invalid macro output path")
    return f"""Sub Main()
    Dim peak As Double
    Dim fileNo As Integer
    If Not SelectTreeItem("Farfields\\farfield (f={frequency:.12g}) [1]") Then
        Err.Raise 513, "UAD", "Farfield monitor missing"
    End If
    With FarfieldPlot
        .Reset
        .PlotType "3d"
        .Step "1"
        .Step2 "1"
        .SetPlotMode "gain"
        .SetScaleLinear "False"
        .Plot
    End With
    Plot.Update
    peak = FarfieldPlot.GetMax
    fileNo = FreeFile
    Open "{target}" For Output As #fileNo
    Print #fileNo, CStr(peak)
    Close #fileNo
End Sub"""


def read_gain(project, folder, frequency):
    path = folder / "gain_dbi.txt"
    if path.exists():
        raise FileExistsError(path)
    code = gain_macro(path, frequency)
    (folder / "gain.bas").write_text(code, encoding="utf8")
    execute = project.schematic.execute_vba_code
    if execute(code) is False or not path.is_file():
        raise RuntimeError(
            "CST did not export peak gain. Check monitor [1] and gain.bas"
        )
    gain = float(path.read_text(encoding="utf-8-sig").strip().replace(",", "."))
    if not math.isfinite(gain):
        raise ValueError("Invalid gain")
    return gain


def make_plan(k, d, req, settings):
    from farfield.engine import frequencies

    base = plan(
        k,
        d,
        *req.band,
        impedance=settings.port_ohm,
        offset=settings.feed_offset,
        mesh=settings.update_mesh
        and not (settings.max_cells or settings.cells_per_wave),
    )
    values = frequencies(settings.monitors, base)
    target = float(format(base.target, ".12g"))
    if target not in values:
        values.append(target)
    return Plan(base, ",".join(format(v, ".12g") for v in values))


def evaluate(controller, folder, design, req, settings=Settings(), sweep=False):
    with Profile(folder, mode(settings), gpu_count=settings.gpu_count if settings.gpu else 0) as timing:
        k = design["antenna_type"]
        path = folder / "antenna.cst"
        try:
            with timing.phase("prepare"):
                ensure_connected(controller)
                d, code = model_history(k, design["parameters"])
                setup = make_plan(k, d, req, settings)
                run = Run(controller)
                print("CST • " + folder.name, flush=True)
                run.prepare(path, code, setup, design)
            with timing.phase("mesh"):
                prepare_mesh(controller, folder, settings)
            if settings.gpu and settings.gpu_mode == "batch":
                with timing.phase("handoff"):
                    batch = Batch(run, settings.gpu_count)
                    pid = batch.launch()
                    print(f"GPU batch • PID {pid} • {settings.gpu_count} GPU requested", flush=True)
                with timing.phase("solver_wall"):
                    batch.wait()
                with timing.phase("reopen_for_farfield"):
                    ensure_connected(controller)
                    controller.open_project(path)
                    run.project = controller.project
            else:
                with timing.phase("solver_wall"):
                    if settings.gpu:
                        print(f"GPU API • cùng phiên CST • {settings.gpu_count} GPU requested", flush=True)
                        run.solve(gpu_count=settings.gpu_count)
                    else:
                        run.solve()
            with timing.phase("result_read"):
                pts, _ = read_project(path)
                export(folder / "s11.csv", pts)
                if sweep:
                    from simulation.sweep import radiation
                    return pts, *radiation(run.project, folder, d["frequency_ghz"])
                return pts, read_gain(run.project, folder, d["frequency_ghz"])
        finally:
            with timing.phase("close_project"):
                controller.close_project(save=False)


def main(folder):
    job = json.loads((folder / "job.json").read_text(encoding="utf8"))
    seed = DesignManager.load_design(folder / "seed.json")
    req = Requirements(**job["requirements"])
    settings = Settings(**job["settings"])
    settings.validate()
    cfg = load_yaml("cst_config.yaml")
    conn = CSTConnection(cfg["cst_install_dir"], cfg["python_api_paths"])
    print("Connecting to CST…", flush=True)
    conn.connect()
    ctrl = CSTController(conn)
    try:
        optimize(
            seed,
            req,
            settings,
            folder,
            lambda *args: evaluate(ctrl, *args, settings=settings),
            lambda row: print("RESULT " + json.dumps(row), flush=True),
        )
    finally:
        shutdown_worker(ctrl)


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    try:
        main(root)
    except Exception as exc:
        write_json(
            root / "error.json", dict(message=str(exc), trace=traceback.format_exc())
        )
        raise
