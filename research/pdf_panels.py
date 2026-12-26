"""Layout recovery for tiled bitmaps and illustrated planar CAD views."""

import re
import numpy as np
from PIL import Image
from .geometry import bounds, components, unpack, filled, shape_of, split_feed
from .recognition import fold


def join_tiles(images):
    pending = list(images)
    out = []
    while pending:
        box, kind = pending.pop(0)
        while True:
            for i, (other, _) in enumerate(pending):
                for axis in (0, 1):
                    j = 1 - axis
                    if (
                        max(abs(box[k] - other[k]) for k in (j, j + 2)) < 0.8
                        and min(
                            abs(box[axis + 2] - other[axis]),
                            abs(other[axis + 2] - box[axis]),
                        )
                        < 0.65
                    ):
                        box = tuple(
                            fn(box[k], other[k])
                            for k, fn in enumerate((min, min, max, max))
                        )
                        pending.pop(i)
                        kind = "mosaic"
                        break
                else:
                    continue
                break
            else:
                break
        out.append((box, kind))
    return out


def caption_rows(lines):
    rows = []
    for line in sorted(lines, key=lambda l: l["bbox"][1]):
        x, y, r, b = line["bbox"]
        if not rows or abs(y - rows[-1][0]["bbox"][1]) > 2:
            rows.append([])
        rows[-1].append(line)
    for row in rows:
        merged = None
        for entry in sorted(row, key=lambda l: l["bbox"][0]):
            x, y, r, b = entry["bbox"]
            if merged and -0.8 <= x - merged["bbox"][2] < 8:
                merged["text"] += (" " if x - merged["bbox"][2] > 1 else "") + entry[
                    "text"
                ]
                merged["bbox"][2:] = [r, max(b, merged["bbox"][3])]
            else:
                merged = dict(text=entry["text"], bbox=[x, y, r, b])
                yield merged


def boards(image, by_contrast=False):
    rgb = np.asarray(image, dtype=np.int16)
    sat = rgb.max(2) - rgb.min(2)
    # Allow dark board colours and light pink substrates. Ignore black annotations.
    mask = sat > 25
    if by_contrast:
        rim = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
        bg = np.median(rim, axis=0)
        mask = np.max(abs(rgb - bg), axis=2) > 29
    found = []
    for size, runs in components(mask, max(80, int(0.065 * mask.size)))[:6]:
        region = unpack(mask.shape, runs)
        x, y, r, b = bounds(region)
        if (
            size > 0.76 * (r - x) * (b - y)
            and min(b - y, r - x) > min(mask.shape) * 0.25
        ):
            sub = region[y:b, x:r]
            xx = np.flatnonzero(sub.mean(0) > 0.55)
            yy = np.flatnonzero(sub.mean(1) > 0.55)
            if len(xx) and len(yy):
                found.append(
                    [
                        x + int(xx[0]),
                        y + int(yy[0]),
                        x + int(xx[-1]) + 1,
                        y + int(yy[-1]) + 1,
                    ]
                )
    return sorted(found, key=lambda box: (box[0], box[1]))


def panels(fig, out):
    if fig["category"] == "Results" or fig["method"] not in ("raster", "mosaic"):
        return []
    cap = fold(fig["caption"])
    if not re.search(r"\([abc]\)|top[- ]view|bottom[- ]layer|mat tren|mat duoi", cap):
        return []
    with Image.open(out / fig["png"]) as src:
        im = src.convert("RGB")
    im.thumbnail((1200, 1200))
    regions = boards(im)
    if len(regions) < 2 and re.search(r"top|bottom|front|back|mat tren|mat duoi", cap):
        other = boards(im, True)
        if len(other) == 2:
            regions = other
    if not 2 <= len(regions) <= 5 and not (
        len(regions) == 1 and fig["method"] == "mosaic"
    ):
        return []
    x, y, r, b = fig["bbox"]
    result = []
    for i, (l, t, u, v) in enumerate(regions):
        box = [
            x + l / im.width * (r - x),
            y + t / im.height * (b - y),
            x + u / im.width * (r - x),
            y + v / im.height * (b - y),
        ]
        roles = re.findall(r"\b(top|bottom|front|back|mat tren|mat duoi)\b", cap)
        role = roles[i] if len(roles) == len(regions) else ""
        result.append(
            (
                box,
                (
                    "bottom"
                    if role in ("bottom", "back", "mat duoi")
                    else "top" if role else "unknown"
                ),
            )
        )
    return result


