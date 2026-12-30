"""One selector catalog for legacy generators, planar CAD, fractals and arrays."""

from dataclasses import dataclass
from antennas.catalog import REGISTRY
from antennas import pro
from antennas.fractal.pro import LIMITS


@dataclass(frozen=True)
class Entry:
    key: str
    name: str
    family: str
    description: str

    def matches(self, text, family):
        data = " ".join((self.key, self.name, self.family, self.description)).casefold()
        return family in (None, self.family) and all(
            w in data for w in text.casefold().split()
        )


FRACTALS = {
    "fp_"
    + k.lower(): Entry(
        "fp_" + k.lower(),
        k + " • Fractal Pro",
        "Fractal Pro",
        "Mẫu in trên bo có ground. Mở Fractal Pro để đổi cấp.",
    )
    for k in LIMITS
}
CROSS = "cross45"
EXTRA = {
    **pro.TEMPLATES,
    **FRACTALS,
    CROSS: Entry(
        CROSS,
        "Cross dipole ±45°",
        "Dual polarization",
        "Hai lưỡng cực chéo lệch cao độ, hai cổng độc lập.",
    ),
}
ENTRIES = {**{s.key: s for s in REGISTRY.search()}, **EXTRA}


def search(text="", family=None, registry=REGISTRY):
    from core.vi import accentless, vi

    def original(query):
        matches = registry.search(query, family)
        if registry is REGISTRY:
            matches += tuple(s for s in EXTRA.values() if s.matches(query, family))
        return matches

    if not text.strip():
        return original("")
    words = accentless(text).split()
    ids = {s.key for s in original(text)}

    def matches(s):
        label = " ".join([s.name, s.family, s.description])
        full = accentless(s.key + " " + label + " " + vi(label))
        return s.key in ids or all(word in full for word in words)

    return tuple(s for s in original("") if matches(s))


def planar(key):
    if key in FRACTALS:
        from antennas.fractal.pro import build

        return build(dict(kind=FRACTALS[key].name.split()[0]))
    return pro.build(key)
