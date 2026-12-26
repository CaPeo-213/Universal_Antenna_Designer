"""Geometry only. Simulation Setup adds a single discrete port."""

from functools import partial

from antennas.registry import AntennaSpec

from .model import TEMPLATES, calculate, defaults

from materials.metals import metal_block


def cylinder(name, material, radius, low, high):
    return f'''With Cylinder
    .Reset
    .Name "{name}"
    .Component "UAD_Monopole"
    .Material "{material}"
    .Axis "z"
    .OuterRadius "{radius:.6f}"
    .InnerRadius "0"
    .Xcenter "0"
    .Ycenter "0"
    .Zrange "{low:.6f}", "{high:.6f}"
    .Segments "0"
    .Create
End With'''


class MonopoleGenerator:
    def __init__(self, kind, parameters):
        self.kind = kind
        self.parameters = parameters

    def generate(self):
        d = calculate(self.kind, self.parameters)
        blocks = [
            'With Units\n    .Geometry "mm"\n    .Frequency "GHz"\n    .Time "ns"\nEnd With'
        ]
        material = d["material"]
        material, block = metal_block("Monopole", material)
        if block:
            blocks.append(block)
        bottom = -d["ground_thickness_mm"]
        if d["ground_shape"] == "circular":
            ground = cylinder(
                "Monopole_Ground", material, d["ground_radius_mm"], bottom, 0
            )
        else:
            x, y = d["ground_length_mm"] / 2, d["ground_width_mm"] / 2
            ground = f'''With Brick
    .Reset
    .Name "Monopole_Ground"
    .Component "UAD_Monopole"
    .Material "{material}"
    .Xrange "{-x:.7f}", "{x:.7f}"
    .Yrange "{-y:.7f}", "{y:.7f}"
    .Zrange "{bottom:.6f}", "0.000000"
    .Create
End With'''
        blocks.append(ground)
        blocks.append(
            cylinder(
                "Monopole_Rod",
                material,
                d["radius_mm"],
                d["gap_mm"],
                d["tip_height_mm"],
            )
        )
        return d, "\n\n".join(blocks)


def launch(kind, window):
    from gui.monopole_dialog import MonopoleDialog

    dialog = MonopoleDialog(window, kind)
    try:
        dialog.exec()
    finally:
        dialog.deleteLater()


def register(registry):
    for kind, (name, _, description) in TEMPLATES.items():
        registry.register(
            AntennaSpec(
                key=kind,
                name=name,
                family="Monopole",
                description=description,
                factory=partial(MonopoleGenerator, kind),
                defaults=partial(defaults, kind),
                aliases=("quarter_wave_monopole", "don_cuc")
                if kind == "monopole"
                else (),
                designer=partial(launch, kind),
                preview=dict,
            )
        )
