"""Offline family ranking. Scores are evidence weights, not probabilities."""

import re
import unicodedata


def fold(text):
    return "".join(
        c
        for c in unicodedata.normalize("NFD", text.casefold().replace("đ", "d"))
        if not unicodedata.combining(c)
    )


FRACTAL = r"fractal|sierpinski|vicsek|minkowski|hilbert|cantor|koch|h tree"
PATCH = (
    r"patch(?:es)?|microstrip (?:antenna|radiator)s?|(?:anten(?:na)?|ang ten) vi dai"
)
RULES = {
    "Fractal Patch": r"(?:%s).{0,65}\b(?:%s|microstrip)|(?:%s|microstrip).{0,65}\b(?:%s)"
    % (FRACTAL, PATCH, PATCH, FRACTAL),
    "Fractal": FRACTAL,
    "Yagi-Uda": r"(?:quasi )?yagi(?: uda)?",
    "LPDA": r"lpda|log ?periodic(?: dipole)?(?: (?:antenna|array|dipole)s?)?",
    "Monopole": r"monopoles?|don cuc|don chan",
    "Dipole": r"dipoles?|luong cuc|chan tu doi",
    "Patch": PATCH,
    "Vivaldi": r"vivaldi|tapered slot antenna",
    "Horn": r"(?:pyramidal |conical |sectoral )?horns?|anten(?:na)? loa",
    "Helical": r"helical|helix antenna|xoan oc tru",
    "Loop": r"(?:small |magnetic |square |circular )?loop antennas?|anten(?:na)? vong",
    "PIFA": r"pifa|planar inverted f(?: antenna)?",
    "Slot": r"(?:slotted waveguide|slot) antennas?|anten(?:na)? khe",
    "Bow-tie": r"bow ?tie(?: antennas?)?",
    "Spiral": r"(?:archimedean |equiangular )?spiral antennas?|anten(?:na)? xoan oc",
    "Reflector": r"parabolic (?:dish|reflector|antenna)|reflector antenna|anten(?:na)? parabol",
    "MIMO": r"mimo antenna(?:s| system)?|antenna system with mimo|mimo smartphone antenna",
    "Array": r"phased arrays?|antenna arrays?|array antennas?|mang (?:anten(?:na)?|ang ten)|(?:patch|dipole|monopole|slot|horn|yagi|microstrip|linear|planar) arrays?",
}
MATCH = {k: re.compile(r"\b(?:" + p + r")\b") for k, p in RULES.items()}
REF = re.compile(
    r"^(?:(?:[ivx]+|\d+)[.)]? )?(?:references|bibliography|tai lieu tham khao)\s*[:.]?(?:\s*\[\d+\].*)?$"
)
PROPOSED = re.compile(
    r"\b(?:we (?:present|propose|design)|this (?:paper|work) (?:proposes|presents)|proposed|de xuat|chung toi thiet ke)\b"
)
CONTEXT = re.compile(
    r"\b(?:related work|previous|prior work|conventional|compared (?:to|with)|tham khao|truoc day|so voi)\b"
)
SPLIT = re.compile(r"(?<=[.!?])\s+|\n\s*\n|;\s*")
DASH = re.compile(r"[-‐‑‒–—_/]+")
QUALIFIERS = {
    "Rectangular": r"rectangular|chu nhat",
    "Circular": r"circular (?:microstrip )?patch|patch (?:tron|hinh tron)|vi dai (?:hinh )?tron",
    "Sierpinski": r"sierpinski",
    "Hilbert": r"hilbert",
    "Koch": r"koch",
    "Vicsek": r"vicsek",
    "Minkowski": r"minkowski",
    "H-Tree": r"h tree",
    "Cantor": r"cantor",
    "Folded": r"folded|gap doi",
}


def normalized(text):
    return " ".join(DASH.sub(" ", fold(text)).split())


def labels(line):
    found = {key for key, regex in MATCH.items() if regex.search(line)}
    if (
        "Patch" in found
        and re.search(r"\b(?:software|security|bug) patch(?:es)?\b", line)
        and "anten" not in line
    ):
        found.discard("Patch")
    if "Fractal Patch" in found:
        found.difference_update(("Fractal", "Patch"))
    if "Yagi-Uda" in found and "driven" in line:
        found.discard("Dipole")
    if "LPDA" in found and re.search(r"log ?periodic dipole", line):
        found.discard("Dipole")
    if "Vivaldi" in found and "tapered slot" in line:
        found.discard("Slot")
    if "Helical" in found and "xoan oc tru" in line:
        found.discard("Spiral")
    if "Fractal" in found:
        found.difference_update(("Dipole", "Monopole"))
    return sorted(found)


