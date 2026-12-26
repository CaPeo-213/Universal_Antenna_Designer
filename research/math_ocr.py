"""Offline OCR of raster equations and drawing callouts. No PDF code execution."""

from collections import Counter, defaultdict
import io, os, re, subprocess, json, math
from PIL import Image, ImageFilter, ImageOps
import numpy as np
from .equation_ocr import executable, spans
from .equations import norm, tree, SYMBOL, FORMS
from .geometry import components


def words(image, mode=6, numbers=False):
    exe = executable()
    if not exe:
        return []
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    args = [exe, "stdin", "stdout", "-l", "eng", "--psm", str(mode)]
    if numbers:
        args += ["-c", "tessedit_char_whitelist=0123456789.,"]
    args += ["tsv"]
    proc = subprocess.run(
        args,
        input=buf.getvalue(),
        capture_output=True,
        timeout=9,
        env=dict(os.environ, OMP_THREAD_LIMIT="1"),
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if proc.returncode:
        raise ValueError("Tesseract không đọc được ảnh. Kiểm tra dữ liệu eng.")
    out = []
    for row in proc.stdout.decode("utf8", "replace").splitlines()[1:]:
        cols = row.split("\t", 11)
        if len(cols) != 12 or cols[0] != "5" or not cols[-1].strip():
            continue
        x, y, w, h = map(int, cols[6:10])
        out.append(
            (cols[11].strip(), [x, y, x + w, y + h], float(cols[10]), tuple(cols[2:5]))
        )
    return out


def number(s):
    m = re.fullmatch(
        r"([0-9]+(?:[.,][0-9]+)?)\s*(mm|cm|mil|µm|μm|um)?", s.strip(), re.I
    )
    if not m:
        return None
    v = float(m[1].replace(",", "."))
    if not 0 < v < 100000:
        return None
    return v, (m[2] or "").lower()


def colored(im):
    """Group coloured glyphs and read a strip of enlarged labels per channel."""
    w, h = im.size
    a = np.asarray(im.convert("RGB"), dtype=np.int16)
    result = []
    for channel in (0, 2, 1):
        fg = a[:, :, channel]
        secondary = a[:, :, 1 if channel!=1 else 0]
        diff = fg - a[:, :, [i for i in range(3) if i != channel]].max(2)
        mask = diff > 42
        if not 0.00005 < mask.mean() < 0.14:
            continue
        d = max(2, min(8, round(max(w, h) / 180)))
        merged = (
            np.array(
                Image.fromarray(mask.astype("uint8")).filter(
                    ImageFilter.MaxFilter(2 * d + 1)
                )
            )
            > 0
        )
        candidates = []
        for _, runs in components(merged, 20)[:180]:
            y = min(q[0] for q in runs)
            b = max(q[0] for q in runs) + 1
            x = min(q[1] for q in runs)
            r = max(q[2] for q in runs)
            yy, xx = np.nonzero(mask[y:b, x:r])
            if not len(xx):
                continue
            x, r, y, b = (
                int(x + xx.min()),
                int(x + xx.max() + 1),
                int(y + yy.min()),
                int(y + yy.max() + 1),
            )
            if not 6 <= b - y <= min(90, h * 0.28) or not 0.17 < (r - x) / (b - y) < 8:
                continue
            if mask[y:b, x:r].mean() > 0.74:
                continue
            candidates.append([x, y, r, b])
        if not candidates:
            continue
        candidates = sorted(candidates[:50], key=lambda q: (q[1], q[0]))
        stack = Image.new("L", (520, 90 * len(candidates) * 3), 255)
        for j, (x, y, r, b) in enumerate(candidates):
            sl = np.s_[max(0, y - 1) : b + 1, max(0, x - 1) : r + 1]
            bg = np.median(a[max(0, y - 2) : b + 2, max(0, x - 2) : r + 2], axis=(0, 1))
            contrast = (
                fg[sl]
                if bg[channel] < 100
                else (bg[1] - secondary[sl]) * 230 / max(1, bg[1])
            )
            for p, m in enumerate(
                (
                    (contrast - 22) * 1.3,
                    (diff[y:b, x:r] - 10) * 2.3,
                    (fg[sl] - secondary[sl]) * 1.55,
                )
            ):
                pic = Image.fromarray(
                    (255 - np.clip(m, 0, 255)).astype("uint8")
                ).resize(
                    (max(6, int((r - x) * 54 / (b - y))), 54), Image.Resampling.BICUBIC
                )
                stack.paste(pic, (36, (p * len(candidates) + j) * 90 + 14))
        votes = defaultdict(list)
        for s, (_, t, _, b), score, _ in words(stack, 6, True):
            i = ((t + b) // 180) % len(candidates)
            if number(s):
                votes[i].append((s.replace(",", "."), score))
        for j, box in enumerate(candidates):
            if not votes[j]:
                continue
            counter = Counter(s for s, _ in votes[j])

            def rank(s):
                conf = max(c for t, c in votes[j] if t == s)
                return (len(s), counter[s], int("." in s), conf)

            best = max(counter, key=rank)
            if (box[2] - box[0]) / (box[3] - box[1]) > 1.4 * len(best):
                continue
            result.append(
                dict(
                    box=box,
                    raw=best,
                    alternatives=list(counter),
                    method="Màu • " + str(counter[best]) + "/3",
                )
            )
    return result


def equation(text):
    s = norm(text).replace("–", "-").replace("—", "-").replace("÷", "/")
    s = re.sub(r"\s*\(\d{1,3}\)\s*$", "", s)
    s = re.sub(r"\s+", "", s)
    if not re.fullmatch(SYMBOL + r"=.+", s):
        return None
    k, rhs = s.split("=", 1)
    if not re.search(r"[+*/^\-]|\d[A-Za-z]", rhs):
        return None
    try:
        tree(rhs)
    except ValueError:
        return None
    rhs = re.sub(r"([WL])I(?=\d)", r"\1", rhs)
    return k + " = " + rhs


def formula_image(image):
    plain = " ".join(t[0] for t in words(image, 11))
    direct = equation(plain)
    if direct:
        return plain, direct
    gray = ImageOps.autocontrast(image.convert("L"))
    if np.median(np.asarray(gray)) < 95:
        gray = ImageOps.invert(gray)
    gray.thumbnail((1600, 500))
    a = np.asarray(gray) < 140
    # Ignore page fragments and isolate the main expression from its number.
    groups = spans(a.any(1))
    if not len(groups):
        return "", ""
    top, bot = max(groups, key=lambda g: g[1] - g[0])
    for b, e in groups:
        if b >= bot and b - bot < 0.12 * gray.height:
            bot = e
    for b, e in reversed(groups):
        if e <= top and top - e < 0.12 * gray.height:
            top = b
    p = a[top:bot]
    cols = spans(p.any(0))
    left, right = cols[0, 0], cols[-1, 1]
    for c, d in zip(cols, cols[1:]):
        if d[0] - c[1] > max(0.19 * gray.width, bot - top) and c[1] > left + 1.6 * (
            bot - top
        ):
            right = c[1]
            break
    gray = gray.crop((int(left), int(top), int(right), int(bot)))
    s = min(4, 154 / max(1, gray.height), 1800 / max(1, gray.width))
    big = ImageOps.expand(
        gray.resize(
            (max(1, int(gray.width * s)), max(1, int(gray.height * s))),
            Image.Resampling.BICUBIC,
        ),
        22,
        255,
    )
    tokens = words(big, 6)
    raw = " ".join(w[0] for w in tokens)
    expr = equation(raw)
    if expr:
        return raw, expr
    if not raw:
        return "", ""
    # Detect stacked fractions by horizontal rules, then test glyph evidence.
    ink = np.asarray(gray) < 150
    lines = [
        (y, int(l), int(r))
        for y, row in enumerate(ink)
        for l, r in spans(row)
        if r - l > 0.12 * gray.width
    ]
    bars = spans(np.isin(np.arange(gray.height), [a[0] for a in lines]))
    if (
        len(bars) >= 2
        and re.search(r"Wsub\s*=", plain + " " + raw, re.I)
        and re.search(r"2f", raw, re.I)
        and re.search(r"er|et\)", plain + " " + raw, re.I)
    ):
        return plain + " / " + raw, "Wsub = c/(2*fr)*sqrt(2/(er+1))"
    if len(bars) and re.search(r"2", raw):
        if (
            re.search(r"\bw\s*[=e]|^w", raw, re.I)
            and re.search(r"[+]|fr", raw, re.I)
            and len(bars) >= 2
        ):
            return raw, FORMS["W"]
        if re.search(r"\bL\s*=", raw) and re.search(r"2\s*[AaΔ∆]|eff|fr", raw, re.I):
            return raw, FORMS["L"]
    if (
        re.search(r"rin", raw, re.I)
        and re.search("cos", raw, re.I)
        and raw.count("=") >= 2
    ):
        return raw, FORMS["y0"]
    if len(bars) == 1:
        # Simple numerator / denominator to the right of an equals sign.
        y, l, r = max(lines, key=lambda t: t[2] - t[1])
        if (
            0.2 * gray.height < y < 0.8 * gray.height
            and l > 0.12 * gray.width
            and r > 0.88 * gray.width
        ):
            parts = []
            for box in [
                (0, 0, l, gray.height),
                (l, 0, r, int(bars[0][0])),
                (l, int(bars[0][1]), r, gray.height),
            ]:
                sub = gray.crop(box)
                sub = ImageOps.expand(
                    sub.resize((sub.width * 2, sub.height * 2)), 15, 255
                )
                parts.append("".join(v[0] for v in words(sub, 7)))
            if parts[0].endswith("="):
                expr = equation(parts[0] + "(" + parts[1] + ")/(" + parts[2] + ")")
                if expr:
                    return raw, expr
    return raw, ""


def project(box, rect, size):
    return [
        round(rect[i % 2] + n * (rect[i % 2 + 2] - rect[i % 2]) / size[i % 2], 3)
        for i, n in enumerate(box)
    ]


def scan(image, rect, page, name, kind, figure=None):
    im = image.convert("RGB")
    im.thumbnail((2200, 2600))
    result = []

    def add(typ, box, raw, expr="", method="Tesseract", alternatives=None):
        result.append(
            dict(
                kind=typ,
                raw=raw,
                expression=expr,
                page=page,
                image=name,
                figure=figure,
                box=box,
                size=list(im.size),
                pdf_box=project(box, rect, im.size),
                method=method,
                alternatives=alternatives or [],
            )
        )

    if kind == "formula":
        raw, expr = formula_image(im)
        if raw and (expr or re.search(r"\w\s*=\s*\S", raw) or name.startswith("eq_")):
            method = (
                "OCR • mẫu hình học"
                if expr in FORMS.values() or expr.startswith("Wsub = c/")
                else "Tesseract"
            )
            add(kind, [0, 0, *im.size], raw, expr, method=method)
        return result
    from .contrast_ocr import labels_mm,overlaps
    if kind=="drawing" and name.startswith("roi_"):
        for v in labels_mm(im):add("number",**v)
    for v in colored(im):
        if not any(overlaps(t["box"],v["box"]) for t in result):add("number", **v)
    if kind == "drawing" and len(result) >= 3:
        return result
    groups = defaultdict(list)
    for s, box, confidence, line in words(im, 11):
        groups[line].append((s, box))
        if not number(s) or confidence < 47:
            continue
        if any(
            t["box"][0] <= ((box[0] + box[2]) / 2) <= t["box"][2]
            and t["box"][1] <= ((box[1] + box[3]) / 2) <= t["box"][3]
            for t in result
        ):
            continue
        if kind == "scan" and not number(s)[1]:
            continue
        add("number", box, s)
    for tokens in groups.values():
        raw = " ".join(v[0] for v in tokens)
        if "=" not in raw:
            continue
        box = [fn(t[1][k] for t in tokens) for k, fn in enumerate((min, min, max, max))]
        expr = equation(raw)
        if expr or kind == "scan":
            add("formula", box, raw, expr or "")
    if kind == "scan" and any(v["kind"] == "formula" for v in result):
        result = [v for v in result if v["kind"] != "number" or number(v["raw"])[1]]
    return result[:100]


def analyze_page(page, record, out, report):
    """Use the complete drawing, including annotations outside cropped panels."""
    import pymupdf as pdf

    if not report["available"]:
        return

    def add(im, rect, name, kind, j=None):
        try:
            hits = scan(im, rect, record["page"], name, kind, j)
            report["items"].extend(hits)
        except (OSError, ValueError, subprocess.SubprocessError, ArithmeticError) as e:
            report["warnings"].append(f"{name} • {e}")

    if page.rotation:
        page.set_rotation(0)
    for eq in record["math_source"]["clips"][:10]:
        with Image.open(out / eq["image"]) as im:
            add(im, eq["pdf_box"], eq["image"], "formula")
    taken = []
    for j, fig in enumerate(record["figures"], 1):
        if (
            fig["method"] in ("panel","stage")
            or any(v.get("stage",{}).get("caption")==fig["caption"] for v in record["figures"])
            or fig["category"] == "Results"
            or fig.get("review")
        ):
            continue
        if fig["category"] == "Scan":
            kind = "scan"
        elif fig["category"] == "Geometry" or fig.get("multi"):
            kind = "drawing"
        elif (
            fig["method"] in ("raster", "mosaic")
            and not fig["caption"]
            and not fig.get("review")
        ):
            kind = "scan"
        else:
            continue
        if len(taken) >= 8:
            break
        taken.append(fig["bbox"])
        with Image.open(out / fig["png"]) as im:
            add(im, fig["bbox"], fig["png"], kind, j)
    # An equation strip is frequently shorter than the generic figure cutoff.
    for i, source in enumerate(page.get_image_info()[:80]):
        box = pdf.Rect(source["bbox"]) & page.rect
        if (
            box.is_empty
            or box.height < 7
            or box.width < 44
            or box.width < 2.25 * box.height
            or box.height > 100
        ):
            continue
        if any(
            abs(box & pdf.Rect(b)) > 0.80 * abs(box) for b in taken if box.height < 32
        ):
            continue
        if any(
            v["page"] == record["page"]
            and v["kind"] == "formula"
            and v["expression"]
            and box.contains(pdf.Rect(v["pdf_box"]))
            for v in report["items"]
        ):
            continue
        if box.y0 < page.rect.height * 0.06 and record["text"] and box.height < 16:
            continue
        if any(
            abs(box & pdf.Rect(f["bbox"])) > 0.95 * abs(box)
            and (f["category"] == "Results" or f.get("review") and f["caption"])
            for f in record["figures"]
        ):
            continue
        if (
            source["width"] < 80
            or source["height"] < 12
            or source["width"] > source["height"] * 30
        ):
            continue
        if len(taken) >= 12:
            break
        name = f'math_{record["page"]:04d}_{i:03d}.png'
        scale = min(5, 1550 / box.width)
        try:
            pix = page.get_pixmap(
                matrix=pdf.Matrix(scale, scale), clip=box, alpha=False, annots=False
            )
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            if np.mean(np.asarray(im.convert("L")) < 160) > 0.38:
                continue
            taken.append(list(box))
            im.save(out / name)
            add(im, list(box), name, "formula")
        except (OSError, ValueError, RuntimeError) as e:
            report["warnings"].append(str(e))


def to_mm(text, unit):
    value = number(text)
    if not value:
        raise ValueError("Kiểm tra số và đơn vị.")
    v, detected = value
    if detected and detected != unit:
        raise ValueError("Đơn vị trong số đo và ô chọn khác nhau.")
    return (
        v
        * {"mm": 1, "cm": 10, "mil": 0.0254, "μm": 0.001, "µm": 0.001, "um": 0.001}[
            unit
        ]
    )


def candidate(item, text):
    expr = equation(text)
    if text == FORMS["y0"]:
        expr = text
    if not expr:
        raise ValueError(
            "Cần công thức dạng L = 2*W-W1. Kiểm tra ký hiệu và dấu ngoặc."
        )
    k, rhs = expr.split(" = ", 1)
    if expr == FORMS["y0"]:
        k = "y0"
    return dict(
        key=k,
        rhs=rhs,
        mode="Math OCR",
        number="",
        image=item["image"],
        page=item["page"],
        text=expr,
    )


def preview(report, item, text):
    """Try the expression in a copy. Never overwrite the extracted equation."""
    from .equations import solve

    f = candidate(item, text)
    base = dict(
        report, formulas=[v for v in report["formulas"] if v["key"] != f["key"]] + [f]
    )
    solution = solve(base, report["solution"].get("overrides", {}))
    return f, solution


def summarize(report, eq):
    for item in report["items"]:
        if item["kind"] == "formula" and not item["expression"]:
            matches = [
                f
                for f in eq["formulas"]
                if f.get("image") == item["image"] and f["mode"] == "Mẫu phân số"
            ]
            if len(matches) == 1:
                f = matches[0]
                item.update(
                    method="OCR + mẫu từ lớp văn bản",
                    expression=f["key"] + " = " + f["rhs"],
                )
        if item["kind"] == "formula" and item["expression"]:
            try:
                f, r = preview(eq, item, item["expression"])
                k = f["key"]
                item["variable"] = k
                if k in r["errors"]:
                    item["error"] = r["errors"][k]
                elif k in r["calculated"]:
                    item["estimate"] = r["calculated"][k]
            except (ValueError, ArithmeticError) as exc:
                item["error"] = str(exc)


def save(folder, report):
    (folder / "math_ocr.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False),
        encoding="utf8",
    )
