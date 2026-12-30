"""RF component equivalents. Values in nH or pF, frequencies MHz, series resistance ohm."""

import csv, json, math, re
from pathlib import Path
from dataclasses import dataclass, asdict, replace
import numpy as np
from simulation.backend import accelerated, tile_length
from core.config import ASSETS
from simulation import filters as ideal

E24 = (
    10,
    11,
    12,
    13,
    15,
    16,
    18,
    20,
    22,
    24,
    27,
    30,
    33,
    36,
    39,
    43,
    47,
    51,
    56,
    62,
    68,
    75,
    82,
    91,
)
E96 = tuple(
    map(
        int,
        (
            "100 102 105 107 110 113 115 118 121 124 127 130 133 137 140 143 147 150 154 158 162 165 169 174 "
            "178 182 187 191 196 200 205 210 215 221 226 232 237 243 249 255 261 267 274 280 287 294 301 309 "
            "316 324 332 340 348 357 365 374 383 392 402 412 422 432 442 453 464 475 487 499 511 523 536 549 "
            "562 576 590 604 619 634 649 665 681 698 715 732 750 768 787 806 825 845 866 887 909 931 953 976"
        ).split(),
    )
)
SERIES = {"E6": E24[::4], "E12": E24[::2], "E24": E24, "E48": E96[::2], "E96": E96}


def nearest(v, series):
    if not 0 < v < 1e14:
        raise ValueError("Giá trị LC phải dương.")
    if series == "LC":
        return v
    seq = SERIES[series]
    decade = math.floor(math.log10(v))
    choices = [x / seq[0] for x in seq] + [10.0]
    scaled = v / 10**decade
    return float(f"{min(choices,key=lambda x:round(abs(x-scaled),12))*10**decade:.12g}")


@dataclass(frozen=True)
class Part:
    kind: str
    model: str
    value: float
    loss_mode: str
    loss: float
    ref_mhz: float
    srf_mhz: float

    def equivalent(self):
        if self.kind not in ("L", "C") or self.loss_mode not in ("Q", "ESR"):
            raise ValueError("Chọn L/C và Q/ESR.")
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_./ #+()-]{0,70}", self.model):
            raise ValueError("Mã linh kiện không hợp lệ.")
        if not all(
            0 < x < 1e14 for x in [self.value, self.loss, self.ref_mhz, self.srf_mhz]
        ):
            raise ValueError("LC, Q/ESR, f tham chiếu và SRF phải dương, hữu hạn.")
        if self.ref_mhz >= self.srf_mhz:
            raise ValueError("f tham chiếu phải dưới SRF.")
        v = self.value * (1e-9 if self.kind == "L" else 1e-12)
        w = 2 * math.pi * 1e6 * self.ref_mhz
        ws = 2 * math.pi * 1e6 * self.srf_mhz
        x = w * v if self.kind == "L" else 1 / (w * v)
        r = x / self.loss if self.loss_mode == "Q" else self.loss
        # Parallel Cp resonates with the complete series R+L at ws.
        parasitic = (
            v / (r * r + (ws * v) ** 2) if self.kind == "L" else 1 / (ws * ws * v)
        )
        return v, r, parasitic, x / r

    def impedance(self, w, scale=1.0):
        v, r, p, _ = self.equivalent()
        if self.kind == "L":
            return 1 / (1 / (r + 1j * w * v * scale) + 1j * w * p)
        return r + 1j * w * p + 1 / (1j * w * v * scale)


def catalog(path=ASSETS / "filter151" / "catalog.csv"):
    values = []
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        for i, row in enumerate(csv.DictReader(f), 2):
            try:
                for k in ("value", "loss", "ref_mhz", "srf_mhz"):
                    row[k] = float(row[k])
                item = Part(**row)
                item.equivalent()
                if any(x.model == item.model for x in values):
                    raise ValueError("Trùng mã")
                values.append(item)
            except Exception as exc:
                raise ValueError(f"CSV dòng {i} • {exc}") from exc
    if not values:
        raise ValueError("CSV không có linh kiện.")
    return values


def defaults(stages, series="LC"):
    return [
        Part(
            name[0],
            series,
            nearest(v, series),
            "Q",
            45 if name[0] == "L" else 300,
            900.0,
            8000.0 if name[0] == "L" else 10000.0,
        )
        for name, _, v, *_ in ideal.parts(stages)
    ]


