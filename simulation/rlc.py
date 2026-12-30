"""Explicit ladder branches, including the two component equivalents in Filter Pro."""

import csv, json, re
from contextlib import nullcontext
from pathlib import Path
from dataclasses import dataclass, asdict
import numpy as np
from simulation.backend import accelerated
from simulation import filters as rf
from simulation.filter_pro import validate

TYPES = ("RL_CP", "RC_LS", "R", "L", "C")


@dataclass(frozen=True)
class Branch:
    name: str
    mode: str
    kind: str
    r: float = 0.0
    l: float = 0.0
    c: float = 0.0

    def values(self):
        if (
            self.kind not in TYPES
            or self.mode not in ("S", "P")
            or not re.fullmatch("[A-Za-z][A-Za-z0-9_]{0,15}", self.name)
        ):
            raise ValueError("Kiểm tra mã nhánh, cách mắc và loại.")
        keys = "RLC" if self.kind in TYPES[:2] else self.kind
        for k, val in zip("RLC", [self.r, self.l, self.c]):
            if not (0 < val < 1e14 if k in keys else val == 0):
                raise ValueError(
                    f"{self.name} • kiểm tra {k}, dùng số dương cho phần tử đang mắc."
                )
        return self.r, self.l * 1e-9, self.c * 1e-12

    def impedance(self, w):
        r, l, c = self.values()
        if self.kind == "R":
            return r
        if self.kind == "L":
            return w * l
        if self.kind == "C":
            return 1 / (w * c)
        if self.kind == "RL_CP":
            return 1 / (1 / (r + w * l) + w * c)
        return r + 1 / (w * c) + w * l


def convert(stages, parts):
    result = []
    for (name, mode, *_), part in zip(validate(stages, parts), parts):
        val, r, par, _ = part.equivalent()
        if part.kind == "L":
            result.append(Branch(name, mode, "RL_CP", r, val * 1e9, par * 1e12))
        else:
            result.append(Branch(name, mode, "RC_LS", r, par * 1e9, val * 1e12))
    return result


def connections(branches):
    if not 1 <= len(branches) <= 36 or len({b.name.upper() for b in branches}) != len(
        branches
    ):
        raise ValueError("Cần 1–36 nhánh có mã riêng.")
    n = 1
    for i, b in enumerate(branches, 1):
        b.values()
        end = n + 1 if b.mode == "S" else 0
        yield i, b, n, end
        if end:
            n = end


def components(branches):
    for i, b, x, y in connections(branches):
        r, l, c = b.values()
        if b.kind in TYPES[:2]:
            yield f"R{i}", x, f"a{i}", r
            if b.kind == "RL_CP":
                yield f"L{i}", f"a{i}", y, l
                yield f"C{i}", x, y, c
            else:
                yield f"C{i}", f"a{i}", f"b{i}", c
                yield f"L{i}", f"b{i}", y, l
        else:
            yield b.kind + str(i), x, y, dict(R=r, L=l, C=c)[b.kind]


@accelerated("Mạch RLC")
def response(p, branches, *, xp):
    f = xp.asarray(rf.grid(**p), dtype=xp.float64)
    ref = p["z0"]
    if not 1 <= ref <= 1000 or not xp.isfinite(f).all() or xp.any(f <= 0):
        raise ValueError("Kiểm tra tần số và Z₀")
    w = 2j * np.pi * 1e6 * f
    a = xp.ones_like(w)
    b = xp.zeros_like(w)
    c = b.copy()
    d = a.copy()
    with np.errstate(over="raise", invalid="raise", divide="raise") if xp is np else nullcontext():
        for _, item, _, _ in connections(branches):
            z = item.impedance(w)
            if item.mode == "S":
                b, d = b + a * z, d + c * z
            else:
                a, c = a + b / z, c + d / z
        den = a + b / ref + c * ref + d
        out = (
            f,
            (a + b / ref - c * ref - d) / den,
            2 / den,
            (-a + b / ref - c * ref + d) / den,
        )
        if not all(bool(xp.isfinite(x).all()) for x in out):
            raise ValueError("Kết quả RLC ngoài miền tính toán.")
        return out


def save(root, p, branches):
    f, s, t, b = response(p, branches)
    ref = p["z0"]
    root = Path(root)
    root.mkdir(parents=True, exist_ok=False)
    (root / "rlc.json").write_text(
        json.dumps(
            dict(
                format="uad-rlc-1", parameters=p, branches=[asdict(b) for b in branches]
            ),
            indent=2,
            allow_nan=False,
        ),
        encoding="utf8",
    )
    with (root / "branches.csv").open("w", encoding="utf-8-sig", newline="") as out:
        w = csv.writer(out)
        w.writerow(
            ["branch", "ref", "mode", "type", "R_ohm", "L_nH", "C_pF", "from", "to"]
        )
        for i, item, x, y in connections(branches):
            w.writerow(
                [i, item.name, item.mode, item.kind, item.r, item.l, item.c, x, y]
            )
    end = 1 + sum(b.mode == "S" for b in branches)
    text = [
        "* UAD equivalent ladder, AC 2V, both ports terminated",
        "V1 src 0 AC 2",
        f"Rs src 1 {ref}",
    ]
    text.extend(f"{key} {x} {y} {v:.15e}" for key, x, y, v in components(branches))
    text.extend(
        [
            f"Rload {end} 0 {ref}",
            f".ac lin 1801 {min(f)*1e6:.12e} {max(f)*1e6:.12e}",
            f".print ac vdb({end})",
            ".end",
        ]
    )
    (root / "rlc.cir").write_text("\n".join(text) + "\n", encoding="ascii")
    np.savetxt(
        root / "rlc.s2p",
        np.c_[f, s.real, s.imag, t.real, t.imag, t.real, t.imag, b.real, b.imag],
        header=f"# MHz S RI R {ref}",
        comments="",
    )
    np.savetxt(
        root / "response.csv",
        np.c_[f, rf.db(s), rf.db(t), rf.db(b)],
        delimiter=",",
        header="MHz,S11_dB,S21_dB,S22_dB",
        comments="",
    )


def load(path):
    d = json.loads(Path(path).read_text(encoding="utf8"))
    if d["format"] != "uad-rlc-1":
        raise ValueError("Chọn rlc.json")
    p = d["parameters"]
    rf.design(**p)
    items = [Branch(**b) for b in d["branches"]]
    response(p, items)
    return p, items
