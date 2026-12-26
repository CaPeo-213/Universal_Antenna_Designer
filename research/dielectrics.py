"""Extract local substrate evidence. No catalogue values or cross-page inference."""
import math
import re
import unicodedata

from .recognition import REF, normalized
from .paper_parameters import LENGTH

NAMES = {
    "FR4": r"fr[ -]?4",
    "Rogers RO4003C": r"(?:rogers\s*)?(?:ro[ -]?)?4003c",
    "Rogers RO4350B": r"(?:rogers\s*)?(?:ro[ -]?)?4350b",
    "Rogers RO3003": r"(?:rogers\s*)?ro[ -]?3003|rogers\s+3003",
    "Rogers RT/duroid 5880": r"(?:rogers\s*)?(?:(?:rt\s*/?\s*)?duroid\s*|rt[ -]?|rogers\s+)5880",
    "Rogers RT/duroid 5870": r"(?:rogers\s*)?(?:(?:rt\s*/?\s*)?duroid\s*|rt[ -]?|rogers\s+)5870",
    "Taconic TLY-5": r"(?:taconic\s*)?tly[ -]?5(?!-\w)",
    "Taconic RF-35": r"(?:taconic\s*)?rf[ -]?35",
    "Rogers RO3010": r"(?:rogers\s*)?ro[ -]?3010|rogers\s+3010",
    "Rogers RO3006": r"(?:rogers\s*)?ro[ -]?3006|rogers\s+3006",
    "Rogers RT/duroid 6010LM": r"(?:rogers\s*)?(?:(?:rt\s*/?\s*)?duroid\s*|rt[ -]?|rogers\s+)6010lm",
    "Taconic TLY-5A": r"(?:taconic\s*)?tly[ -]?5a",
    "PTFE": r"ptfe|teflon|polytetrafluoroethylene",
    "Polyimide": r"polyimide|kapton",
    "Alumina": r"alumina|al2o3",
    "Rogers": r"rogers",
    "Taconic": r"taconic",
}
MATERIAL = re.compile(r"(?<!\w)(?:" + "|".join(
    "(?P<m%d>%s)" % (i, s) for i, s in enumerate(NAMES.values())) + r")(?!\w)", re.I)
KEYS = {
    "epsilon_r": r"ε[ _]?r|ϵ[ _]?r|epsilon[ _]?r|eps[ _]?r|e_r|er|relative (?:dielectric )?permittivity|dielectric constant|d[ _]?k|hằng số điện môi|độ điện thẩm tương đối",
    "tan_delta": r"tan\s*[_ ]?(?:δ|delta)|loss tangent|dissipation factor|d[ _]?f|hệ số tổn hao(?: điện môi)?",
    "substrate_height_mm": r"substrate (?:height|thickness)|dielectric thickness|h(?:[ _]?s)?|độ dày (?:đế|nền|điện môi)|chiều dày (?:đế|nền)|bề dày đế",
}
UNIT = r"mm|μm|um|mils?|cm"
NUMBER = r"(?:\d+(?:[.,]\d+)?|[.,]\d+)(?:e[+-]?\d+)?"
VALUE = re.compile(r"(?P<n>" + NUMBER + r")(?![.,]\d)(?:\s*(?P<u>" + UNIT + r"|%))?(?!\w)", re.I)
LABELS = {k: re.compile(r"(?<!\w)(?:" + v + r")(?!\w)", re.I) for k, v in KEYS.items()}
SEP = re.compile(r"\s*(?:\((?:ε[ _]?r|tan\s*δ|dk|df|h)\)\s*)?(?:is|of|was|là|bằng|=|:|≈|~)?\s*", re.I)
HEADER_UNIT = re.compile(r"\s*[(\[]\s*(" + UNIT + r"|%)\s*[)\]]", re.I)
DIM = re.compile(r"(?<![\w.+-])(" + NUMBER + r")\s*(" + UNIT + r")\b", re.I)
SCALE = dict(LENGTH, mils=0.0254)


def clean(text):
    text = re.sub(r"10([⁻⁺][⁰¹²³⁴⁵⁶⁷⁸⁹]+)", r"10^\1", text)
    text = unicodedata.normalize("NFKC", text).replace("−", "-").replace("ϵ", "ε")
    text = re.sub(r"[‐‑‒–—]", "-", text)
    text = re.sub(r"(?<=\d)\s*[×x·*]\s*10\s*\^?\s*([+-]?\d+)", r"e\1", text)
    return " ".join(text.split())


def names(text):
    return list(dict.fromkeys(list(NAMES)[int(m.lastgroup[1:])] for m in MATERIAL.finditer(text)))


def parse_number(key, text, unit=""):
    m = VALUE.match(text)
    if not m:
        return None
    suffix = text[m.end():].lstrip()
    if re.match(r"(?:[×*^%]|[xX]\s*10|(?:-|to\b)\s*\d)", suffix):
        return None
    u = (m["u"] or unit).lower()
    if unit and m["u"] and unit.lower() != u:
        return None
    n = float(m["n"].replace(",", "."))
    if not math.isfinite(n):
        return None
    if key == "substrate_height_mm":
        if u in SCALE and n > 0:
            return float(format(n * SCALE[u], ".12g"))
    elif key == "tan_delta":
        if u == "%":
            n /= 100
        if u in ("", "%") and 0 <= n <= 1:
            return n
    elif not u and n >= 1:
        return n
    return None


