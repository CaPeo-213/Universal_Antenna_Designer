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
 .Xrange "-5.250000000", "9.042202995"
 .Yrange "-3.000000000", "21.886495080"
 .Zrange "0.000000000", "0.508000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.250000000", "9.042202995"
 .Yrange "-3.000000000", "21.886495080"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Finger1"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "0.000000000", "1.097400998"
 .Yrange "0.000000000", "18.886495075"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Finger2"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "1.347400998", "2.444801997"
 .Yrange "0.000000000", "18.886495075"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Finger3"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "2.694801997", "3.792202995"
 .Yrange "0.000000000", "18.886495075"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Input"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "-5.250000000", "-0.250000000"
 .Yrange "12.654511596", "13.751912594"
 .Zrange "0.508000000", "0.543000000"
 .Create
End With
With Brick
 .Reset
 .Name "Output"
 .Component "UAD_MS"
 .Material "UAD_MS_Copper"
 .Xrange "4.042202995", "9.042202995"
 .Yrange "12.654511596", "13.751912594"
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
 .Xcenter "0.5487004992"
 .Ycenter "0.5487004992"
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
 .Xcenter "0.5487004992"
 .Ycenter "0.5487004992"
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
 .Xcenter "1.8961014975"
 .Ycenter "18.3377945760"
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
 .Xcenter "1.8961014975"
 .Ycenter "18.3377945760"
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
 .Xcenter "3.2435024958"
 .Ycenter "0.5487004992"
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
 .Xcenter "3.2435024958"
 .Ycenter "0.5487004992"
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
    .SetP1 "False", "-5.2500000", "13.2032121", "0.0000000"
    .SetP2 "False", "-5.2500000", "13.2032121", "0.5080000"
    .Create
End With
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "9.0422030", "13.2032121", "0.0000000"
    .SetP2 "False", "9.0422030", "13.2032121", "0.5080000"
    .Create
End With
End Sub
