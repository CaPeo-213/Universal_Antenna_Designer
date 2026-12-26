from functools import partial

from antennas.patch.circular_patch_generator import CircularPatchGenerator
from antennas.patch.patch_parameters import DEFAULT_PARAMETERS
from antennas.patch.rectangular_patch_generator import RectangularPatchGenerator
from antennas.registry import AntennaSpec
from preview.patch_geometry import build_patch_geometry


def launch(kind, window):
    window.open_patch_designer(kind)


def register(registry):
    for kind, name, description, alias, factory in (
        (
            "rectangular",
            "Rectangular Patch",
            "Microstrip patch chữ nhật, đường cấp nguồn trên mặt đế.",
            "chu_nhat",
            RectangularPatchGenerator,
        ),
        (
            "circular",
            "Circular Patch",
            "Microstrip patch tròn với mặt đất tròn đồng tâm.",
            "tron",
            CircularPatchGenerator,
        ),
    ):
        registry.register(
            AntennaSpec(
                key=kind,
                name=name,
                family="Patch",
                description=description,
                aliases=(kind + "_patch", alias),
                factory=factory,
                defaults=DEFAULT_PARAMETERS.copy,
                preview=partial(build_patch_geometry, kind),
                designer=partial(launch, kind),
            )
        )
