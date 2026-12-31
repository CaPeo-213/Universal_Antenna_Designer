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
 .Point "18.4345104147", "-15.9795759187"
 .LineTo "18.4345104147", "5.19480199666"
 .LineTo "-9", "5.19480199666"
 .LineTo "-9", "-15.9795759187"
 .LineTo "18.4345104147", "-15.9795759187"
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
 .Point "18.4345104147", "-15.9795759187"
 .LineTo "18.4345104147", "5.19480199666"
 .LineTo "-9", "5.19480199666"
 .LineTo "-9", "-15.9795759187"
 .LineTo "18.4345104147", "-15.9795759187"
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
 .Point "13.3858099155", "-11.8821749204"
 .LineTo "11.4832109139", "-11.8821749204"
 .LineTo "11.4832109139", "-1.09740099833"
 .LineTo "9.43451041469", "-1.09740099833"
 .LineTo "9.43451041469", "-1.35643037901"
 .LineTo "0.289671118487", "-1.35643037901"
 .LineTo "0.289671118487", "1.35643037901"
 .LineTo "9.43451041469", "1.35643037901"
 .LineTo "9.43451041469", "1.09740099833"
 .LineTo "15.4345104147", "1.09740099833"
 .LineTo "15.4345104147", "2.19480199666"
 .LineTo "9.43451041469", "2.19480199666"
 .LineTo "9.43451041469", "1.93577261598"
 .LineTo "-0.289671118487", "1.93577261598"
 .LineTo "-0.289671118487", "0.548700499165"
 .LineTo "-6", "0.548700499165"
 .LineTo "-6", "-0.548700499165"
 .LineTo "-0.289671118487", "-0.548700499165"
 .LineTo "-0.289671118487", "-1.93577261598"
 .LineTo "9.43451041469", "-1.93577261598"
 .LineTo "9.43451041469", "-2.19480199666"
 .LineTo "10.3858099155", "-2.19480199666"
 .LineTo "10.3858099155", "-12.9795759187"
 .LineTo "14.4832109139", "-12.9795759187"
 .LineTo "14.4832109139", "-2.19480199666"
 .LineTo "15.4345104147", "-2.19480199666"
 .LineTo "15.4345104147", "-1.09740099833"
 .LineTo "13.3858099155", "-1.09740099833"
 .LineTo "13.3858099155", "-11.8821749204"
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
    .SetP1 "False", "-6.0000000", "0.0000000", "0.0000000"
    .SetP2 "False", "-6.0000000", "0.0000000", "0.5080000"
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
    .SetP1 "False", "15.4345104", "1.6461015", "0.0000000"
    .SetP2 "False", "15.4345104", "1.6461015", "0.5080000"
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
    .SetP1 "False", "15.4345104", "-1.6461015", "0.0000000"
    .SetP2 "False", "15.4345104", "-1.6461015", "0.5080000"
    .Create
End With
End Sub
Sub Item10()
With LumpedElement
 .Reset
 .SetName "R186"
 .SetType "RLCSerial"
 .SetR "100"
 .SetL "0"
 .SetC "0"
 .SetP1 "False", "9.43451041469", "1.64610149749", "0.543"
 .SetP2 "False", "9.43451041469", "-1.64610149749", "0.543"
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
