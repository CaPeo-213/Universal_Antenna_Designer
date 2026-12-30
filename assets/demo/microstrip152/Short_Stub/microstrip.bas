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
 .Yrange "-3.548700500", "22.096462670"
 .Zrange "0.000000000", "0.508000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.000000000", "42.095524346"
 .Yrange "-3.548700500", "22.096462670"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Stub1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-0.548700499", "0.548700499"
 .Yrange "0.548700499", "19.096462672"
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
 .Yrange "0.548700499", "19.096462672"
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
 .Yrange "0.548700499", "19.096462672"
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
With Cylinder
 .Reset
 .Name "Tool1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Axis "z"
 .OuterRadius "0.1500000000"
 .InnerRadius "0"
 .Xcenter "0.0000000000"
 .Ycenter "18.5477621730"
 .Zrange "0", "0.5080000000"
 .Segments "0"
 .Create
End With
Solid.Subtract "UAD_MS:Board", "UAD_MS:Tool1"
With Cylinder
 .Reset
 .Name "Via1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Axis "z"
 .OuterRadius "0.1500000000"
 .InnerRadius "0"
 .Xcenter "0.0000000000"
 .Ycenter "18.5477621730"
 .Zrange "0", "0.5080000000"
 .Segments "0"
 .Create
End With
With Cylinder
 .Reset
 .Name "Tool2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Axis "z"
 .OuterRadius "0.1500000000"
 .InnerRadius "0"
 .Xcenter "18.5477621730"
 .Ycenter "18.5477621730"
 .Zrange "0", "0.5080000000"
 .Segments "0"
 .Create
End With
Solid.Subtract "UAD_MS:Board", "UAD_MS:Tool2"
With Cylinder
 .Reset
 .Name "Via2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Axis "z"
 .OuterRadius "0.1500000000"
 .InnerRadius "0"
 .Xcenter "18.5477621730"
 .Ycenter "18.5477621730"
 .Zrange "0", "0.5080000000"
 .Segments "0"
 .Create
End With
With Cylinder
 .Reset
 .Name "Tool3"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Axis "z"
 .OuterRadius "0.1500000000"
 .InnerRadius "0"
 .Xcenter "37.0955243460"
 .Ycenter "18.5477621730"
 .Zrange "0", "0.5080000000"
 .Segments "0"
 .Create
End With
Solid.Subtract "UAD_MS:Board", "UAD_MS:Tool3"
With Cylinder
 .Reset
 .Name "Via3"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Axis "z"
 .OuterRadius "0.1500000000"
 .InnerRadius "0"
 .Xcenter "37.0955243460"
 .Ycenter "18.5477621730"
 .Zrange "0", "0.5080000000"
 .Segments "0"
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
