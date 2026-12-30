"""Array factors in a right handed Cartesian frame, length in mm, angles in degrees."""

from dataclasses import dataclass
import math
import numpy as np
from simulation.backend import accelerated, tile_length

LAYOUTS = ("Linear", "Rectangular", "Circular", "Conformal")
TAPERS = ("Uniform", "Taylor", "Chebyshev")
DEFAULTS = dict(
    layout="Linear",
    nx=8,
    ny=2,
    unit="λ",
    dx=0.5,
    dy=0.5,
    radius=2.0,
    frequency=3.8,
    theta=0.0,
    phi=0.0,
    cut=0.0,
    taper="Uniform",
    attenuation=30.0,
    ohms=50.0,
)


def options(values):
    if not isinstance(values, dict) or set(values) - set(DEFAULTS):
        raise ValueError("Cấu hình mảng không hợp lệ.")
    p = dict(DEFAULTS, **values)
    for k, choices in (("layout", LAYOUTS), ("unit", ("λ", "mm")), ("taper", TAPERS)):
        if p[k] not in choices:
            raise ValueError(k)
    for k in ("nx", "ny"):
        if type(p[k]) != int or not 1 <= p[k] <= 128:
            raise ValueError(k)
    for k, lo, hi in [
        ("dx", 0.001, 1e4),
        ("dy", 0.001, 1e4),
        ("radius", 0.001, 1e4),
        ("frequency", 0.1, 60),
        ("theta", -90, 90),
        ("phi", -360, 360),
        ("cut", -360, 360),
        ("attenuation", 15, 100),
        ("ohms", 1, 1000),
    ]:
        if type(p[k]) not in (int, float) or not lo <= p[k] <= hi:
            raise ValueError(k)
    return p


def window(n, p):
    if n <= 2 or p["taper"] == "Uniform":
        return np.ones(n)
    import warnings
    from scipy.signal.windows import taylor, chebwin

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="This window is not suitable.*")
        w = (
            taylor(n, nbar=min(n, 4), sll=p["attenuation"])
            if p["taper"] == "Taylor"
            else chebwin(n, p["attenuation"])
        )
    return w / max(w)


def direction(theta, phi):
    t, p = np.broadcast_arrays(np.deg2rad(theta), np.deg2rad(phi))
    return np.stack([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)], axis=-1)


@dataclass
class Array:
    settings: dict
    xyz: np.ndarray
    frames: np.ndarray
    weights: np.ndarray
    wavelength: float

    @accelerated("Hệ số mảng anten")
    def db(self, directions, channel=0, *, xp):
        w = xp.asarray(self.weights[:, channel, :])
        v = w[:, 0] * xp.exp(1j * xp.deg2rad(w[:, 1]))
        shape = directions.shape[:-1]
        dirs = xp.asarray(directions.reshape(-1, 3))
        # Chunk to keep memory bounded. Avoid heavyweight BLAS for three columns.
        coord = xp.asarray(self.xyz) * (2 * np.pi / self.wavelength)
        size = 512 if xp is np else tile_length(xp, len(dirs), len(coord) * 64)
        levels = xp.empty(len(dirs), dtype=xp.float64)
        for i in range(0, len(dirs), size):
            ph = xp.einsum("ij,kj->ik", dirs[i : i + size], coord)
            levels[i:i+size] = abs(xp.einsum("ij,j->i", xp.exp(1j * ph), v))
        af = levels.reshape(shape) / w[:, 0].sum()
        return 20 * xp.log10(xp.maximum(af, 1e-8))


def build(raw, channels=1, weights=None):
    p = options(raw)
    n = p["nx"]
    m = p["ny"] if p["layout"] in ("Rectangular", "Conformal") else 1
    if n * m > 256 or channels not in (1, 2):
        raise ValueError("Giới hạn 256 vị trí, tối đa hai cổng mỗi vị trí.")
    wave = 299.792458 / p["frequency"]
    scale = wave if p["unit"] == "λ" else 1.0
    dx, dy, r = [scale * p[k] for k in ("dx", "dy", "radius")]
    if p["layout"] == "Circular" and n < 3:
        raise ValueError("Mảng tròn cần ít nhất 3 phần tử.")
    if p["layout"] == "Conformal" and (n - 1) * dx >= 2 * np.pi * r:
        raise ValueError("Cung phải nhỏ hơn 360°. Tăng bán kính.")
    xyz = []
    frames = []
    for row in range(m):
        for col in range(n):
            x = (col - (n - 1) / 2) * dx
            y = (row - (m - 1) / 2) * dy
            z = a = 0.0
            if p["layout"] == "Circular":
                t = 2 * np.pi * col / n
                x, y = r * math.cos(t), r * math.sin(t)
            if p["layout"] == "Conformal":
                a = x / r
                x, z = r * math.sin(a), r * (math.cos(a) - 1)
            c, s = math.cos(a), math.sin(a)
            frames.append([[c, 0, s], [0, 1, 0], [-s, 0, c]])
            xyz.append((x, y, z))
    xyz = np.array(xyz)
    if weights is None:
        amp = np.outer(window(m, p), window(n, p)).ravel()
        phase = -360 / wave * (xyz @ direction(p["theta"], p["phi"]))
        weights = np.repeat(
            np.column_stack([amp, (phase + 180) % 360 - 180])[:, None, :],
            channels,
            axis=1,
        )
    w = np.asarray(weights, dtype=float)
    if (
        w.shape != (n * m, channels, 2)
        or not np.isfinite(w).all()
        or np.any(w[:, :, 0] < 0)
        or np.max(w[:, :, 0]) > 1e6
        or np.any(w[:, :, 0].sum(axis=0) <= 0)
        or np.max(abs(w[:, :, 1])) > 1e6
    ):
        raise ValueError(
            "Kiểm tra biên độ và pha. Mỗi kênh cần ít nhất một cổng có biên độ dương."
        )
    return Array(p, xyz, np.array(frames), w, wave)


def metrics(angles, levels, target):
    """Dominant peak in the cut, first half-power crossings and outer local maxima."""
    a = np.asarray(angles)
    y = np.asarray(levels) - np.max(levels)
    peaks = np.flatnonzero(y >= -1e-7)
    peak = int(peaks[np.argmin(abs(a[peaks] - target))])
    if np.ptp(y) < 1e-6:
        return None, None, None
    edges = []
    outer = []
    for sign in (-1, 1):
        idx = np.arange(peak, -1 if sign < 0 else len(a), sign)
        v = y[idx]
        low = np.flatnonzero(v <= -10 * math.log10(2))
        if len(low):
            j = low[0]
            edges.append(
                np.interp(-10 * math.log10(2), v[[j, j - 1]], a[idx[[j, j - 1]]])
            )
        rise = np.flatnonzero(np.diff(v) > 1e-9)
        if len(rise):
            outer.append(float(max(v[rise[0] :])))
    return (
        float(a[peak]),
        float(edges[1] - edges[0]) if len(edges) == 2 else None,
        max(outer) if outer else None,
    )


def analyze(arr, channel=0):
    p = arr.settings
    x = np.linspace(-90, 90, 1801)
    y = arr.db(direction(x, p["cut"]), channel)
    proj = math.cos(math.radians(p["cut"] - p["phi"]))
    stats = metrics(x, y, p["theta"] * proj)
    az, el = np.meshgrid(np.arange(0, 361, 4), np.arange(0, 181, 2))
    u = direction(el, az)
    z = arr.db(u, channel)
    return x, y - y.max(), stats, u, z - z.max()
