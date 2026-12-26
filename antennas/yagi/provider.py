from functools import partial

from antennas.registry import AntennaSpec

from .model import TEMPLATES, calculate, defaults, rods

from materials.metals import metal_block


class YagiGenerator:
    def __init__(self, kind, parameters):
        self.kind = kind
        self.parameters = parameters

    def generate(self):
        d = calculate(self.kind, self.parameters)
        material = d["material"]
        blocks = [
            'With Units\n    .Geometry "mm"\n    .Frequency "GHz"\n    .Time "ns"\nEnd With'
        ]
        material, block = metal_block("Yagi", material)
        if block:
            blocks.append(block)
        for name, x, lo, hi in rods(d):
            blocks.append(f'''With Cylinder
    .Reset
    .Name "Yagi_{name}"
    .Component "UAD_Yagi"
    .Material "{material}"
    .Axis "z"
    .OuterRadius "{d["radius_mm"]:.6f}"
    .InnerRadius "0"
    .Xcenter "{x:.7f}"
    .Ycenter "0"
    .Zrange "{lo:.7f}", "{hi:.7f}"
    .Segments "0"
    .Create
End With''')
        return d, "\n\n".join(blocks)


def launch(kind, window):
    from gui.yagi_dialog import YagiDialog

    dialog = YagiDialog(window, kind)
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
                family="Yagi-Uda",
                description=description,
                factory=partial(YagiGenerator, kind),
                defaults=partial(defaults, kind),
                aliases=("yagi_uda",),
                designer=partial(launch, kind),
                preview=dict,
            )
        )
