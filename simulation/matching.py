"""Ideal lossless one-port matching. Branch order is source to load."""

import json
from pathlib import Path
import numpy as np
from simulation.backend import accelerated


def synthesize(z, ref, f, kind="L", q=2.0):
    """Work in ohms and siemens. Use a virtual resistance for Pi or T."""
    z = complex(z)
    if (
        not np.isfinite([z.real, z.imag, ref, f, q]).all()
        or min(z.real, ref, f, q) <= 0
    ):
        raise ValueError("R tải, Z₀, tần số và Q phải dương, hữu hạn.")
    w = 2 * np.pi * f
    y = 1 / z
    out = []

    def add(branches):
        net = []
        for mode, t in branches:
            if abs(t) < 1e-13:
                continue
            # GHz × nH -> ohm, GHz × pF × 0.001 -> siemens
            if mode == "S":
                component, value = ("L", t / w) if t > 0 else ("C", -1000 / (w * t))
            else:
                component, value = ("C", 1000 * t / w) if t > 0 else ("L", -1 / (w * t))
            net.append((mode, component, float(value)))
        if net not in out:
            out.append(net)

    for s in (1, -1):
        if kind == "L":
            if z.real <= ref:
                x = s * np.sqrt(z.real * (ref - z.real))
                add([("P", x / (ref * z.real)), ("S", x - z.imag)])
            if y.real <= 1 / ref:
                b = s * np.sqrt(y.real * (1 / ref - y.real))
                add([("S", b * ref / y.real), ("P", b - y.imag)])
        elif kind == "π":
            rv = min(ref, 1 / y.real) / (1 + q * q)
            a = s * np.sqrt((1 / rv - 1 / ref) / ref)
            b = s * np.sqrt(y.real * (1 / rv - y.real))
            add([("P", a), ("S", rv * (a * ref + b / y.real)), ("P", b - y.imag)])
        elif kind == "T":
            rv = max(ref, z.real) * (1 + q * q)
            a = s * np.sqrt(ref * (rv - ref))
            b = s * np.sqrt(z.real * (rv - z.real))
            add([("S", a), ("P", (a / ref + b / z.real) / rv), ("S", b - z.imag)])
        else:
            raise ValueError("Sai kiểu mạng")
    return out


@accelerated("Phối hợp trở kháng")
def transform(freq, z, net, *, xp):
    f = xp.asarray(freq, float)
    if xp.any(f <= 0) or not xp.all(xp.isfinite(f)):
        raise ValueError("Sai tần số")
    v = xp.broadcast_to(xp.asarray(z, complex), f.shape).copy()
    if not xp.isfinite(v).all() or xp.any(v.real <= 0):
        raise ValueError("Tải phải có R > 0")
    for mode, k, n in reversed(net):
        if (
            mode not in ("S", "P")
            or k not in ("L", "C")
            or not np.isfinite(n)
            or n <= 0
        ):
            raise ValueError("L và C phải là số dương hữu hạn.")
        branch = 2j * np.pi * f * n if k == "L" else 1000 / (2j * np.pi * f * n)
        v = v + branch if mode == "S" else 1 / (1 / v + 1 / branch)
    if not xp.isfinite(v).all():
        raise ValueError("Kết quả ngoài miền số.")
    return v


def gamma(z, ref):
    return (z - ref) / (z + ref)


def db(g):
    return 20 * np.log10(np.maximum(abs(g), 1e-8))


