"""Separate annotated panels before interpreting dimensions."""

import io, re, subprocess
from PIL import Image
import numpy as np
from .geometry import components, bounds
from .equation_ocr import executable, spans


def ink(im):
    r, g, b = np.array(im.convert("RGB"), dtype=np.int16).transpose(2, 0, 1)
    return (r > 125) & (r - g > 92) & (r - b > 80)


def panels(mask):
    def regions(v):
        cuts = (
            [0]
            + [
                (a + b) // 2
                for a, b in spans(~v)
                if a and b < len(v) and b - a > 0.045 * len(v)
            ]
            + [len(v)]
        )
        return zip(cuts, cuts[1:])

    for y, b in regions(mask.any(1)):
        for x, r in regions(mask[y:b].any(0)):
            area = mask[y:b, x:r]
            if area.sum() < 350:
                continue
            l, t, u, v = bounds(area)
            if min(u - l, v - t) > 115:
                yield (
                    max(0, x + l - 9),
                    max(0, y + t - 9),
                    min(mask.shape[1], x + u + 9),
                    min(mask.shape[0], y + v + 9),
                )


def labels(mask, gap=1.14):
    glyphs = []
    for n, runs in components(mask, 14):
        x = min(a for _, a, _ in runs)
        r = max(b for _, _, b in runs)
        y = runs[0][0]
        b = runs[-1][0] + 1
        if (
            min(r - x, b - y) >= 3
            and max(r - x, b - y) >= 7
            and max(r - x, b - y) <= min(mask.shape) * 0.12
        ):
            glyphs.append((x, y, r, b))
    for axis in range(2):
        boxes = [(y, x, b, r) if axis else (x, y, r, b) for x, y, r, b in glyphs]
        while boxes:
            x, y, r, b = min(boxes)
            boxes.remove((x, y, r, b))
            group = [(x, y, r, b)]
            for l, t, u, v in sorted(boxes):
                if (
                    l >= r - 1
                    and l - r < gap * (b - y)
                    and abs(t + v - y - b) < 0.55 * (b - y)
                    and 0.55 * (b - y) < v - t < 1.7 * (b - y)
                ):
                    group.append((l, t, u, v))
                    boxes.remove((l, t, u, v))
                    r = u
                    y = min(t, y)
                    b = max(v, b)
            if len(group) >= 3 and r - x > 2.8 * (b - y):
                yield (y, x, b, r) if axis else (x, y, r, b)


