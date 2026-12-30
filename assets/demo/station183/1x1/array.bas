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
 .Epsilon "4.3"
 .Mue "1.0"
 .Kappa "0.0"
 .TanD "0.02"
 .TanDFreq "4.2"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
End Sub
Sub Item1()
With Extrude
 .Reset
 .Name "E1_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "23.535"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .LineTo "18", "-16"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "E1_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.784236868157", "0.5"
 .LineTo "18", "0.5"
 .LineTo "18", "13.2"
 .LineTo "17.4537470984", "13.2538012149"
 .LineTo "16.9284863894", "13.413137309"
 .LineTo "16.4444033475", "13.6718850856"
 .LineTo "16.0201010127", "14.0201010127"
 .LineTo "15.6718850856", "14.4444033475"
 .LineTo "15.413137309", "14.9284863894"
 .LineTo "15.2538012149", "15.4537470984"
 .LineTo "15.2", "16"
 .LineTo "0.5", "16"
 .LineTo "0.5", "1.02541984848"
 .LineTo "3.88653977222", "7.28553390593"
 .LineTo "7.78553390593", "7.28553390593"
 .LineTo "7.78553390593", "9.78553390593"
 .LineTo "4.03553390593", "9.78553390593"
 .LineTo "4.03553390593", "10.2855339059"
 .LineTo "8.28553390593", "10.2855339059"
 .LineTo "8.28553390593", "7.03553390593"
 .LineTo "8.28553390593", "3.78553390593"
 .LineTo "4.03553390593", "3.78553390593"
 .LineTo "4.03553390593", "4.28553390593"
 .LineTo "7.78553390593", "4.28553390593"
 .LineTo "7.78553390593", "6.78553390593"
 .LineTo "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
 .Create
End With
End Sub
Sub Item3()
With Extrude
 .Reset
 .Name "E1_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.784236868157", "-0.5"
 .LineTo "4.18452803965", "-6.78553390593"
 .LineTo "7.78553390593", "-6.78553390593"
 .LineTo "7.78553390593", "-4.28553390593"
 .LineTo "4.03553390593", "-4.28553390593"
 .LineTo "4.03553390593", "-3.78553390593"
 .LineTo "8.28553390593", "-3.78553390593"
 .LineTo "8.28553390593", "-7.03553390593"
 .LineTo "8.28553390593", "-10.2855339059"
 .LineTo "4.03553390593", "-10.2855339059"
 .LineTo "4.03553390593", "-9.78553390593"
 .LineTo "7.78553390593", "-9.78553390593"
 .LineTo "7.78553390593", "-7.28553390593"
 .LineTo "3.88653977222", "-7.28553390593"
 .LineTo "0.5", "-1.02541984848"
 .LineTo "0.5", "-16"
 .LineTo "15.2", "-16"
 .LineTo "15.2538012149", "-15.4537470984"
 .LineTo "15.413137309", "-14.9284863894"
 .LineTo "15.6718850856", "-14.4444033475"
 .LineTo "16.0201010127", "-14.0201010127"
 .LineTo "16.4444033475", "-13.6718850856"
 .LineTo "16.9284863894", "-13.413137309"
 .LineTo "17.4537470984", "-13.2538012149"
 .LineTo "18", "-13.2"
 .LineTo "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
 .Create
End With
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "E1_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-0.784236868157", "0.5"
 .LineTo "-4.18452803965", "6.78553390593"
 .LineTo "-7.78553390593", "6.78553390593"
 .LineTo "-7.78553390593", "4.28553390593"
 .LineTo "-4.03553390593", "4.28553390593"
 .LineTo "-4.03553390593", "3.78553390593"
 .LineTo "-8.28553390593", "3.78553390593"
 .LineTo "-8.28553390593", "7.03553390593"
 .LineTo "-8.28553390593", "10.2855339059"
 .LineTo "-4.03553390593", "10.2855339059"
 .LineTo "-4.03553390593", "9.78553390593"
 .LineTo "-7.78553390593", "9.78553390593"
 .LineTo "-7.78553390593", "7.28553390593"
 .LineTo "-3.88653977222", "7.28553390593"
 .LineTo "-0.5", "1.02541984848"
 .LineTo "-0.5", "16"
 .LineTo "-15.2", "16"
 .LineTo "-15.2538012149", "15.4537470984"
 .LineTo "-15.413137309", "14.9284863894"
 .LineTo "-15.6718850856", "14.4444033475"
 .LineTo "-16.0201010127", "14.0201010127"
 .LineTo "-16.4444033475", "13.6718850856"
 .LineTo "-16.9284863894", "13.413137309"
 .LineTo "-17.4537470984", "13.2538012149"
 .LineTo "-18", "13.2"
 .LineTo "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
 .Create
