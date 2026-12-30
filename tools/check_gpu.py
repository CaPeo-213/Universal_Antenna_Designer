"""Run on Windows: python -m tools.check_gpu"""
import argparse
import json
import sys
from time import perf_counter
import numpy as np
from simulation import backend, filters

def main():
    parser = argparse.ArgumentParser(description="UAD CUDA self-test (not a CST solver test)")
    parser.add_argument("--device", type=int, default=0)
    args = parser.parse_args()
    cp, detail = backend.probe(args.device, refresh=True)
    print(detail)
    if cp is None:
        print("CUDA NOT AVAILABLE. CPU mode remains usable; CST GPU is separate.")
        return 2
    stages = filters.design(kind="BP", low=2400, high=2485, n=5)
    f = np.linspace(2000, 3000, 100001)
    results = {}
    outputs = []
    for mode in ("cpu", "gpu"):
        backend.configure(mode, args.device)
        start = perf_counter()
        out = filters.response(f, stages, 50)
        results[mode] = dict(seconds=perf_counter()-start, actual=backend.last_status().backend)
        outputs.append(out)
    error = float(np.max(np.abs(np.asarray(outputs[0])-np.asarray(outputs[1]))))
    print(json.dumps(dict(results=results, max_abs_error=error, passed=error<1e-7), indent=2))
    print("Timing includes transfer and CUDA warm-up. CST GPU requires its own solver log.")
    return 0 if error<1e-7 else 1

if __name__ == "__main__":
    sys.exit(main())
