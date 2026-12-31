"""Quasi-static microstrip synthesis, planar artwork and lossless line estimates.
Coordinates are in mm, frequencies in MHz. Each trace is an axis-aligned rectangle.
"""

from dataclasses import dataclass, asdict
from math import log, cosh, tanh, sqrt, exp, pi, e, atan, asin, isfinite
import numpy as np
from simulation.backend import accelerated
from shapely import box, Point, union_all
from simulation import filters as rf

MATERIALS = {
    "FR4": (4.3, 0.02, 1.6),
    "Rogers RO4003C": (3.55, 0.0027, 0.508),
    "Rogers RO4350B": (3.66, 0.0037, 0.508),
}
NAMES = (
    "Hairpin",
    "Interdigital",
    "Parallel Coupled",
    "Stepped Impedance LP",
    "Open Stub LP",
    "Open Stub Notch",
    "Short Stub",
)
BP = NAMES[:3]
LP = NAMES[3:5]


@dataclass(frozen=True)
class Spec:
    kind: str = "Hairpin"
    material: str = "Rogers RO4003C"
    er: float = 3.55
    loss: float = 0.0027
    h: float = 0.508
    t: float = 0.035
    gap: float = 0.25
    fold: float = 1.5
    via: float = 0.3
    margin: float = 3.0
    feed: float = 5.0
    high_z: float = 100.0
    low_z: float = 22.0
    line_z: float = 50.0
    scale: float = 1.0
    minimum: float = 0.12
    feed_gap: float = 0.0


def line(width, er, h, t):
    """Hammerstad-Jensen including finite thickness."""
    if not (width > 0 and h > 0 and er >= 1 and t >= 0):
        raise ValueError("Sai thông số đường truyền")
    u = width / h
    tau = t / h
    delta = tau / pi * log(1 + 4 * e * tanh(sqrt(6.517 * u)) ** 2 / tau) if tau else 0
    ur = u + 0.5 * delta * (1 + 1 / cosh(sqrt(er - 1)))

    def air(x):
        f = 6 + (2 * pi - 6) * exp(-((30.666 / x) ** 0.7528))
        return 376.730313668 / (2 * pi) * log(f / x + sqrt(1 + (2 / x) ** 2))

    a = (
        1
        + log((ur**4 + (ur / 52) ** 2) / (ur**4 + 0.432)) / 49
        + log(1 + (ur / 18.1) ** 3) / 18.7
    )
    b = 0.564 * ((er - 0.9) / (er + 3)) ** 0.053
    eff = (er + 1) / 2 + (er - 1) / 2 * (1 + 10 / ur) ** (-a * b)
    return air(ur) / sqrt(eff), eff * (air(u + delta) / air(ur)) ** 2


def synth(z, f, s):
    lo, hi = 0.01 * s.h, 100 * s.h
    calc = lambda w: line(w, s.er, s.h, s.t)
    if not calc(hi)[0] <= z <= calc(lo)[0]:
        raise ValueError(
            f"Không tìm được W cho {z:g} Ω trong miền W/h từ 0,01 đến 100."
        )
    for _ in range(64):
        w = (lo + hi) / 2
        if calc(w)[0] > z:
            lo = w
        else:
            hi = w
    eff = calc(w)[1]
    wave = 299792.458 / (f * sqrt(eff))
    u = w / s.h
    fringe = 0.412 * s.h * (eff + 0.3) * (u + 0.264) / ((eff - 0.258) * (u + 0.8))
    return w, eff, wave, fringe


def edges(p):
    if p["kind"] == "BP":
        return p["low"], p["high"], sqrt(p["low"] * p["high"])
    f = p["high"] if p["kind"] == "LP" else p["low"]
    return f * 0.8, f * 1.2, f