def read_load(path):
    """Touchstone 1 one-port or GHz,R,X CSV. Preserve complex data."""
    p = Path(path)
    if p.suffix.lower() == ".s1p":
        rows = []
        scale, fmt, ref = 1.0, "MA", 50.0
        header = False
        for line in p.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            line = line.partition("!")[0].upper().strip()
            if not line:
                continue
            if line.startswith("#"):
                if header or rows:
                    raise ValueError("Chỉ hỗ trợ một khối S1P")
                header = True
                opt = line[1:].split()
                if "R" in opt and opt.index("R") != len(opt) - 2:
                    raise ValueError("Sai trở kháng tham chiếu S1P")
                labels = opt[:-2] if "R" in opt else opt
                groups = [{"HZ", "KHZ", "MHZ", "GHZ"}, {"S"}, {"MA", "DB", "RI"}]
                if len(labels) != sum(bool(set(labels) & group) for group in groups):
                    raise ValueError("Cần Touchstone 1 S1P với RI, MA hoặc DB")
                for unit, fac in [
                    ("HZ", 1e-9),
                    ("KHZ", 1e-6),
                    ("MHZ", 1e-3),
                    ("GHZ", 1.0),
                ]:
                    if unit in opt:
                        scale = fac
                if set(opt) & {"Z", "Y", "G", "H"}:
                    raise ValueError("Cần dữ liệu S11")
                for form in ["MA", "DB", "RI"]:
                    if form in opt:
                        fmt = form
                if "R" in opt:
                    ref = float(opt[opt.index("R") + 1])
                continue
            f, a, b = map(float, line.split())
            if fmt == "MA" and a < 0:
                raise ValueError("Sai biên độ S11")
            g = (
                complex(a, b)
                if fmt == "RI"
                else (a if fmt == "MA" else 10 ** (a / 20)) * np.exp(1j * np.deg2rad(b))
            )
            if abs(g) >= 1 or not 0 < ref < np.inf:
                raise ValueError("Cần tải thụ động với |S11| < 1.")
            z = ref * (1 + g) / (1 - g)
            rows.append([f * scale, z.real, z.imag])
        data = np.asarray(rows)
    else:
        data = np.loadtxt(p, delimiter=",", skiprows=1, ndmin=2, encoding="utf-8-sig")
    return validate(data)


def validate(data):
    d = np.asarray(data, float)
    if (
        d.ndim != 2
        or d.shape[1] != 3
        or not 2 <= len(d) <= 200001
        or not np.isfinite(d).all()
        or np.any(d[:, :2] <= 0)
        or np.any(np.diff(d[:, 0]) <= 0)
    ):
        raise ValueError("Cần 2–200001 dòng GHz,R,X tăng theo tần số với R > 0.")
    return d


def sweep(data, f0):
    d = validate(data)
    if not d[0, 0] <= f0 <= d[-1, 0]:
        raise ValueError("f₀ nằm ngoài dải dữ liệu")
    f = np.unique(np.append(d[:, 0], f0))
    z = np.interp(f, d[:, 0], d[:, 1] + 1j * d[:, 2])
    return f, z, int(np.searchsorted(f, f0))


def band(f, levels, i):
    if levels[i] > -10:
        return None

    def end(step):
        j = i
        while 0 <= j + step < len(f):
            k = j + step
            if levels[k] > -10:
                return f[j] + (f[k] - f[j]) * (-10 - levels[j]) / (
                    levels[k] - levels[j]
                )
            j = k
        return f[j]

    return end(-1), end(1)


def export(root, data, settings, net):
    f, z, i = sweep(data, settings["f0"])
    v = transform(f, z, net)
    ref = settings["ref"]
    g = gamma(v, ref)
    p = Path(root)
    p.mkdir(parents=True, exist_ok=False)
    (p / "matching.json").write_text(
        json.dumps(
            dict(
                format="uad-match-1", settings=settings, network=net, data=data.tolist()
            ),
            indent=2,
            allow_nan=False,
        ),
        encoding="utf8",
    )
    np.savetxt(
        p / "response.csv",
        np.c_[f, z.real, z.imag, v.real, v.imag, db(gamma(z, ref)), db(g)],
        delimiter=",",
        header="GHz,R_load,X_load,R_in,X_in,S11_load_dB,S11_in_dB",
        comments="",
    )
    np.savetxt(
        p / "matched.s1p",
        np.c_[f, g.real, g.imag],
        header=f"# GHz S RI R {ref}",
        comments="",
    )
    bom = ["order,connection,part,value,unit"]
    for n, (mode, k, value) in enumerate(net, 1):
        bom.append(
            f"{n},{'series' if mode=='S' else 'shunt'},{k},{value:.12g},{'nH' if k=='L' else 'pF'}"
        )
    (p / "components.csv").write_text("\n".join(bom) + "\n", encoding="utf8")
