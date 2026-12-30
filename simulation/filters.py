"""Equal real terminations. Ladder stages are series impedance or shunt admittance."""

import csv, json, math
from pathlib import Path
import numpy as np
from simulation.backend import accelerated

BANDS = (
    (758, 788),
    (925, 960),
    (1805, 1880),
    (2110, 2170),
    (2300, 2390),
    (2400, 2485),
    (2500, 2600),
    (2600, 2690),
    (3600, 3800),
    (3800, 3980),
    (5150, 5500),
    (5490, 5850),
)
KINDS = ("BP", "LP", "HP")
FAMILIES = ("Butterworth", "Chebyshev I")


def prototype(n, family, ripple):
    if type(n) != int or not 1 <= n <= 9 or family not in FAMILIES:
        raise ValueError("Kiểm tra bậc 1–9 và họ lọc.")
    a = [math.sin((2 * k - 1) * math.pi / (2 * n)) for k in range(1, n + 1)]
    if family == "Butterworth":
        return [2 * x for x in a]
    if n % 2 == 0 or not 0.01 <= ripple <= 3:
        raise ValueError("Chebyshev I hai đầu bằng nhau dùng bậc lẻ, ripple 0,01–3 dB.")
    beta = math.sinh(math.asinh(1 / math.sqrt(10 ** (ripple / 10) - 1)) / n)
    g = [2 * a[0] / beta]
    for k in range(1, n):
        g.append(
            4 * a[k - 1] * a[k] / ((beta**2 + math.sin(math.pi * k / n) ** 2) * g[-1])
        )
    return g


def design(kind="BP", low=758, high=788, n=3, z0=50, family="Butterworth", ripple=0.5):
    if (
        kind not in KINDS
        or not 1 <= z0 <= 1000
        or not 0 < low <= 1e6
        or not 0 < high <= 1e6
        or (kind == "BP" and low >= high)
    ):
        raise ValueError(
            "Cần tần số dương (MHz), biên dưới < biên trên cho BP và Z₀ 1–1000 Ω."
        )
    a, b = 2 * np.pi * 1e6 * np.array([low, high])
    stages = []
    for i, g in enumerate(prototype(n, family, ripple)):
        series = i % 2 == 0
        if kind == "LP":
            l, c = (g * z0 / b, 0) if series else (0, g / (b * z0))
        elif kind == "HP":
            l, c = (0, 1 / (g * z0 * a)) if series else (z0 / (g * a), 0)
        else:
            width = b - a
            l = g * z0 / width if series else z0 * width / (g * a * b)
            c = 1 / (a * b * l)
        stages.append(("S" if series else "P", float(l * 1e9), float(c * 1e12)))
    return stages


def grid(kind, low, high, **_):
    if kind == "BP":
        bw = high - low
        return np.unique(
            np.r_[
                np.linspace(max(low * 0.25, low - 2 * bw), high + 2 * bw, 1801),
                low,
                high,
                np.sqrt(low * high),
            ]
        )
    cutoff = high if kind == "LP" else low
    return np.unique(np.r_[np.geomspace(cutoff / 10, cutoff * 10, 1801), cutoff])


@accelerated("Bộ lọc LC lý tưởng")
def response(mhz, stages, z0, *, xp):
    w = 2 * np.pi * xp.asarray(mhz, dtype=xp.float64) * 1e6
    if not xp.isfinite(w).all() or xp.any(w <= 0) or not 1 <= z0 <= 1000:
        raise ValueError("Sai tần số hoặc Z₀")
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    for mode, l, cap in stages:
        if (
            not np.isfinite([l, cap]).all()
            or min(l, cap) < 0
            or max(l, cap) <= 0
            or mode not in ("S", "P")
        ):
            raise ValueError("Sai giá trị linh kiện")
        if mode == "S":
            z = 1j * w * l * 1e-9 + (1 / (1j * w * cap * 1e-12) if cap else 0)
            b, d = b + a * z, d + c * z
        else:
            y = 1j * w * cap * 1e-12 + (1 / (1j * w * l * 1e-9) if l else 0)
            a, c = a + b * y, c + d * y
    den = a + b / z0 + c * z0 + d
    out = ((a + b / z0 - c * z0 - d) / den, 2 / den, (-a + b / z0 - c * z0 + d) / den)
    if not all(bool(xp.isfinite(x).all()) for x in out):
        raise ValueError("Ngoài miền tính toán")
    return out


def parts(stages):
    node = 1
    for i, (mode, l, c) in enumerate(stages, 1):
        for k, val in [("L", l), ("C", c)]:
            if val:
                end = node + 1 if mode == "S" else 0
                yield [k + str(i), mode, val, "nH" if k == "L" else "pF", node, end]
                if end:
                    node = end


def save(path, p, stages):
    root = Path(path)
    f = grid(**p)
    ref = p["z0"]
    a, t, b = response(f, stages, ref)
    root.mkdir(parents=True, exist_ok=False)
    (root / "filter.json").write_text(
        json.dumps(dict(parameters=p, stages=stages), indent=2, allow_nan=False),
        encoding="utf8",
    )
    rows = list(parts(stages))
    with (root / "BOM.csv").open("w", newline="", encoding="utf8") as s:
        w = csv.writer(s)
        w.writerow(["part", "S_series_P_shunt", "value", "unit", "node1", "node2"])
        w.writerows(rows)
    net = [
        "* UAD ideal LC ladder. V(out) referenced to a 2 V source",
        "V1 src 0 AC 2",
        f"Rs src 1 {ref}",
    ]
    for name, _, v, unit, x, y in rows:
        net.append(f"{name} {x} {y} {v:.12g}{unit[0]}")
    end = max(row[-1] for row in rows)
    net.extend(
        [
            f"Rload {end} 0 {ref}",
            f".ac lin 1801 {f[0]*1e6:g} {f[-1]*1e6:g}",
            f".print ac vdb({end})",
            ".end",
        ]
    )
    (root / "filter.cir").write_text("\n".join(net) + "\n", encoding="ascii")
    np.savetxt(
        root / "filter.s2p",
        np.c_[f, a.real, a.imag, t.real, t.imag, t.real, t.imag, b.real, b.imag],
        header=f"# MHz S RI R {ref}",
        comments="",
    )
    np.savetxt(
        root / "response.csv",
        np.c_[f, db(a), db(t), db(b)],
        header="MHz,S11_dB,S21_dB,S22_dB",
        delimiter=",",
        comments="",
    )


def db(s):
    return 20 * np.log10(np.maximum(abs(s), 1e-10))
