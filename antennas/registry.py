"""Registry for trusted, explicitly installed antenna providers. No Qt or CST imports."""

import re
from copy import deepcopy
from dataclasses import dataclass
from typing import Callable, Optional, Tuple


def normalize(value):
    if not isinstance(value, str):
        raise ValueError("Antenna ID must be a string")
    key = re.sub(r"[ -]+", "_", value.strip().lower())
    if not re.fullmatch(r"[a-z][a-z0-9_]*", key):
        raise ValueError(f"Invalid antenna ID: {value!r}")
    return key


@dataclass(frozen=True)
class AntennaSpec:
    key: str
    name: str
    family: str
    description: str
    factory: Callable
    defaults: Callable
    aliases: Tuple[str, ...] = ()
    preview: Optional[Callable] = None
    designer: Optional[Callable] = None


class GeneratorRegistry:
    def __init__(self):
        self._entries = {}
        self._lookup = {}

    def register(self, spec):
        if not isinstance(spec, AntennaSpec):
            raise TypeError("Expected AntennaSpec")
        if normalize(spec.key) != spec.key or not all(
            isinstance(s, str) and s.strip()
            for s in (spec.name, spec.family, spec.description)
        ):
            raise ValueError("Canonical ID, name, family and description are required")
        if not isinstance(spec.aliases, tuple):
            raise TypeError("aliases must be a tuple")
        if not callable(spec.factory) or not callable(spec.defaults):
            raise TypeError("factory and defaults must be callable")
        if any(
            x is not None and not callable(x) for x in (spec.preview, spec.designer)
        ):
            raise TypeError("Invalid preview or designer")
        keys = [normalize(k) for k in (spec.key, *spec.aliases)]
        if len(set(keys)) != len(keys) or any(k in self._lookup for k in keys):
            raise ValueError(f"Duplicate antenna ID or alias: {spec.key}")
        self._entries[spec.key] = spec
        self._lookup.update(dict.fromkeys(keys, spec))

    def get(self, key):
        try:
            return self._lookup[normalize(key)]
        except KeyError:
            raise ValueError(f"Unknown antenna: {key}") from None

    def search(self, query="", family=None):
        words = query.casefold().split()

        def match(s):
            text = " ".join(
                (s.key, s.name, s.family, s.description, *s.aliases)
            ).casefold()
            return (family is None or s.family == family) and all(
                w in text for w in words
            )

        return tuple(s for s in self._entries.values() if match(s))

    def create(self, key, parameters=None):
        spec = self.get(key)
        params = spec.defaults() if parameters is None else parameters
        if not isinstance(params, dict):
            raise TypeError("Expected a parameter dictionary")
        generator = spec.factory(deepcopy(params))
        if not callable(getattr(generator, "generate", None)):
            raise TypeError(f"{spec.key}: generator must provide generate()")
        return generator

    def generate(self, key, parameters=None):
        result = self.create(key, parameters).generate()
        if not isinstance(result, tuple) or len(result) != 2:
            raise ValueError("Expected (dimensions, VBA)")
        dimensions, code = result
        if (
            not isinstance(dimensions, dict)
            or not dimensions
            or not isinstance(code, str)
            or not code.strip()
        ):
            raise ValueError(f"{key}: empty dimensions or VBA")
        return dimensions, code
