"""Optional local OCR of outlined two-column dimension tables."""

import re, shutil, subprocess, os
from pathlib import Path
import numpy as np
from PIL import Image


def executable():
    for path in [os.environ.get("UAD_TESSERACT"),str(Path(os.environ.get("LOCALAPPDATA",""))/"Programs"/"Tesseract-OCR"/"tesseract.exe"),str(Path(os.environ.get("ProgramFiles(x86)",""))/"Tesseract-OCR"/"tesseract.exe")]:
        if path and Path(path).is_absolute() and Path(path).is_file():return str(path)
    exe = shutil.which("tesseract")
    if exe and Path(exe).resolve().parent != Path.cwd():
        return exe
    path = (
        Path(os.environ.get("ProgramFiles", "C:/Program Files"))
        / "Tesseract-OCR"
        / "tesseract.exe"
    )
    if path.is_file():
        return str(path)


def spans(v):
    return np.flatnonzero(np.diff(np.pad(v.astype("int8"), 1))).reshape(-1, 2)


def parse(im, exe):
    a = np.asarray(im.convert("L")) < 130
    a[a.sum(1) > a.shape[1] * 0.5] = False
    a[:, a.sum(0) > a.shape[0] * 0.6] = False
    pairs = []
    for y, z in spans(a.any(1)):
        if not 11 <= z - y <= 65:
            continue
        m = a[y:z]
        cols = spans(m.any(0))
        if len(cols) < 2:
            continue
        gaps = cols[1:, 0] - cols[:-1, 1]
        split = gaps.argmax()
        if gaps[split] < 0.14 * a.shape[1]:
            continue
        l, r = cols[0, 0], cols[split, 1]
        if r - l > 130:
            continue
        pair = []
        for mask in [m[:, l:r], m[:, cols[split + 1, 0] : cols[-1, 1]]]:
            pic = Image.fromarray(np.where(mask, 0, 255).astype("uint8"))
            pair.append(pic)
        pairs.append(pair)
    if not 3 <= len(pairs) <= 50:
        return []
    canvas = Image.new("L", (600, 80 * len(pairs)), 255)
    for j, (label, num) in enumerate(pairs):
        for x, pic in [(35, label), (330, num)]:
            if x == 35:
                sections = spans((np.asarray(pic) < 128).any(0))
                if len(sections) > 1:
                    split = int(sections[0, 1])
                    for left, right in [(0, split), (split, pic.width)]:
                        crop = Image.fromarray(255 - np.asarray(pic))
                        crop = crop.crop((left, 0, right, crop.height))
                        crop = crop.crop(crop.getbbox())
                        crop = Image.fromarray(255 - np.asarray(crop))
                        crop = crop.resize(
                            (max(19, round(crop.width * 44 / crop.height)), 44)
                        )
                        canvas.paste(crop, (x, 80 * j + 15))
                        x += crop.width + 4
                    continue
            pic = pic.resize((round(pic.width * 44 / pic.height), 44))
            canvas.paste(pic, (x, 80 * j + 15))
    import io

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
            "tessedit_char_whitelist=WLShsubf1234567890x.",
        ],
        input=buf.getvalue(),
        capture_output=True,
        timeout=8,
    )
    lines = [s for s in raw.stdout.decode("utf8", "replace").splitlines() if s.strip()]
    if len(lines) == len(pairs):
        for i, (img, _) in enumerate(pairs):
            cols = spans((np.asarray(img) < 128).any(0))
            if len(cols) == 2 and re.fullmatch(r"[WL] [0-9.]+", lines[i]):
                sub = np.asarray(img)[:, cols[1, 0] : cols[1, 1]] < 128
                if (
                    sub.shape[1] < 0.31 * sub.any(1).sum()
                    and not sub[: img.height // 4].any()
                ):
                    lines[i] = lines[i][0] + "1" + lines[i][1:]
    return lines


def tables(page, lines, out):
    import pymupdf as pdf

    results = []
    for line in lines:
        if len(results) >= 2:
            break
        if not re.match(r"^(?:Table|Bảng)\s+[\dIVX]+[.: ]", line["text"], re.I):
            continue
        x, y, r, b = line["bbox"]
        w = page.rect.width
        edge = w / 2 - 8 if r < w / 2 else w - x if x < w / 2 else w - 30
        end = min(
            [
                v["bbox"][1]
                for v in lines
                if v["bbox"][1] > b + 5 and x - 5 <= v["bbox"][0] < edge
            ]
            + [b + 325, page.rect.height]
        )
        if end - b < 75 or edge - x < 110:
            continue
        rect = pdf.Rect(x, b + 3, min(edge, x + 420), min(b + 325, end - 3))
        if rect.is_empty:
            continue
        pix = page.get_pixmap(
            matrix=pdf.Matrix(4, 4), clip=rect, alpha=False, annots=False
        )
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        name = f"tbl_{page.number+1:04d}_{len(results)+1}.png"
        im.save(out / name)
        exe = executable()
        try:
            rows = parse(im, exe) if exe else []
        except (OSError, subprocess.SubprocessError, ValueError):
            rows = []
        results.append(
            dict(image=name, rows=rows, page=page.number + 1, caption=line["text"])
        )
    return results
