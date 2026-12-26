"""Extract explicit linear dimensions. Do not assume units for unlabeled numbers."""
import math
import re
import unicodedata

from .recognition import REF, normalized, fold

FACTOR = {"mm": 1, "cm": 10, "μm": .001, "um": .001, "mil": .0254, "mils": .0254}
UNIT = r"(?:mm|cm|μm|um|mils?)"
NUM = r"(?:\d+(?:[.,]\d+)?|[.,]\d+)(?:e[+-]?\d+)?"
ALIASES = {
    "Wp": r"w[ _]?p|patch width|width of (?:the )?patch|chieu rong patch",
    "Lp": r"l[ _]?p|patch length|length of (?:the )?patch|chieu dai patch",
    "Side": r"patch side(?: length)?|canh patch",
    "Wf": r"w[ _]?f|feed(?:[ -]?line)? width|chieu rong duong cap",
    "Lf": r"l[ _]?f|feed(?:[ -]?line)? length|chieu dai duong cap",
    "Wg": r"w[ _]?g|ground(?: plane)? width|chieu rong mat dat",
    "Lg": r"l[ _]?g|ground(?: plane)? length|chieu dai mat dat",
    "Wb": r"w[ _]?b|(?:substrate|board) width|chieu rong de",
    "Lb": r"l[ _]?b|(?:substrate|board) length|chieu dai de",
    "SlotW": r"slot width|chieu rong khe",
    "SlotL": r"slot length|chieu dai khe",
    "R": r"r[ _]?p|(?:patch )?radius|ban kinh(?: patch)?|r",
    "D": r"d[ _]?p|(?:patch )?diameter|duong kinh(?: patch)?",
    "W": "w", "L": "l",
}
SYMBOL = "(?:" + "|".join(ALIASES.values()) + ")"
FIELD = re.compile(r"(?<![\w.])(?P<sym>" + SYMBOL + r")(?!\w)"
                   r"(?:\s*[(\[]\s*(?P<pre>" + UNIT + r")\s*[)\]])?"
                   r"\s*(?P<sep>=|:|≈|is|of|la|bang)?\s*"
                   r"(?P<num>" + NUM + r")(?![.,]\d)\s*(?P<post>" + UNIT + r")?(?!\w)")
PAIR = re.compile(r"\b(board|substrate|patch|ground(?: plane)?)\s*(?:size|dimensions?)?"
                  r"\s*(?:=|:|of|is)?\s*(" + NUM + r")\s*(" + UNIT + r")?\s*[×x*]\s*("
                  + NUM + r")\s*(" + UNIT + r")\b")
FIG = re.compile(r"\b(?:fig(?:ure)?|hinh)\.?\s*(\d+)\b")
UNIT_HEADER = re.compile(r"\b(" + UNIT + r")\b")
STOP = re.compile(r"^\s*(?:[-–—±]|to\b|den\b|×|\^|%|[x*]\s*\d)")


def clean(s):
    s = fold(unicodedata.normalize("NFKC", str(s or "")))
    return " ".join(s.replace("−", "-").split())


def number(text, unit):
    n = float(text.replace(",", ".")) * FACTOR[unit]
    return float(format(n, ".12g")) if math.isfinite(n) and 1e-6 <= n <= 1e6 else None


def dimensions(text, default="", in_table=False):
    s = clean(text)
    # Only inherit a unit across a sequence of explicit assignments on one line.
    if not default:
        group = re.fullmatch(
            r"(?:" + SYMBOL + r"\s*=\s*" + NUM + r"\s*[,;]\s*)+"
            + SYMBOL + r"\s*=\s*" + NUM + r"\s*(" + UNIT + r")\.?", s)
        if group:
            default = group[1]
    for m in PAIR.finditer(s):
        role = {"board": "Board", "substrate": "Board", "patch": "Patch"}.get(m[1], "Ground")
        if STOP.match(s[m.end():]):
            continue
        for axis, value, unit in [("X", m[2], m[3] or m[5]), ("Y", m[4], m[5])]:
            yield role + axis, number(value, unit), unit
    for m in FIELD.finditer(s):
        sym = next(k for k, pat in ALIASES.items() if re.fullmatch(pat, m["sym"]))
        unit = m["post"] or m["pre"] or default
        if not unit or (m["pre"] and m["post"] and m["pre"] != m["post"]):
            continue
        if STOP.match(s[m.end():]) or re.match(r"^\s*(?:[kmg]?hz|ohm|dbi?|ghz|ω|rad|deg|inch|inches|°)\b", s[m.end():]):
            continue
        if not in_table and len(m["sym"]) == 1 and not m["sep"] and not m["pre"]:
            continue
        yield sym, number(m["num"], unit), unit


def table_lines(t, page_unit=""):
    rows = [[str(c).strip() if c is not None else "" for c in row] for row in t["rows"]]
    if not rows:
        return
    head = [clean(c) for c in rows[0]]
    common = set(UNIT_HEADER.findall(clean(t.get("caption", ""))))
    if any(re.match(r"^(value|dimension|size|gia tri|kich thuoc)", c) for c in head):
        common.update(UNIT_HEADER.findall(" ".join(head)))
    default = next(iter(common)) if len(common) == 1 else (page_unit if not common else "")
    for i, row in enumerate(rows):
        if not row:
            continue
        unit_cells = [clean(c) for c in row if clean(c) in FACTOR]
        unit = unit_cells[0] if len(unit_cells) == 1 else default
        yield i + 1, " ".join(row), unit
        # Horizontal parameter tables, e.g. Symbol | Wp | Lp and Value (mm) | 30 | 20.
        if i and len(row) == len(head):
            header_syms = [re.fullmatch(SYMBOL + r"(?:\s*[(\[]" + UNIT + r"[)\]])?", c) for c in head]
            if any(header_syms):
                row_unit = UNIT_HEADER.search(clean(row[0]))
                for h, v, is_sym in zip(rows[0], row, header_syms):
                    if is_sym and v:
                        yield i + 1, h + " " + v, row_unit[1] if row_unit else unit


def extract(pages):
    hits, seen = [], set()

    def add(page, location, raw, unit="", table=False, context=""):
        refs = sorted(set(FIG.findall(clean(context + " " + raw))))
        for key, mm, source_unit in dimensions(raw, unit, table):
            marker = (page, key, mm, tuple(refs))
            if mm is None or marker in seen:
                continue
            seen.add(marker)
            hits.append(dict(id=len(hits) + 1, symbol=key, mm=mm, unit=source_unit,
                             page=page, location=location, evidence=raw[:700], figures=refs))

    for page in pages:
        n = page["page"]
        lines = page.get("text", "").splitlines()
        stop = next((i for i, line in enumerate(lines) if REF.fullmatch(normalized(line))), None)
        declarations = set(re.findall(
            r"(?:all dimensions (?:are |are given )?in|tat ca kich thuoc tinh bang)\s+(" + UNIT + r")\b",
            clean(" ".join(lines[:stop]))))
        page_unit = next(iter(declarations)) if len(declarations) == 1 else ""
        for i, table in enumerate(page.get("tables", []), 1):
            if stop is not None and not any(x.strip() for x in lines[:stop]):
                break
            for row, text, unit in table_lines(table, page_unit):
                add(n, "Table %d / row %d" % (i, row), text, unit, True, table.get("caption", ""))
        for i, line in enumerate(lines[:stop], 1):
            add(n, "Line %d" % i, line, page_unit)
        if stop is not None:
            break
    return hits
