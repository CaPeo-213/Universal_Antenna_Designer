"""Map dimensions to segmented regions, with one independent scale per figure."""
import csv
import json
import math
from pathlib import Path
import re
from statistics import median

from .dimension_text import FIG, clean, extract

TARGETS = {
    "W": ("Patch", "W"), "L": ("Patch", "L"),
    "Wp": ("Patch", "W"), "Lp": ("Patch", "L"),
    "Side": ("Patch", "Side"), "R": ("Patch", "Radius"), "D": ("Patch", "Diameter"),
    "Wf": ("Feed", "Short"), "Lf": ("Feed", "Long"),
    "Wg": ("Ground", "W"), "Lg": ("Ground", "L"),
    "Wb": ("Board", "W"), "Lb": ("Board", "L"),
    "SlotW": ("Slot", "Short"), "SlotL": ("Slot", "Long"),
}
for role in ("Patch", "Ground", "Board"):
    for axis in "XY":
        TARGETS[role + axis] = (role, axis)


def extents(part):
    x, y, r, b = part["box"]
    return r - x, b - y


def measure(part, axis):
    w, h = extents(part)
    if axis in ("Radius", "Diameter") and part["shape"] != "Circular":
        raise ValueError("Circular feature required")
    if axis == "Side" and part["shape"] != "Square":
        raise ValueError("Square feature required")
    return {"X": w, "Y": h, "Side": (w+h)/2, "Radius": (w+h)/4,
            "Diameter": (w+h)/2}[axis]


def match(parts, hit, width_axis):
    role, axis = TARGETS[hit["symbol"]]
    choices = [p for p in parts if p["role"] == role]
    if len(choices) != 1:
        return None
    p = choices[0]
    w, h = extents(p)
    if axis in ("W", "L"):
        if role == "Patch" and p["shape"] not in ("Square", "Rectangular"):
            return None
        axis = width_axis if axis == "W" else ("Y" if width_axis == "X" else "X")
    if axis in ("Short", "Long"):
        axis = "X" if (w <= h) == (axis == "Short") else "Y"
    try:
        px = measure(p, axis)
    except ValueError:
        return None
    return dict(candidate_id=hit["id"], symbol=hit["symbol"], part_id=p["id"],
                role=role, axis=axis, pixels=px, mm=hit["mm"], px_per_mm=px/hit["mm"])


def fit(links):
    # A broad feature is less sensitive to a one-pixel segmentation error.
    if not links:
        return None, False
    unique = {}
    for a in links:
        key = (a["part_id"], a["axis"])
        if key in unique and not math.isclose(unique[key]["mm"], a["mm"], rel_tol=1e-6):
            return None, False
        unique[key] = a
    used = list(unique.values())
    broad = [a for a in used if a["pixels"] >= 24] or used
    scale = median(a["px_per_mm"] for a in broad)
    # Repeated reports of the same physical dimension must agree.
    if len({a["symbol"] for a in links}) != len({(a["symbol"], a["mm"]) for a in links}):
        return None, False
    ok = all(abs(a["pixels"] - a["mm"] * scale) <= 2 + .04*a["pixels"] for a in links)
    return scale, ok


def apply_scale(item, scale):
    item["px_per_mm"] = scale
    item["mm_per_px"] = 1 / scale if scale else None
    for part in item["parts"]:
        part["box_mm"] = [round(x / scale, 6) for x in part["box"]] if scale else None
        part["size_mm"] = [round(x / scale, 6) for x in extents(part)] if scale else None
    for link in item["links"]:
        link["residual_px"] = round(link["pixels"] - link["mm"] * scale, 5) if scale else None


