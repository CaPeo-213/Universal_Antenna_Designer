"""Farfield source, CST FFS 3.0, regular full-sphere grids only."""

import csv
import math
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np


def frequencies(text, base):
    raw = text.strip().split(",") if text.strip() else [base.target]
    values = tuple(float(format(float(x), ".12g")) for x in raw)
    if not 1 <= len(values) <= 20 or len(set(values)) != len(values):
        raise ValueError("Enter 1–20 distinct frequencies in GHz.")
    if not all(base.low < f < base.high for f in values):
        raise ValueError("Each monitor must lie strictly between Fmin and Fmax.")
    return sorted(values)


class Plan:
    def __init__(self, base, text):
        self.__dict__.update(vars(base))
        self.monitors_GHz = frequencies(text, base)
        self._blocks = base.blocks()

    def blocks(self):
        result = list(self._blocks)
        for i, f in enumerate(self.monitors_GHz):
            v = format(f, ".12g")
            result.insert(
                4 + i,
                (
                    "Farfield " + v + " GHz",
                    f'''With Monitor
    .Reset
    .Name "farfield (f={v})"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "{v}"
    .Create
End With''',
                ),
            )
        return result


@dataclass(frozen=True)
class Result:
    GHz: float
    D_peak_dBi: float
    Gain_peak_dBi: float
    Realized_peak_dBi: float
    Radiation_pct: float
    Total_pct: float
    Theta_deg: float
    Phi_deg: float
    Prad_W: float
    Pacc_W: float
    Pstim_W: float
    Delta_theta_deg: float
    Delta_phi_deg: float


def calculate(powers, rows, nphi, ntheta):
    pr, pa, ps, hz = powers
    if not all(math.isfinite(v) and v > 0 for v in powers) or not pr <= pa <= ps:
        raise ValueError(
            "For a passive one-port require 0 < Prad ≤ Pacc ≤ Pstim and frequency > 0. Check normalization."
        )
    a = np.asarray(rows, dtype=float)
    if a.shape != (nphi * ntheta, 6) or not np.isfinite(a).all():
        raise ValueError("Invalid number of samples or non-finite field.")
    a = a[np.lexsort((a[:, 1], a[:, 0]))].reshape(nphi, ntheta, 6)
    phi = a[:, 0, 0]
    theta = a[0, :, 1]
    if (
        ntheta < 3
        or nphi < 4
        or not np.allclose(a[:, :, 1], theta, rtol=0, atol=1e-5)
        or not np.allclose(a[:, :, 0], phi[:, None], rtol=0, atol=1e-5)
        or not np.allclose(theta, np.linspace(0, 180, ntheta), atol=0.0001, rtol=0)
    ):
        raise ValueError(
            "Need full regular theta 0–180 degrees and a rectangular grid."
        )
    if np.isclose(phi[-1] - phi[0], 360, rtol=0, atol=0.0001):
        phi = phi[:-1]
        a = a[:-1]
    dp = 360 / len(phi)
    if len(phi) < 4 or not np.allclose(
        phi, phi[0] + np.arange(len(phi)) * dp, atol=0.0001, rtol=0
    ):
        raise ValueError("Need uniform 360 degree phi coverage.")
    scale = np.max(np.abs(a[:, :, 2:]))
    if not scale:
        raise ValueError("All farfield samples are zero.")
    u = np.sum((a[:, :, 2:] / scale) ** 2, axis=2)
    # Solid angles of theta bins bounded by sample midpoints.
    edges = np.r_[0, (theta[1:] + theta[:-1]) / 2, 180]
    weights = -np.diff(np.cos(np.deg2rad(edges)))
    mean = float(u.mean(axis=0) @ weights) / 2
    i, j = np.unravel_index(u.argmax(), u.shape)
    d = 10 * math.log10(float(u[i, j]) / mean)
    rad, tot = pr / pa, pr / ps
    return Result(
        hz / 1e9,
        d,
        d + 10 * math.log10(rad),
        d + 10 * math.log10(tot),
        rad * 100,
        tot * 100,
        float(theta[j]),
        float(phi[i]),
        pr,
        pa,
        ps,
        180 / (ntheta - 1),
        dp,
    )


def read_ffs(path, capture=None):
    blocks = []
    with Path(path).open(encoding="utf-8-sig", errors="replace") as f:
        for line in f:
            line = line.strip()
            if line.startswith("//"):
                blocks.append(("".join(line.lower().split()), []))
            elif line and blocks:
                blocks[-1][1].append(line)

    def find(*terms):
        return [lines for label, lines in blocks if all(t in label for t in terms)]

    def numbers(lines):
        return [
            float(v.replace("D", "E").replace("d", "e"))
            for line in lines
            for v in line.split()
        ]

    versions = find("version")
    if not versions or numbers(versions[0]) != [3.0]:
        raise ValueError("Expected an ASCII CST farfield source .ffs version 3.0.")
    pw = find("radiated", "accepted", "stimulated", "frequency")
    sizes = find("#phi", "#theta")
    fields = find("phi,theta", "e_theta", "e_phi")
    if len(pw) != 1 or not sizes or len(fields) != len(sizes):
        raise ValueError(
            "Missing power, size or complex field headers. Export full sphere FFS."
        )
    power = numbers(pw[0])
    if len(power) != 4 * len(fields):
        raise ValueError("Power and field block counts differ.")
    n = find("frequencies")
    if n and numbers(n[0]) != [len(fields)]:
        raise ValueError("Frequency count mismatch.")
    results = []
    for k, (size, lines) in enumerate(zip(sizes, fields)):
        np_, nt = map(int, " ".join(size).split())
        rows = [numbers([line]) for line in lines]
        results.append(calculate(power[k * 4 : k * 4 + 4], rows, np_, nt))
        if capture is not None:
            capture(results[-1],np.asarray(rows,float))
    return sorted(results, key=lambda r: r.GHz)


def export(path, results):
    if not results:
        raise ValueError("No data to export")
    with Path(path).open("x", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(results[0])))
        writer.writeheader()
        writer.writerows(map(asdict, results))
