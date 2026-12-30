"""Read-only resource monitor for other UAD simulations running in parallel.

This command does not launch, stop or configure any CST process.
"""
import argparse
from datetime import datetime
import json
import time

from simulation.resources import collect, warnings


def show(s):
    def fmt(v, unit):
        return "N/A" if v is None else f"{v:.1f}{unit}"
    lines = [
        f"{datetime.fromtimestamp(s.timestamp):%H:%M:%S} | CPU {fmt(s.cpu_pct, '%')} | "
        f"RAM {fmt(s.ram_available_gib, ' GiB')} free / {fmt(s.ram_total_gib, ' GiB')}"
    ]
    for g in s.gpus:
        lines.append(f"  GPU {g.index} {g.name} | load {fmt(g.utilization, '%')} | "
                     f"VRAM free {fmt(g.free_gib, ' GiB')} | {fmt(g.temp_c, ' C')}")
    for p in s.processes:
        lines.append(f"  PID {p.pid}: {p.name} | RSS {fmt(p.rss_gib, ' GiB')} | {p.status}")
    lines += ["  " + msg for msg in warnings(s)]
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--interval", type=float, default=2)
    p.add_argument("--samples", type=int, default=0, help="0 = until Ctrl+C")
    p.add_argument("--jsonl", action="store_true")
    args = p.parse_args()
    if not 0.5 <= args.interval <= 3600 or args.samples < 0:
        p.error("interval 0.5..3600; samples >= 0")
    from core.config import load_yaml
    install_dir = load_yaml("cst_config.yaml")["cst_install_dir"]
    i = 0
    try:
        while not args.samples or i < args.samples:
            s = collect(install_dir)
            print(json.dumps(s.to_dict(), ensure_ascii=False, allow_nan=False) if args.jsonl else show(s), flush=True)
            i += 1
            if not args.samples or i < args.samples:
                time.sleep(args.interval)
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
