"""Register side-by-side ground apertures against the measured top artwork."""

import re
import numpy as np
from PIL import Image
from .geometry import components, unpack, bounds, filled


def back_panel(im):
    a = np.asarray(im.convert("L")) < 190
    h, w = a.shape
    if w < 1.45 * h:
        return
    # Locate the largest nearly square conductor in the right-hand diagram.
    right = a[:, w // 2 :]
    groups = components(right, 100)
    if not groups:
        return
    x, y, r, b = bounds(unpack(right.shape, groups[0][1]))
    if abs((r - x) / (b - y) - 1) > 0.06 or b - y < 0.45 * h:
        return
    panel = right[y:b, x:r]
    if not 0.28 < panel.mean() < 0.94:
        return
    return panel


def align(top, back):
    # Compare inverse artwork, excluding slot interiors on both sides.
    def normalize(m):
        l, t, r, b = bounds(m)
        return np.asarray(Image.fromarray(filled(m[t:b, l:r])).resize((192, 192)))

    front = normalize(top)
    hole = normalize(~back)
    scores = [
        (front & v).sum() / max(1, (front | v).sum()) for v in (hole, np.fliplr(hole))
    ]
    return (
        bool(scores[1] > scores[0]),
        round(float(max(scores)), 4),
        round(float(abs(scores[0] - scores[1])), 4),
    )


def pair(data, doc, out):
    backs = []
    for p in data["pages"]:
        for f in p["figures"]:
            if not re.search(
                r"front.*(?:defected ground|DGS|back|bottom)", f["caption"], re.I
            ):
                continue
            page = doc[p["page"] - 1]
            for z in page.get_image_info(xrefs=True):
                if (
                    not z["xref"]
                    or z["width"] * z["height"] > 6000000
                    or max(abs(a - b) for a, b in zip(z["bbox"], f["bbox"])) > 2
                ):
                    continue
                import pymupdf

                pix = pymupdf.Pixmap(doc, z["xref"])
                if pix.n != 3:
                    continue
                m = back_panel(
                    Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                )
                if m is not None:
                    backs.append((p["page"], f["caption"], m))
    stages = [g for g in data["geometry"]["figures"] if "stage" in g and g.get("mask")]
    for g in stages:
        s = g["stage"]
        if not any(p["role"] == "Slot" for p in g["parts"]):
            continue
        ids = np.asarray(Image.open(out / g["mask"]))
        top = ids == 2
        candidates = []
        for n, cap, back in backs:
            if abs(n - g["page"]) > 2:
                continue
            flip, score, margin = align(top, back)
            if score >= 0.58 and margin > 0.07:
                candidates.append((n, cap, back, flip, score))
        if len(candidates) != 1:
            continue
        n, cap, back, flip, score = candidates[0]
        if flip:
            back = np.fliplr(back)
        name = g["source"][:-4] + "_back.png"
        im = Image.fromarray(np.where(back, 65, 255).astype("uint8")).resize(
            tuple(g["analysis_size_px"]), Image.Resampling.NEAREST
        )
        im.save(out / name)
        s["back"] = dict(image=name, page=n, caption=cap, mirror=flip, score=score)
        g["notes"].append(f"DGS • P{n} • X mirror={flip} • overlap={score}")


def add_numbers(page, report, out):
    from .math_ocr import project

    for f in page["figures"]:
        if not f.get("stage"):
            continue
        s = f["stage"]
        with Image.open(out / s["image"]) as im:
            size = list(im.size)
        for v in s["values"]:
            if not v.get("box"):
                continue
            box = project(v["box"], s["label_rect"], size)
            report["items"].append(
                dict(
                    kind="number",
                    raw=f'{v["mm"]:g} mm',
                    page=page["page"],
                    image=s["image"],
                    figure=None,
                    box=v["box"],
                    size=size,
                    pdf_box=box,
                    expression="",
                    method=s["reader"],
                    alternatives=[],
                    native=True,
                )
            )


def inside(items, page, rect):
    l, t, r, b = rect
    return [
        dict(v)
        for v in items
        if v.get("native")
        and v["page"] == page
        and l <= (v["pdf_box"][0] + v["pdf_box"][2]) / 2 <= r
        and t <= (v["pdf_box"][1] + v["pdf_box"][3]) / 2 <= b
    ]


def named_pairs(data, out):
    """Pair only two explicitly identified views of the same board and caption."""
    from collections import defaultdict

    groups = defaultdict(list)
    for g in data["geometry"]["figures"]:
        if g["method"] == "panel" and g.get("mask") and g.get("caption"):
            groups[(g["page"], g["caption"])].append(g)
    for pair in groups.values():
        if len(pair) != 2 or {g.get("side") for g in pair} != {"top", "bottom"}:
            continue
        front, back = sorted(pair, key=lambda g: g["side"], reverse=True)
        w, h = front["analysis_size_px"]
        r, b = back["analysis_size_px"]
        if abs(w * b / (h * r) - 1) > 0.04:
            continue
        ids = [p["id"] for p in back["parts"] if p["role"] == "Ground"]
        if not ids:
            continue
        with Image.open(out / back["mask"]) as im:
            mask = np.isin(np.asarray(im), ids)
        if not mask.any():
            continue
        name = front["source"][:-4] + "_back.png"
        Image.fromarray(np.where(mask, 65, 255).astype("uint8")).resize(
            (w, h), Image.Resampling.NEAREST
        ).save(out / name)
        front["back"] = dict(
            image=name, page=back["page"], caption=back["caption"], mirror=False
        )
        front["notes"].append(
            "Paired bottom in published orientation. Verify X mirror before CST."
        )
