"""UAD local FFS axes. Power relative to sampled peak, no dB flooring in analysis."""

import csv
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from farfield.engine import calculate


@dataclass
class Pattern:
    summary: object
    phi0: float
    power: np.ndarray

    @property
    def GHz(self):
        return self.summary.GHz

    def meridian(self, phi):
        n = len(self.power)
        k = ((phi - self.phi0) % 360) * n / 360
        i = int(k)
        return self.power[i % n] * (1 - (k - i)) + self.power[(i + 1) % n] * (k - i)

    def cut(self, phi):
        # clockwise from +Z toward phi, return via the opposite meridian
        return np.r_[self.meridian(phi), self.meridian(phi + 180)[-2:0:-1]]

    def mesh(self):
        n, m = self.power.shape
        phi = np.deg2rad(self.phi0 + np.arange(n + 1) * 360 / n)[:, None]
        theta = np.linspace(0, np.pi, m)[None, :]
        u = np.vstack((self.power, self.power[:1]))
        return (
            np.cos(phi) * np.sin(theta),
            np.sin(phi) * np.sin(theta),
            np.broadcast_to(np.cos(theta), u.shape),
            u,
        )


def pattern(powers, rows, nphi, ntheta):
    summary = calculate(powers, rows, nphi, ntheta)
    a = np.asarray(rows, float)
    a = a[np.lexsort((a[:, 1], a[:, 0]))].reshape(nphi, ntheta, 6)
    if np.isclose(a[-1, 0, 0] - a[0, 0, 0], 360, rtol=0, atol=0.0001):
        a = a[:-1]
    e = a[:, :, 2:]
    u = np.sum((e / np.max(np.abs(e))) ** 2, axis=2)
    return Pattern(summary, float(a[0, 0, 0]), u / u.max())


def db(u):
    with np.errstate(divide="ignore"):
        return 10 * np.log10(u)


def beam(u):
    """Peak angle and left/right half-power offsets in degrees, on a periodic cut."""
    u = np.asarray(u, dtype=float)
    if u.ndim != 1 or len(u) < 4 or not np.isfinite(u).all() or np.min(u) < 0:
        raise ValueError("Invalid angular samples")
    peak = int(np.argmax(u))
    if u[peak] <= 0:
        return None, None, None
    step = 360 / len(u)
    half = u[peak] / 2
    if np.min(u) >= half:
        return step * peak, None, None

    def side(direction):
        prev = u[peak]
        for k in range(1, len(u) + 1):
            v = u[(peak + direction * k) % len(u)]
            if v <= half:
                return (k - 1 + (prev - half) / (prev - v)) * step
            prev = v

    return peak * step, side(-1), side(1)


def export(path, p, phi):
    cuts = [p.cut(phi), p.cut(phi + 90)]
    with Path(path).open("x", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "GHz",
                "phi_plane_deg",
                "angle_deg",
                "relative_dB",
                "D_dBi",
                "gain_dBi",
                "realized_gain_dBi",
            ]
        )
        r = p.summary
        for j, u in enumerate(cuts):
            for k, d in enumerate(db(u)):
                writer.writerow(
                    [
                        p.GHz,
                        (phi + j * 90) % 360,
                        k * 360 / len(u),
                        d,
                        d + r.D_peak_dBi,
                        d + r.Gain_peak_dBi,
                        d + r.Realized_peak_dBi,
                    ]
                )


# Adapted from the validated UAD 0.3.6 reader to retain E-field power grids.
def read_ffs(path):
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
        results.append(pattern(power[k * 4 : k * 4 + 4], rows, np_, nt))
    return sorted(results, key=lambda r: r.GHz)
