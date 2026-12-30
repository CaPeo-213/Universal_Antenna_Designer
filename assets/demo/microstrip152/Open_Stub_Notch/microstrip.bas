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
 .Xrange "-5.000000000", "42.095524346"
 .Yrange "-3.548700500", "21.337794580"
 .Zrange "0.000000000", "0.508000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.000000000", "42.095524346"
 .Yrange "-3.548700500", "21.337794580"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Stub1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-0.548700499", "0.548700499"
 .Yrange "0.548700499", "18.337794576"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Space1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "18.547762173"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Stub2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "17.999061674", "19.096462672"
 .Yrange "0.548700499", "18.337794576"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Space2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "18.547762173", "37.095524346"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Stub3"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "36.546823847", "37.644224845"
 .Yrange "0.548700499", "18.337794576"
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
 .Xrange "37.095524346", "42.095524346"
 .Yrange "-0.548700499", "0.548700499"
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
    .SetP1 "False", "42.0955243", "0.0000000", "0.0000000"
    .SetP2 "False", "42.0955243", "0.0000000", "0.5080000"
    .Create
End With
End Sub