End With
End Sub
Sub Item5()
With Extrude
 .Reset
 .Name "E1_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-0.784236868157", "-0.5"
 .LineTo "-18", "-0.5"
 .LineTo "-18", "-13.2"
 .LineTo "-17.4537470984", "-13.2538012149"
 .LineTo "-16.9284863894", "-13.413137309"
 .LineTo "-16.4444033475", "-13.6718850856"
 .LineTo "-16.0201010127", "-14.0201010127"
 .LineTo "-15.6718850856", "-14.4444033475"
 .LineTo "-15.413137309", "-14.9284863894"
 .LineTo "-15.2538012149", "-15.4537470984"
 .LineTo "-15.2", "-16"
 .LineTo "-0.5", "-16"
 .LineTo "-0.5", "-1.02541984848"
 .LineTo "-3.88653977222", "-7.28553390593"
 .LineTo "-7.78553390593", "-7.28553390593"
 .LineTo "-7.78553390593", "-9.78553390593"
 .LineTo "-4.03553390593", "-9.78553390593"
 .LineTo "-4.03553390593", "-10.2855339059"
 .LineTo "-8.28553390593", "-10.2855339059"
 .LineTo "-8.28553390593", "-7.03553390593"
 .LineTo "-8.28553390593", "-3.78553390593"
 .LineTo "-4.03553390593", "-3.78553390593"
 .LineTo "-4.03553390593", "-4.28553390593"
 .LineTo "-7.78553390593", "-4.28553390593"
 .LineTo "-7.78553390593", "-6.78553390593"
 .LineTo "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
 .Create
End With
End Sub
Sub Item6()
With Extrude
 .Reset
 .Name "E1_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-0.282842712475", "0.282842712475", "0"
 .Uvector "0.707106781187", "0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "-15.75", "0"
 .LineTo "-0.55", "0"
 .LineTo "-0.55", "20"
 .LineTo "0.55", "20"
 .LineTo "0.55", "0"
 .LineTo "15.75", "0"
 .LineTo "15.75", "23.5"
 .LineTo "-15.75", "23.5"
 .LineTo "-15.75", "0"
 .Create
End With
End Sub
Sub Item7()
With Extrude
 .Reset
 .Name "E1_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-0.307591449816", "0.307591449816", "0"
 .Uvector "0.707106781187", "0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "-8.55", "22"
 .LineTo "-8.55", "0"
 .LineTo "-0.55", "0"
 .LineTo "-0.55", "22"
 .LineTo "-3.05", "22"
 .LineTo "-3.05", "23.5"
 .LineTo "-6.05", "23.5"
 .LineTo "-6.05", "22"
 .LineTo "-8.55", "22"
 .Create
End With
End Sub
Sub Item8()
With Extrude
 .Reset
 .Name "E1_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-0.307591449816", "0.307591449816", "0"
 .Uvector "0.707106781187", "0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "8.55", "22"
 .LineTo "6.05", "22"
 .LineTo "6.05", "23.5"
 .LineTo "3.05", "23.5"
 .LineTo "3.05", "22"
 .LineTo "0.55", "22"
 .LineTo "0.55", "0"
 .LineTo "8.55", "0"
 .LineTo "8.55", "22"
 .Create
