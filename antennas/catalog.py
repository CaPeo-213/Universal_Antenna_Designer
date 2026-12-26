"""Composition root. Add each installed family's provider to PROVIDERS."""

from antennas.dipole import provider as dipole_provider
from antennas.monopole import provider as monopole_provider
from antennas.patch import provider
from antennas.yagi import provider as yagi_provider
from antennas.fractal import provider as fractal_provider
from antennas.slotted import provider as slot_provider
from antennas.registry import GeneratorRegistry

PROVIDERS = (
    provider,
    dipole_provider,
    monopole_provider,
    yagi_provider,
    fractal_provider,
    slot_provider,
)


def build_registry(providers=PROVIDERS):
    registry = GeneratorRegistry()
    for module in providers:
        module.register(registry)
    return registry


REGISTRY = build_registry()
