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
 .Point "28.4941953226", "-5.54870049916"
 .LineTo "28.4941953226", "5.76594407899"
 .LineTo "-8", "5.76594407899"
 .LineTo "-8", "-5.54870049916"
 .LineTo "28.4941953226", "-5.54870049916"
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
 .Point "28.4941953226", "-5.54870049916"
 .LineTo "28.4941953226", "5.76594407899"
 .LineTo "-8", "5.76594407899"
 .LineTo "-8", "-5.54870049916"
 .LineTo "28.4941953226", "-5.54870049916"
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
 .Point "20.4941953226", "-1.6220954015"
 .LineTo "9.53310050846", "-1.6220954015"
 .LineTo "9.53310050846", "-1.91587497704"
 .LineTo "0.0841250229631", "-1.91587497704"
 .LineTo "0.0841250229631", "0"
 .LineTo "0.579716253666", "0"
 .LineTo "0.579716253666", "1.42028374633"
 .LineTo "8.75820063783", "1.42028374633"
 .LineTo "8.75820063783", "1.23405592101"
 .LineTo "19.3807186808", "1.23405592101"
 .LineTo "19.3807186808", "1.45129950084"
 .LineTo "24.3807186808", "1.45129950084"
 .LineTo "24.3807186808", "2.54870049916"
 .LineTo "19.3807186808", "2.54870049916"
 .LineTo "19.3807186808", "2.76594407899"
 .LineTo "8.75820063783", "2.76594407899"
 .LineTo "8.75820063783", "2.57971625367"
 .LineTo "-0.579716253666", "2.57971625367"
 .LineTo "-0.579716253666", "0.548700499165"
 .LineTo "-5", "0.548700499165"
 .LineTo "-5", "-0.548700499165"
 .LineTo "-0.0841250229631", "-0.548700499165"
 .LineTo "-0.0841250229631", "-2.08412502296"
 .LineTo "9.53310050846", "-2.08412502296"
 .LineTo "9.53310050846", "-2.3779045985"
 .LineTo "20.4941953226", "-2.3779045985"
 .LineTo "20.4941953226", "-2.54870049916"
 .LineTo "25.4941953226", "-2.54870049916"
 .LineTo "25.4941953226", "-1.45129950084"
 .LineTo "20.4941953226", "-1.45129950084"
 .LineTo "20.4941953226", "-1.6220954015"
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
    .SetP1 "False", "24.3807187", "2.0000000", "0.0000000"
    .SetP2 "False", "24.3807187", "2.0000000", "0.5080000"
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
    .SetP1 "False", "25.4941953", "-2.0000000", "0.0000000"
    .SetP2 "False", "25.4941953", "-2.0000000", "0.5080000"
    .Create
End With
End Sub
Sub Item10()
With LumpedElement
 .Reset
 .SetName "Riso"
 .SetType "RLCSerial"
 .SetR "109.108945118"
 .SetL "0"
 .SetC "0"
 .SetP1 "False", "8.75820063783", "2", "0.543"
 .SetP2 "False", "9.53310050846", "-2", "0.543"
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
