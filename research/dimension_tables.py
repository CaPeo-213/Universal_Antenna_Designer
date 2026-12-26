"""Read individual cells without assuming a unit for unlabelled values."""

import re
from .dimension_text import clean, UNIT_HEADER, NUM, UNIT, number, ALIASES, FIG


def symbol(s):
    s = re.sub(r"\s*[\[(]" + UNIT + r"[\])]", "", clean(s)).strip(" .:")
    if s in ("w_s", "w s"):
        return "Ws"
    if s in ("l_s", "l s"):
        return "Ls"
    for key, pat in ALIASES.items():
        if re.fullmatch(pat, s):
            return key
    s = re.sub(r"[ _{}]", "", s)
    if s in ("slotw", "slotl"):
        return "Slot" + s[-1].upper()
    if re.fullmatch("[a-z]", s):
        return s if s in ("x", "y", "t", "h") else s.upper()
    if s in (
        "wsub",
        "lsub",
        "hsub",
        "hs",
        "h",
        "wf",
        "lf",
        "ws",
        "ls",
        "wg",
        "lg",
        "gap",
        "g",
        "x",
        "y",
        "d",
        "t",
        "r",
        "pitch",
        "spacing",
    ) or re.fullmatch(r"(?:w|l|r|s|g|d|slotw|slotl|wp|lp|wf|lf)\d{1,3}", s):
        if s in ("hsub", "gap", "x", "y", "t", "h", "pitch", "spacing"):
            return s
        return s[0].upper() + s[1:]
    return None


def unit_of(text):
    found = set(UNIT_HEADER.findall(clean(text)))
    return next(iter(found)) if len(found) == 1 else ""


def read_table(rows, caption="", default=""):
    """Vertical, paired or transposed table. One observation per symbol/value pair."""
    rows = [[clean(c) for c in row] for row in rows]
    if not rows:
        return []
    references = []

    def add(sym, raw, context, i, j, source):
        key = symbol(sym)
        match = re.fullmatch("(" + NUM + r")\s*(" + UNIT + ")?", raw)
        if not key or not match:
            return
        units = {u for u in (match[2], unit_of(sym), unit_of(context)) if u}
        unit = (
            next(iter(units))
            if len(units) == 1
            else "" if units else unit_of(caption) or default
        )
        value = float(match[1].replace(",", "."))
        if not 0 < value <= 1e7:
            return
        references.append(
            dict(
                symbol=key,
                value=value,
                unit=unit,
                mm=number(match[1], unit) if unit else None,
                row=i + 1,
                column=j + 1,
                evidence=source[:300],
            )
        )

    head = rows[0]
    if unit_of(" ".join(head)) and any(
        re.match(
            "parameter|symbol|dimension|value|size|ky hieu|tham so|gia tri|kich thuoc",
            v,
        )
        for v in head
    ):
        default = unit_of(" ".join(head))
    for i, row in enumerate(rows):
        if not row:
            continue
        # A symbol row followed by a value row, also for repeating blocks.
        if i + 1 < len(rows) and (
            sum(bool(symbol(c)) for c in row) >= 2
            or re.match(r"symbol|parameter|ky hieu|tham so", row[0])
        ):
            nxt = rows[i + 1]
            for j, (s, v) in enumerate(zip(row, nxt)):
                add(s, v, " ".join((row[0], nxt[0])), i + 1, j, s + " = " + v)
        ux = unit_of(" ".join(c for c in row if re.fullmatch(UNIT, c)))
        for j, s in enumerate(row[:-1]):
            if not symbol(s):
                continue
            col = j + 1
            if re.fullmatch(UNIT, row[col]) and col + 1 < len(row):
                col += 1
            if (
                i
                and len(head) > col
                and not re.fullmatch(NUM + r"\s*(?:" + UNIT + r")?", row[col])
            ):
                indices = [
                    k
                    for k, label in enumerate(head)
                    if k > j
                    and k < len(row)
                    and re.match("value|size|dimension|gia tri|kich thuoc", label)
                ]
                if indices:
                    col = indices[0]
            if (
                i
                and col < len(head)
                and re.search("frequency|ghz|mhz|ohm|dbi", head[col])
            ):
                continue
            context = ux or (
                head[col] if i and col < len(head) and not symbol(head[col]) else ""
            )
            add(s, row[col], context, i, col, " | ".join(row))
    return references


def collect(data):
    pages = data["pages"]
    out = []
    for p in pages:
        n = p["page"]
        default = ""
        m = re.search(
            r"(?:all dimensions (?:are |are given )?in|tat ca kich thuoc tinh bang)\s+("
            + UNIT
            + r")\b",
            clean(p["text"]),
        )
        if m:
            default = m[1]
        for j, t in enumerate(p.get("tables", []), 1):
            cap = t.get("caption", "")
            for row in read_table(t["rows"], cap, default):
                out.append(
                    dict(
                        row,
                        page=n,
                        source="PDF",
                        table=j,
                        caption=cap,
                        refs=FIG.findall(clean(cap)),
                    )
                )
    for j, t in enumerate(data.get("equation_analysis", {}).get("ocr", []), 1):
        n = t["page"]
        cap = t["caption"]
        default = ""
        no = re.search(r"(?:table|bang)\s+([0-9ivx]+)\b", clean(cap))
        if no:
            for p in pages[max(0, n - 2) : n]:
                for sentence in re.split(r"[.!?]", clean(p["text"])):
                    if re.search(
                        r"(?:table|bang)\s+" + no[1] + r"\b", sentence
                    ) and re.search("dimension|parameter|in mm|kich thuoc", sentence):
                        default = unit_of(sentence) or default
        for i, line in enumerate(t["rows"]):
            a = line.split()
            if len(a) < 2:
                continue
            if any(
                z["page"] == n
                and z["source"] == "PDF"
                and z["symbol"] == symbol(a[0])
                and z["mm"]
                for z in out
            ):
                continue
            for row in read_table([[a[0], " ".join(a[1:])]], cap, default):
                out.append(
                    dict(
                        row,
                        page=n,
                        row=i + 1,
                        table=j,
                        source="OCR",
                        caption=cap,
                        image=t["image"],
                        refs=FIG.findall(clean(cap)),
                    )
                )
    from .paper_values import extra

    out.extend(v for v in extra(pages) if v["mm"] is not None)
    for index, hit in enumerate(out, 1):
        hit["id"] = index
    return out
