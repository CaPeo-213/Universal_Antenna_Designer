"""PDF-native text, foreground separation and rotation-aware number recognition."""

import re
import numpy as np
from PIL import Image, ImageFilter
from .geometry import components
from .equation_ocr import spans


def masks(image):
    rgb = np.asarray(image.convert("RGB"), dtype=np.int16)
    # Saturation independent of hue, then channel-wise distance to the local field.
    chroma = np.ptp(rgb, axis=2)
    if 0.00002 < (chroma > 74).mean() < 0.25:
        yield chroma > 74, np.clip(255 - chroma * 1.4, 0, 255).astype("uint8")
    bg = np.asarray(
        image.convert("RGB").filter(
            ImageFilter.BoxBlur(max(5, min(26, min(image.size) // 18)))
        ),
        dtype=np.int16,
    )
    contrast = np.max(abs(rgb - bg), axis=2)
    for level in (84, 44):
        a = contrast > level
        if 0.00001 < a.mean() < 0.28:
            yield a, np.clip(255 - contrast * 1.65, 0, 255).astype("uint8")
    light = np.asarray(image.convert("L"))
    for a in (light < 112, light > 151):
        if 0.00001 < a.mean() < 0.28:
            yield a, light if a[0, 0] == (light[0, 0] < 112) else 255 - light


def digits(a):
    from .local_digits import bank, glyphs

    samples, answers = bank()
    h, w = a.shape
    tokens = []
    for x, k, pic in glyphs(a):
        if k == ".":
            tokens.append((".", 0))
            continue
        loss = ((samples - pic / 255.0) ** 2).mean((1, 2))
        i = int(loss.argmin())
        if loss[i] > 0.16:
            return None
        tokens.append((answers[i], loss[i]))
    s = "".join(v[0] for v in tokens)
    if not re.fullmatch(r"\d{1,4}(?:\.\d{1,4})?", s) or float(s) == 0:
        return None
    return s, float(np.mean([t[1] for t in tokens]))


def with_unit(a):
    h, w = a.shape
    cuts = spans(a.any(0))
    for (_, end), (start, _) in zip(cuts, cuts[1:]):
        if start - end < 0.18 * h or not 1.1 * h < w - start < 3.1 * h:
            continue
        unit = a[:, start:]
        # Two similar lower-case m's with shorter ascenders than digits.
        if not 0.4 * h <= unit.any(1).sum() <= 0.96 * h:
            continue
        halves = np.array_split(unit, 2, axis=1)
        if min(t.mean() for t in halves) < 0.14:
            continue
        if (
            min(
                np.mean(
                    halves[0][:, : unit.shape[1] // 2]
                    != np.roll(halves[1], shift, axis=1)
                )
                for shift in range(-3, 4)
            )
            > 0.32
        ):
            continue
        if len(spans(unit[int(h * 0.74)])) < 4:
            continue
        val = digits(a[:, :end])
        if val:
            return val


def overlaps(a, b):
    x, y, r, t = a
    l, u, v, w = b
    return max(0, min(r, v) - max(x, l)) * max(0, min(t, w) - max(y, u)) > 0.55 * min(
        (r - x) * (t - y), (v - l) * (w - u)
    )


def labels_mm(im):
    from .stages import labels

    result = []
    for mask, _ in masks(im):
        try:
            boxes = list(labels(mask, 1.65))[:70]
        except ValueError:
            continue
        for box in boxes:
            x, y, r, b = box
            a = mask[y:b, x:r]
            for rot in ((1, -1) if b - y > r - x else (0,)):
                hit = with_unit(np.rot90(a, rot))
                if not hit:
                    continue
                val, loss = hit
                prior = next((v for v in result if overlaps(v["box"], box)), None)
                if prior and prior["loss"] <= loss:
                    continue
                if prior:
                    result.remove(prior)
                result.append(
                    dict(
                        box=list(box),
                        raw=val + " mm",
                        loss=loss,
                        method="OCR tương phản • kiểm tra mm",
                    )
                )
    for v in result:
        v.pop("loss")
    return result


def embedded(page, fig, idx, size):
    from .math_ocr import number
    import pymupdf as pdf

    rect = pdf.Rect(fig["bbox"])
    rows = []
    for line in (
        line
        for block in page.get_text("dict", clip=rect, flags=0)["blocks"]
        for line in block.get("lines", [])
    ):
        raw = "".join(s["text"] for s in line["spans"]).strip()
        found = number(raw)
        if not found:
            continue
        if not found[1] and (
            found[0] > 1000
            or not re.search(
                r"geometry|layout|dimension|kích thước", fig["caption"], re.I
            )
        ):
            continue
        box = list(pdf.Rect(line["bbox"]) & rect)
        if box[0] >= box[2] or box[1] >= box[3]:
            continue
        xy = [
            round((n - rect[i % 2]) * size[i % 2] / (rect.width, rect.height)[i % 2])
            for i, n in enumerate(box)
        ]
        rows.append(
            dict(
                kind="number",
                page=page.number + 1,
                image=fig["png"],
                figure=idx,
                raw=raw,
                box=xy,
                pdf_box=box,
                size=list(size),
                expression="",
                alternatives=[],
                method="Chữ PDF",
                native=True,
            )
        )
    return rows[:100]


def analyze_native(page, record, out, report):
    """Keep the highest-resolution embedded drawing for OCR, project back to its PDF crop."""
    import pymupdf as pdf
    from .math_ocr import project

    sources = None
    for j, fig in enumerate(record["figures"][:36], 1):
        if (
            fig["category"] != "Geometry"
            or fig["method"] in ("panel", "stage", "manual")
            or fig.get("review")
        ):
            continue
        if any(
            t.get("stage", {}).get("caption") == fig["caption"]
            for t in record["figures"]
        ):
            continue
        with Image.open(out / fig["png"]) as pic:
            size = pic.size
            data = embedded(page, fig, j, size)
            if sources is None:
                sources = page.get_image_info(xrefs=True)
            source = next(
                (
                    o
                    for o in sources
                    if o["xref"]
                    and o["width"] * o["height"] < 5000000
                    and max(abs(x - y) for x, y in zip(o["bbox"], fig["bbox"])) < 1
                    and o["transform"][0] > 0
                    and o["transform"][3] > 0
                    and abs(o["transform"][1]) + abs(o["transform"][2]) < 0.01
                ),
                None,
            )
            image = pic.convert("RGB")
            if source:
                pix = pdf.Pixmap(page.parent, source["xref"])
                if pix.n in (1, 3):
                    image = Image.frombytes(
                        "RGB" if pix.n == 3 else "L",
                        (pix.width, pix.height),
                        pix.samples,
                    )
            image.thumbnail((1800, 1800))
            for v in labels_mm(image):
                box = [
                    round(n * size[i % 2] / image.size[i % 2])
                    for i, n in enumerate(v["box"])
                ]
                if any(overlaps(a["box"], box) for a in data):
                    continue
                data.append(
                    dict(
                        kind="number",
                        page=record["page"],
                        figure=j,
                        image=fig["png"],
                        size=list(size),
                        box=box,
                        pdf_box=project(box, fig["bbox"], size),
                        method=v["method"],
                        raw=v["raw"],
                        expression="",
                        alternatives=[],
                        native=True,
                    )
                )
            for item in data:
                old = [
                    a
                    for a in report["items"]
                    if a["kind"] == "number"
                    and a["image"] == fig["png"]
                    and overlaps(a["pdf_box"], item["pdf_box"])
                ]
                for a in old:
                    report["items"].remove(a)
                    if a["raw"] != item["raw"]:
                        item["alternatives"] = [item["raw"], a["raw"]]
                report["items"].append(item)
