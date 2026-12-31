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
 .Point "18.2", "-3.54870049916"
 .LineTo "18.2", "3.54870049916"
 .LineTo "-3", "3.54870049916"
 .LineTo "-3", "-3.54870049916"
 .LineTo "18.2", "-3.54870049916"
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
 .Point "18.2", "-3.54870049916"
 .LineTo "18.2", "3.54870049916"
 .LineTo "-3", "3.54870049916"
 .LineTo "-3", "-3.54870049916"
 .LineTo "18.2", "-3.54870049916"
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
 .Point "0", "0.548700499165"
 .LineTo "0", "-0.548700499165"
 .LineTo "4", "-0.548700499165"
 .LineTo "4", "0.548700499165"
 .LineTo "0", "0.548700499165"
 .Create
End With
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "Trace2"
 .Component "UAD_Array"
 .Material "UAD_Circuit187_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.6", "0.548700499165"
 .LineTo "4.6", "-0.548700499165"
 .LineTo "6.6", "-0.548700499165"
 .LineTo "6.6", "0.548700499165"
 .LineTo "4.6", "0.548700499165"
 .Create
End With
End Sub
Sub Item5()
With Extrude
 .Reset
 .Name "Trace3"
 .Component "UAD_Array"
 .Material "UAD_Circuit187_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "7.2", "-0.548700499165"
 .LineTo "15.2", "-0.548700499165"
 .LineTo "15.2", "0.548700499165"
 .LineTo "7.2", "0.548700499165"
 .LineTo "7.2", "-0.548700499165"
 .Create
End With
End Sub
Sub Item6()
With LumpedElement
 .Reset
 .SetName "SL1"
 .SetType "RLCSerial"
 .SetR "0"
 .SetL "4e-09"
 .SetC "0"
 .SetP1 "False", "4", "0", "0.508"
 .SetP2 "False", "4.6", "0", "0.508"
 .SetRadius "0"
 .Create
End With
End Sub
Sub Item7()
With LumpedElement
 .Reset
 .SetName "SC2"
 .SetType "RLCSerial"
 .SetR "0"
 .SetL "0"
 .SetC "1.1e-12"
 .SetP1 "False", "6.6", "0", "0.508"
 .SetP2 "False", "7.2", "0", "0.508"
 .SetRadius "0"
 .Create
End With
End Sub
Sub Item8()
With LumpedElement
 .Reset
 .SetName "PL3"
 .SetType "RLCSerial"
 .SetR "0"
 .SetL "2e-09"
 .SetC "0"
 .SetP1 "False", "9.2", "0", "0"
 .SetP2 "False", "9.2", "0", "0.508"
 .SetRadius "0"
 .Create
End With
End Sub
Sub Item9()
With LumpedElement
 .Reset
 .SetName "PC4"
 .SetType "RLCSerial"
 .SetR "0"
 .SetL "0"
 .SetC "2.2e-12"
 .SetP1 "False", "11.2", "0", "0"
 .SetP2 "False", "11.2", "0", "0.508"
 .SetRadius "0"
 .Create
End With
End Sub
Sub Item10()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item11()
Solver.FrequencyRange "0.1", "6"
End Sub
Sub Item12()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item13()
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
Sub Item14()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "15.2000000", "0.0000000", "0.0000000"
    .SetP2 "False", "15.2000000", "0.0000000", "0.5080000"
    .Create
End With
End Sub
Sub Item15()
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
Call Item10
Call Item11
Call Item12
Call Item13
Call Item14
Call Item15
End Sub
