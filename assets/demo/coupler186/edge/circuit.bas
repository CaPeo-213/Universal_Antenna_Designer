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
    .Name "UAD_RF186_Copper"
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
 .Material "UAD_RF186_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "14.3334744212", "-9.67370049916"
 .LineTo "14.3334744212", "9.67370049916"
 .LineTo "-3.54870049916", "9.67370049916"
 .LineTo "-3.54870049916", "-9.67370049916"
 .LineTo "14.3334744212", "-9.67370049916"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "PCB"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.508"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "14.3334744212", "-9.67370049916"
 .LineTo "14.3334744212", "9.67370049916"
 .LineTo "-3.54870049916", "9.67370049916"
 .LineTo "-3.54870049916", "-9.67370049916"
 .LineTo "14.3334744212", "-9.67370049916"
 .Create
End With
End Sub
Sub Item3()
With Extrude
 .Reset
 .Name "RFtrace0"
 .Component "UAD_Array"
 .Material "UAD_RF186_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-0.548700499165", "-0.673700499165"
 .LineTo "-0.548700499165", "-6.67370049916"
 .LineTo "0.548700499165", "-6.67370049916"
 .LineTo "0.548700499165", "-1.22240099833"
 .LineTo "10.2360734229", "-1.22240099833"
 .LineTo "10.2360734229", "-6.67370049916"
 .LineTo "11.3334744212", "-6.67370049916"
 .LineTo "11.3334744212", "-0.673700499165"
 .LineTo "10.7847739221", "-0.673700499165"
 .LineTo "10.7847739221", "-0.125"
 .LineTo "0", "-0.125"
 .LineTo "0", "-0.673700499165"
 .LineTo "-0.548700499165", "-0.673700499165"
 .Create
End With
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "RFtrace1"
 .Component "UAD_Array"
 .Material "UAD_RF186_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0", "0.125"
 .LineTo "10.7847739221", "0.125"
 .LineTo "10.7847739221", "0.673700499165"
 .LineTo "11.3334744212", "0.673700499165"
 .LineTo "11.3334744212", "6.67370049916"
 .LineTo "10.2360734229", "6.67370049916"
 .LineTo "10.2360734229", "1.22240099833"
 .LineTo "0.548700499165", "1.22240099833"
 .LineTo "0.548700499165", "6.67370049916"
 .LineTo "-0.548700499165", "6.67370049916"
 .LineTo "-0.548700499165", "0.673700499165"
 .LineTo "0", "0.673700499165"
 .LineTo "0", "0.125"
 .Create
End With
End Sub
Sub Item5()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item6()
Solver.FrequencyRange "2.73", "5.67"
End Sub
Sub Item7()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item8()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "0.0000000", "6.6737005", "0.0000000"
    .SetP2 "False", "0.0000000", "6.6737005", "0.5080000"
    .Create
End With
End Sub
Sub Item9()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "10.7847739", "6.6737005", "0.0000000"
    .SetP2 "False", "10.7847739", "6.6737005", "0.5080000"
    .Create
End With
End Sub
Sub Item10()
With DiscretePort
    .Reset
    .PortNumber "3"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "0.0000000", "-6.6737005", "0.0000000"
    .SetP2 "False", "0.0000000", "-6.6737005", "0.5080000"
    .Create
End With
End Sub
Sub Item11()
With DiscretePort
    .Reset
    .PortNumber "4"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "10.7847739", "-6.6737005", "0.0000000"
    .SetP2 "False", "10.7847739", "-6.6737005", "0.5080000"
    .Create
End With
End Sub
Sub Item12()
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
End Sub
