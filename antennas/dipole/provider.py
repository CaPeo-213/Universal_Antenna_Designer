from functools import partial

from antennas.registry import AntennaSpec

from .model import TEMPLATES, calculate, defaults, spans

from materials.metals import metal_block


class DipoleGenerator:
    def __init__(self, kind, parameters):
        self.kind = kind
        self.parameters = parameters

    def generate(self):
        d = calculate(self.kind, self.parameters)
        axis = d["axis"]
        material = d["material"]
        blocks = [
            'With Units\n    .Geometry "mm"\n    .Frequency "GHz"\n    .Time "ns"\nEnd With'
        ]
        material, block = metal_block("Dipole", material)
        if block:
            blocks.append(block)
        centers = "\n".join(f'    .{k}center "0"' for k in "XYZ" if k != axis)
        for side, (lo, hi) in zip(("Negative", "Positive"), spans(d)):
            blocks.append(f'''With Cylinder
    .Reset
    .Name "Dipole_{side}"
    .Component "UAD_Dipole"
    .Material "{material}"
    .Axis "{axis.lower()}"
    .OuterRadius "{d["radius_mm"]:.6f}"
    .InnerRadius "0"
{centers}
    .{axis}range "{lo:.7f}", "{hi:.7f}"
    .Segments "0"
    .Create
End With''')
        return d, "\n\n".join(blocks)


def launch(kind, window):
    from gui.dipole_dialog import DipoleDialog

    dialog = DipoleDialog(window, kind)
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
                family="Dipole",
                description=description,
                factory=partial(DipoleGenerator, kind),
                defaults=partial(defaults, kind),
                aliases=("half_wave_dipole", "luong_cuc") if kind == "dipole" else (),
                designer=partial(launch, kind),
                preview=dict,
            )
        )