def metal_color(image, bottom=False):
    a = np.asarray(image, dtype=np.int32)
    codes = (a[:, :, 0] // 16) * 256 + (a[:, :, 1] // 16) * 16 + a[:, :, 2] // 16
    hist = np.bincount(codes.ravel(), minlength=4096)
    options = []
    for k in hist.argsort()[::-1][:12]:
        if hist[k] < 0.004 * codes.size:
            break
        c = np.median(a[codes == k], axis=0).astype(int)
        if np.ptp(c) < 26 or any(max(abs(c - v)) < 39 for v in options):
            continue
        options.append(c)
    if len(options) < 2:
        # Resolve monochrome panels by the rim and the labelled side.
        if min(a.shape[:2]) < 14:
            raise ValueError("Select a conductor colour")
        rim = np.concatenate([a[4], a[-5], a[:, 4], a[:, -5]])
        base = np.median(rim, axis=0)
        for k in hist.argsort()[::-1][:10]:
            if hist[k] < 0.018 * codes.size:
                break
            c = np.median(a[codes == k], axis=0).astype(int)
            if np.max(abs(base - c)) > 45:
                return (np.rint(base).astype(int) if bottom else c).tolist()
        raise ValueError("Select a conductor colour")
    # Strongly saturated metal on pale substrate, otherwise use non-rim colour.
    rim = np.concatenate([a[5], a[-6], a[:, 5], a[:, -6]])

    def score(c):
        return (
            np.ptp(c) > 140 and max(c) > 200,
            -np.mean(np.max(abs(rim - c), axis=1) < 32),
        )

    return max(options[:2], key=score).tolist()


def segment(image, color, tolerance=34, bottom=False, as_board=True, cleanup=False):
    a = np.asarray(image, dtype=np.int16)
    mask = np.max(abs(a - np.array(color, dtype=np.int16)), axis=2) <= tolerance
    if cleanup == "annotations":
        # Only interpolate over annotation colours. Keep substrate-coloured gaps.
        from PIL import ImageFilter

        red, green, blue = a.transpose(2, 0, 1)
        if color[2] > color[1]:
            unknown = (green < red + 15) & (a.min(2) < 205)
            bridge = (
                np.asarray(
                    Image.fromarray(mask.astype("uint8") * 255)
                    .filter(ImageFilter.MaxFilter(17))
                    .filter(ImageFilter.MinFilter(17))
                )
                > 0
            )
            mask |= bridge & unknown
        if bottom and mask.mean() > 0.6:
            for _, runs in components(filled(mask) & ~mask, 1):
                hole = unpack(mask.shape, runs)
                if (a[hole].min(1) > 160).mean() < 0.12:
                    mask[hole] = True
    elif cleanup:
        from PIL import ImageFilter

        mask = (
            np.asarray(
                Image.fromarray(mask.astype("uint8") * 255)
                .filter(ImageFilter.MaxFilter(5))
                .filter(ImageFilter.MinFilter(5))
            )
            > 0
        )
    groups = components(mask, max(8, int(0.0004 * mask.size)))
    if cleanup == "annotations":
        # Discard long one-pixel compression borders at the crop edges.
        def border(runs):
            l, t, r, b = bounds(unpack(mask.shape, runs))
            h, w = mask.shape
            return (r - l <= 2 and b - t > 0.8 * h and min(l, w - r) < 5) or (
                b - t <= 2 and r - l > 0.8 * w and min(t, h - b) < 5
            )

        groups = [g for g in groups if not border(g[1])]
    if not groups or len(groups) > 32 or mask.mean() > 0.987:
        raise ValueError("Kiểm tra vùng cắt và màu kim loại.")
    labels = np.zeros(mask.shape, dtype=np.uint8)
    parts = []

    def part(role, shape, m):
        parts.append((role, shape, bounds(m), "RGB " + str(color)))
        labels[m] = len(parts)

    if as_board:
        part("Board", "Rectangular", np.ones_like(mask))
    ink = np.zeros_like(mask)
    for size, runs in groups:
        m = unpack(mask.shape, runs)
        ink |= m
        body, feed = (m, None) if bottom or len(groups) > 1 else split_feed(m)
        role = "Ground" if bottom else "Patch"
        # Separate coupled strips from an isolated ring without joining gaps.
        l, t, r, b = bounds(body)
        if (
            not bottom
            and len(groups) > 1
            and size < groups[0][0] * 0.85
            and (min(r - l, b - t) * 2 < max(r - l, b - t))
        ):
            role = "Arm"
        contour = filled(body)
        shape = shape_of(contour)
        if (
            role == "Patch"
            and shape in ("Square", "Rectangular")
            and body.sum() < 0.58 * contour.sum()
            and len(components(contour & ~body, 9)) == 1
        ):
            shape += " ring"
        part(role, shape, body)
        if feed:
            part("Feed", "Strip", m & ~body)
    holes = components(filled(ink) & ~ink, max(9, int(0.0001 * mask.size)))
    for size, runs in holes[:80]:
        hole = unpack(mask.shape, runs)
        part("Slot", shape_of(hole), hole)
    if as_board and not (labels == 1).any():
        labels[labels > 0] -= 1
        parts.pop(0)
    title = (
        "Mặt dưới" if bottom else "Mặt dẫn"
    ) + f" • {len(groups)} vùng dẫn • {len(holes)} khe kín"
    return (
        title,
        parts,
        labels,
        ["Kiểm tra màu kim loại, lớp PCB và các nét chú thích trước khi hiệu chuẩn."],
    )


def perspective(path):
    """Flag ambiguous sparse coloured views without a rectangular board."""
    with Image.open(path) as image:
        im = image.convert("RGB")
    im.thumbnail((500, 500))
    rgb = np.array(im, dtype=np.int16)
    coverage = (np.ptp(rgb, axis=2) > 28).mean()
    return 0.18 < coverage < 0.65 and not boards(im)
