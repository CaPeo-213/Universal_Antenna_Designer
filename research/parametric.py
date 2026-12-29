"""Affine dimensional constraints. Solve all independent variable responses at once."""

from copy import deepcopy
import re
import numpy as np
from .vector_edit import checked

TYPES = {
    "width": "Rộng W",
    "height": "Cao H",
    "length": "Dài cạnh",
    "gap_x": "Khoảng X",
    "gap_y": "Khoảng Y",
    "parallel": "Song song",
    "normal": "Vuông góc",
    "mirror_x": "Đối xứng qua X",
    "mirror_y": "Đối xứng qua Y",
}
DIMS = tuple(TYPES)[:5]
SINGLE = tuple(TYPES)[:3]


def points(data, key):
    if (
        not isinstance(key, list)
        or len(key) != 3
        or any(type(v) != int or v < 0 for v in key)
    ):
        raise ValueError("Chọn lại đỉnh.")
    i, j, k = key
    try:
        xy = data[i]["rings"][j]
        return np.array([xy[k], xy[(k + 1) % len(xy)]], float)
    except IndexError:
        raise ValueError("Không tìm thấy đường bao hoặc đỉnh.") from None


def measure(data, r):
    t = r["type"]
    a, b = points(data, r["at"])
    i, j, k = r["at"]
    xy = data[i]["rings"][j]
    if t in ("width", "height"):
        return float(np.ptp(xy, axis=0)[int(t == "height")])
    if t == "length":
        return float(np.linalg.norm(b - a))
    if t in ("gap_x", "gap_y"):
        return float(abs((a - points(data, r["ref"])[0])[int(t == "gap_y")]))
    return 0.0


