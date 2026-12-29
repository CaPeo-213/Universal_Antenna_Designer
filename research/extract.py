"""Offline extraction worker. Coordinates in unrotated page points, origin top left."""

import csv
import json
import math
import re
import sys
from pathlib import Path
from .database import digest
from .geometry import analyze_page
from .pdf_panels import join_tiles, caption_rows, panels, perspective
from .dimension_mapping import map_document, write_mapping
from .recognition import recognize
from .dielectrics import analyze

FIG = re.compile(r"^(?:fig(?:ure)?\.?|hình)\s*\d+[a-z]?(?=\W|$)", re.I)
TABLE = re.compile(r"^(?:table|bảng)\s*(?:\d+|[ivxlcdm]+)\b", re.I)
SECTION = re.compile(
    r"^(?:(?:[IVXLC]+|\d+(?:\.\d+)*)[.)]?\s+)?(abstract|introduction|background|related work|antenna (?:geometry|design|configuration)|design(?: methodology)?|method(?:s|ology)?|simulation(?: results)?|measurements?|results(?: and discussion)?|discussion|conclusions?|references|tóm tắt|giới thiệu|thiết kế(?: anten)?|phương pháp|kết quả|kết luận|tài liệu tham khảo)\b",
    re.I,
)
EQUATION = re.compile(r"(?:[=≈∑∫≤≥]|[+×÷−√].*\(\d+\)\s*$)")


def classify(s):
    if re.search(
        r"top[- ](?:layer|view)|bottom[- ]layer|front,? and .*back views|cấu trúc anten",
        s,
        re.I,
    ):
        return "Geometry"
    if re.search(
        r"far[ -]?fi(?:eld|e)|electric field|magnetic field|s[- ]?parameters?|s(?:nn|mn)|reflect(?:ion)?\b|radiations?|efficiencies|ecc and|current densit|current distributions|sar analysis|s\s*[_\(]?\s*1[, ]?1|return loss|vswr|radiation pattern|gain|efficiency|simulated|measured|bức xạ|độ lợi|impedance|reflection coefficient",
        s,
        re.I,
    ):
        return "Results"
    if re.search(
        r"geometr|dimension|structure|configuration|layout|top view|side view|feed|prototype|patch|substrate|cấu trúc|kích thước",
        s,
        re.I,
    ):
        return "Geometry"
    return "Other"


def bbox(rect):
    return [round(v, 3) for v in rect]


def union(rs):
    return [
        min(r[0] for r in rs),
        min(r[1] for r in rs),
        max(r[2] for r in rs),
        max(r[3] for r in rs),
    ]


