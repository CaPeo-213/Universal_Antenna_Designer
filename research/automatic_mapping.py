"""Join tabulated dimensions and arrow evidence to the segmented image grid."""

import csv, re
from collections import defaultdict
from statistics import median
from .dimension_text import FIG, clean, number
from .dimension_mapping import apply_scale, match, TARGETS
from .dimension_tables import collect
from .arrow_mapping import map_arrows


def key(s):
    return {"Wsub": "Wb", "Lsub": "Lb", "W": "Wp", "L": "Lp"}.get(s, s)


def part_for(parts, s):
    s = key(s)
    if s in TARGETS and s not in ("R", "D", "Side"):
        return match(parts, dict(id=0, symbol=s, mm=1), "X")
    m = re.fullmatch(r"(?:Slot|Slot_?)([wl])(\d+)", s, re.I)
    if m:
        slots = [p for p in parts if p["role"] == "Slot"]
        n = int(m[2])
        if 1 <= n <= len(slots):
            return match(
                [slots[n - 1]], dict(id=0, symbol="Slot" + m[1].upper(), mm=1), "X"
            )
    return None


def pair_fit(g, group):
    boards = [v for v in g["parts"] if v["role"] == "Board"]
    if len(boards) != 1:
        return False
    x, y, r, b = boards[0]["box"]
    dims = {key(t["symbol"]): t["mm"] for t in group if t["mm"]}
    return bool(
        dims.get("Wb")
        and dims.get("Lb")
        and abs((r - x) * dims["Lb"] / ((b - y) * dims["Wb"]) - 1) < 0.055
    )


