"""Original square-patch adaptations. All interior cutters fit in a reserved window."""

PATTERNS = {
    "sierpinski_carpet": (
        "Sierpinski Carpet",
        2,
        "Khoét ô vuông giữa rồi lặp trong tám ô xung quanh.",
    ),
    "vicsek_plus": (
        "Vicsek Plus Slots",
        2,
        "Cụm khe vuông lặp theo hình dấu cộng, có cầu kim loại.",
    ),
    "vicsek_x": ("Vicsek X Slots", 2, "Cụm khe vuông lặp theo hai đường chéo."),
    "cantor_slots": (
        "Cantor Bar Slots",
        2,
        "Hai hàng rãnh ngang lặp theo quy tắc bỏ một phần ba giữa.",
    ),
    "h_tree": ("H-Tree Slots", 2, "Rãnh chữ H và bốn nhánh con tại mỗi cấp."),
    "edge_minkowski": (
        "Minkowski Edge",
        2,
        "Rãnh bậc thang trên ba cạnh. Giữ cạnh trái cho inset feed.",
    ),
}


def carpet(x, y, l, n):
    u = l / 3
    yield x - u / 2, x + u / 2, y - u / 2, y + u / 2
    if n > 1:
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if i or j:
                    yield from carpet(x + i * u, y + j * u, u, n - 1)


def vicsek(x, y, l, n, diag):
    u = l / 3
    for i, j in [(0, 0)] + (
        [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        if diag
        else [(-1, 0), (1, 0), (0, 1), (0, -1)]
    ):
        a, b = x + i * u, y + j * u
        if n > 1:
            yield from vicsek(a, b, u, n - 1, diag)
        else:
            r = 0.405 * u
            yield a - r, a + r, b - r, b + r


def cantor(x, y, l, n):
    r = l / 3
    for sign in (-1, 1):
        b = y + sign * l / 4
        yield x - r * 0.91, x + r * 0.91, b - l / 22, b + l / 22
        if n > 1:
            for side in (-1, 1):
                yield from cantor(x + side * r, b, r, n - 1)


def tree(x, y, l, n):
    a = l * 0.26
    t = l * 0.035
    yield x - a + t, x + a - t, y - t, y + t
    for sign in (-1, 1):
        u = x + sign * a
        yield u - t, u + t, y - a, y + a
        if n > 1:
            for side in (-1, 1):
                yield from tree(u, y + side * (a + l * 0.085), l * 0.29, n - 1)


def edge(center, length, n):
    unit = length / 3
    yield center - unit / 2, center + unit / 2, unit * 0.46
    if n > 1:
        for sign in (-1, 1):
            yield from edge(center + sign * unit, unit, n - 1)


def rectangles(d):
    k = d["antenna_type"]
    a = d["patch_length_mm"] / 2
    n = d["order"]
    l = d["pattern_ratio"] * 2 * a
    if k == "sierpinski_carpet":
        yield from carpet(0, 0, l, n)
    elif k in ("vicsek_plus", "vicsek_x"):
        yield from vicsek(0, 0, l, n, k == "vicsek_x")
    elif k == "cantor_slots":
        yield from cantor(0, 0, l, n)
    elif k == "h_tree":
        yield from tree(0, 0, l, n)
    elif k == "edge_minkowski":
        for lo, hi, depth in edge(0, l, n):
            yield lo, hi, a - depth, a
            yield lo, hi, -a, -a + depth
            yield a - depth, a, lo, hi
    else:
        raise ValueError("Unknown fractal pattern")