def calibrate(fig, hits):
    parts = [{k: p[k] for k in ("id", "shape", "role", "box")} for p in fig["parts"]]
    result = dict(page=fig["page"], figure=fig["figure"], label=fig["label"],
                  source=fig["source"], overlay=fig.get("overlay"), parts=parts,
                  analysis_size_px=fig.get("analysis_size_px"), notes=[], links=[],
                  unmatched_ids=[], width_axis=None, status="No reference", manual=None)
    feed = next((p for p in parts if p["role"] == "Feed"), None)
    preferred = "X" if not feed or extents(feed)[1] >= extents(feed)[0] else "Y"
    trials = {}
    for axis in ("X", "Y"):
        links = [link for hit in hits if (link := match(parts, hit, axis))]
        trials[axis] = (links, *fit(links))
    other = "X" if preferred == "Y" else "Y"
    if not trials[preferred][2] and trials[other][2]:
        preferred, other = other, preferred
        if feed:
            result["notes"].append("Paper dimensions favour an axis different from the feed convention.")
    links, scale, ok = trials[preferred]
    result["links"] = links
    result["unmatched_ids"] = [h["id"] for h in hits if not any(a["candidate_id"] == h["id"] for a in links)]
    oriented = any(TARGETS[a["symbol"]][1] in ("W", "L") for a in links)
    if oriented:
        result["width_axis"] = preferred
    if not parts:
        result["status"] = "No geometry"
    elif re.search(r"not (?:drawn )?to scale|khong (?:theo|dung) (?:ti|ty) le", clean(fig.get("caption", ""))):
        result["status"] = "Not to scale"
        scale = None
    elif links and not ok:
        result["status"] = "Conflict"
        result["notes"].append("References disagree. Check units, view, axis and segmentation.")
        scale = None
    elif oriented and not feed and trials[other][2] and not math.isclose(scale, trials[other][1], rel_tol=.01):
        result["status"] = "Ambiguous axis"
        result["width_axis"] = None
        result["notes"].append("X and Y both fit. Select a known part and axis.")
        scale = None
    elif links:
        axes = {(a["part_id"], "radial" if a["axis"] in ("Radius","Diameter") else a["axis"])
                for a in links}
        result["status"] = "Consistent" if len(axes) > 1 else "Single reference"
        if len(axes) == 1:
            result["notes"].append("One reference only. Check the image proportions.")
        if max(a["pixels"] for a in links) < 24:
            result["notes"].append("Short reference. Pixel rounding can strongly affect the scale.")
    if result["unmatched_ids"]:
        result["notes"].append("Some dimensions have no unique compatible part.")
    apply_scale(result, scale)
    return result


def map_document(data):
    hits = extract(data["pages"])
    figures = data["geometry"]["figures"]
    captions = [FIG.search(clean(f.get("caption",""))) for f in figures]
    numbers = [m[1] if m else None for m in captions]
    output = []
    for f, number in zip(figures, numbers):
        count = sum(bool(g["parts"]) and g["page"] == f["page"] for g in figures)
        selected = []
        for h in hits:
            if h["figures"]:
                if number and h["figures"] == [number] and numbers.count(number) == 1:
                    selected.append(h)
            elif count == 1 and h["page"] == f["page"]:
                selected.append(h)
        item = calibrate(f, selected)
        if count > 1:
            item["notes"].append("Multiple drawings on this page. Only explicit figure references used.")
        output.append(item)
    return dict(schema="uad.dimensions.1", file=data["file"], sha256=data["sha256"],
                coordinates="Analysis pixels; mm relative to crop top left, X right and Y down. "
                            "Uniform scale per figure. Estimates, not manufacturing dimensions.",
                candidates=hits, figures=output)


def manual_scale(item, part_id, axis, mm, candidate=None):
    if not math.isfinite(mm) or not 1e-6 <= mm <= 1e6:
        raise ValueError("Enter a positive reference in mm (0.000001 to 1000000).")
    part = next((p for p in item["parts"] if p["id"] == part_id), None)
    if not part or axis not in ("X", "Y", "Radius", "Diameter"):
        raise ValueError("Select a valid part and axis.")
    pixels = measure(part, axis)
    if not item["manual"]:
        item["automatic"] = dict(status=item["status"], px_per_mm=item["px_per_mm"])
    item["manual"] = dict(part_id=part_id, axis=axis, pixels=pixels, mm=mm,
                          candidate_id=candidate["id"] if candidate and candidate["mm"] == mm else None)
    item["status"] = "Manual"
    apply_scale(item, pixels/mm)


def reset(item):
    if item["manual"]:
        auto = item.pop("automatic")
        item["manual"] = None
        item["status"] = auto["status"]
        apply_scale(item, auto["px_per_mm"])


def write_mapping(report, out):
    out = Path(out)
    if "tables" in report:
        from .automatic_mapping import write_csv
        write_csv(report,out)
    (out / "dimensions.json").write_text(
        json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2), encoding="utf-8")
    with (out / "dimensions.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["page","figure","status","px_per_mm","id","role","shape",
                         "x_px","y_px","width_px","height_px","width_mm","height_mm"])
        for item in report["figures"]:
            for p in item["parts"]:
                writer.writerow([item["page"], item["figure"], item["status"], item["px_per_mm"],
                                 p["id"], p["role"], p["shape"], *p["box"][:2], *extents(p),
                                 *(p["size_mm"] or ["", ""])])
