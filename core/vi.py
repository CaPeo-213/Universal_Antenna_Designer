"""Vietnamese presentation strings. Input values, source documents and API IDs stay unchanged."""

import re
import unicodedata
from pathlib import Path
from functools import lru_cache

GLOSSARY = {}
for row in Path(__file__).with_suffix(".txt").read_text(encoding="utf8").splitlines():
    if row and not row.startswith("#"):
        key, value = row.split("|", 1)
        GLOSSARY[key.casefold()] = value


def accentless(text):
    text = unicodedata.normalize("NFD", text.casefold().replace("đ", "d"))
    return "".join(c for c in text if not unicodedata.combining(c))


_terms = "|".join(
    re.escape(k).replace(r"\ ", r"[ \t]+")
    for k in sorted(GLOSSARY, key=len, reverse=True)
)
# Preserve HTML tags, UAD identifiers, drive paths and file names embedded in messages.
_pattern = re.compile(
    r"(<[a-z/][^>]*>|(?:[a-z]:[\\/]|(?<!\S)/(?!\s))[^\n•|]+|[\w.-]+\.(?:json|pdf|cst|csv|png|bas|s2p|ffs|xlsx|docx|txt|py|log|yaml)\b|Universal Antenna Designer)|(?<!\w)(?:"
    + _terms
    + r")(?!\w)",
    re.I,
)


def _sub(m):
    if m.group(1):
        return m.group()
    return GLOSSARY.get(" ".join(m.group().casefold().split()), m.group())


@lru_cache(maxsize=2048)
def _label(s):
    if s.casefold() in GLOSSARY:
        return GLOSSARY[s.casefold()]
    if s.startswith(("http://", "https://")):
        return s
    return _pattern.sub(_sub, s.replace("Gain && Efficiency", "Gain & Efficiency"))


def vi(x):
    if not isinstance(x, str):
        return x
    if len(x) > 1024:
        return _label.__wrapped__(x)
    return _label(x)


def labels(xs):
    return [vi(x) for x in xs]