End With
End Sub
Sub Item9()
With Extrude
 .Reset
 .Name "E1_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0.282842712475", "-0.282842712475", "0"
 .Uvector "0.707106781187", "0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "-4.55", "21.1"
 .LineTo "4.55", "21.1"
 .LineTo "4.55", "9.1"
 .LineTo "4.3", "9.1"
 .LineTo "4.3", "0.7"
 .LineTo "5.6", "0.7"
 .LineTo "5.6", "9.1"
 .LineTo "5.35", "9.1"
 .LineTo "5.35", "21.9"
 .LineTo "-5.35", "21.9"
 .LineTo "-5.35", "10"
 .LineTo "-4.55", "10"
 .LineTo "-4.55", "21.1"
 .Create
End With
End Sub
Sub Item10()
With Extrude
 .Reset
 .Name "E1_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "0.282842712475", "0.282842712475", "0"
 .Uvector "0.707106781187", "-0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "15.75", "23.5"
 .LineTo "0.55", "23.5"
 .LineTo "0.55", "19.5"
 .LineTo "-0.55", "19.5"
 .LineTo "-0.55", "23.5"
 .LineTo "-15.75", "23.5"
 .LineTo "-15.75", "0"
 .LineTo "15.75", "0"
 .LineTo "15.75", "23.5"
 .Create
End With
End Sub
Sub Item11()
With Extrude
 .Reset
 .Name "E1_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0.307591449816", "0.307591449816", "0"
 .Uvector "0.707106781187", "-0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "-8.55", "22"
 .LineTo "-8.55", "0"
 .LineTo "-0.55", "0"
 .LineTo "-0.55", "22"
 .LineTo "-3.05", "22"
 .LineTo "-3.05", "23.5"
 .LineTo "-6.05", "23.5"
 .LineTo "-6.05", "22"
 .LineTo "-8.55", "22"
 .Create
End With
End Sub
Sub Item12()
With Extrude
 .Reset
 .Name "E1_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0.307591449816", "0.307591449816", "0"
 .Uvector "0.707106781187", "-0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "8.55", "22"
 .LineTo "6.05", "22"
 .LineTo "6.05", "23.5"
 .LineTo "3.05", "23.5"
 .LineTo "3.05", "22"
 .LineTo "0.55", "22"
 .LineTo "0.55", "0"
 .LineTo "8.55", "0"
 .LineTo "8.55", "22"
 .Create
End With
End Sub
Sub Item13()
With Extrude
 .Reset
 .Name "E1_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-0.282842712475", "-0.282842712475", "0"
 .Uvector "0.707106781187", "-0.707106781187", "0"
 .Vvector "0", "0", "1"
 .Point "-4.075", "17.65"
 .LineTo "4.075", "17.65"
 .LineTo "4.075", "7.9"
 .LineTo "3.775", "7.9"
 .LineTo "3.775", "0.7"
 .LineTo "5.075", "0.7"
 .LineTo "5.075", "7.9"
 .LineTo "4.775", "7.9"
 .LineTo "4.775", "18.35"
 .LineTo "-4.775", "18.35"
 .LineTo "-4.775", "6.5"
 .LineTo "-4.075", "6.5"
 .LineTo "-4.075", "17.65"
 .Create
End With
End Sub
Sub Item14()
With Extrude
 .Reset
 .Name "Reflector_0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "50", "-50"
 .LineTo "50", "50"
 .LineTo "-50", "50"
 .LineTo "-50", "-50"
 .LineTo "50", "-50"
 .Create
End With
End Sub
Sub Item15()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item16()
Solver.FrequencyRange "3.2", "5.2"
End Sub
Sub Item17()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item18()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "3.7953956", "3.2049615", "0.0000000"
    .SetP2 "False", "3.7953956", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item19()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "2.8337304", "-3.4241646", "0.0000000"
    .SetP2 "False", "2.8337304", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item20()
With Monitor
    .Reset
    .Name "farfield (f=3.675)"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "3.675"
    .Create
End With
End Sub
Sub Item21()
With Monitor
    .Reset
    .Name "farfield (f=4.175)"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "4.175"
    .Create
End With
End Sub
Sub Item22()
With Monitor
    .Reset
    .Name "farfield (f=4.885)"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "4.885"
    .Create
End With
End Sub
Sub Item23()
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
Call Item16
Call Item17
Call Item18
Call Item19
Call Item20
Call Item21
Call Item22
Call Item23
End Sub
