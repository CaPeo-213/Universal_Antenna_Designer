"""Keep symbols case-sensitive. Do not map generic L/W from captions to patch edges."""

import re
from unicodedata import normalize
from .dimension_text import number, UNIT, NUM

SYMBOL = r"[a-zA-Z](?:_?[a-zA-Z0-9]{1,5})?"
ASSIGN = re.compile(
    r"(?<![\w.])(" + SYMBOL + r")\s*=\s*(" + NUM + r")\s*(" + UNIT + r")?(?!\w|\.\d)"
)
HEADER = re.compile(
    r"\b(?:dimensions?|sizes?|kích thước)\s*(?:(?:are |are given |given )?(?:in|theo|bằng)\s*|[\[(]\s*)("
    + UNIT
    + r")\b[\])\s.:,]*",
    re.I,
)
PAIR = re.compile(r"\(\s*(" + SYMBOL + r")\s*[,;]\s*(" + SYMBOL + r")\s*\)\s*$")
TWO = re.compile(
    r"([0-9]+(?:\.\d+)?)\s*[,;]\s*([0-9]+(?:\.\d+)?)\s*(" + UNIT + r")", re.I
)


def extra(pages):
    for p in pages:
        n = p["page"]

        def value(sym, raw, unit, src, i, j, context, reference):
            return dict(
                page=n,
                source=src,
                table=i,
                row=j,
                column=2,
                symbol=sym,
                value=float(raw.replace(",", ".")),
                mm=number(raw, unit.lower()),
                unit=unit.lower(),
                caption=reference,
                evidence=context[:260],
                refs=[],
            )

        for i, t in enumerate(p.get("tables", []), 1):
            for j, row in enumerate(t["rows"], 1):
                if len(row) != 2:
                    continue
                key, raw = [" ".join((str(a or "")).split()) for a in row]
                pair = PAIR.search(key)
                dims = TWO.fullmatch(raw)
                if pair and dims:
                    for sym, v in zip(pair.groups(), dims.groups()[:2]):
                        yield value(
                            sym,
                            v,
                            dims[3],
                            "Pair",
                            i,
                            j,
                            key + " | " + raw,
                            t.get("caption", ""),
                        )
                elif re.fullmatch("patch height|thickness of (the )?ground", key, re.I):
                    a = re.fullmatch("(" + NUM + r")\s*(" + UNIT + ")", raw, re.I)
                    if a:
                        yield value(
                            key,
                            a[1],
                            a[2],
                            "Cell",
                            i,
                            j,
                            key + " | " + raw,
                            t.get("caption", ""),
                        )
        text = normalize("NFKC", p["text"]).replace("\x00", " ")
        used = set()
        for i, m in enumerate(HEADER.finditer(text), 1):
            pos = m.end()
            for j in range(1, 65):
                a = ASSIGN.match(text, pos)
                if not a:
                    break
                used.add(a.start())
                yield value(
                    a[1],
                    a[2],
                    a[3] or m[1],
                    "Caption",
                    i,
                    j,
                    " ".join(a[0].split()),
                    " ".join(text[max(0, m.start() - 80) : m.end()].split()),
                )
                sep = re.match(r"\s*[,;]\s*(?:and\s+)?", text[a.end() :])
                if not sep:
                    break
                pos = a.end() + sep.end()
        for j, a in enumerate(ASSIGN.finditer(text), 1):
            if (
                not a[3]
                or a.start() in used
                or not re.match(r"[wWlLhHtTgGrRdDsS]", a[1])
            ):
                continue
            if len(a[1]) > 1 and not re.fullmatch(
                r"[wWlLhHtTgGrRdDsS]_?(?:[pfgbs]|par|sub|slot|\d{1,3})", a[1], re.I
            ):
                continue
            yield value(
                a[1],
                a[2],
                a[3],
                "Text",
                1,
                j,
                " ".join(a[0].split()),
                " ".join(text[max(0, a.start() - 40) : a.end() + 18].split()),
            )