def solve(spec):
    if not isinstance(spec, dict):
        raise ValueError("Thiếu dữ liệu tham số.")
    data = checked(spec.get("base"))
    rules = spec.get("rules")
    if not isinstance(rules, list) or not 1 <= len(rules) <= 48:
        raise ValueError("Cần từ 1 đến 48 ràng buộc.")
    values = {}
    for r in rules:
        if (
            not isinstance(r, dict)
            or not isinstance(r.get("type"), str)
            or r["type"] not in TYPES
        ):
            raise ValueError("Loại ràng buộc không hợp lệ.")
        points(data, r.get("at"))
        if r["type"] not in SINGLE:
            points(data, r.get("ref"))
            if (
                r["ref"] == r["at"]
                or data[r["ref"][0]]["layer"] != data[r["at"][0]]["layer"]
            ):
                raise ValueError("Chọn hai đỉnh khác nhau trên cùng một mặt.")
        if r["type"] in DIMS:
            name, v = r.get("name"), r.get("value")
            if (
                not isinstance(name, str)
                or not re.fullmatch("[A-Za-z][A-Za-z0-9_]{0,23}", name)
                or name.lower()
                in (
                    "pi",
                    "sin",
                    "cos",
                    "tan",
                    "sqrt",
                    "abs",
                    "exp",
                    "log",
                    "mod",
                    "if",
                    "end",
                    "sub",
                    "time",
                    "freq",
                    "true",
                    "false",
                )
            ):
                raise ValueError(
                    "Tên biến phải bắt đầu bằng chữ, tối đa 24 ký tự ASCII, tránh từ khóa."
                )
            if type(v) not in (int, float) or not 0 < v <= 1e7:
                raise ValueError("Kích thước phải dương.")
            if any(
                key.lower() == name.lower() and (key != name or values[key] != v)
                for key in values
            ):
                raise ValueError("Biến dùng chung phải trùng tên và giá trị.")
            values[name] = float(v)
    # Adjacent horizontal and vertical segments share an ordinate or abscissa.
    groups = {}
    rings = {
        tuple(r[key][:2])
        for r in rules
        for key in (["at"] if r["type"] in SINGLE else ["at", "ref"])
    }
    for i, j in sorted(rings):
        xy = data[i]["rings"][j]
        for d in (0, 1):
            start = next(
                (k for k, p in enumerate(xy) if abs(p[d] - xy[k - 1][d]) > 1e-9), 0
            )
            for l in range(len(xy)):
                k = (start + l) % len(xy)
                if not l or abs(xy[k][d] - xy[k - 1][d]) > 1e-9:
                    g = (i, j, k, d)
                groups[i, j, k, d] = g
    for rule in rules:
        if rule["type"] in ("width", "height"):
            i, j, _ = rule["at"]
            d = int(rule["type"] == "height")
            vals = np.array(data[i]["rings"][j])[:, d]
            for extreme in (vals.argmin(), vals.argmax()):
                for k in np.flatnonzero(abs(vals - vals[extreme]) < 1e-9):
                    groups[i, j, k, d] = groups[i, j, int(extreme), d]
    columns = {}
    rows = []
    rhs = []
    names = list(values)

    def equation(terms, name=None):
        row = {}
        target = np.zeros(len(names) + 1)
        if name:
            target[1 + names.index(name)] = 1
        for (i, j, k), d, c in terms:
            group = groups[i, j, k, d]
            idx = columns.setdefault(group, len(columns))
            row[idx] = row.get(idx, 0) + c
            target[0] -= data[i]["rings"][j][k][d] * c
        rows.append(row)
        rhs.append(target)

    def edge(key):
        i, j, k = key
        return [i, j, (k + 1) % len(data[i]["rings"][j])]

    def direction(key):
        a, b = points(data, key)
        length = np.linalg.norm(b - a)
        if length < 1e-9:
            raise ValueError("Cạnh suy biến.")
        return (b - a) / length

    def align(key, vec):
        equation(
            [
                (edge(key), 0, -vec[1]),
                (key, 0, vec[1]),
                (edge(key), 1, vec[0]),
                (key, 1, -vec[0]),
            ]
        )

    for r in rules:
        t, key, ref, name = r["type"], r["at"], r.get("ref"), r.get("name")
        i, j, k = key
        if t in ("width", "height"):
            d = int(t == "height")
            xy = np.array(data[i]["rings"][j])[:, d]
            lo, hi = int(xy.argmin()), int(xy.argmax())
            equation([([i, j, hi], d, 1), ([i, j, lo], d, -1)], name)
        elif t == "length":
            u = direction(key)
            align(key, u)
            equation(
                [
                    (p, d, s * u[d])
                    for p, s in [(key, -1), (edge(key), 1)]
                    for d in (0, 1)
                ],
                name,
            )
        elif t in ("gap_x", "gap_y"):
            d = int(t == "gap_y")
            sign = 1 if points(data, key)[0, d] >= points(data, ref)[0, d] else -1
            equation([(key, d, sign), (ref, d, -sign)], name)
        elif t in ("parallel", "normal"):
            u = direction(ref)
            align(ref, u)
            align(key, u if t == "parallel" else [-u[1], u[0]])
        else:
            d = int(t == "mirror_y")
            equation([(key, d, 1), (ref, d, -1)])
            equation([(key, 1 - d, 1), (ref, 1 - d, 1)])
    mat = np.zeros((len(rows), len(columns)))
    for n, row in enumerate(rows):
        for c, v in row.items():
            mat[n, c] = v
    coeff = np.linalg.lstsq(mat, rhs, rcond=1e-10)[0]
    if not np.allclose(mat @ coeff, rhs, atol=1e-8, rtol=1e-10):
        raise ValueError(
            "Ràng buộc xung đột. Hãy dùng chung tên cho các kích thước phụ thuộc."
        )
    expressions = {}
    for (i, j, k, d), g in groups.items():
        if g not in columns:
            continue
        pt = data[i]["rings"][j][k]
        terms = coeff[columns[g]]
        const = pt[d] + terms[0]
        expr = f"{const:.14g}" if abs(const) > 1e-12 else "0"
        val = const
        for n, c in zip(names, terms[1:]):
            if abs(c) > 1e-11:
                expr += f"{c:+.14g}*{n}"
                val += c * values[n]
        if abs(val - pt[d]) > 1e-11:
            pt[d] = float(val)
        if "*" in expr:
            expressions[i, j, k, d] = expr
    for r in rules:
        if r["type"] in DIMS and not np.isclose(
            measure(data, r), r["value"], rtol=1e-8, atol=1e-8
        ):
            raise ValueError("Đỉnh khác đã vượt kích thước đặt. Kiểm tra lại giới hạn.")
    return data, expressions, values


def parameters(p, spec):
    q = dict(p, parametric=deepcopy(spec))
    q["edited_mm"] = solve(spec)[0]
    return q


def sweep(p, name, start, stop, count):
    from .vector_geometry import model, stats

    if not 2 <= count <= 101:
        raise ValueError("Cần 2–101 mẫu.")
    spec = deepcopy(p["parametric"])
    for v in np.linspace(start, stop, count):
        for rule in spec["rules"]:
            if rule.get("name") == name:
                rule["value"] = float(v)
        try:
            parts = model(parameters(p, spec))
            yield [
                name,
                float(v),
                "OK",
                stats(parts)["holes"],
                sum(x["area_mm2"] for x in parts if x["role"] == "Pattern"),
            ]
        except ValueError as e:
            yield [name, float(v), str(e), "", ""]
