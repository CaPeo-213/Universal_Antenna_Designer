Sub Main()
Call Batch0
End Sub
Sub Item0()
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
With Material
 .Reset
 .Name "UAD_PDF_Dielectric"
 .Folder ""
 .FrqType "all"
 .Type "Normal"
 .Epsilon "3.55"
 .Mue "1.0"
 .Kappa "0.0"
 .TanD "0.0027"
 .TanDFreq "3.05"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
With Material
    .Reset
    .Name "UAD_Circuit187_Copper"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "1"
    .Mue "1"
    .Kappa "58000000"
    .Create
End With
End Sub
Sub Item1()
With Extrude
 .Reset
 .Name "Ground"
 .Component "UAD_Array"
 .Material "UAD_Circuit187_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "26", "-4.5"
 .LineTo "26", "4.5"
 .LineTo "-3", "4.5"
 .LineTo "-3", "-4.5"
 .LineTo "26", "-4.5"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "Laminate"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.508"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "26", "-4.5"
 .LineTo "26", "4.5"
 .LineTo "-3", "4.5"
 .LineTo "-3", "-4.5"
 .LineTo "26", "-4.5"
 .Create
End With
End Sub
Sub Item3()
With Extrude
 .Reset
 .Name "Trace1"
 .Component "UAD_Array"
 .Material "UAD_Circuit187_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0", "-0.548700499165"
 .LineTo "3", "-0.548700499165"
 .LineTo "3", "-0.175"
 .LineTo "9", "-0.175"
 .LineTo "9", "-1.5"
 .LineTo "14", "-1.5"
 .LineTo "14", "-0.175"
 .LineTo "20", "-0.175"
 .LineTo "20", "-0.548700499165"
 .LineTo "23", "-0.548700499165"
 .LineTo "23", "0.548700499165"
 .LineTo "20", "0.548700499165"
 .LineTo "20", "0.175"
 .LineTo "14", "0.175"
 .LineTo "14", "1.5"
 .LineTo "9", "1.5"
 .LineTo "9", "0.175"
 .LineTo "3", "0.175"
 .LineTo "3", "0.548700499165"
 .LineTo "0", "0.548700499165"
 .LineTo "0", "-0.548700499165"
 .Create
End With
End Sub
Sub Item4()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item5()
Solver.FrequencyRange "0.1", "6"
End Sub
Sub Item6()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item7()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "0.0000000", "0.0000000", "0.0000000"
    .SetP2 "False", "0.0000000", "0.0000000", "0.5080000"
    .Create
End With
End Sub
Sub Item8()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "23.0000000", "0.0000000", "0.0000000"
    .SetP2 "False", "23.0000000", "0.0000000", "0.5080000"
    .Create
End With
End Sub
Sub Item9()
With Solver
 .CalculationType "TD-S"
 .StimulationPort "All"
 .StimulationMode "All"
End With
End Sub
Sub Batch0()
Call Item0
Call Item1
Call Item2
Call Item3
Call Item4
Call Item5
Call Item6
Call Item7
Call Item8
Call Item9
End Sub
