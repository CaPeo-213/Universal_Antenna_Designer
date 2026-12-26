from antennas.patch.patch_parameters import resolve_dimensions


class CircularPatchGenerator:
    def __init__(self, parameters=None):

        self.parameters = parameters or {}

    def generate(self):

        p = resolve_dimensions("circular", self.parameters)

        r = p["patch_radius_mm"]

        rg = p["ground_radius_mm"]

        h = p["substrate_height_mm"]

        tc = p["copper_thickness_mm"]

        code = f'''
' Universal Antenna Designer
' Circular Microstrip Patch

With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
End With

With Material
    .Reset
    .Name "UAD_Circular_Dielectric"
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

With Cylinder
    .Reset
    .Name "Circular_Substrate"
    .Component "UAD_Circular"
    .Material "UAD_Circular_Dielectric"
    .Axis "z"
    .OuterRadius "{rg:.6f}"
    .InnerRadius "0"
    .Xcenter "0"
    .Ycenter "0"
    .Zrange "0", "{h:.6f}"
    .Segments "0"
    .Create
End With

With Cylinder
    .Reset
    .Name "Circular_Ground"
    .Component "UAD_Circular"
    .Material "PEC"
    .Axis "z"
    .OuterRadius "{rg:.6f}"
    .InnerRadius "0"
    .Xcenter "0"
    .Ycenter "0"
    .Zrange "{-tc:.6f}", "0"
    .Segments "0"
    .Create
End With

With Cylinder
    .Reset
    .Name "Circular_Patch"
    .Component "UAD_Circular"
    .Material "PEC"
    .Axis "z"
    .OuterRadius "{r:.6f}"
    .InnerRadius "0"
    .Xcenter "0"
    .Ycenter "0"
    .Zrange "{h:.6f}", "{h + tc:.6f}"
    .Segments "0"
    .Create
End With
'''

        from materials.metals import patch_metal
        return p, patch_metal(code, p.get("conductor","PEC"))