def build(p, s=Spec(), lc=None):
    nominal = rf.design(**p)
    if s.kind not in NAMES or s.material not in (*MATERIALS, "Custom"):
        raise ValueError("Kiểm tra kiểu mạch và vật liệu")
    for key, x in asdict(s).items():
        if key in ("kind", "material"):
            continue
        if (
            type(x) not in (int, float)
            or not isfinite(x)
            or x < 0
            or x > 1000
            or (key not in ("loss", "feed_gap") and not x)
        ):
            raise ValueError("Sai tham số " + key)
    if not (
        1.01 <= s.er <= 25
        and s.loss <= 0.2
        and 0.02 <= s.h <= 10
        and 0.001 <= s.t < s.h
        and 0.2 <= s.scale <= 3
        and s.via >= 0.01
        and min(s.gap, s.fold, s.margin, s.feed) >= 0.001
    ):
        raise ValueError("Kiểm tra εr, tanδ, h, đồng, kích thước và hệ số chiều dài.")
    if s.kind in BP and p["kind"] != "BP":
        raise ValueError("Chọn thông dải ở RF Filters.")
    if s.kind in LP and p["kind"] != "LP":
        raise ValueError("Chuyển L nối tiếp và C xuống mass cần nguồn thông thấp.")
    lo, hi, f0 = edges(p)
    if not 1 <= f0 <= 100000:
        raise ValueError("f₀ cần trong 1–100000 MHz.")
    z = p["z0"]
    n = p["n"]
    w0, ef0, wave0, _ = synth(z, f0, s)
    w, ef, wave, fringe = synth(s.line_z, f0, s)
    if s.kind in ("Short Stub", "Interdigital") and s.via >= w:
        raise ValueError(
            f"Via phải nhỏ hơn đường {w:.4g} mm. Giảm via hoặc giảm Z đường."
        )
    rects = []
    vias = []
    rows = []
    lines = []
    notes = []

    def trace(name, x1, x2, y1, y2):
        if min(x2 - x1, y2 - y1) < 1e-5:
            raise ValueError(
                f"{name} quá ngắn hoặc hẹp. Kiểm tra tần số và kích thước."
            )
        rects.append((name, x1, x2, y1, y2))

    def row(name, zl, width, length, wl):
        rows.append((name, zl, width, length, length * 360 / wl))

    def link(label, x, y, size, zl, width, wl):
        trace(label, x, x + size, y - width / 2, y + width / 2)
        row(label, zl, width, size, wl)
        lines.append(("line", zl, 2 * pi * size / wl))
        return x + size

    kind = s.kind
    gap = s.gap
    outer = s.feed_gap or gap
    yi = yo = 0.0
    x = 0.0
    coupling = []
    if kind in BP:
        g = rf.prototype(n, p["family"], p["ripple"])
        fbw = (hi - lo) / f0
        coupling = [("Qe in", g[0] / fbw), ("Qe out", g[-1] / fbw)] + [
            (f"k{i+1},{i+2}", fbw / sqrt(g[i] * g[i + 1])) for i in range(n - 1)
        ]
        notes.append(
            "Khe theo cấu hình PCB. Qe và k là mục tiêu băng hẹp. Cần hiệu chỉnh bằng mô phỏng EM."
        )
        half = wave / 2 * s.scale - 2 * fringe
        if kind == "Hairpin":
            span = w + s.fold
            arm = (half - span) / 2
            if arm < max(w * 1.2, w0):
                raise ValueError(
                    "Nhánh U quá ngắn. Giảm khe trong hoặc tăng chiều dài."
                )
            for i in range(n):
                name = f"U{i+1}"
                y = 0 if i % 2 == 0 else arm
                a = x + w / 2
                trace(name + "_base", x, x + span + w, y - w / 2, y + w / 2)
                y1, y2 = (w / 2, arm) if i % 2 == 0 else (0, arm - w / 2)
                for j in range(2):
                    start = x + j * span
                    trace(name + "_" + str(j), start, start + w, y1, y2)
                row(name, s.line_z, w, half, wave)
                x += span + w + gap
            x -= gap
            yi = arm * 0.72
            yo = yi if n % 2 else arm - yi
            notes.append(f"U • dài mỗi tay theo tim {arm:.4g} mm, đáy {span:.4g} mm.")
        elif kind == "Interdigital":
            length = wave / 4 * s.scale - fringe
            if length < w or length < w0:
                raise ValueError("Thanh quá ngắn so với W.")
            for i in range(n):
                name = f"Finger{i+1}"
                trace(name, x, x + w, 0, length + w / 2)
                vias.append((x + w / 2, w / 2 if i % 2 == 0 else length))
                row(name, s.line_z, w, length, wave)
                x += w + gap
            x -= gap
            yi = 0.72 * length
            yo = yi if n % 2 else length + w / 2 - yi
        else:
            pitch = half / 2
            if pitch <= w / 2:
                raise ValueError("Tăng chiều dài cộng hưởng.")
            for i in range(n):
                y = w + outer + i * (w + gap)
                link("Pair" + str(i + 1), x, y, half, s.line_z, w, wave)
                x += pitch
            yo = n * (w + gap) + w + 2 * outer - gap
            trace("CoupleIn", 0, pitch, -w / 2, w / 2)
            trace("CoupleOut", x, x + pitch, yo - w / 2, yo + w / 2)
            row("CoupleIn/Out", s.line_z, w, pitch, wave)
            x += pitch
            if w0 > w + 2 * outer:
                raise ValueError(
                    "Feed chạm thanh ghép. Tăng gap hoặc giảm trở kháng đường cộng hưởng."
                )
    elif kind in LP:
        if not s.low_z < z < s.high_z:
            raise ValueError("Cần Z thấp < Z₀ < Z cao.")
        steps = nominal if lc is None else lc
        if len(steps) != n:
            raise ValueError("Sai số nhánh LC.")
        for i, (mode, l, c) in enumerate(steps):
            if mode != nominal[i][0] or not (
                0 < l < 1e9 and c == 0 if mode == "S" else 0 < c < 1e9 and l == 0
            ):
                raise ValueError("Chỉ hỗ trợ L nối tiếp xen kẽ C xuống mass.")
            zl = s.high_z if mode == "S" else s.low_z
            width, _, wl, end = synth(zl, f0, s)
            omega = 2 * pi * f0 * 1e6
            angle = omega * l * 1e-9 / zl if mode == "S" else omega * c * 1e-12 * zl
            if mode == "P" and kind == "Open Stub LP":
                length = wl / (2 * pi) * atan(angle) * s.scale - end
                if length < w0 / 2 + 0.001:
                    raise ValueError(
                        "Stub ngắn hơn nửa bề rộng feed. Tăng Z thấp hoặc chiều dài."
                    )
                link("Tee" + str(i + 1), x, 0, width, z, w0, wave0)
                trace("Open" + str(i + 1), x, x + width, w0 / 2, length)
                row("Open" + str(i + 1), zl, width, length, wl)
                lines.pop()
                lines.extend(
                    [
                        ("line", z, pi * width / wave0),
                        ("open", zl, 2 * pi * (length + end) / wl),
                        ("line", z, pi * width / wave0),
                    ]
                )
                x += width
            else:
                length = angle * wl / (2 * pi) * s.scale
                if angle * s.scale > pi / 4:
                    notes.append(
                        f"Đoạn {i+1} dài hơn 45°. Sai số xấp xỉ LC có thể lớn."
                    )
                x = link(
                    ("L" if mode == "S" else "C") + str(i + 1),
                    x,
                    0,
                    length,
                    zl,
                    width,
                    wl,
                )
        notes.append(
            "Đổi L, C chính tại tần số cắt. Bỏ qua ESR, Cp, ESL, bước nhảy và ghép ký sinh."
        )
    else:
        short = kind == "Short Stub"
        length = wave / 4 * s.scale - (0 if short else fringe)
        if length <= w0 / 2:
            raise ValueError("Stub quá ngắn so với feed.")
        pitch = wave0 / 4
        if pitch <= w:
            raise ValueError("Các stub chạm nhau. Tăng Z đường stub.")
        for i in range(n):
            x = i * pitch
            if i:
                link("Space" + str(i), x - pitch, 0, pitch, z, w0, wave0)
            trace(
                "Stub" + str(i + 1),
                x - w / 2,
                x + w / 2,
                w0 / 2,
                length + (w / 2 if short else 0),
            )
            if short:
                vias.append((x, length))
            row("Stub" + str(i + 1), s.line_z, w, length, wave)
            lines.append(
                (
                    "short" if short else "open",
                    s.line_z,
                    2 * pi * (length + (0 if short else fringe)) / wave,
                )
            )
        if s.feed <= w / 2:
            raise ValueError("Tăng chiều dài feed quá W stub / 2.")
        notes.append(
            "Chuỗi stub λg/4 tại f₀. Dùng tần số và số nhánh từ mẫu gốc, không giữ nguyên hàm truyền LC."
        )
    offset = outer if kind in BP[:2] else 0.0
    xin = -offset - s.feed
    xout = x + offset + s.feed
    trace("Input", xin, -offset, yi - w0 / 2, yi + w0 / 2)
    trace("Output", x + offset, xout, yo - w0 / 2, yo + w0 / 2)
    row("Feed x2", z, w0, s.feed, wave0)
    if kind not in BP:
        lines = [
            ("line", z, 2 * pi * s.feed / wave0),
            *lines,
            ("line", z, 2 * pi * s.feed / wave0),
        ]
    top = union_all(
        [box(x1, y1, x2, y2) for _, x1, x2, y1, y2 in rects], grid_size=1e-8
    )
    islands = list(top.geoms) if top.geom_type == "MultiPolygon" else [top]
    if len(islands) != (n + 2 if kind in BP else 1):
        raise ValueError(
            "Số vùng đồng không đúng. Kiểm tra khe, kích thước và các điểm chạm."
        )
    if any(not top.covers(Point(a, b).buffer(s.via / 2)) for a, b in vias):
        raise ValueError("Via không nằm trọn trong đường dẫn.")
    ymin, ymax = top.bounds[1] - s.margin, top.bounds[3] + s.margin
    before_dfm = len(notes)
    if min(r[2] for r in rows) < s.minimum:
        notes.append("Có đường hẹp hơn giới hạn gia công.")
    if kind in BP and min(outer, gap if n > 1 else outer) < s.minimum:
        notes.append("Khe ghép nhỏ hơn giới hạn gia công.")
    if kind == "Hairpin" and s.fold < s.minimum:
        notes.append("Khe trong U dưới giới hạn.")
    if vias and (w - s.via) / 2 < s.minimum:
        notes.append("Vành đồng via hẹp. Kiểm tra DFM.")
    return dict(
        p=p,
        s=s,
        f0=f0,
        band=(lo, hi),
        rects=rects,
        vias=vias,
        ports=[(xin, yi), (xout, yo)],
        board=(xin, xout, ymin, ymax),
        islands=islands,
        rows=rows,
        notes=notes,
        violations=notes[before_dfm:],
        coupling=coupling,
        lines=[] if kind in BP else lines,
        lc=lc,
        ef0=ef0,
        wave0=wave0,
    )


def transmission(d):
    if not d["lines"]:
        return None
    return _transmission(d)


@accelerated("Đáp ứng đường vi dải")
def _transmission(d, *, xp):
    f0 = d["f0"]
    f = xp.asarray(np.unique(np.r_[np.linspace(0.05 * f0, 2 * f0, 1601), f0]), dtype=xp.float64)
    z = d["p"]["z0"]
    a, b, c, e = 1.0, 0.0, 0.0, 1.0
    for mode, r, theta in d["lines"]:
        angle = theta * f / f0
        u, v = xp.cos(angle), 1j * xp.sin(angle)
        if mode == "line":
            a, b, c, e = (
                a * u + b * v / r,
                a * r * v + b * u,
                c * u + e * v / r,
                c * r * v + e * u,
            )
        else:
            y = (
                v / (r * xp.where(abs(u) < 1e-13, 1e-13, u))
                if mode == "open"
                else u / (r * xp.where(abs(v) < 1e-13, 1e-13j, v))
            )
            a, c = a + b * y, c + e * y
    den = a + b / z + c * z + e
    return f, (a + b / z - c * z - e) / den, 2 / den, (-a + b / z - c * z + e) / den