def table_matches(tables, figures):
    grouped = defaultdict(list)
    for t in tables:
        if t["source"] not in ("PDF", "OCR"):
            continue
        grouped[(t["page"], t["source"], t["table"])].append(t)
    out = []
    for group in grouped.values():
        first = group[0]
        scope = []
        for j, g in enumerate(figures):
            if not g["parts"]:
                continue
            ref = FIG.search(clean(g.get("caption", "")))
            if first["refs"]:
                if ref and ref[1] in first["refs"]:
                    scope.append(j)
            elif first["page"] == g["page"]:
                scope.append(j)
        # Cross-page board pairs are useful only when aspect matches one assembly.
        fits = [j for j, g in enumerate(figures) if pair_fit(g, group)]
        shared = len({figures[j]["page"] for j in fits}) == 1 and len(fits) <= 2
        for t in group:
            s = t["symbol"]
            choices = scope[:]
            board = key(s) in ("Wb", "Lb")
            if board and not first["refs"] and shared and not set(scope) & set(fits):
                choices = fits
            if board and set(choices) & set(fits):
                choices = [j for j in choices if j in fits]
            if not choices and not first["refs"]:
                near = [
                    j
                    for j, g in enumerate(figures)
                    if abs(g["page"] - t["page"]) == 1 and part_for(g["parts"], s)
                ]
                if len(near) == 1:
                    choices = near
            pairs = []
            for j in choices:
                g = figures[j]
                hit = part_for(g["parts"], s)
                if not hit:
                    continue
                if len(choices) > 1 and not (board and j in fits) and not first["refs"]:
                    if sum(bool(part_for(figures[i]["parts"], s)) for i in choices) > 1:
                        continue
                p = next(p for p in g["parts"] if p["id"] == hit["part_id"])
                x, y, r, b = p["box"]
                axis = hit["axis"]
                seg = [x, (y + b) // 2, r] if axis == "X" else [y, (x + r) // 2, b]
                pairs.append(
                    dict(
                        index=j,
                        page=g["page"],
                        figure=g["figure"],
                        source="Table",
                        table_id=t["id"],
                        symbol=s,
                        value=t["value"],
                        mm=t["mm"],
                        unit=t["unit"],
                        part_id=p["id"],
                        role=p["role"],
                        axis=axis,
                        segment=seg,
                        pixels=hit["pixels"],
                        whole=True,
                        check=bool(re.search(r"\d", s))
                        or (
                            g["page"] != t["page"]
                            and not (first["refs"] or (board and shared and j in fits))
                        ),
                    )
                )
            out.extend(pairs)
    return out


def agreement(row, scale):
    return abs(row["pixels"] - row["mm"] * scale) <= 3 + 0.055 * row["pixels"]


def calibrate_links(rows, item):
    # Never use unresolved values to scale or count the same measurement twice.
    pool = {}
    for row in rows:
        row["status"] = "Cần đơn vị" if not row["mm"] else "Đề xuất"
        if row.get("check"):
            row["status"] = "Kiểm tra vị trí"
        if not row["mm"] or row.get("check"):
            continue
        ident = (
            row["part_id"],
            row["axis"],
            None if row["whole"] else tuple(row["segment"]),
        )
        pool.setdefault(ident, []).append(row)
    eligible = []
    for group in pool.values():
        direct = [v for v in group if v["source"] == "Table"]
        primary = direct or group
        if len({round(v["mm"], 7) for v in primary}) > 1:
            for v in group:
                v["status"] = "Xung đột"
            continue
        eligible.append(primary[0])
        for v in group:
            if v != primary[0]:
                v["status"] = (
                    "Đối chiếu"
                    if abs(v["mm"] / primary[0]["mm"] - 1) < 0.035
                    else "Khác bảng"
                )
    refs = [r for r in eligible if r["pixels"] >= 24]
    direct = [r for r in refs if r["source"] == "Table" and r["whole"]]
    broad = [r for r in refs if r["role"] == "Board"]
    base = direct if len(direct) >= 2 else broad if len(broad) >= 2 else refs
    if len(base) < 2:
        return
    scale = median(v["pixels"] / v["mm"] for v in base)
    good = [v for v in base if agreement(v, scale)]
    if len(good) < 2 or len(good) < 0.65 * len(base):
        return
    scale = median(v["pixels"] / v["mm"] for v in good)
    for v in eligible:
        v["residual_px"] = round(v["pixels"] - scale * v["mm"], 3)
        v["status"] = "Khớp" if agreement(v, scale) else "Lệch tỷ lệ"
    if item["status"] in ("Manual", "Not to scale", "Conflict"):
        return
    if any(
        v["source"] == "Table" and v["status"] in ("Lệch tỷ lệ", "Xung đột")
        for v in rows
    ):
        return
    if item["px_per_mm"] and abs(item["px_per_mm"] / scale - 1) > 0.055:
        return
    if not all(agreement(v, scale) for v in good):
        return
    if len({v["axis"] for v in good}) < 2:
        return
    if not item["px_per_mm"]:
        item["status"] = "Auto • Table" if direct else "Auto • OCR"
        item["notes"].append(
            "Tỷ lệ từ các số đo phù hợp. Kiểm tra trục và bảng trước khi dựng."
        )
        apply_scale(item, scale)
    for row in good:
        row["anchor"] = True


def build(data, out, units=None):
    report = data["dimensions"]
    tables = report["tables"] = collect(data)
    for t in tables:
        patch = report.get("corrections", {}).get(str(t["id"]))
        if patch:
            t.update(patch)
            t["corrected"] = True
        label = f'{t["source"]}-{t["page"]}-{t["table"]}'
        if not t["mm"] and units and units.get(label):
            t["unit"] = units[label]
            t["mm"] = number(str(t["value"]), t["unit"])
    figures = data["geometry"]["figures"]
    from .stages import mapping, details

    links = [
        r for r in table_matches(tables, figures) if "stage" not in figures[r["index"]]
    ]
    for j, g in enumerate(figures):
        if "stage" in g:
            links.extend(mapping(data, j))
            report["figures"][j]["variant"] = dict(
                name=g["stage"]["name"], values=details(data, j)
            )
    groups = defaultdict(list)
    for row in map_arrows(data, out):
        ident = (row["index"], row["axis"], tuple(row["line"]))
        groups[ident].append(row)
    page_units = {}
    for p in data["pages"]:
        m = re.search(
            r"(?:all dimensions (?:are |are given )?in|tat ca kich thuoc tinh bang)\s+(mm|cm|mil|μm)\b",
            clean(p["text"]),
        )
        if m:
            page_units[p["page"]] = m[1]
    for group in groups.values():
        row = min(group, key=lambda v: v["score"])
        row["unit"] = (
            row["unit"]
            or page_units.get(row["page"], "")
            or (units or {}).get(str(row["index"]), "")
        )
        row["mm"] = number(str(row["value"]), row["unit"]) if row["unit"] else None
        row["symbol"] = "OCR"
        links.append(row)
    # A pair of independent paper dimensions can establish otherwise omitted mm.
    for j, item in enumerate(report["figures"]):
        if item.get("status", "").startswith("Auto •"):
            item["status"] = "No reference"
            apply_scale(item, None)
            item["notes"] = [
                note for note in item["notes"] if not note.startswith("Tỷ lệ từ")
            ]
        rows = item["auto_links"] = [v for v in links if v["index"] == j]
        drawing = [r for r in rows if r["source"] == "Drawing"]
        facts = {
            round(v["value"], 4)
            for v in data["equation_analysis"]["facts"]
            if v["page"] == item["page"]
            and v["key"] in ("W", "L", "Wf", "Lf", "Wsub", "Lsub")
        }
        facts.update(
            round(r["mm"], 4) for r in rows if r["source"] == "Table" and r["mm"]
        )
        refs = [r for r in drawing if round(r["value"], 4) in facts and not r["unit"]]
        if len({v["value"] for v in refs}) >= 2 and len({v["axis"] for v in refs}) >= 2:
            ratio = median(r["pixels"] / r["value"] for r in refs)
            if all(abs(r["pixels"] / r["value"] / ratio - 1) < 0.055 for r in refs):
                for r in drawing:
                    if not r["unit"]:
                        r.update(unit="mm", mm=r["value"], inferred=True)
        calibrate_links(rows, item)
    report["unit_choices"] = units or {}
    report["unmapped_ocr"] = [
        i
        for i, v in enumerate(data["math_ocr"]["items"])
        if v["kind"] == "number" and not any(i == r.get("ocr") for r in links)
    ]
    return report


def write_csv(report, out):
    for title, rows, keys in [
        (
            "antenna_variants",
            [
                dict(v, page=f["page"], figure=f["figure"], name=f["variant"]["name"])
                for f in report["figures"]
                if "variant" in f
                for v in f["variant"]["values"]
            ],
            "page figure name role axis mm source raw box",
        ),
        (
            "dimension_tables",
            report.get("tables", []),
            "id page table row column symbol value unit mm source corrected",
        ),
        (
            "automatic_mapping",
            [v for f in report["figures"] for v in f.get("auto_links", [])],
            "page figure source table_id symbol part_id role axis whole segment pixels value unit mm inferred status residual_px anchor",
        ),
    ]:
        with (out / (title + ".csv")).open("w", encoding="utf-8-sig", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=keys.split(), extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
