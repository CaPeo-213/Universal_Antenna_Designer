"""Bounded direct search over fresh CST two-port projects. All bands in MHz."""

import csv, json, re, sys, traceback, time
import hashlib
from pathlib import Path
from dataclasses import replace
import numpy as np
from simulation import microstrip as ms, microstrip_io as io
from simulation.acceleration import Batch, ensure_connected, port1_code, shutdown_worker
from simulation.performance import Profile, mode
from simulation.setup import Run
from simulation.optimization import Settings
from simulation.mesh_budget import prepare_mesh


def dump(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(
        json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False), encoding="utf8"
    )
    tmp.replace(path)


def axes(d):
    s = d["s"]
    keys = ["scale"]
    if s.kind in ms.BP:
        if d["p"]["n"] > 1:
            keys.append("gap")
        keys.append("feed_gap")
        if s.kind == "Hairpin":
            keys.append("fold")
    return keys + (["high_z", "low_z"] if s.kind in ms.LP else ["line_z"])


def seed(d):
    s = d["s"]
    return replace(s, feed_gap=s.feed_gap or s.gap) if s.kind in ms.BP else s


def defaults(d):
    f = d["f0"]
    k = d["s"].kind
    lo, hi = d["band"]
    if k in ms.LP:
        lo, hi = 0.15 * f, 0.8 * f
    if k == "Short Stub":
        lo, hi = 0.96 * f, 1.04 * f
    stops = []
    if k == "Open Stub Notch":
        lo, hi = 0.4 * f, 0.75 * f
        stops = [[0.98 * f, 1.02 * f, -20]]
    s = seed(d)
    bounds = {}
    for key in axes(d):
        v = getattr(s, key)
        frac = {"scale": 0.1, "gap": 0.55, "feed_gap": 0.55}.get(key, 0.2)
        a, b = (v * (1 - frac), v * (1 + frac))
        if key in ("gap", "feed_gap", "fold"):
            a = max(a, s.minimum)
        bounds[key] = [round(a, 5), round(b, 5)]
    return dict(
        band=[lo, hi],
        s11=-15,
        s21=-2,
        stops=stops,
        weights=[1, 1, 1],
        budget=25,
        port1_only=True,
        minutes=0,
        solver=dict(gpu=False, gpu_count=1, cells_per_wave=0, max_cells=0, update_mesh=False),
        bounds=bounds,
    )


