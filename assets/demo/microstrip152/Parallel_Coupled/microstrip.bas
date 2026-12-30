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
 .TanDFreq "2.44213021766"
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
 .Xrange "-5.000000000", "78.351178304"
 .Yrange "-3.548700500", "8.938304490"
 .Zrange "0.000000000", "0.508000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.000000000", "78.351178304"
 .Yrange "-3.548700500", "8.938304490"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pair1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "36.675589152"
 .Yrange "0.798700499", "1.896101497"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pair2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "18.337794576", "55.013383728"
 .Yrange "2.146101497", "3.243502496"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pair3"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "36.675589152", "73.351178304"
 .Yrange "3.493502496", "4.590903494"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "CoupleIn"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "18.337794576"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "CoupleOut"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "55.013383728", "73.351178304"
 .Yrange "4.840903494", "5.938304492"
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
 .Xrange "73.351178304", "78.351178304"
 .Yrange "4.840903494", "5.938304492"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
ChangeSolverType "HF Time Domain"
Solver.FrequencyRange "1.92", "2.982"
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
    .SetP1 "False", "78.3511783", "5.3896040", "0.0000000"
    .SetP2 "False", "78.3511783", "5.3896040", "0.5080000"
    .Create
End With
End Sub
