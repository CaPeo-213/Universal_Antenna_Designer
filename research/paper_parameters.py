"""Candidates only. A human selects the input for each design field."""
import math
import re
import unicodedata

FREQ = {"ghz": 1, "mhz": 0.001}
LENGTH = {"mm": 1, "μm": 0.001, "um": 0.001, "mil": 0.0254, "cm": 10}
FIELDS = {
    "frequency_ghz": ("Frequency (GHz)", r"frequency|f[_ ]?[0r]|tần số(?: cộng hưởng)?", FREQ),
    "epsilon_r": ("Relative permittivity", r"ε[_ ]?r|epsilon[_ ]?r|relative permittivity|dielectric constant|hằng số điện môi", {}),
    "tan_delta": ("Loss tangent", r"tan\s*[_ ]?(?:δ|delta)|loss tangent|hệ số tổn hao", {}),
    "substrate_height_mm": ("Substrate (mm)", r"substrate (?:height|thickness)|h[_ ]?s?|độ dày đế", LENGTH),
    "copper_thickness_mm": ("Metal (mm)", r"copper thickness|t[_ ]?cu|độ dày đồng", LENGTH),
}
NUM = r"(?:\d+(?:[.,]\d+)?|[.,]\d+)(?:e[+-]?\d+)?"
SEP = r"\s*(?:=|:|≈|is|of|là)?\s*"


def pattern(label, units):
    unit = "|".join(units)
    start = r"(?<!\w)(?:" + label + r")(?!\w)"
    value = "(?P<num>" + NUM + r")(?![.,]\d)"
    if units:
        return re.compile(start + r"(?:\s*[(\[](?P<pre>" + unit +
                          r")[)\]])?" + SEP + value +
                          r"\s*(?P<post>" + unit + r")?(?!\w)", re.I)
    return re.compile(start + SEP + value + r"(?!\w|\s*%|\s*[×])", re.I)


PATTERNS = {k: pattern(label, units) for k, (_, label, units) in FIELDS.items()}


def valid(key, n):
    if not math.isfinite(n):
        return False
    if key == "tan_delta":
        return 0 <= n <= 1
    return n > (1 if key == "epsilon_r" else 0)


def lines(page):
    for i, line in enumerate(page.get("text", "").splitlines(), 1):
        yield "line %d" % i, line
    for i, table in enumerate(page.get("tables", []), 1):
        for j, row in enumerate(table["rows"], 1):
            yield "table %d / row %d" % (i, j), " ".join(str(c or "") for c in row)


def candidates(data):
    results = []
    for page in data["pages"]:
        for location, raw in lines(page):
            line = unicodedata.normalize("NFKC", raw).replace("−", "-")
            for key, regex in PATTERNS.items():
                for match in regex.finditer(line):
                    value = float(match["num"].replace(",", "."))
                    units = FIELDS[key][2]
                    if units:
                        pre, post = match["pre"], match["post"]
                        if not (pre or post) or (pre and post and pre.lower() != post.lower()):
                            continue
                        value *= units[(post or pre).lower()]
                    if valid(key, value):
                        results.append((key, value, page["page"], location, raw))
    return results


def draft(inputs, name, material_name="Custom (manual)"):
    from designs.design_manager import DesignManager
    params = {}
    for key, (title, _, _) in FIELDS.items():
        try:
            n = float(str(inputs[key]).replace(",", "."))
            if not valid(key, n):
                raise ValueError
        except (KeyError, ValueError):
            raise ValueError("Check input • " + title) from None
        params[key] = n
    return DesignManager.create_design("rectangular", params, name=name, material_name=material_name)