def select(stages, items, limit_pct=10):
    result = []
    for base in defaults(stages):
        candidates = [p for p in items if p.kind == base.kind]
        match = min(candidates, key=lambda p: abs(p.value - base.value), default=None)
        result.append(
            match
            if match and abs(match.value / base.value - 1) * 100 <= limit_pct + 1e-9
            else base
        )
    return result


def validate(stages, items):
    nodes = list(ideal.parts(stages))
    if len(nodes) != len(items):
        raise ValueError("Thiếu hoặc thừa linh kiện.")
    for node, item in zip(nodes, items):
        if node[0][0] != item.kind:
            raise ValueError("Sai thứ tự L/C.")
        item.equivalent()
    return nodes


def _response(f, stages, items, z0, scale=None, *, xp, transmission_only=False):
    nodes = validate(stages, items)
    if scale is not None:
        scale = xp.asarray(scale, dtype=xp.float64)
    w = 2 * np.pi * 1e6 * xp.asarray(f, dtype=xp.float64)
    if not xp.isfinite(w).all() or xp.any(w <= 0) or not 1 <= z0 <= 1000:
        raise ValueError("Sai tần số hoặc Z₀.")
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    for i, (node, item) in enumerate(zip(nodes, items)):
        z = item.impedance(w, 1.0 if scale is None else scale[i] if scale.ndim == 1 else scale[:, i, None])
        if node[1] == "S":
            b, d = b + a * z, d + c * z
        else:
            a, c = a + b / z, c + d / z
    den = a + b / z0 + c * z0 + d
    if transmission_only:
        return 2 / den
    out = ((a + b / z0 - c * z0 - d) / den, 2 / den, (-a + b / z0 - c * z0 + d) / den)
    if not all(bool(xp.isfinite(x).all()) for x in out):
        raise ValueError("Kết quả ngoài miền số.")
    return out


response = accelerated("Bộ lọc LC thực tế")(_response)


@accelerated("Monte Carlo bộ lọc")
def monte_carlo(f, stages, items, z0, scales, *, xp):
    # Partition frequency only. Every percentile still uses all tolerance trials.
    n = len(f)
    if not n or not len(scales):
        raise ValueError("Cần ít nhất một tần số và một lượt Monte Carlo.")
    step = n if xp is np else tile_length(xp, n, len(scales)*320)
    result = xp.empty((2, n), dtype=xp.float64)
    scales = xp.asarray(scales, dtype=xp.float64)
    f = xp.asarray(f, dtype=xp.float64)
    for i in range(0, n, step):
        t = _response(f[i:i+step], stages, items, z0, scales, xp=xp, transmission_only=True)
        if not bool(xp.isfinite(t).all()):
            raise ValueError("Kết quả ngoài miền số.")
        curves = 20 * xp.log10(xp.maximum(abs(t), 1e-10))
        result[:, i:i+step] = xp.percentile(curves, [5, 95], axis=0)
    return result


def analyze(p, stages, items, tol=5.0, runs=0):
    if not 0 <= tol <= 50 or type(runs) != int or not 0 <= runs <= 300:
        raise ValueError("Kiểm tra dung sai và số lượt.")
    nodes = validate(stages, items)
    f = ideal.grid(**p)
    a, t, b = response(f, stages, items, p["z0"])
    a0, t0, _ = ideal.response(f, stages, p["z0"])
    rounded = [
        (
            mode,
            next(
                (x.value for x, node in zip(items, nodes) if node[0] == "L" + str(i)), 0
            ),
            next(
                (x.value for x, node in zip(items, nodes) if node[0] == "C" + str(i)), 0
            ),
        )
        for i, (mode, _, _) in enumerate(stages, 1)
    ]
    _, t1, _ = ideal.response(f, rounded, p["z0"])
    top = p["high"] if p["kind"] != "HP" else f[-1]
    warnings = []
    for part, node in zip(items, nodes):
        if part.srf_mhz <= top:
            warnings.append(node[0] + " vượt/chạm SRF trong miền làm việc")
        elif part.srf_mhz <= f[-1]:
            warnings.append(node[0] + " chạm SRF trong miền quét")
        if abs(part.value / node[2] - 1) > 0.10 + 1e-10:
            warnings.append(node[0] + " lệch trên 10%")
    mc = None
    if runs:
        rng = np.random.default_rng(151)
        scales = rng.uniform(1 - tol / 100, 1 + tol / 100, (runs, len(items)))
        mc = monte_carlo(f, stages, items, p["z0"], scales)
    return dict(f=f, a=a, t=t, b=b, a0=a0, t0=t0, t1=t1, warnings=warnings, mc=mc)


