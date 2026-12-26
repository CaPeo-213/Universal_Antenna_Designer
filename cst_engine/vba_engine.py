from antennas.catalog import REGISTRY


class VBAEngine:
    def __init__(self, controller):
        self.controller = controller
        self.history_count = 0

    def execute(self, title, code):
        if self.controller is None:
            raise RuntimeError("CST Controller is not initialized.")

        self.controller.execute_vba(title, code)
        self.history_count += 1

    def test_connection(self):
        code = """
MsgBox "Universal Antenna Designer VBA Engine is working.", _
       vbInformation, "UAD Test"
"""
        self.execute("UAD - VBA Connection Test", code)

    def create_demo_brick(self):
        code = """
With Brick
    .Reset
    .Name "UAD_TestBrick"
    .Component "UAD_Test"
    .Material "PEC"
    .Xrange "-5", "5"
    .Yrange "-5", "5"
    .Zrange "0", "2"
    .Create
End With
"""
        self.execute("UAD - Create Demo Brick", code)

    def configure_units(self):
        code = """
With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
    .Voltage "V"
    .Resistance "Ohm"
End With
"""
        self.execute("UAD - Configure Units", code)

    def add_parameter(self, name, value):
        if not name.replace("_", "").isalnum():
            raise ValueError("Invalid parameter name.")

        value = float(value)

        code = f'StoreDoubleParameter "{name}", {value:.8f}'

        self.execute("UAD - Add Parameter", code)

    def create_antenna(self, antenna_type, parameters=None):
        spec = REGISTRY.get(antenna_type)
        result, code = REGISTRY.generate(spec.key, parameters)
        self.execute(f"UAD - Generate {spec.name}", code)
        return result

    def create_rectangular_patch(self, parameters=None):
        return self.create_patch("rectangular", parameters)

    def create_patch(self, antenna_type, parameters=None):
        if REGISTRY.get(antenna_type).family != "Patch":
            raise ValueError("Expected a patch antenna")
        return self.create_antenna(antenna_type, parameters)