def overlap(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(
        0, min(a[3], b[3]) - max(a[1], b[1])
    )


def area(r):
    return max(0, r[2] - r[0]) * max(0, r[3] - r[1])


def caption(box, items, above=False):
    candidates = []
    for line in items:
        b = line["bbox"]
        if b[2] < box[0] or b[0] > box[2]:
            continue
        gap = box[1] - b[3] if above else b[1] - box[3]
        if -9 <= gap <= 65:
            candidates.append((abs(gap), line["text"]))
    return min(candidates)[1] if candidates else ""


def safe_csv(text):
    s = str(text or "")
    return (
        "'" + s
        if s.lstrip().startswith(("=", "+", "-", "@"))
        and not re.fullmatch(r"[-+]?\d+(?:[.,]\d+)?", s.strip())
        else s
    )


def aligned(lines):
    """Conservative fallback for rows of short cells with stable left edges."""
    rows = []
    for item in sorted(lines, key=lambda x: x["bbox"][1]):
        if not rows or abs(rows[-1][0]["bbox"][1] - item["bbox"][1]) > 3:
            rows.append([])
        rows[-1].append(item)
    run = []

    def emit():
        from .dimension_tables import read_table

        short = (
            len(run) == 2
            and len(read_table([[c["text"] for c in row] for row in run])) >= 2
        )
        if (len(run) >= 3 or short) and any(
            re.search(r"\d", cell["text"]) for row in run for cell in row
        ):
            return [
                (
                    union([c["bbox"] for row in run for c in row]),
                    [[c["text"] for c in row] for row in run],
                    "aligned",
                )
            ]
        return []

    for row in rows:
        row.sort(key=lambda x: x["bbox"][0])
        ok = (
            2 <= len(row) <= 14
            and all(len(x["text"]) <= 48 for x in row)
            and all(b["bbox"][0] - a["bbox"][2] >= 4 for a, b in zip(row, row[1:]))
        )
        if run and (
            not ok
            or len(run[0]) != len(row)
            or row[0]["bbox"][1] - run[-1][0]["bbox"][3] > 25
            or any(abs(x["bbox"][0] - y["bbox"][0]) > 10 for x, y in zip(row, run[0]))
        ):
            yield from emit()
            run = []
        if ok:
            run.append(row)
    yield from emit()


def snapshot(page, r, path):
    import pymupdf as pdf

    clip = pdf.Rect(r) & page.rect
    if clip.is_empty:
        raise ValueError("Invalid crop")
    scale = min(
        2.5, 3200 / max(clip.width, clip.height), math.sqrt(6000000 / area(clip))
    )
    page.get_pixmap(
        matrix=pdf.Matrix(scale, scale), clip=clip, alpha=False, annots=False
    ).save(str(path))


def extract_page(page, out):
    import pymupdf as pdf

    num = page.number + 1
    angle = page.rotation
    if angle:
        page.set_rotation(0)
    bounds = page.rect
    prefix = f"p{num:04d}"
    lines = []
    blocks = []
    for block in page.get_text(
        "dict", flags=pdf.TEXTFLAGS_DICT & ~pdf.TEXT_PRESERVE_IMAGES, sort=True
    )["blocks"]:
        parts = []
        for line in block.get("lines", []):
            text = "".join(span["text"] for span in line["spans"]).strip()
            if not text:
                continue
            parts.append(text)
            lines.append(dict(text=text, bbox=bbox(line["bbox"])))
        if parts:
            blocks.append(dict(text="\n".join(parts), bbox=bbox(block["bbox"])))
    text = "\n\n".join(b["text"] for b in blocks)
    from .equations import read_rows

    result = dict(
        math_source=read_rows(page, lines, out),
        page=num,
        rotation=angle,
        size_pt=[bounds.width, bounds.height],
        text=text,
        blocks=blocks,
        tables=[],
        figures=[],
        sections=[],
        equations=[],
        captions=[],
        warnings=[],
    )
    if not text:
        result["warnings"].append("No text layer detected. OCR required for text.")
    combined = list(caption_rows(lines))
    for line in combined:
        s = line["text"]
        if FIG.match(s) or TABLE.match(s):
            result["captions"].append(
                dict(line, kind="figure" if FIG.match(s) else "table")
            )
        elif SECTION.match(s) and (
            len(s) <= 95 or s.lower().startswith(("abstract", "tóm tắt"))
        ):
            result["sections"].append(line)
        elif EQUATION.search(s) and len(s) <= 160:
            result["equations"].append(line)

    def caps(kind):
        return [x for x in result["captions"] if x["kind"] == kind]

    candidates = []
    try:
        for t in page.find_tables(strategy="lines_strict").tables:
            if t.row_count >= 2 and t.col_count >= 2:
                data = [[str(cell or "") for cell in row] for row in t.extract()]
                if sum(bool(c.strip()) for row in data for c in row) >= 3:
                    candidates.append((bbox(t.bbox), data, "grid"))
    except Exception as exc:
        result["warnings"].append("Grid detection: " + str(exc))
    candidates.extend(aligned(lines))
    for box, data, method in candidates:
        if any(
            overlap(box, x["bbox"]) > 0.45 * min(area(box), area(x["bbox"]))
            for x in result["tables"]
        ):
            continue
        name = f"{prefix}_table_{len(result['tables']) + 1:02d}"
        with (out / (name + ".csv")).open("w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows([[safe_csv(c) for c in row] for row in data])
        result["tables"].append(
            dict(
                bbox=box,
                rows=data,
                method=method,
                caption=caption(box, caps("table"), True)
                or caption(box, caps("table")),
                csv=name + ".csv",
            )
        )
    images = join_tiles([(i["bbox"], "raster") for i in page.get_image_info()])
    try:
        paths = page.get_drawings()
        if len(paths) <= 2500:
            images.extend(
                (r, "vector")
                for r in page.cluster_drawings(
                    drawings=paths, x_tolerance=5, y_tolerance=5
                )
            )
        else:
            result["warnings"].append(
                "Complex vector graphics. Review the original page."
            )
    except Exception as exc:
        result["warnings"].append("Vector detection: " + str(exc))
    for raw, kind in sorted(images, key=lambda pair: -area(pair[0])):
        rect = pdf.Rect(raw) & bounds
        if rect.is_empty or rect.width < 42 or rect.height < 32:
            continue
        # Keep a margin around standalone paths to retain the exterior of
        # tightly cropped rectangular and circular vector drawings.
        if kind == "vector":
            inside = [p for p in paths if rect.contains(p["rect"])]
            if 1 <= len(inside) <= 2 and area(rect) < 0.75 * area(bounds):
                rect = (rect + (-3, -3, 3, 3)) & bounds
        box = bbox(rect)
        if any(
            overlap(box, x["bbox"]) > 0.65 * area(box)
            for x in result["tables"] + result["figures"]
        ):
            continue
        if len(result["figures"]) >= 50:
            result["warnings"].append("Figure limit reached (50/page).")
            break
        cap = caption(box, caps("figure")) or caption(box, caps("figure"), True)
        category = classify(cap)
        if area(box) > 0.85 * area(bounds):
            if kind == "vector" or text:
                continue
            category = "Scan"
        file = f"{prefix}_figure_{len(result['figures']) + 1:02d}.png"
        try:
            snapshot(page, box, out / file)
        except Exception as exc:
            result["warnings"].append("Crop failed: " + str(exc))
            continue
        result["figures"].append(
            dict(bbox=box, method=kind, caption=cap, category=category, png=file)
        )
    for fig in list(result["figures"]):
        try:
            views = panels(fig, out)
            if not views or len(result["figures"]) + len(views) > 50:
                continue
            fig["multi"] = True
            for i, (box, role) in enumerate(views, 1):
                name = f"{prefix}_figure_{len(result['figures'])+1:02d}.png"
                snapshot(page, box, out / name)
                result["figures"].append(
                    dict(
                        bbox=box,
                        method="panel",
                        caption=fig["caption"],
                        category="Geometry",
                        png=name,
                        side=role,
                        panel=i,
                    )
                )
        except (ValueError, OSError, RuntimeError) as exc:
            result["warnings"].append(str(exc))
    from .stages import detect
    import subprocess

    try:
        detect(page, result, out)
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as exc:
        result["warnings"].append("Stage OCR: " + str(exc))
    return result


def run(source, out, progress=None):
    import pymupdf as pdf

    source = Path(source).resolve(strict=True)
    out = Path(out)
    if source.suffix.lower() != ".pdf":
        raise ValueError("Choose a PDF")
    fingerprint = digest(source)
    data = dict(
        schema="uad.extract.1",
        file=source.name,
        sha256=fingerprint,
        coordinates="PDF points, unrotated, top left; pages start at 1",
        geometry=dict(
            schema="uad.geometry.1",
            file=source.name,
            sha256=fingerprint,
            coordinates="x0,y0,x1,y1 in analysis pixels, right/bottom exclusive. "
            "pdf_box uses unrotated PDF points. No physical scale.",
            figures=[],
        ),
        pages=[],
    )
    from . import math_ocr

    ocr = data["math_ocr"] = dict(
        available=bool(math_ocr.executable()), sha256=fingerprint, items=[], warnings=[]
    )
    with pdf.open(str(source)) as doc:
        if not doc.is_pdf or not doc.page_count:
            raise ValueError("Invalid PDF")
        if doc.needs_pass:
            raise ValueError("Password-protected PDF")
        if not doc.permissions & pdf.PDF_PERM_COPY:
            raise ValueError("PDF copying is restricted")
        title = (doc.metadata or {}).get("title") or ""
        out.mkdir(parents=True, exist_ok=False)
        with (out / "text.txt").open("w", encoding="utf-8") as txt:
            for i in range(doc.page_count):
                p = extract_page(doc[i], out)
                if not i:
                    lead = data["lead"] = recognize([p], title).get("focus", "")
                for candidate in p["figures"]:
                    if candidate["category"] == "Results":
                        continue
                    cap = candidate["caption"]
                    if lead.startswith("Quang tử") and not re.search(
                        r"antenna (?:layout|geometry|structure)", cap, re.I
                    ):
                        candidate["review"] = "Quang tử • kiểm tra thủ công"
                    elif candidate.get("multi"):
                        continue
                    elif candidate["method"] in ("raster", "mosaic") and (
                        (not cap and len(p["text"]) > 500)
                        or (
                            re.search(r"configuration|structure|layout", cap, re.I)
                            and not re.search(
                                r"top|bottom|front|back|planar", cap, re.I
                            )
                            and perspective(out / candidate["png"])
                        )
                        or re.search(
                            r"perspective|isometric|3[- ]?d view|fabricated|prototype photo|sar |3d.radiation|radiation|evaluation and|measurements|efficien|current |setup|spectrum",
                            cap,
                            re.I,
                        )
                    ):
                        candidate["review"] = "Ảnh hoặc đồ thị • xác nhận vùng vẽ"
                    elif (
                        candidate["method"] == "vector"
                        and not cap
                        and p["text"]
                        and candidate["bbox"][3] - candidate["bbox"][1] < 80
                        and len(p["text"]) > 500
                    ):
                        candidate["review"] = "Khung văn bản • kiểm tra thủ công"
                data["geometry"]["figures"].extend(analyze_page(p, out))
                try:
                    math_ocr.analyze_page(doc[i], p, out, ocr)
                except (
                    ValueError,
                    RuntimeError,
                    OSError,
                    IndexError,
                    ArithmeticError,
                ) as exc:
                    ocr["warnings"].append(f"Trang {i+1} • {exc}")
                from .paired_layers import add_numbers

                add_numbers(p, ocr, out)
                from .contrast_ocr import analyze_native

                try:
                    analyze_native(doc[i], p, out, ocr)
                except (OSError, ValueError, RuntimeError, ArithmeticError) as exc:
                    ocr["warnings"].append(f"P{i+1} • OCR: {exc}")
                data["pages"].append(p)
                txt.write(f"--- Page {i + 1} ---\n{p['text']}\n\n")
                if progress:
                    progress(i + 1, doc.page_count)
        from .paired_layers import pair, named_pairs

        try:
            named_pairs(data, out)
            pair(data, doc, out)
        except (ValueError, RuntimeError, OSError) as exc:
            ocr["warnings"].append("DGS: " + str(exc))
    if digest(source) != fingerprint:
        raise ValueError("Source changed during extraction")
    from .vector_geometry import preview

    for view in data["geometry"]["figures"]:
        preview(view, out)
    data["dimensions"] = map_document(data)
    (out / "geometry.json").write_text(
        json.dumps(data["geometry"], ensure_ascii=False, indent=2, allow_nan=False),
        encoding="utf-8",
    )
    data["dielectrics"] = analyze(data["pages"])
    (out / "materials.json").write_text(
        json.dumps(
            dict(
                schema="uad.materials.1",
                file=source.name,
                sha256=fingerprint,
                **data["dielectrics"],
            ),
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        ),
        encoding="utf-8",
    )
    data["recognition"] = recognize(data["pages"], title)
    from .equations import extract as read_equations, solve

    report = data["equation_analysis"] = read_equations(data)
    from .automatic_mapping import build

    build(data, out)
    write_mapping(data["dimensions"], out)
    for t in data["dimensions"]["tables"]:
        if t["source"] == "PDF" and t["mm"]:
            symbol = {
                "Wp": "W",
                "Lp": "L",
                "hsub": "h",
                "Wb": "Wsub",
                "Lb": "Lsub",
            }.get(t["symbol"], t["symbol"])
            if symbol not in ("x", "y", "t"):
                report["facts"].append(
                    dict(
                        key=symbol,
                        value=t["mm"],
                        page=t["page"],
                        text=f'Table {t["table"]} • ' + t["evidence"],
                        rank=5,
                    )
                )
    report["solution"] = solve(report)
    math_ocr.summarize(ocr, report)
    math_ocr.save(out, ocr)
    for item in data["pages"]:
        item.pop("math_source", None)
    (out / "equations.json").write_text(
        json.dumps(
            dict(sha256=fingerprint, **report),
            ensure_ascii=False,
            allow_nan=False,
            indent=2,
        ),
        encoding="utf8",
    )
    (out / "antenna_type.json").write_text(
        json.dumps(
            dict(file=source.name, sha256=fingerprint, **data["recognition"]),
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (out / "extraction.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False),
        encoding="utf-8",
    )
    return data


if __name__ == "__main__":
    try:
        run(
            sys.argv[1],
            sys.argv[2],
            lambda i, n: print(f"UAD_PROGRESS {i} {n}", flush=True),
        )
    except Exception as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