def solver_settings(j):
    # Compatibility with v1.5.3/4 jobs, which contained no solver settings.
    raw = j.get("solver", {})
    allowed = {"gpu", "gpu_count", "gpu_mode", "cells_per_wave", "max_cells", "update_mesh"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("Cấu hình solver bộ lọc không hợp lệ.")
    settings = Settings(**raw)
    settings.validate()
    return settings


def check(d, j):
    solver_settings(j)
    if type(j.get("port1_only", False)) is not bool:
        raise ValueError("Chế độ kích thích port không hợp lệ.")
    minutes = j.get("minutes", 0)
    if type(minutes) is not int or not 0 <= minutes <= 10080:
        raise ValueError("Giới hạn thời gian 0–10080 phút.")
    if type(j["budget"]) != int or not 1 <= j["budget"] <= 500:
        raise ValueError("Số lượt từ 1 đến 500.")
    if len(j["weights"]) != 3 or not all(0 < x <= 100 for x in j["weights"]):
        raise ValueError("Trọng số phải dương.")
    lo, hi = j["band"]
    if not 0 < lo < hi <= 200000 or not (
        -200 <= j["s11"] < 0 and -200 <= j["s21"] <= 0
    ):
        raise ValueError("Kiểm tra dải thông và ngưỡng dB.")
    if len(j["stops"]) > 2:
        raise ValueError("Tối đa hai dải chặn.")
    for a, b, v in j["stops"]:
        if not (0 < a < b <= 200000 and (b < lo or a > hi) and -200 <= v < 0):
            raise ValueError("Dải chặn phải nằm ngoài dải thông.")
    if not j["bounds"]:
        raise ValueError("Chọn ít nhất một biến.")
    s = seed(d)
    for k, (a, b) in j["bounds"].items():
        if k not in axes(d) or not (0 < a < b <= 1000 and a <= getattr(s, k) <= b):
            raise ValueError(f"{k} • khoảng phải chứa giá trị ban đầu.")
        if k in ("gap", "feed_gap", "fold") and a < s.minimum:
            raise ValueError("Cận khe nhỏ hơn giới hạn DFM.")
    feasible(d)


def feasible(d):
    if d["violations"]:
        raise ValueError("DFM • " + " ".join(d["violations"]))
    return d


def read_pair(path, api=None):
    if api is None:
        import cst.results as api
    project = api.ProjectFile(str(path.resolve()), allow_interactive=True)
    model = project.get_3d()
    try:
        items = list(model.get_tree_items())
    except Exception:
        items = []

    def trace(i):
        prefix = "1D Results\\S-Parameters\\"
        ids = [f"S{i},1", f"S{i}(1),1(1)", f"S{i},1(1)"]
        names = [prefix + x for x in ids]

        def norm(x):
            return str(x).lower().replace("/", "\\").replace(" ", "")

        options = [x for x in items if norm(x) in map(norm, names)]
        for name in dict.fromkeys(options + names):
            try:
                obj = model.get_result_item(name)
                x = np.array(obj.get_xdata(), float) * 1000
                y = np.array(obj.get_ydata(), complex)
            except Exception:
                continue
            return x, y
        raise RuntimeError(
            f"Thiếu S{i},1. Kiểm tra kích thích cổng 1 và cây 1D Results trong {path}."
        )

    return trace(1), trace(2)


def evaluate(ctrl, root, d, j, reader=read_pair):
    settings = solver_settings(j)
    only_port1 = j.get("port1_only", False)
    path = root / "filter.cst"
    with Profile(root, mode(settings), gpu_count=settings.gpu_count if settings.gpu else 0,
                 port1_only=only_port1) as timing:
        ranges = [j["band"]] + j["stops"]
        lo = min(a[0] for a in ranges) * 0.95
        hi = max(a[1] for a in ranges) * 1.05
        code = re.sub(
            r"(?m)^Solver\.FrequencyRange .*$",
            f'Solver.FrequencyRange "{lo/1000:.12g}", "{hi/1000:.12g}"',
            io.macro(d),
        )
        if only_port1:
            code = code.rsplit("End Sub", 1)[0] + port1_code() + "\nEnd Sub\n"
        (root / "microstrip.bas").write_text(code, encoding="ascii")
        if getattr(ctrl, "project", None) is not None:
            raise RuntimeError("Cần bộ điều khiển CST trống.")
        try:
            with timing.phase("prepare"):
                ensure_connected(ctrl)
                ctrl.new_project(str(path))
                body = "\n".join(code.splitlines()[1:-1])
                if ctrl.execute_vba("UAD filter 1.8.5", body) is False:
                    raise RuntimeError("CST từ chối hình học hoặc thiết lập cổng.")
                ctrl.save_project()
            with timing.phase("mesh"):
                if settings.update_mesh and not (settings.max_cells or settings.cells_per_wave):
                    if ctrl.execute_vba("UAD | Mesh.Update", "Mesh.Update") is False:
                        raise RuntimeError("CST từ chối cập nhật mesh.")
                    ctrl.save_project()
                prepare_mesh(ctrl, root, settings)
            if settings.gpu and settings.gpu_mode == "batch":
                with timing.phase("handoff"):
                    run = Run.adopt(ctrl)
                    batch = Batch(run, settings.gpu_count)
                    pid = batch.launch()
                    print(f"GPU batch • PID {pid} • {settings.gpu_count} GPU requested", flush=True)
                with timing.phase("solver_wall"):
                    batch.wait()
            elif settings.gpu:
                with timing.phase("solver_wall"):
                    print(f"GPU API • cùng phiên CST • {settings.gpu_count} GPU requested", flush=True)
                    Run.adopt(ctrl).solve(gpu_count=settings.gpu_count)
            else:
                with timing.phase("solver_wall"):
                    model = getattr(ctrl.project, "model3d", None)
                    if model is None:
                        model = ctrl.project.modeler
                    from simulation.telemetry import measured
                    with measured(ctrl, "RF Filter", path):
                        if model.run_solver() is False:
                            raise RuntimeError("Solver thất bại. Xem CST Messages.")
                        ctrl.save_project()
        finally:
            with timing.phase("close_project"):
                ctrl.close_project(save=False)
        with timing.phase("result_read"):
            return reader(path)


def analyze(pair, j):
    traces = []
    for x, y in pair:
        x, y = np.asarray(x, float), np.asarray(y, complex)
        if (
            x.ndim != 1
            or len(x) < 3
            or x.shape != y.shape
            or not np.all(np.isfinite(x))
            or not np.all(np.isfinite(y))
            or np.any(np.diff(x) <= 0)
        ):
            raise ValueError("Dữ liệu CST không hợp lệ.")
        traces.append((x, 20 * np.log10(np.maximum(abs(y), 1e-15))))

    def band(i, lo, hi):
        x, y = traces[i]
        if x[0] > lo + 1e-6 or x[-1] < hi - 1e-6:
            raise ValueError("Kết quả CST không phủ dải mục tiêu. Kiểm tra đơn vị GHz.")
        vals = x[(x > lo) & (x < hi)]
        if len(vals) < 3:
            raise ValueError(
                "Quá ít điểm trong dải. Tăng mật độ lấy mẫu trong CST hoặc thu hẹp khoảng quét."
            )
        return np.interp(np.r_[lo, vals, hi], x, y)

    s11 = float(max(band(0, *j["band"])))
    s21 = float(min(band(1, *j["band"])))
    stops = [float(max(band(1, a, b))) for a, b, _ in j["stops"]]
    errors = [s11 - j["s11"], j["s21"] - s21] + [
        v - r[2] for v, r in zip(stops, j["stops"])
    ]
    errors = [0 if abs(v) < 1e-10 else v for v in errors]
    loss = sum(j["weights"][min(i, 2)] * max(v, 0) ** 2 for i, v in enumerate(errors))
    return dict(s11=s11, s21=s21, stops=stops, loss=loss, passed=loss == 0)


def search(d, j, root, solve, emit=lambda r: None):
    check(d, j)
    s = seed(d)
    keys = list(j["bounds"])
    start = {k: getattr(s, k) for k in keys}
    step = {k: (b - a) / 4 for k, (a, b) in j["bounds"].items()}
    seen = set()
    seen_geometry = set()
    duplicates = 0
    started = time.monotonic()
    best = None
    count = 0

    def trial(values):
        nonlocal best, count, duplicates
        token = tuple(values.values())
        if token in seen:
            return
        seen.add(token)
        try:
            pcb = feasible(ms.build(d["p"], replace(s, **values), d["lc"]))
        except ValueError as err:
            with (root / "skipped.log").open("a", encoding="utf8") as log:
                print(values, err, file=log)
            return
        # Different rounded parameters can yield the identical emitted CST geometry.
        fingerprint = hashlib.sha256(io.macro(pcb).encode("ascii")).hexdigest()
        if fingerprint in seen_geometry:
            duplicates += 1
            return
        seen_geometry.add(fingerprint)
        count += 1
        folder = root / f"run_{count:03}"
        io.save(folder, pcb)
        print("RUN", count, flush=True)
        tick = time.monotonic()
        pair = solve(folder, pcb, j)
        row = dict(index=count, folder=folder.name, values=values,
                   elapsed_s=round(time.monotonic()-tick, 3),
                   **analyze(pair, j))
        for name, (x, y) in zip(("S11", "S21"), pair):
            np.savetxt(
                folder / (name + ".csv"),
                np.c_[x, y.real, y.imag, 20 * np.log10(np.maximum(abs(y), 1e-15))],
                delimiter=",",
                header="MHz,real,imag,dB",
                comments="",
            )
        dump(folder / "score.json", row)
        with (root / "history.csv").open("a", newline="", encoding="utf8") as f:
            w = csv.writer(f)
            if count == 1:
                w.writerow(
                    [
                        "run",
                        *keys,
                        "S11_max_dB",
                        "S21_min_dB",
                        *[f"stop{i+1}_max_dB" for i in range(len(j["stops"]))],
                        "loss",
                        "passed",
                        "elapsed_s",
                    ]
                )
            w.writerow(
                [
                    count,
                    *values.values(),
                    row["s11"],
                    row["s21"],
                    *row["stops"],
                    row["loss"],
                    row["passed"],
                    row["elapsed_s"],
                ]
            )
        if best is None or row["loss"] < best["loss"]:
            best = row
            dump(root / "best.json", best)
        emit(row)

    def done():
        return (
            (root / "STOP").exists()
            or count >= j["budget"]
            or (j.get("minutes", 0) and time.monotonic()-started >= j["minutes"]*60)
            or (best and best["passed"])
        )

    if not done():
        trial(start)
    while not done() and best is not None:
        center = best
        for k, (lo, hi) in j["bounds"].items():
            for sign in (-1, 1):
                if done():
                    break
                v = center["values"][k] + sign * step[k]
                trial(dict(center["values"], **{k: round(min(hi, max(lo, v)), 5)}))
        if best is center:
            step = {k: v / 2 for k, v in step.items()}
            if all(
                step[k] < max(1e-5, (b - a) / 256) for k, (a, b) in j["bounds"].items()
            ):
                break
    reason = (
        "stopped"
        if (root / "STOP").exists()
        else (
            "passed"
            if best and best["passed"]
            else "budget" if count >= j["budget"] else "time" if j.get("minutes", 0) and time.monotonic()-started >= j["minutes"]*60 else "converged"
        )
    )
    dump(root / "status.json", dict(reason=reason, count=count, duplicate_geometry=duplicates, elapsed_s=round(time.monotonic()-started, 3)))
    return best


def main(root):
    from core.config import load_yaml
    from cst_engine.cst_connection import CSTConnection
    from cst_engine.cst_controller import CSTController

    d = io.load(root / "seed/microstrip.json")
    j = json.loads((root / "job.json").read_text(encoding="utf8"))
    check(d, j)
    cfg = load_yaml("cst_config.yaml")
    conn = CSTConnection(cfg["cst_install_dir"], cfg["python_api_paths"])
    conn.connect()
    ctrl = CSTController(conn)
    try:
        search(
            d,
            j,
            root,
            lambda *args: evaluate(ctrl, *args),
            lambda row: print("RESULT " + json.dumps(row), flush=True),
        )
    finally:
        shutdown_worker(ctrl)


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    try:
        main(root)
    except Exception as exc:
        dump(root / "error.json", dict(message=str(exc), trace=traceback.format_exc()))
        raise
