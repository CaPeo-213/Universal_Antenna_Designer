"""Optional regeneration from installed fonts and reviewed, local stage examples.

Run python -m tools.build_digits [folder-with-reviewed-extraction.json].
Requires DejaVuSans-Bold.ttf, LiberationSans-Bold.ttf and LiberationSans-Regular.ttf.
The distributed bank already includes digit examples from the supplied paper.
"""

from pathlib import Path
from PIL import ImageFont, ImageDraw, Image
import json, sys
import numpy as np
from research.stages import ink
from research.local_digits import glyphs


def build(folder=None):
    samples = []
    answers = []

    def train(a, s):
        g = glyphs(a)
        if len(g) != len(s):
            return
        for (_, k, p), c in zip(g, s):
            if c.isdigit() and k == "digit":
                samples.append(p)
                answers.append(c)

    for font in [
        "LiberationSans-Bold.ttf",
        "DejaVuSans-Bold.ttf",
        "LiberationSans-Regular.ttf",
        "DejaVuSerif.ttf",
        "DejaVuSerif-Bold.ttf",
        "DejaVuSansMono.ttf",
        "DejaVuSans.ttf",
        "LiberationSerif-Regular.ttf",
        "LiberationSans-Italic.ttf",
        "LiberationMono-Regular.ttf",
        "LiberationSans-BoldItalic.ttf",
    ]:
        for n in (14, 18, 24, 28, 36, 40):
            f = ImageFont.truetype(font, n)
            for c in "0123456789":
                pic = Image.new("L", (60, 60))
                ImageDraw.Draw(pic).text((2, 2), c, 255, font=f)
                train(np.asarray(pic.crop(pic.getbbox())) > 100, c)
    if folder:
        d = json.loads((folder / "extraction.json").read_text(encoding="utf8"))
        for g in d["geometry"]["figures"]:
            if "stage" not in g:
                continue
            v = g["stage"]
            m = ink(Image.open(folder / Path(v["image"]).name))
            for t in v["values"]:
                if not t.get("box"):
                    continue
                x, y, r, b = t["box"]
                a = m[y:b, x:r]
                if b - y > r - x:
                    a = np.rot90(a, 1 if x > m.shape[1] * 0.5 else -1)
                train(a, t["raw"])
    np.savez_compressed("research/digits.npz", x=samples, y=answers)


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
