"""Offline planar figure analysis. All bounds are half-open, in image coordinates."""

import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .recognition import fold

COLORS = {
    "Board": "#18bfb0",
    "Patch": "#246bfe",
    "Feed": "#e73783",
    "Slot": "#f45a19",
    "Ground": "#7549d7",
    "Arm": "#246bfe",
}
MAX_EDGE = 800


def bounds(mask):
    yy, xx = np.nonzero(mask)
    if not len(xx):
        return None
    return [int(xx.min()), int(yy.min()), int(xx.max()) + 1, int(yy.max()) + 1]


def components(mask, minimum):
    """Four-connected components as lists of scanline runs, largest first."""
    parent, runs, prev = [], [], []

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for y, line in enumerate(mask):
        changes = np.flatnonzero(np.diff(np.pad(line.view(np.uint8), 1)))
        current, k = [], 0
        for a, b in changes.reshape(-1, 2).tolist():
            i = len(parent)
            if i > 18000:
                raise ValueError("Too many edges for a planar drawing")
            parent.append(i)
            while k < len(prev) and prev[k][1] <= a:
                k += 1
            j = k
            while j < len(prev) and prev[j][0] < b:
                parent[root(prev[j][2])] = root(i)
                j += 1
            current.append((a, b, i))
            runs.append((y, a, b))
        prev = current
    groups = {}
    for i, row in enumerate(runs):
        groups.setdefault(root(i), []).append(row)
    sizes = [(sum(b - a for _, a, b in group), group) for group in groups.values()]
    return sorted((x for x in sizes if x[0] >= minimum), key=lambda x: -x[0])


def unpack(shape, runs):
    mask = np.zeros(shape, bool)
    for y, a, b in runs:
        mask[y, a:b] = True
    return mask


def filled(mask):
    # The padded exterior is one component. Keep enclosed spaces only.
    external = np.pad(~mask, 1, constant_values=True)
    for _, runs in components(external, 1):
        if runs[0][0] == 0:
            return ~unpack(external.shape, runs)[1:-1, 1:-1]
    raise ValueError("Cannot isolate the exterior")


