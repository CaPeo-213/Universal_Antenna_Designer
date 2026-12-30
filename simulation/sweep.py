"""Deterministic Cartesian sweep. Run in a fresh directory and a dedicated CST process."""

import csv, itertools, json, math, sys, time, traceback
from decimal import Decimal
from pathlib import Path
from designs.automatic import Requirements
from designs.design_manager import DesignManager as DM
from simulation.optimization import Settings, AXES, metrics, variant, write_json
from simulation.opt_worker import make_plan, read_gain, gain_macro, evaluate
from simulation.setup import model_history


def grid(seed, axes):
    if not axes or not set(axes) <= set(AXES[seed["antenna_type"]]):
        raise ValueError("Chọn ít nhất một biến hợp lệ.")
    total = 1
    columns = []
    for key, triple in axes.items():
        a, b, h = map(lambda x: Decimal(str(x)), triple)
        if (
            not all(t.is_finite() for t in (a, b, h))
            or a < 0
            or b < a
            or h <= 0
            or b > 10**7
        ):
            raise ValueError(f"{key} cần 0 ≤ đầu ≤ cuối và bước dương.")
        n = int((b - a) // h) + 1
        total *= n
        if total > 256:
            raise ValueError("Tối đa 256 tổ hợp. Tăng bước hoặc thu hẹp miền quét.")
        columns.append([float(a + i * h) for i in range(n)])
    return [dict(zip(axes, row)) for row in itertools.product(*columns)]


def radiation(project, folder, f):
    try:
        gain = read_gain(project, folder, f)
    except Exception as exc:
        return None, None, "Gain: " + str(exc)
    try:
        path = folder / "directivity_dbi.txt"
        code = gain_macro(path, f).replace(
            '.SetPlotMode "gain"', '.SetPlotMode "directivity"'
        )
        (folder / "directivity.bas").write_text(code, encoding="utf8")
        if project.schematic.execute_vba_code(code) is False:
            raise RuntimeError("CST rejected directivity")
        direct = float(path.read_text(encoding="utf-8-sig").strip().replace(",", "."))
        if not math.isfinite(direct) or direct < gain - 1e-6:
            raise ValueError("Kiểm tra gain và directivity")
        return gain, min(100.0, 100 * 10 ** ((gain - direct) / 10)), ""
    except Exception as exc:
        return gain, None, "Directivity: " + str(exc)


def rank(row, objective):
    if row["state"] != "solved":
        return None
    if objective == "s11":
        return (row["s11_db"],)
    if row["gain_dbi"] is None:
        return None
    if objective == "gain":
        return (-row["gain_dbi"], row["s11_db"])
    if objective == "efficiency":
        if row["efficiency_pct"] is None:
            return None
        return (-row["efficiency_pct"], row["s11_db"])
    return row["score"], row["s11_db"], -row["gain_dbi"]


def execute(
    root,
    seed,
    req,
    settings,
    axes,
    objective="targets",
    solver=None,
    notify=lambda r: None,
):
    root = Path(root)
    settings.validate()
    req.validate(library=True)
    if objective not in ("s11", "gain", "efficiency", "targets"):
        raise ValueError("Sai mục tiêu")
    if abs(req.frequency_ghz - seed["calculated_dimensions"]["frequency_ghz"]) > 1e-7:
        raise ValueError("Sai f₀")
    positions = grid(seed, axes)
    rows = []
    best = None
    dims = (
        "s11_db",
        "worst_ghz",
        "vswr",
        "gain_dbi",
        "efficiency_pct",
        "score",
        "passed",
    )
    state = "complete"
    start = time.monotonic()
    with (root / "sweep.csv").open("x", encoding="utf-8-sig", newline="") as out:
        writer = csv.DictWriter(
            out, fieldnames=["run", "folder", "state", *axes, *dims, "seconds", "note"]
        )
        writer.writeheader()
        for i, change in enumerate(positions, 1):
            if (root / "STOP").exists():
                state = "stopped"
                break
            if settings.minutes and time.monotonic() - start >= 60 * settings.minutes:
                state = "time"
                break
            before = time.monotonic()
            folder = root / f"case_{i:03d}"
            folder.mkdir()
            row = dict(
                run=i,
                folder=folder.name,
                state="invalid",
                note="",
                **change,
                **dict.fromkeys(dims),
            )
            try:
                design = variant(seed, change, req)
                d = design["calculated_dimensions"]
                for key, value in change.items():
                    if not math.isclose(value, d[key], rel_tol=1e-6, abs_tol=1e-6):
                        raise ValueError(f"{key} thực tế {d[key]:g} khác giá trị đặt")
                k = design["antenna_type"]
                make_plan(k, d, req, settings)
                model_history(k, design["parameters"])
                DM.save_design(folder / "design.json", design)
                row["state"] = "planned"
                if solver:
                    row["state"] = "error"
                    pts, gain, eff, note = solver(folder, design, req, settings)
                    m = metrics(
                        pts,
                        gain if gain is not None else req.gain_dbi,
                        req,
                        settings.vswr,
                    )
                    if gain is None:
                        m.update(score=None, passed=None, gain_dbi=None)
                    row.update(m, state="solved", efficiency_pct=eff, note=note)
            except Exception as exc:
                row["note"] = str(exc)[:500]
                (folder / "error.txt").write_text(
                    traceback.format_exc(), encoding="utf8"
                )
            row["seconds"] = round(time.monotonic() - before, 3)
            key = rank(row, objective)
            if key is not None and (best is None or key < rank(best, objective)):
                best = row
                write_json(root / "best.json", row)
                write_json(root / "best_design.json", design)
            rows.append(row)
            writer.writerow(row)
            out.flush()
            write_json(folder / "result.json", row)
            notify(row)
    summary = dict(
        state=state,
        total=len(positions),
        processed=len(rows),
        best=best,
        objective=objective,
        counts={
            name: sum(r["state"] == name for r in rows)
            for name in ("planned", "solved", "invalid", "error")
        },
    )
    write_json(root / "summary.json", summary)
    return summary


def main(root):
    job = json.loads((root / "job.json").read_text(encoding="utf8"))
    seed = DM.load_design(root / "seed.json")
    req = Requirements(**job["requirements"])
    settings = Settings(**job["settings"])
    conn = None
    controller = None

    def solve(folder, design, req, settings):
        try:
            return evaluate(controller, folder, design, req, settings, sweep=True)
        finally:
            controller.close_project(save=False)

    try:
        if job["cst"]:
            from core.config import load_yaml
            from cst_engine.cst_connection import CSTConnection
            from cst_engine.cst_controller import CSTController

            cfg = load_yaml("cst_config.yaml")
            conn = CSTConnection(cfg["cst_install_dir"], cfg["python_api_paths"])
            conn.connect()
            controller = CSTController(conn)
        return execute(
            root,
            seed,
            req,
            settings,
            job["axes"],
            job["objective"],
            solve if conn else None,
            lambda r: print("RESULT " + json.dumps(r), flush=True),
        )
    finally:
        if conn:
            from simulation.acceleration import shutdown_worker
            if controller is not None:
                shutdown_worker(controller)
            else:
                conn.disconnect()


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    try:
        main(root)
    except Exception as exc:
        write_json(
            root / "error.json", dict(message=str(exc), trace=traceback.format_exc())
        )
        raise