def values(text, known):
    found = {k: [] for k in KEYS}
    for key, label in LABELS.items():
        for m in label.finditer(text):
            if re.search(r"(?:effective|hiệu dụng)\s*$", text[:m.start()], re.I):
                continue
            tail = text[m.end():]
            unit = HEADER_UNIT.match(tail)
            if unit:
                tail = tail[unit.end():]
            n = parse_number(key, tail[SEP.match(tail).end():], unit[1] if unit else "")
            if n is not None and n not in found[key]:
                found[key].append(n)
    if known and not found["substrate_height_mm"]:
        for m in DIM.finditer(text):
            left, right = text[:m.start()], text[m.end():]
            if re.search(r"(?:copper|foil|đồng|metal|patch|feed|width|length|ground)\b.{0,30}$", left, re.I):
                continue
            if re.match(r"\s*(?:thick[ -]*)?(?:copper|foil|metal|đồng|cu\b)", right, re.I):
                continue
            if (re.search(r"\b(?:thickness|thick|dày)\s*(?:is|of|=|:|là)?\s*$", left, re.I)
                    or re.match(r"\s*[- ]?thick\b", right, re.I)
                    or (names(left) and re.fullmatch(r"\s*(?:substrate\s+)?[ /:]*", MATERIAL.sub("", left), re.I))
                    or re.match(r"\s*[- ]?(?:fr[ -]?4|rogers|ptfe|taconic)\b", right, re.I)):
                val = parse_number("substrate_height_mm", m.group())
                if val is not None and val not in found["substrate_height_mm"]:
                    found["substrate_height_mm"].append(val)
    return {k: v for k, v in found.items() if v}


def table_items(rows):
    rows = [[clean(str(c if c is not None else "")) for c in row] for row in rows]
    if not rows:
        return
    def header_label(cell):
        if re.fullmatch(r"thickness(?:\s*[(\[].*?[)\]])?", cell, re.I):
            return "Substrate " + cell
        return cell

    header = [header_label(c) for c in rows[0]]
    # A single vertical property/value table is one material only if explicitly labeled.
    if (len(rows) > 1 and all(len(row) == 2 for row in rows)
            and re.fullmatch(r"material|substrate|vật liệu|đế", header[0], re.I)
            and len(names(header[1])) == 1 and not any(names(" ".join(row)) for row in rows[1:])
            and any(rx.search(header_label(row[0])) for row in rows[1:] for rx in LABELS.values())):
        yield "properties", " ; ".join(header_label(row[0]) + " " + row[1] for row in rows)
        return
    is_matrix = sum(bool(names(c)) for c in header) > 1
    if is_matrix:
        for col, cell in enumerate(header):
            if names(cell):
                yield "column %d" % (col + 1), " ; ".join([cell] + [
                    header_label(row[0]) + " " + row[col] for row in rows[1:] if len(row) > col and row[col]])
        return
    labeled = (any(rx.search(c) for c in header for rx in LABELS.values())
               and not names(" ".join(header))
               and not any(re.match(r"^\d", c) for c in header))
    for i, row in enumerate(rows, 1):
        if labeled and i == 1:
            continue
        if labeled and len(header) == len(row):
            text = " ; ".join(h + " " + c for h, c in zip(header, row) if c)
        else:
            text = " ".join(row)
        yield "row %d" % i, text


def analyze(pages):
    items, seen = [], set()
    has_text = False

    def collect(raw, page, location):
        text = clean(raw)
        materials = names(text)
        fields = values(text, materials)
        if not materials and not fields:
            return
        marker = (page, tuple(materials), tuple((k, tuple(v)) for k, v in fields.items()))
        if marker in seen:
            return
        seen.add(marker)
        status = ("Multiple materials" if len(materials) > 1 else
                  "Unassigned" if not materials else
                  "Conflicting values" if any(len(v) > 1 for v in fields.values()) else
                  "Complete" if len(fields) == 3 else "Partial")
        items.append(dict(materials=materials, values=fields, page=page,
                          location=location, text=raw, status=status))

    for p in pages:
        lines = []
        ended = False
        for line in p.get("text", "").splitlines():
            if REF.fullmatch(normalized(line)):
                ended = True
                break
            lines.append(line)
        body = "\n".join(lines)
        has_text |= bool(body.strip())
        for i, table in enumerate(p.get("tables", []), 1):
            if ended and not body.strip():
                break
            for label, row in table_items(table["rows"]):
                if ended and any(n not in names(clean(body)) for n in names(clean(row))):
                    continue
                collect(row, p["page"], "Table %d / %s" % (i, label))
        # Some PDFs place a wrapped sentence in two adjacent text blocks.
        body = re.sub(r"(?i)\b(with|having|and|of|có|với|và)\s*\n\s*\n(?=\S)", r"\1 ", body)
        for j, raw in enumerate(re.split(r"\n\s*\n|(?<=[.!?])\s+", body), 1):
            if raw.strip():
                collect(raw.strip(), p["page"], "Text %d" % j)
        if ended:
            break
    # Suppress duplicate material-only lines from the PDF text layer.
    detailed = {(x["page"], tuple(x["materials"])) for x in items if x["values"]}
    items = [x for x in items if x["values"] or (x["page"], tuple(x["materials"])) not in detailed]
    items.sort(key=lambda x: (len(x["materials"]) != 1, -len(x["values"]), x["page"]))
    return dict(materials=sorted({m for x in items for m in x["materials"]}),
                records=items, has_text=has_text)


def patch_inputs(record):
    """Only the selected evidence can supply values. Never combine different rows."""
    if len(record["materials"]) != 1:
        raise ValueError("Select one identified material.")
    return {k: v[0] for k, v in record["values"].items()
            if len(v) == 1 and not (k == "epsilon_r" and v[0] <= 1)}
