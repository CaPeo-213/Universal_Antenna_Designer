"""Compatibility API for existing scripts and Simulation Setup."""

from types import MappingProxyType

from antennas.catalog import REGISTRY


class PatchRegistry:
    GENERATORS = MappingProxyType(
        {s.key: s.factory for s in REGISTRY.search(family="Patch")}
    )

    @classmethod
    def available_types(cls):
        return [s.key for s in REGISTRY.search(family="Patch")]

    @classmethod
    def create(cls, antenna_type, parameters=None):
        if REGISTRY.get(antenna_type).family != "Patch":
            raise ValueError(f"Unsupported patch type: {antenna_type}")
        return REGISTRY.create(antenna_type, parameters)