def save(path, p, stages, items, tol=5.0, runs=0):
    data = analyze(p, stages, items, tol, runs)
    f, a, t, b = (data[k] for k in ("f", "a", "t", "b"))
    ref = p["z0"]
    root = Path(path)
    root.mkdir(parents=True, exist_ok=False)
    rec = dict(
        format="uad-rf-151",
        parameters=p,
        stages=stages,
        components=[asdict(x) for x in items],
        tolerance=tol,
        runs=runs,
        warnings=data["warnings"],
    )
    (root / "filter_pro.json").write_text(
        json.dumps(rec, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf8"
    )
    net = [
        "* UAD 1.5.1 series ESR, Cp across RL, ESL in series with RC",
        "V1 src 0 AC 2",
        f"Rs src 1 {ref}",
    ]
    nodes = list(ideal.parts(stages))
    with (root / "BOM_pro.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(
            [
                "ref",
                "branch",
                "model",
                "original",
                "value",
                "unit",
                "change_pct",
                "source",
                "Q_series",
                "ESR_ohm",
                "ref_MHz",
                "SRF_MHz",
                "Cp_pF",
                "ESL_nH",
                "node1",
                "node2",
            ]
        )
        for (name, mode, orig, unit, x, y), part in zip(nodes, items):
            v, r, par, q = part.equivalent()
            ind = part.kind == "L"
            writer.writerow(
                [
                    name,
                    mode,
                    part.model,
                    orig,
                    part.value,
                    unit,
                    100 * (part.value / orig - 1),
                    part.loss_mode,
                    q,
                    r,
                    part.ref_mhz,
                    part.srf_mhz,
                    par * 1e12 if ind else "",
                    par * 1e9 if not ind else "",
                    x,
                    y,
                ]
            )
            net.append(f"R{name} {x} r{name} {r:.14e}")
            if ind:
                net.extend(
                    [f"{name} r{name} {y} {v:.14e}", f"Cp{name} {x} {y} {par:.14e}"]
                )
            else:
                net.extend(
                    [
                        f"{name} r{name} c{name} {v:.14e}",
                        f"Ls{name} c{name} {y} {par:.14e}",
                    ]
                )
    end = max(x[-1] for x in nodes)
    net.extend(
        [
            f"Rload {end} 0 {ref}",
            f".ac lin 1801 {f[0]*1e6:.14e} {f[-1]*1e6:.14e}",
            f".print ac vdb({end})",
            ".end",
        ]
    )
    (root / "filter_pro.cir").write_text("\n".join(net) + "\n", encoding="ascii")
    np.savetxt(
        root / "filter_pro.s2p",
        np.c_[f, a.real, a.imag, t.real, t.imag, t.real, t.imag, b.real, b.imag],
        header=f"# MHz S RI R {ref}",
        comments="",
    )
    cols = [
        f,
        ideal.db(data["t0"]),
        ideal.db(data["t1"]),
        ideal.db(t),
        ideal.db(a),
        ideal.db(b),
    ]
    header = "MHz,S21_original_dB,S21_selected_ideal_dB,S21_model_dB,S11_model_dB,S22_model_dB"
    if runs:
        cols.extend(data["mc"])
        header += ",S21_P05_dB,S21_P95_dB"
    np.savetxt(
        root / "comparison.csv",
        np.column_stack(cols),
        header=header,
        delimiter=",",
        comments="",
    )


def load(path):
    d = json.loads(Path(path).read_text(encoding="utf8"))
    if d["format"] != "uad-rf-151":
        raise ValueError("Chọn filter_pro.json")
    p = d["parameters"]
    stages = d["stages"]
    proto = ideal.design(**p)
    if len(proto) != len(stages) or any(
        m != k or (l > 0) != (x > 0) or (c > 0) != (y > 0)
        for (m, l, c), (k, x, y) in zip(proto, stages)
    ):
        raise ValueError("Sai cấu trúc mạch")
    args = (
        p,
        stages,
        [Part(**item) for item in d["components"]],
        d["tolerance"],
        d["runs"],
    )
    analyze(*args)
    return args