def layers(image):
    """Find a high-contrast inner region and an optional surrounding board."""
    rgb = np.asarray(image.filter(ImageFilter.MedianFilter(3)), dtype=np.int16)
    h, w = rgb.shape[:2]
    codes = (rgb[:, :, 0] // 16) * 256 + (rgb[:, :, 1] // 16) * 16 + rgb[:, :, 2] // 16
    counts = np.bincount(codes.ravel(), minlength=4096)
    if counts[np.argsort(counts)[-12:]].sum() < 0.64 * h * w:
        raise ValueError("Complex colours or photo")
    edges = np.concatenate((codes[2], codes[-3], codes[:, 2], codes[:, -3]))
    bg = np.bincount(edges).argmax()
    base = rgb[codes == bg][0]
    mask = np.max(np.abs(rgb - base), axis=2) > 38
    # Fractional PDF clips sometimes leave a white 1 px line at an outer edge.
    for view in (mask, mask[::-1], mask.T, mask.T[::-1]):
        if view[0].mean() > 0.9 and view[1:3].mean() < 0.03:
            view[0] = False
    # A single clipped corner pixel must not enlarge the board bounds.
    padded = np.pad(mask, 1)
    mask &= padded[:-2, 1:-1] | padded[2:, 1:-1] | padded[1:-1, :-2] | padded[1:-1, 2:]
    rect = bounds(mask)
    if not rect or mask.sum() < 0.006 * h * w:
        raise ValueError("No distinct foreground")
    x, y, r, b = rect
    view = mask[y:b, x:r]
    board = None
    if view.mean() > 0.93 and min(view.shape) > 20:
        # A second uniform layer inside a solid rectangle can delimit the metal.
        sub = codes[y:b, x:r]
        rim = np.concatenate((sub[2], sub[-3], sub[:, 2], sub[:, -3]))
        board_code = np.bincount(rim).argmax()
        color = rgb[codes == board_code][0]
        inner = mask & (np.max(np.abs(rgb - color), axis=2) > 38)
        inner[y : y + 2] = inner[b - 2 : b] = False
        inner[:, x : x + 2] = inner[:, r - 2 : r] = False
        if 0.025 < inner.sum() / view.size < 0.87 and (rim == board_code).mean() > 0.55:
            board, mask = rect, inner
    elif (
        int(base.max() - base.min()) > 25
        and (edges == bg).mean() > 0.65
        and mask.mean() < 0.82
    ):
        board = [0, 0, w, h]
    return mask, board


def split_feed(mask):
    """Trim a long, narrow, constant-width extension from one edge of a patch."""
    x, y, r, b = bounds(mask)
    best = None
    for axis in (0, 1):
        crop = mask[y:b, x:r]
        if axis:
            crop = crop.T
        for reverse in (False, True):
            m = crop[:, ::-1] if reverse else crop
            spans = m.shape[0] - m.argmax(0) - m[::-1].argmax(0)
            thin = max(3, 0.21 * m.shape[0])
            broad = np.flatnonzero(spans >= 0.48 * m.shape[0])
            if not len(broad):
                continue
            length = int(broad[0])
            if not max(5, 0.045 * m.shape[1]) <= length <= 0.68 * m.shape[1]:
                continue
            width = np.median(spans[: max(4, length // 2)])
            # A circular body widens gradually at the junction with the feed.
            transition = np.flatnonzero(spans[:length] > width * 1.45 + 1)
            if len(transition):
                length = int(transition[0])
            if length < max(5, 0.045 * m.shape[1]):
                continue
            if width > thin or width < 2 or length < width * 0.65:
                continue
            if np.mean(np.abs(spans[:length] - width) <= max(2, width * 0.16)) < 0.86:
                continue
            strip = m[:, :length]
            yy = np.flatnonzero(strip.mean(1) > 0.6)
            if not len(yy) or yy[-1] - yy[0] > thin:
                continue
            start, end = int(yy[0]), int(yy[-1] + 1)
            u, v = (m.shape[1] - length, m.shape[1]) if reverse else (0, length)
            box = (
                [x + start, y + u, x + end, y + v]
                if axis
                else [x + u, y + start, x + v, y + end]
            )
            if best is None or length > best[0]:
                best = (length, box)
    if not best:
        return mask, None
    _, box = best
    body = mask.copy()
    # Keep the curved shoulder with the patch instead of assigning an entire
    # scanline to the feed at the junction.
    body[box[1] : box[3], box[0] : box[2]] = False
    return body, bounds(mask & ~body)


def shape_of(solid):
    x, y, r, b = bounds(solid)
    m = solid[y:b, x:r]
    h, w = m.shape
    density = float(m.mean())
    if density > 0.935:
        return "Square" if abs(w - h) < 0.045 * max(w, h) else "Rectangular"
    if 0.67 < density < 0.88:
        yy, xx = np.ogrid[:h, :w]
        ellipse = ((xx + 0.5) / w * 2 - 1) ** 2 + ((yy + 0.5) / h * 2 - 1) ** 2 <= 1
        if (ellipse ^ m).mean() < 0.055:
            return "Circular" if 0.925 <= w / h <= 1.08 else "Elliptical"
    if 0.43 < density < 0.57:
        for dim in (0, 1):
            profile = m.mean(dim)
            ideal = np.linspace(0, 1, len(profile))
            if (
                min(
                    np.abs(profile - ideal).mean(), np.abs(profile[::-1] - ideal).mean()
                )
                < 0.07
            ):
                return "Triangular"
    return "Irregular"


def infer(image, caption=""):
    mask, board = layers(image)
    h, w = mask.shape
    groups = components(mask, max(12, int(0.003 * mask.size)))
    if not groups or len(groups) > 18:
        raise ValueError("No isolated planar region")
    first = unpack(mask.shape, groups[0][1])
    x, y, r, b = bounds(first)
    parts = []
    labels = np.zeros(mask.shape, dtype=np.uint8)
    notes = []
    cap = fold(caption)
    ground = bool(
        re.search(
            r"\b(ground plane|ground layer|bottom ground|mat dat|mat phang dat)\b", cap
        )
    )
    if board and not (ground and board == [0, 0, w, h]):
        bx, by, br, bb = board
        labels[by:bb, bx:br] = 1
        parts.append(("Board", "Rectangular", board, "Surrounding colour region"))
    if len(groups) >= 2 and groups[1][0] > 0.52 * groups[0][0]:
        second = unpack(mask.shape, groups[1][1])
        a, c, d, e = bounds(second)
        aligned = (
            r - x > 2.8 * (b - y)
            and d - a > 2.8 * (e - c)
            and abs(c + e - y - b) < 0.35 * (b - y)
            and (a >= r or d <= x)
        ) or (
            b - y > 2.8 * (r - x)
            and e - c > 2.8 * (d - a)
            and abs(a + d - x - r) < 0.35 * (r - x)
            and (c >= b or e <= y)
        )
        if aligned and len(groups) == 2:
            for m in (first, second):
                labels[m] = len(parts) + 1
                parts.append(
                    ("Arm", shape_of(filled(m)), bounds(m), "Aligned isolated strip")
                )
            return (
                "Dipole-like pair",
                parts,
                labels,
                ["Two strips only. Verify the excitation gap."],
            )
        raise ValueError(
            "Multiple similar regions. Check for an array or multiple views"
        )
    if min(r - x, b - y) < 10 or max((r - x) / (b - y), (b - y) / (r - x)) > 8:
        raise ValueError("Region too narrow for a patch")
    if len(groups) > 1:
        notes.append("Only the largest connected region was analysed.")
    body, feed = (first, None) if ground else split_feed(first)
    solid = filled(body)
    shape = shape_of(solid)
    if solid.sum() < mask.size * 0.025:
        raise ValueError("Foreground too small")
    role = "Ground" if ground else "Patch"
    labels[body] = len(parts) + 1
    parts.append(
        (role, shape, bounds(body), "Caption and contour" if ground else "Main contour")
    )
    if feed:
        labels[first & ~body] = len(parts) + 1
        parts.append(("Feed", "Strip", feed, "Narrow extension"))
    hole_groups = []
    if body.sum() / solid.sum() < 0.20:
        notes.append("Outline or ring. Interior not interpreted as a slot.")
    else:
        hole_groups = components(solid & ~body, max(12, int(solid.sum() * 0.00045)))
        for size, runs in hole_groups[:40]:
            hole = unpack(mask.shape, runs)
            labels[hole] = len(parts) + 1
            parts.append(("Slot", shape_of(hole), bounds(hole), "Enclosed opening"))
        if len(hole_groups) > 40:
            notes.append("Showing the 40 largest openings.")
    title = shape + " " + role.lower()
    if hole_groups:
        title += " / %d opening%s" % (
            len(hole_groups),
            "s" if len(hole_groups) != 1 else "",
        )
        if len(hole_groups) >= 5:
            notes.append(
                "Repeated openings. Verify any fractal interpretation against the paper."
            )
    if any(p[0] == "Board" for p in parts):
        notes.append(
            "Board denotes a colour boundary. Verify substrate and layer order."
        )
    return title, parts, labels, notes


def overlay(image, parts, labels, path, mask_path):
    from PIL import ImageColor

    indexed = Image.fromarray(labels)
    palette = [26, 35, 49]
    for p in parts:
        palette.extend(ImageColor.getrgb(COLORS[p["role"]]))
    indexed.putpalette(palette + [0] * (768 - len(palette)))
    indexed.save(mask_path)
    rgb = np.asarray(image).copy()
    pixels = np.asarray(indexed.convert("RGB"))
    pad = np.pad(labels, 2)
    edge = np.zeros(labels.shape, dtype=bool)
    for dy, dx in [(0, 2), (2, 0), (4, 2), (2, 4)]:
        edge |= pad[dy : dy + image.height, dx : dx + image.width] != labels
    edge &= labels > 0
    rgb[edge] = pixels[edge]
    im = Image.fromarray(rgb)
    pen = ImageDraw.Draw(im)
    font = ImageFont.load_default()
    for i, part in enumerate(parts, 1):
        x, y, r, b = part["box"]
        color = COLORS[part["role"]]
        text = str(i)
        tw = int(pen.textlength(text, font=font)) + 8
        u, v = max(0, min(x, im.width - tw)), max(0, min(y, im.height - 17))
        pen.rectangle((u, v, u + tw, v + 16), fill="#102033", outline=color, width=2)
        pen.text((u + 4, v + 2), text, font=font, fill="white")
    im.save(path)


def analyze_figure(fig, page, index, out):
    result = dict(
        page=page,
        figure=index,
        source=fig["png"],
        method=fig["method"],
        caption=fig["caption"],
        pdf_box=fig["bbox"],
        parts=[],
        notes=[],
        status="Review",
        label="Unclassified",
        overlay=None,
        mask=None,
    )
    if fig.get("multi") or fig.get("review"):
        result["label"] = fig.get("review") or "Đã tách hình • xem các vùng panel"
        return result
    if fig["category"] == "Results":
        result.update(status="Skipped", label="Results figure")
        return result
    with Image.open(Path(out) / fig["png"]) as src:
        im = src.convert("RGB")
    im.thumbnail((MAX_EDGE, MAX_EDGE), Image.Resampling.LANCZOS)
    w, h = im.size
    result["analysis_size_px"] = [w, h]
    if fig["category"] == "Scan":
        result["notes"].append("Full-page scan. Text and drawings may be connected.")
    try:
        if fig["method"]=="stage":
            from .stages import segment as stage_segment
            title,parts,labels,notes=stage_segment(im,fig["stage"])
            result.update(stage=fig["stage"],side="top")
        elif fig["method"] in ("panel", "manual"):
            from .pdf_panels import segment, metal_color

            c = fig.get("color") or metal_color(im,fig.get("side")=="bottom")
            title, parts, labels, notes = segment(
                im,
                c,
                fig.get("tol", 34),
                fig.get("side") == "bottom",
                fig.get("board", True),
                fig.get("cleanup", "annotations"),
            )
            result.update(color=c, side=fig.get("side", "unknown"))
        else:
            title, parts, labels, notes = infer(im, fig["caption"])
    except ValueError as exc:
        result["notes"].append(str(exc))
        return result
    result.update(status="Candidate", label=title)
    result["notes"].extend(notes)
    x, y, r, b = fig["bbox"]
    for role, shape, box, basis in parts:
        # Derive exported dimensions directly from the final label image.
        box = bounds(labels == len(result["parts"]) + 1) or box
        norm = [round(t / n, 6) for t, n in zip(box, [w, h, w, h])]
        pdf = [
            round(o + f * size, 3)
            for o, f, size in zip([x, y, x, y], norm, [r - x, b - y, r - x, b - y])
        ]
        result["parts"].append(
            dict(
                id=len(result["parts"]) + 1,
                role=role,
                shape=shape,
                box=box,
                normalized=norm,
                pdf_box=pdf,
                basis=basis,
            )
        )
    name = Path(fig["png"]).stem + "_geometry.png"
    mask_name = Path(fig["png"]).stem + "_mask.png"
    overlay(im, result["parts"], labels, Path(out) / name, Path(out) / mask_name)
    result["mask"] = mask_name
    result["overlay"] = name
    return result


def analyze_page(page, out):
    records = []
    for i, fig in enumerate(page["figures"], 1):
        try:
            records.append(analyze_figure(fig, page["page"], i, out))
        except (OSError, ValueError, RuntimeError, ArithmeticError, IndexError) as exc:
            page["warnings"].append("Geometry %d: %s" % (i, exc))
    return records
