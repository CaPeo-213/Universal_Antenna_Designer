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
 .TanDFreq "4.2"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
With Material
    .Reset
    .Name "UAD_Wilkinson_Copper"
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
 .Material "UAD_Wilkinson_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "27.8653858342", "-5.54870049916"
 .LineTo "27.8653858342", "5.54870049916"
 .LineTo "-8", "5.54870049916"
 .LineTo "-8", "-5.54870049916"
 .LineTo "27.8653858342", "-5.54870049916"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "Board"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.508"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "27.8653858342", "-5.54870049916"
 .LineTo "27.8653858342", "5.54870049916"
 .LineTo "-8", "5.54870049916"
 .LineTo "-8", "-5.54870049916"
 .LineTo "27.8653858342", "-5.54870049916"
 .Create
End With
End Sub
Sub Item3()
With Extrude
 .Reset
 .Name "Divider"
 .Component "UAD_Array"
 .Material "UAD_Wilkinson_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "19.8653858342", "-1.45129950084"
 .LineTo "9.08061191219", "-1.45129950084"
 .LineTo "9.08061191219", "-1.71032888151"
 .LineTo "0.289671118487", "-1.71032888151"
 .LineTo "0.289671118487", "1.71032888151"
 .LineTo "9.08061191219", "1.71032888151"
 .LineTo "9.08061191219", "1.45129950084"
 .LineTo "24.8653858342", "1.45129950084"
 .LineTo "24.8653858342", "2.54870049916"
 .LineTo "9.08061191219", "2.54870049916"
 .LineTo "9.08061191219", "2.28967111849"
 .LineTo "-0.289671118487", "2.28967111849"
 .LineTo "-0.289671118487", "0.548700499165"
 .LineTo "-5", "0.548700499165"
 .LineTo "-5", "-0.548700499165"
 .LineTo "-0.289671118487", "-0.548700499165"
 .LineTo "-0.289671118487", "-2.28967111849"
 .LineTo "9.08061191219", "-2.28967111849"
 .LineTo "9.08061191219", "-2.54870049916"
 .LineTo "24.8653858342", "-2.54870049916"
 .LineTo "24.8653858342", "-1.45129950084"
 .LineTo "19.8653858342", "-1.45129950084"
 .Create
End With
End Sub
Sub Item4()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item5()
Solver.FrequencyRange "2.73", "5.67"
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
    .SetP1 "False", "-5.0000000", "0.0000000", "0.0000000"
    .SetP2 "False", "-5.0000000", "0.0000000", "0.5080000"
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
    .SetP1 "False", "24.8653858", "2.0000000", "0.0000000"
    .SetP2 "False", "24.8653858", "2.0000000", "0.5080000"
    .Create
End With
End Sub
Sub Item9()
With DiscretePort
    .Reset
    .PortNumber "3"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "24.8653858", "-2.0000000", "0.0000000"
    .SetP2 "False", "24.8653858", "-2.0000000", "0.5080000"
    .Create
End With
End Sub
Sub Item10()
With LumpedElement
 .Reset
 .SetName "Riso"
 .SetType "RLCSerial"
 .SetR "100"
 .SetL "0"
 .SetC "0"
 .SetP1 "False", "9.08061191219", "2", "0.543"
 .SetP2 "False", "9.08061191219", "-2", "0.543"
 .SetRadius "0"
 .Create
End With
End Sub
Sub Item11()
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
End Sub
