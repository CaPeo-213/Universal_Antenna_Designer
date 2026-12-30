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
 .Xrange "-5.250000000", "16.834405990"
 .Yrange "-3.548700500", "20.587794580"
 .Zrange "0.000000000", "0.508000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.250000000", "16.834405990"
 .Yrange "-3.548700500", "20.587794580"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "U1_base"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "3.694801997"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U1_0"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "1.097400998"
 .Yrange "0.548700499", "17.039094077"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U1_1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "2.597400998", "3.694801997"
 .Yrange "0.548700499", "17.039094077"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U2_base"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "3.944801997", "7.639603993"
 .Yrange "16.490393578", "17.587794576"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U2_0"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "3.944801997", "5.042202995"
 .Yrange "0.000000000", "16.490393578"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U2_1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "6.542202995", "7.639603993"
 .Yrange "0.000000000", "16.490393578"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U3_base"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "7.889603993", "11.584405990"
 .Yrange "-0.548700499", "0.548700499"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U3_0"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "7.889603993", "8.987004992"
 .Yrange "0.548700499", "17.039094077"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "U3_1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "10.487004992", "11.584405990"
 .Yrange "0.548700499", "17.039094077"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Input"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.250000000", "-0.250000000"
 .Yrange "11.719447236", "12.816848234"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Output"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "11.834405990", "16.834405990"
 .Yrange "11.719447236", "12.816848234"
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
    .SetP1 "False", "-5.2500000", "12.2681477", "0.0000000"
    .SetP2 "False", "-5.2500000", "12.2681477", "0.5080000"
    .Create
End With
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "16.8344060", "12.2681477", "0.0000000"
    .SetP2 "False", "16.8344060", "12.2681477", "0.5080000"
    .Create
End With
End Sub
