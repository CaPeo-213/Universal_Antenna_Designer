class VBAMacroGenerator:
    @staticmethod
    def create_message_box(message):

        message = str(message).replace('"', '""')

        return """
MsgBox "{0}", vbInformation, "Universal Antenna Designer"
""".format(message)

    @staticmethod
    def create_demo_brick():

        return """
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

    @staticmethod
    def set_units():

        return """
With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
    .Voltage "V"
    .Resistance "Ohm"
End With
"""

    @staticmethod
    def create_parameter(name, value):

        name = str(name)

        if not name.replace("_", "").isalnum():
            raise ValueError("Invalid parameter name")

        value = float(value)

        if value <= 0:
            raise ValueError("Parameter must be positive")

        return """
StoreDoubleParameter "{0}", {1}
""".format(name, value)
