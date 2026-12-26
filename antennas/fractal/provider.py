from functools import partial

from antennas.registry import AntennaSpec

from .model import TEMPLATES, calculate, defaults, strips

from materials.metals import metal_block


class FractalGenerator:
    def __init__(self, kind, parameters):
        self.kind = kind
        self.parameters = parameters

    def generate(self):
        d = calculate(self.kind, self.parameters)
        material = d["material"]
        blocks = [
            'With Units\n    .Geometry "mm"\n    .Frequency "GHz"\n    .Time "ns"\nEnd With'
        ]
        material, block = metal_block("Fractal", material)
        if block:
            blocks.append(block)
        for arm, i, box in strips(d):
            name = arm if not i else f"{arm}_{i:03}"
            ranges = "\n".join(
                f'    .{k}range "{a:.7f}", "{b:.7f}"'
                for k, a, b in zip("XYZ", box[::2], box[1::2])
            )
            blocks.append(f'''With Brick
    .Reset
    .Name "{name}"
    .Component "UAD_Fractal"
    .Material "{material}"
{ranges}
    .Create
End With''')
            if i:
                blocks.append(f'Solid.Add "UAD_Fractal:{arm}", "UAD_Fractal:{name}"')
        return d, "\n\n".join(blocks)


def launch(kind, window):
    from gui.fractal_dialog import FractalDialog

    dialog = FractalDialog(window, kind)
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
                family="Fractal",
                description=description,
                factory=partial(FractalGenerator, kind),
                defaults=partial(defaults, kind),
                aliases=(kind + "_dipole",),
                designer=partial(launch, kind),
                preview=dict,
            )
        )