def fragments(pages, title):
    if title.strip():
        yield None, "PDF title", 10, title[:500]
    for page in pages:
        lines = []
        ended = False
        for line in page["text"].splitlines():
            if REF.fullmatch(normalized(line)):
                ended = True
                break
            lines.append(line)
        text = re.sub(r"(?<=\w)[-\u00ad]\n(?=[a-z])", "", "\n".join(lines))
        for i, part in enumerate(SPLIT.split(text)):
            part = " ".join(part.split())
            if not part:
                continue
            for offset in range(0, len(part), 500):
                raw = part[offset : offset + 500]
                line = normalized(raw)
                if re.match(r"^\[\d+\]", line):
                    continue
                if PROPOSED.search(line):
                    kind, weight = "Proposed design", 8
                elif CONTEXT.search(line):
                    kind, weight = "Comparison", 1
                elif re.match(
                    r"^(abstract|keywords|index terms|tom tat|tu khoa)\b", line
                ):
                    kind, weight = "Abstract / keywords", 6
                elif re.match(r"^(fig\.?|figure|hinh)\s*\d", line):
                    kind, weight = "Caption", 4
                elif page["page"] == 1 and i < 5 and not offset:
                    kind, weight = "Opening", 5
                else:
                    kind, weight = "Body", 2
                yield page["page"], kind, weight, raw
        if ended:
            break


def recognize(pages, title=""):
    """Keep only the strongest distinct excerpts per type, including source pages."""
    groups = {}
    for page, kind, weight, raw in fragments(pages, title):
        line = normalized(raw)
        # A comparison should not give the baseline the weight of a proposed design.
        parts = re.split(r"\b(?:compared (?:to|with)|in contrast to|so voi)\b", line, 1)
        for index, part in enumerate(parts):
            names = labels(part)
            for name in names:
                score = 1 if index else weight
                if not index and len(parts) > 1 and kind == "Comparison":
                    score = 5
                if name == "Array" and len(names) > 1:
                    score = min(score, 2)
                by_text = groups.setdefault(name, {})
                if line in by_text and by_text[line]["weight"] >= score:
                    if by_text[line]["page"] is None and page is not None:
                        by_text[line].update(
                            page=page, text=raw, source="PDF title / page"
                        )
                    continue
                by_text[line] = dict(
                    page=page,
                    source="Comparison" if index else kind,
                    weight=score,
                    text=raw,
                )
                if len(by_text) > 8:
                    weakest = min(by_text, key=lambda k: by_text[k]["weight"])
                    del by_text[weakest]
    ranked = []
    for family, hits in groups.items():
        evidence = sorted(hits.values(), key=lambda h: -h["weight"])
        # Repetition in the body cannot by itself outweigh a strong title.
        score = evidence[0]["weight"] + min(7, sum(h["weight"] for h in evidence[1:]))
        tags = []
        for phrase in hits:
            for tag, pat in QUALIFIERS.items():
                if tag in ("Rectangular", "Circular") and "Patch" not in family:
                    continue
                if tag == "Folded" and family != "Dipole":
                    continue
                if tag not in (
                    "Rectangular",
                    "Circular",
                    "Folded",
                ) and not family.startswith("Fractal"):
                    continue
                if tag not in tags and re.search(r"\b(?:" + pat + r")\b", phrase):
                    tags.append(tag)
        ranked.append(dict(family=family, score=score, tags=tags, evidence=evidence))
    ranked.sort(key=lambda item: (-item["score"], item["family"]))
    has_text = any(p["text"].strip() for p in pages)
    status = "No match" if has_text else "No text"
    best = "Unclassified"
    if ranked:
        top = ranked[0]["score"]
        if top < 4 or not has_text or ranked[0]["evidence"][0]["weight"] == 1:
            status = "Weak evidence"
        elif len(ranked) > 1 and top - ranked[1]["score"] <= 2:
            status = "Ambiguous"
        else:
            status, best = "Suggested", ranked[0]["family"]
    lead = normalized(pages[0]["text"][:500]) if pages else ""
    focus = ""
    if (
        re.search(r"silicon photonics|photonic integrated circuit", lead)
        and "antenna" not in lead
    ):
        focus = "Quang tử • không tự dựng hình anten"
        best, status = "Unclassified", "Weak evidence"
    elif "mimo antenna" in lead and any(h["family"] == "MIMO" for h in ranked):
        best, status = "MIMO", "Suggested"
        match = re.search(r"(\w+) element (\w+) port mimo", lead)
        focus = "MIMO"
        if match:
            nums = "zero one two three four five six seven eight nine ten".split()
            a, b = [nums.index(t) if t in nums else t for t in match.groups()]
            focus = f"MIMO • {a} phần tử • {b} cổng"
        ranked.sort(key=lambda h: h["family"] != "MIMO")
    elif "patch antenna array" in lead:
        focus = "Mảng anten patch"
    return dict(family=best, status=status, candidates=ranked, focus=focus)
