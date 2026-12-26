"""Single-port UAD results. Keep raw complex samples in memory."""

import csv
import importlib
import math
import sys
from dataclasses import dataclass
from pathlib import Path

UNITS = {"GHz": 1.0, "MHz": 1e-3, "kHz": 1e-6, "Hz": 1e-9}
TREE = r"1D Results\S-Parameters\S1,1"


@dataclass(frozen=True)
class Point:
    f: float
    s: complex

    @property
    def db(self):
        return 20 * math.log10(abs(self.s)) if self.s else -math.inf

    @property
    def vswr(self):
        m = abs(self.s)
        if m > 1:
            return math.nan
        return (1 + m) / (1 - m) if m < 1 else math.inf


def samples(x, y, unit="GHz"):
    x, y = list(x), list(y)
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Need at least two paired S11 samples.")
    pts = [Point(float(f) * UNITS[unit], complex(s)) for f, s in zip(x, y)]
    if any(
        p.f < 0 or not math.isfinite(p.f) or not math.isfinite(abs(p.s)) for p in pts
    ):
        raise ValueError("Invalid frequency or S11 sample.")
    pts.sort(key=lambda p: p.f)
    if any(a.f == b.f for a, b in zip(pts, pts[1:])):
        raise ValueError("Duplicate frequencies. Select one sweep only.")
    return pts


def crossing(a, b):
    # dB interpolation except at exact zero magnitude, where dB is undefined.
    if a.s and b.s:
        u, v, t = a.db, b.db, -10.0
    else:
        u, v, t = abs(a.s), abs(b.s), 10 ** (-0.5)
    return a.f + (b.f - a.f) * ((t - u) / (v - u))


def bands(pts):
    """Return all contiguous intervals. None means an unobserved edge."""
    result = []
    i = 0
    while i < len(pts):
        if pts[i].db > -10:
            i += 1
            continue
        j = i
        while j + 1 < len(pts) and pts[j + 1].db <= -10:
            j += 1
        left = crossing(pts[i - 1], pts[i]) if i else None
        right = crossing(pts[j], pts[j + 1]) if j + 1 < len(pts) else None
        result.append((left, right, min(pts[i : j + 1], key=lambda p: abs(p.s))))
        i = j + 1
    return result


def read_project(path, unit="GHz", api=None):
    if api is None:
        from core.config import load_yaml

        cfg = load_yaml("cst_config.yaml")
        for folder in cfg.get("python_api_paths", []):
            if str(folder) not in sys.path:
                sys.path.insert(0, str(folder))
        api = importlib.import_module("cst.results")
    project = api.ProjectFile(str(Path(path).resolve()), allow_interactive=True)
    model = project.get_3d()
    names = [TREE, TREE + "(1)", r"1D Results\S-Parameters\S1(1),1(1)"]
    if callable(getattr(model, "get_tree_items", None)):
        try:
            for name in model.get_tree_items():
                normalized = str(name).replace("/", "\\").replace(" ", "").lower()
                if any(normalized == n.replace(" ", "").lower() for n in names[:3]):
                    if name not in names:
                        names.append(name)
        except Exception:
            pass
    errors = []
    for name in names:
        try:
            item = model.get_result_item(name)
            if item is None:
                raise ValueError("No result item")
        except Exception as exc:
            errors.append(str(exc))
            continue
        return samples(item.get_xdata(), item.get_ydata(), unit), name
    raise RuntimeError(
        "S1,1 missing. Check Solver, Save Project and 1D Results.\n" + errors[0]
    )


def export(path, pts):
    with Path(path).open("x", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["frequency_GHz", "S11_real", "S11_imag", "S11_dB", "VSWR"])
        for p in pts:
            writer.writerow(
                [
                    p.f,
                    p.s.real,
                    p.s.imag,
                    p.db,
                    p.vswr if not math.isnan(p.vswr) else "",
                ]
            )


def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return samples(
        (r["frequency_GHz"] for r in rows),
        (complex(float(r["S11_real"]), float(r["S11_imag"])) for r in rows),
    )
