from antennas.patch.patch_parameters import resolve_dimensions


class RectangularPatchGenerator:
    def __init__(self, parameters=None):

        self.parameters = parameters or {}

    def generate(self):

        p = resolve_dimensions("rectangular", self.parameters)

        L = p["patch_length_mm"]
        W = p["patch_width_mm"]

        Lg = p["ground_length_mm"]
        Wg = p["ground_width_mm"]

        h = p["substrate_height_mm"]
        tc = p["copper_thickness_mm"]
        wf = p["feed_width_mm"]

        x_ground_left = -Lg / 2
        x_patch_left = -L / 2

        code = f'''
' Universal Antenna Designer
' Rectangular Microstrip Patch

With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
End With

With Material
    .Reset
    .Name "UAD_Dielectric"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "{p["epsilon_r"]:.6f}"
    .Mue "1.0"
    .Kappa "0.0"
    .TanD "{p["tan_delta"]:.8f}"
    .TanDFreq "{p["frequency_ghz"]:.6f}"
    .TanDGiven "True"
    .TanDModel "ConstTanD"
    .Create
End With

With Brick
    .Reset
    .Name "Substrate"
    .Component "UAD_Rectangular"
    .Material "UAD_Dielectric"
    .Xrange "{-Lg / 2:.6f}", "{Lg / 2:.6f}"
    .Yrange "{-Wg / 2:.6f}", "{Wg / 2:.6f}"
    .Zrange "0", "{h:.6f}"
    .Create
End With

With Brick
    .Reset
    .Name "Ground"
    .Component "UAD_Rectangular"
    .Material "PEC"
    .Xrange "{-Lg / 2:.6f}", "{Lg / 2:.6f}"
    .Yrange "{-Wg / 2:.6f}", "{Wg / 2:.6f}"
    .Zrange "{-tc:.6f}", "0"
    .Create
End With

With Brick
    .Reset
    .Name "Patch"
    .Component "UAD_Rectangular"
    .Material "PEC"
    .Xrange "{-L / 2:.6f}", "{L / 2:.6f}"
    .Yrange "{-W / 2:.6f}", "{W / 2:.6f}"
    .Zrange "{h:.6f}", "{h + tc:.6f}"
    .Create
End With

With Brick
    .Reset
    .Name "Feed_Line"
    .Component "UAD_Rectangular"
    .Material "PEC"
    .Xrange "{x_ground_left:.6f}", "{x_patch_left:.6f}"
    .Yrange "{-wf / 2:.6f}", "{wf / 2:.6f}"
    .Zrange "{h:.6f}", "{h + tc:.6f}"
    .Create
End With
'''

        from materials.metals import patch_metal
        return p, patch_metal(code, p.get("conductor","PEC"))
