Sub Main()
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
With Material
 .Reset
 .Name "UAD_MS_Dielectric"
 .Folder ""
 .FrqType "all"
 .Type "Normal"
 .Epsilon "3.55"
 .Mue "1.0"
 .Kappa "0.0"
 .TanD "0.0027"
 .TanDFreq "2.485"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
With Material
    .Reset
    .Name "UAD_MS_Copper"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "1"
    .Mue "1"
    .Kappa "58000000"
    .Create
End With
With Brick
 .Reset
 .Name "Board"
 .Component "UAD_MS"
 .Material "UAD_MS_Dielectric"
 .Xrange "-5.000000000", "20.785535954"
 .Yrange "-3.548700500", "10.710660630"
 .Zrange "0.000000000", "0.508000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.000000000", "20.785535954"
 .Yrange "-3.548700500", "10.710660630"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "L1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "6.137861382"
 .Yrange "-0.123644663", "0.123644663"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Tee2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "6.137861382", "9.647674573"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Open2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "6.137861382", "9.647674573"
 .Yrange "0.548700499", "7.710660634"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "L3"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "9.647674573", "15.785535954"
 .Yrange "-0.123644663", "0.123644663"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Input"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.000000000", "-0.000000000"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Output"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "15.785535954", "20.785535954"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
ChangeSolverType "HF Time Domain"
Solver.FrequencyRange "1.5904", "3.5784"
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-5.0000000", "0.0000000", "0.0000000"
    .SetP2 "False", "-5.0000000", "0.0000000", "0.5080000"
    .Create
End With
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "20.7855360", "0.0000000", "0.0000000"
    .SetP2 "False", "20.7855360", "0.0000000", "0.5080000"
    .Create
End With
End Sub
