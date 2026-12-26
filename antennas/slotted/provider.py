from functools import partial

from antennas.registry import AntennaSpec

from .model import TEMPLATES, calculate, cuts, defaults, solids


class Generator:
    def __init__(self, kind, params):
        self.kind = kind
        self.parameters = params

    def generate(self):
        d = calculate(self.kind, self.parameters)
        h = d["substrate_height_mm"]
        t = d["copper_thickness_mm"]
        a = d["patch_length_mm"] / 2
        all_boxes = solids(d)
        from materials.metals import metal_block
        metal, block = metal_block("Slot", d["material"])
        blocks = [
            f'''With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
End With
With Material
    .Reset
    .Name "UAD_Slot_Dielectric"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "{d["epsilon_r"]:.6f}"
    .Mue "1"
    .Kappa "0"
    .TanD "{d["tan_delta"]:.8f}"
    .TanDFreq "{d["frequency_ghz"]:.6f}"
    .TanDGiven "True"
    .TanDModel "ConstTanD"
    .Create
End With'''
        ]
        if block:
            blocks.append(block)

        def brick(name, material, box):
            ranges = "\n".join(
                f'    .{k}range "{lo:.9f}", "{hi:.9f}"'
                for k, lo, hi in zip("XYZ", box[::2], box[1::2])
            )
            blocks.append(f'''With Brick
    .Reset
    .Name "{name}"
    .Component "UAD_Slot"
    .Material "{material}"
{ranges}
    .Create
End With''')

        brick("Ground", metal, all_boxes[0].bounds)
        brick("Substrate", "UAD_Slot_Dielectric", all_boxes[1].bounds)
        brick("Patch", metal, (-a, a, -a, a, h, h + t))
        for i, rect in enumerate(cuts(d)):
            brick(f"Cut_{i}", "Vacuum", (*rect, h, h + t))
            blocks.append(f'Solid.Subtract "UAD_Slot:Patch", "UAD_Slot:Cut_{i}"')
        x0, x1, *rest = all_boxes[-1].bounds
        # Small overlap entirely inside the central patch for a robust union.
        brick("Inset_Feed", metal, (x0, x1 + min(0.01, -x1 / 2), *rest))
        blocks.append('Solid.Add "UAD_Slot:Patch", "UAD_Slot:Inset_Feed"')
        return d, "\n\n".join(blocks)


def launch(kind, window):
    from gui.slot_dialog import SlotDialog

    dialog = SlotDialog(window, kind)
    try:
        dialog.exec()
    finally:
        dialog.deleteLater()


def register(registry):
    for key, (name, _, desc) in TEMPLATES.items():
        registry.register(
            AntennaSpec(
                key=key,
                name=name,
                family="Fractal Patch",
                description=desc,
                factory=partial(Generator, key),
                defaults=partial(defaults, key),
                designer=partial(launch, key),
                preview=solids,
            )
        )
