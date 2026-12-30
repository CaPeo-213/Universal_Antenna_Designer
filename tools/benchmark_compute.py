"""Reproducible LC NumPy/CUDA timing; warmup excluded, transfer included.

This is a numerical UAD benchmark, not a CST full-wave solver benchmark.
"""
import argparse
import json
import statistics
import sys
import time
import numpy as np
from simulation import backend, filters


def run(points=100001, repeats=7, device=0):
    if type(points) is not int or not 1001 <= points <= 1000001:
        raise ValueError("points 1001..1000001")
    if type(repeats) is not int or not 1 <= repeats <= 30:
        raise ValueError("repeats 1..30")
    prior = backend.policy()
    f = np.linspace(2000, 3000, points)
    stages = filters.design(kind="BP", low=2400, high=2485, n=5)
    report = dict(workload="LC-ABCD", points=points, repeats=repeats, device=device,
                  cpu_s=None, gpu_s=None, speedup=None, max_abs_error=None,
                  equivalent=None, gpu_detail="", status="cpu_only")
    try:
        def measure(mode):
            backend.configure(mode, device)
            result = filters.response(f, stages, 50)  # warm up kernels
            samples = []
            for _ in range(repeats):
                start = time.perf_counter()
                result = filters.response(f, stages, 50)
                samples.append(time.perf_counter() - start)
            return result, statistics.median(samples), backend.last_status()
        cpu, report["cpu_s"], _ = measure("cpu")
        try:
            cp, detail = backend.probe(device, refresh=True)
            report["gpu_detail"] = detail
            if cp is not None:
                gpu, report["gpu_s"], status = measure("gpu")
                if status.backend != "CUDA":
                    raise RuntimeError("CUDA không được xác nhận bằng backend.")
                error = float(np.max(np.abs(np.asarray(cpu) - np.asarray(gpu))))
                report["max_abs_error"] = error
                report["equivalent"] = error <= 1e-7
                report["status"] = "matched" if report["equivalent"] else "mismatch"
                if report["equivalent"] and report["gpu_s"] > 0:
                    report["speedup"] = report["cpu_s"] / report["gpu_s"]
        except Exception as exc:
            report.update(status="gpu_error", gpu_detail=str(exc), speedup=None)
        return report
    finally:
        backend.configure(prior.mode, prior.device)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--points", type=int, default=100001)
    p.add_argument("--repeats", type=int, default=7)
    p.add_argument("--device", type=int, default=0)
    args = p.parse_args()
    report = run(args.points, args.repeats, args.device)
    print(json.dumps(report, ensure_ascii=False, allow_nan=False))
    return 0 if report["status"] in ("matched", "cpu_only") else 1


if __name__ == "__main__":
    sys.exit(main())