def read(mask, exe, gray=None):
    boxes = sorted(labels(mask), key=lambda b: b[1])[:60]
    if not boxes:
        return []
    canvas = Image.new("L", (460, 86 * len(boxes)), 255)
    for i, (x, y, r, b) in enumerate(boxes):
        a = (gray if gray is not None else mask)[y:b, x:r]
        if b - y > r - x:
            a = np.rot90(a, 1 if x > mask.shape[1] * 0.5 else -1)
        im = Image.fromarray(
            a if gray is not None else np.where(a, 0, 255).astype("uint8")
        )
        canvas.paste(
            im.resize((min(430, round(im.width * 50 / im.height)), 50)),
            (12, 86 * i + 16),
        )
    buf = io.BytesIO()
    canvas.save(buf, format="PNG")
    raw = subprocess.run(
        [
            exe,
            "stdin",
            "stdout",
            "--psm",
            "6",
            "-c",
            "tessedit_char_whitelist=0123456789.mm",
            "tsv",
        ],
        input=buf.getvalue(),
        capture_output=True,
        timeout=15,
    )
    lines = [""] * len(boxes)
    for l in raw.stdout.decode(errors="replace").splitlines()[1:]:
        f = l.split("\t")
        if len(f) == 12 and f[0] == "5":
            lines[int(f[7]) // 86] += f[-1]
    return list(zip(boxes, lines))


def board(im):
    rgb = np.asarray(im.convert("RGB"), dtype=int)
    white = rgb.min(2) > 228
    h, w = white.shape
    y = h // 20 + int(np.argmax(white[h // 20 :].mean(1) > 0.55))
    left, right = max(spans(white[y : y + 5].mean(0) > 0.38), key=lambda p: p[1] - p[0])
    # Include the squares' outer boundaries once, suppress border lines.
    x = int(left) - 1
    r = int(right) + 1
    b = y - 1 + r - x
    if x < 0 or r > w or not 0.93 * h < b <= h or not 0.77 * w < r - x < w:
        raise ValueError("Cannot verify square substrate")
    return x, y - 1, r, b


def silhouette(im):
    rgb = np.asarray(im.convert("RGB"), dtype=np.int16)
    metal = (rgb.max(2) < 189) & (np.ptp(rgb, axis=2) < 31)
    metal[:2] = metal[-2:] = False
    metal[:, :2] = metal[:, -2:] = False
    from .geometry import unpack

    groups = components(metal, 15)
    if not groups or groups[0][0] < 0.04 * metal.size:
        raise ValueError("No planar conductor")
    return unpack(metal.shape, groups[0][1])


def interpret(pairs, w, h, feed=None):
    valid = []
    for box, raw in pairs:
        m = re.fullmatch(r"(\d+(?:\.\d+)?)mm?", raw)
        if not m:
            continue
        v = float(m[1])
        if not 0 < v < 10000:
            continue
        x, y, r, b = box
        valid.append(
            dict(
                box=list(box),
                raw=raw,
                mm=v,
                axis="X" if r - x > b - y else "Y",
                role="Chi tiết",
                source="OCR" if raw.endswith("mm") else "OCR • kiểm tra đơn vị",
            )
        )
    top = [a for a in valid if a["box"][1] < 0.08 * h and a["axis"] == "X"]
    right = [a for a in valid if a["box"][0] > 0.91 * w and a["axis"] == "Y"]
    if len(top) != 1 or len(right) != 1 or top[0]["mm"] != right[0]["mm"]:
        return None
    top[0]["role"] = "Wsub"
    right[0]["role"] = "Lsub"
    size = top[0]["mm"]
    bottom = sorted(
        [a for a in valid if a["axis"] == "X" and a["box"][1] > 0.9 * h],
        key=lambda a: a["box"][0],
    )
    if len(bottom) != 2:
        return None
    left, east = bottom
    wf = round(size - left["mm"] - east["mm"], 6)
    if not 0 < wf < size * 0.1:
        return None
    left["role"] = "Mép trái → feed"
    east["role"] = "Feed → mép phải"
    hits = [
        a
        for a in valid
        if a["role"] == "Chi tiết"
        and a["axis"] == "X"
        and a["box"][1] > 0.75 * h
        and abs(a["mm"] - wf) < 0.001
    ]
    if len(hits) == 1:
        hits[0]["role"] = "Wf"
    elif feed and abs(feed - wf) < 0.001:
        valid.append(
            dict(role="Wf", mm=wf, axis="X", source="Wsub − trái − phải + văn bản")
        )
    else:
        return None
    return dict(size=size, left=left["mm"], right=east["mm"], feed=wf, values=valid)


def parse_text(pages):
    text = " ".join(" ".join(p["text"] for p in pages).replace("\xad\n", "").split())
    width = re.search(r"feeding inset width of \[?(\d+(?:\.\d+)?)\s*mm", text, re.I)
    offset = re.search(
        r"feeding inset shifted by \[?([\d.]+)\s*mm\]? to the left", text, re.I
    )
    return dict(
        feed=float(width[1]) if width else None,
        offset=float(offset[1]) if offset else None,
        perimeter=bool(
            re.search(
                r"perimeter of the modified square patch.{0,25}=\s*8x", text, re.I
            )
        ),
        fractal="fractal" in text.lower(),
        full="full ground" in text.lower(),
    )


def ids(text):
    return list(
        dict.fromkeys(re.findall(r"\bAntenna[ -]+(\d+[- ][a-z])\b", text, re.I))
    )


def detect(page, p, out):
    import pymupdf as pdf

    exe = executable()
    for fig in list(p["figures"]):
        cap = fig["caption"]
        if (
            not re.search("dimension|kích thước", cap, re.I)
            or fig.get("multi")
            or fig["category"] == "Results"
        ):
            continue
        obj = next(
            (
                z
                for z in page.get_image_info(xrefs=True)
                if z["xref"]
                and max(abs(t - u) for t, u in zip(z["bbox"], fig["bbox"])) < 2
            ),
            None,
        )
        if not obj or obj["width"] * obj["height"] > 6000000:
            continue
        pix = pdf.Pixmap(page.parent, obj["xref"])
        if pix.n != 3:
            continue
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        mask = ink(im)
        boxes = list(panels(mask))
        if not boxes:
            from .contrast_ocr import masks

            for alt, _ in masks(im):
                if alt.mean() > 0.12:
                    continue
                boxes = list(panels(alt))
                if boxes:
                    mask = alt
                    break
        if not 1 <= len(boxes) <= 10:
            continue
        names = ids(cap) or ids(p["text"])
        scales = re.findall(r"\bS\s*=\s*(\d+\.\d+)", p["text"])
        for i, rect in enumerate(boxes):
            if len(p["figures"]) >= 50:
                break
            pic = im.crop(rect)
            rgb = np.array(pic, dtype=np.int16)
            gray = np.clip(255 - (rgb[:, :, 0] - rgb[:, :, 1]) * 1.35, 0, 255).astype(
                "uint8"
            )
            from .local_digits import local

            l, t, u, v = rect
            m = mask[t:v, l:u]
            if not ink(pic).any():
                gray = np.where(m, 0, 255).astype("uint8")
            pairs = local(m, sorted(labels(m), key=lambda q: q[1])[:60])
            record = interpret(pairs, *pic.size, parse_text([p])["feed"])
            reader = "OCR nội bộ"
            if not record and exe:
                record = interpret(
                    read(m, exe, gray), *pic.size, parse_text([p])["feed"]
                )
                reader = "Tesseract"
            if not record:
                continue
            try:
                crop = board(pic)
                shape = silhouette(pic.crop(crop))
            except ValueError:
                continue
            name = (
                "Antenna-" + names[i].replace(" ", "-")
                if len(names) == len(boxes)
                else "Panel " + str(i + 1)
            )
            record.update(
                name=name,
                caption=cap,
                page=p["page"],
                order=i + 1,
                count=len(boxes),
                crop=crop,
            )
            if len(scales) == len(boxes) - 1 and i:
                record["factor"] = float(scales[i - 1])
            # Require a conductive strip at the proposed feed position before bridging annotation gaps.
            H, W = shape.shape
            a = round(W * record["left"] / record["size"])
            z = round(W * (record["left"] + record["feed"]) / record["size"])
            if a < 1 or z <= a or z >= W:
                continue
            raw = np.array(pic.crop(crop), dtype=np.int16)
            strip = raw[:, a:z]
            occ = ((strip.max(2) < 200) & (np.ptp(strip, axis=2) < 45)).mean(1)
            if (occ[int(H * 0.8) :] > 0.24).mean() < 0.45:
                continue
            y = H - 1
            while y > H * 0.35 and (
                occ[y] > 0.24 or (occ[max(0, y - 8) : y] > 0.24).any()
            ):
                y -= 1
            joined = np.flatnonzero(shape[y:, max(0, a - 1) : z + 1].any(1))
            if not len(joined):
                continue
            start = y + int(joined[0])
            shape[start:, a:z] = True
            index = len(p["figures"]) + 1
            fn = f'p{p["page"]:04d}_figure_{index:02d}'
            pic.save(out / (fn + "_labels.png"))
            record["image"] = fn + "_labels.png"
            clean = Image.fromarray(np.where(shape, 72, 255).astype("uint8")).convert(
                "RGB"
            )
            clean.save(out / (fn + ".png"))
            left, top, right, bottom = fig["bbox"]
            from .math_ocr import project

            record.update(label_rect=project(rect, fig["bbox"], im.size), reader=reader)
            box = [
                origin + (pos + base) * extent / length
                for origin, pos, base, extent, length in zip(
                    [left, top] * 2,
                    crop,
                    list(rect[:2]) * 2,
                    [right - left, bottom - top] * 2,
                    list(im.size) * 2,
                )
            ]
            fig["multi"] = True
            p["figures"].append(
                dict(
                    png=fn + ".png",
                    bbox=box,
                    caption=cap + " • " + name,
                    category="Geometry",
                    method="stage",
                    stage=record,
                )
            )


def segment(im, s):
    from .geometry import filled, unpack, shape_of

    m = np.asarray(im.convert("L")) < 160
    h, w = m.shape
    a = round(w * s["left"] / s["size"])
    z = round(w * (s["left"] + s["feed"]) / s["size"])
    center = (a + z) // 2
    y = h
    for k in range(h - 1, 0, -1):
        line = next(((l, r) for l, r in spans(m[k]) if l <= center < r), None)
        if not line or line[1] - line[0] > 2 * (z - a) + 2:
            break
        y = k
    labels = np.ones_like(m, dtype=np.uint8)
    labels[m] = 2
    parts = [
        ("Board", "Square", [0, 0, w, h], "OCR X + Y"),
        ("Patch", "Irregular", bounds(m), "Conductor silhouette"),
    ]
    if y < h - 4:
        labels[y:, a:z] = 3
        parts.append(("Feed", "Strip", [a, y, z, h], "OCR + conductive strip"))
    # Suppress tiny breaks where red annotation dashes cross metal.
    for size, runs in components(filled(m) & ~m, 1)[:80]:
        if size < max(12, int(m.size * 0.00006)):
            labels[unpack(m.shape, runs)] = 2
            continue
        hole = unpack(m.shape, runs)
        parts.append(("Slot", shape_of(hole), bounds(hole), "Enclosed opening"))
        labels[hole] = len(parts)
    return (
        s["name"],
        parts,
        labels,
        ["Estimated mask. Check slots, feed and ground before reconstruction."],
    )


def details(data, j):
    g = data["geometry"]["figures"][j]
    s = g["stage"]
    info = parse_text(data["pages"])
    vals = [dict(a) for a in s["values"]]

    def add(label, n, source):
        vals.append(dict(role=label, mm=round(n, 6), source=source, axis=""))

    add("Tâm feed từ trái", s["left"] + s["feed"] / 2, "Trái + Wf/2")
    cap = s["caption"].lower()
    if "optim" in cap and info["offset"]:
        add("Dịch trái", info["offset"], "Văn bản • đối chiếu số làm tròn trên hình")
    if (
        info["fractal"]
        and info["perimeter"]
        and "square" in " ".join(p["text"] for p in data["pages"]).lower()
    ):
        steps = {a["mm"] for a in vals if a["role"] == "Chi tiết"}
        candidates = [
            d
            for d in steps
            if round(2 * d, 5) in steps and 0.2 * s["size"] < d * 8 < s["size"]
        ]
        if len(candidates) == 1:
            x = 8 * candidates[0]
            add("Cạnh x ước tính", x, "Giả thiết bước nhỏ gốc = x/8")
            add("Chiều dài mỗi cạnh Lt", 2 * x, "Lt = 2x • ước tính")
            add("Chu vi mô-đun gốc", 8 * x, "P = 8x • ước tính")
            if "factor" in s:
                add("Cạnh mô-đun mới", x * s["factor"], f'x × {s["factor"]} • ước tính')
    # Link only explicitly scoped tables. Performance tables never supply geometry.
    for t in data["dimensions"]["tables"]:
        if not t["mm"] or ids(t["caption"]) != [s["name"][8:]]:
            continue
        ref = next((v for v in vals if v["role"] == t["symbol"]), None)
        status = " • lệch ảnh" if ref and abs(ref["mm"] - t["mm"]) > 0.001 else ""
        add(t["symbol"], t["mm"], f'Bảng {t["table"]} tr. {t["page"]}' + status)
    for sym, mm, src in stage_columns(data["pages"], s["name"]):
        if any(v["role"] == sym and v["source"].startswith(src) for v in vals):
            continue
        conflict = any(v["role"] == sym and abs(v["mm"] - mm) > 0.001 for v in vals)
        add(sym, mm, src + (" • lệch ảnh" if conflict else ""))
    return vals


def mapping(data, j):
    g = data["geometry"]["figures"][j]
    s = g["stage"]
    result = []
    for val in s["values"]:
        if val["role"] not in ("Wsub", "Lsub", "Wf"):
            continue
        p = next(
            (
                p
                for p in g["parts"]
                if p["role"] == ("Feed" if val["role"] == "Wf" else "Board")
            ),
            None,
        )
        if not p:
            continue
        x, y, r, b = p["box"]
        seg = [x, (y + b) // 2, r] if val["axis"] == "X" else [y, (x + r) // 2, b]
        result.append(
            dict(
                index=j,
                page=g["page"],
                figure=g["figure"],
                source="Drawing",
                symbol=val["role"],
                raw=val.get("raw", val["source"]),
                value=val["mm"],
                mm=val["mm"],
                unit="mm",
                axis=val["axis"],
                role=p["role"],
                part_id=p["id"],
                segment=seg,
                pixels=seg[2] - seg[0],
                whole=True,
            )
        )
    return result


def stage_columns(pages, name):
    """Extract the column or row explicitly named for the chosen antenna."""
    from .dimension_tables import read_table

    for p in pages:
        for n, t in enumerate(p.get("tables", []), 1):
            rows = t["rows"]
            if not rows:
                continue
            for matrix in [rows, list(zip(*rows))]:
                if not matrix:
                    continue
                for col, label in enumerate(matrix[0]):
                    if (
                        not col
                        or not name.startswith("Antenna-")
                        or name[8:] not in ids(str(label))
                    ):
                        continue
                    selected = [[row[0], row[col]] for row in matrix if len(row) > col]
                    for a in read_table(selected, t.get("caption", "")):
                        if a["mm"]:
                            yield a["symbol"], a["mm"], f'Bảng {n} tr. {p["page"]}'
