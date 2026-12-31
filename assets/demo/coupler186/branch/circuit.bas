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
 .Point "19.5264030738", "-3.93293537741"
 .LineTo "19.5264030738", "14.7177092995"
 .LineTo "-9", "14.7177092995"
 .LineTo "-9", "-3.93293537741"
 .LineTo "19.5264030738", "-3.93293537741"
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
 .Point "19.5264030738", "-3.93293537741"
 .LineTo "19.5264030738", "14.7177092995"
 .LineTo "-9", "14.7177092995"
 .LineTo "-9", "-3.93293537741"
 .LineTo "19.5264030738", "-3.93293537741"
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
 .Point "-0.548700499165", "10.2360734229"
 .LineTo "-0.548700499165", "0.548700499165"
 .LineTo "-6", "0.548700499165"
 .LineTo "-6", "-0.548700499165"
 .LineTo "0", "-0.548700499165"
 .LineTo "0", "-0.93293537741"
 .LineTo "10.5264030738", "-0.93293537741"
 .LineTo "10.5264030738", "-0.548700499165"
 .LineTo "16.5264030738", "-0.548700499165"
 .LineTo "16.5264030738", "0.548700499165"
 .LineTo "11.075103573", "0.548700499165"
 .LineTo "11.075103573", "10.2360734229"
 .LineTo "16.5264030738", "10.2360734229"
 .LineTo "16.5264030738", "11.3334744212"
 .LineTo "10.5264030738", "11.3334744212"
 .LineTo "10.5264030738", "11.7177092995"
 .LineTo "0", "11.7177092995"
 .LineTo "0", "11.3334744212"
 .LineTo "-6", "11.3334744212"
 .LineTo "-6", "10.2360734229"
 .LineTo "-0.548700499165", "10.2360734229"
 .Create
End With
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "RFtrace0_hole0"
 .Component "UAD_Array"
 .Material "UAD_RF186_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "0.5045"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.548700499165", "0.93293537741"
 .LineTo "9.97770257465", "0.93293537741"
 .LineTo "9.97770257465", "9.85183854465"
 .LineTo "0.548700499165", "9.85183854465"
 .LineTo "0.548700499165", "0.93293537741"
 .Create
End With
Solid.Subtract "UAD_Array:RFtrace0", "UAD_Array:RFtrace0_hole0"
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
    .SetP1 "False", "-6.0000000", "10.7847739", "0.0000000"
    .SetP2 "False", "-6.0000000", "10.7847739", "0.5080000"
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
    .SetP1 "False", "16.5264031", "10.7847739", "0.0000000"
    .SetP2 "False", "16.5264031", "10.7847739", "0.5080000"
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
    .SetP1 "False", "16.5264031", "0.0000000", "0.0000000"
    .SetP2 "False", "16.5264031", "0.0000000", "0.5080000"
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
    .SetP1 "False", "-6.0000000", "0.0000000", "0.0000000"
    .SetP2 "False", "-6.0000000", "0.0000000", "0.5080000"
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
