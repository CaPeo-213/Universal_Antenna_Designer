"""Offline digit classification using normalized component masks."""

from pathlib import Path
from functools import lru_cache
from PIL import Image
import numpy as np
from .geometry import components, unpack


def glyphs(mask):
    h, w = mask.shape
    chunks = []
    for area, run in components(mask, max(3, int(h * h * 0.015))):
        x = min(a for _, a, b in run)
        r = max(b for _, a, b in run)
        y = run[0][0]
        b = run[-1][0] + 1
        if b - y < 0.39 * h and y < h * 0.55:
            continue
        a = unpack(mask.shape, run)[y:b, x:r]
        if b - y < 0.42 * h:
            kind = "."
        elif r - x > h * 0.85:
            kind = "m"
        else:
            kind = "digit"
        pic = Image.fromarray(a.astype("uint8") * 255).resize(
            (16, 22), Image.Resampling.BILINEAR
        )
        chunks.append((x, kind, np.asarray(pic)))
    return sorted(chunks, key=lambda q: q[0])


@lru_cache(1)
def bank():
    with np.load(Path(__file__).with_name("digits.npz"), allow_pickle=False) as z:
        return z["x"].astype(float) / 255, z["y"]


def recognize(mask):
    import re

    samples, answers = bank()
    text = ""
    from .equation_ocr import spans

    h, w = mask.shape
    runs = spans(mask.any(0))
    for (l, r), (u, v) in zip(runs, runs[1:]):
        if u - r > 0.29 * h and h * 0.85 < w - u < 2.8 * h and r > 1.2 * h:
            mask = mask[:, :r]
            break
    else:
        return ""
    for _, k, im in glyphs(mask):
        if k == "digit":
            loss = ((samples - im / 255.0) ** 2).mean((1, 2))
            i = int(loss.argmin())
            if loss[i] > 0.19:
                return ""
            k = str(answers[i])
        text += k
    return (
        text + ("mm" if w - u > 1.65 * h else "m")
        if re.fullmatch(r"\d{1,4}(?:\.\d{1,4})?", text)
        else ""
    )


def local(mask, boxes):
    result = []
    for x, y, r, b in boxes:
        a = mask[y:b, x:r]
        if b - y > r - x:
            a = np.rot90(a, 1 if x > mask.shape[1] * 0.5 else -1)
        s = recognize(a)
        if s:
            result.append(((x, y, r, b), s))
    return result
