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
 .Origin "-168", "0", "23.535"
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
 .Origin "-168", "0", "23.5"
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
 .Origin "-168", "0", "23.5"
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
 .Origin "-168", "0", "23.5"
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
 .Origin "-168", "0", "23.5"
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
 .Origin "-168.282842712", "0.282842712475", "0"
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
 .Origin "-168.30759145", "0.307591449816", "0"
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
 .Origin "-168.30759145", "0.307591449816", "0"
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
 .Origin "-167.717157288", "-0.282842712475", "0"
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
 .Origin "-167.717157288", "0.282842712475", "0"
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
 .Origin "-167.69240855", "0.307591449816", "0"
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
 .Origin "-167.69240855", "0.307591449816", "0"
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
 .Origin "-168.282842712", "-0.282842712475", "0"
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
 .Name "E2_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.535"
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
Sub Item15()
With Extrude
 .Reset
 .Name "E2_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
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
Sub Item16()
With Extrude
 .Reset
 .Name "E2_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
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
Sub Item17()
With Extrude
 .Reset
 .Name "E2_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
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
Sub Item18()
With Extrude
 .Reset
 .Name "E2_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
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
Sub Item19()
With Extrude
 .Reset
 .Name "E2_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-120.282842712", "0.282842712475", "0"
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
Sub Item20()
With Extrude
 .Reset
 .Name "E2_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120.30759145", "0.307591449816", "0"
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
Sub Item21()
With Extrude
 .Reset
 .Name "E2_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120.30759145", "0.307591449816", "0"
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
Sub Item22()
With Extrude
 .Reset
 .Name "E2_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-119.717157288", "-0.282842712475", "0"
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
Sub Item23()
With Extrude
 .Reset
 .Name "E2_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-119.717157288", "0.282842712475", "0"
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
Sub Item24()
With Extrude
 .Reset
 .Name "E2_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-119.69240855", "0.307591449816", "0"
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
Sub Item25()
With Extrude
 .Reset
 .Name "E2_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-119.69240855", "0.307591449816", "0"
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
Sub Item26()
With Extrude
 .Reset
 .Name "E2_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-120.282842712", "-0.282842712475", "0"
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
Sub Item27()
With Extrude
 .Reset
 .Name "E3_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.535"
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
Sub Item28()
With Extrude
 .Reset
 .Name "E3_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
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
Sub Item29()
With Extrude
 .Reset
 .Name "E3_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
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
Sub Item30()
With Extrude
 .Reset
 .Name "E3_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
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
Sub Item31()
With Extrude
 .Reset
 .Name "E3_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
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
Sub Item32()
With Extrude
 .Reset
 .Name "E3_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-72.2828427125", "0.282842712475", "0"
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
Sub Item33()
With Extrude
 .Reset
 .Name "E3_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72.3075914498", "0.307591449816", "0"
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
Sub Item34()
With Extrude
 .Reset
 .Name "E3_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72.3075914498", "0.307591449816", "0"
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
Sub Item35()
With Extrude
 .Reset
 .Name "E3_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-71.7171572875", "-0.282842712475", "0"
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
Sub Item36()
With Extrude
 .Reset
 .Name "E3_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-71.7171572875", "0.282842712475", "0"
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
Sub Item37()
With Extrude
 .Reset
 .Name "E3_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-71.6924085502", "0.307591449816", "0"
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
Sub Item38()
With Extrude
 .Reset
 .Name "E3_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-71.6924085502", "0.307591449816", "0"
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
Sub Item39()
With Extrude
 .Reset
 .Name "E3_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-72.2828427125", "-0.282842712475", "0"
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
Sub Item40()
With Extrude
 .Reset
 .Name "E4_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.535"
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
Sub Item41()
With Extrude
 .Reset
 .Name "E4_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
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
Sub Item42()
With Extrude
 .Reset
 .Name "E4_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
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
Sub Item43()
With Extrude
 .Reset
 .Name "E4_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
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
Sub Item44()
With Extrude
 .Reset
 .Name "E4_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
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
Sub Item45()
With Extrude
 .Reset
 .Name "E4_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-24.2828427125", "0.282842712475", "0"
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
Sub Item46()
With Extrude
 .Reset
 .Name "E4_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24.3075914498", "0.307591449816", "0"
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
Sub Item47()
With Extrude
 .Reset
 .Name "E4_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24.3075914498", "0.307591449816", "0"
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
Sub Item48()
With Extrude
 .Reset
 .Name "E4_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.7171572875", "-0.282842712475", "0"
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
Sub Item49()
With Extrude
 .Reset
 .Name "E4_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-23.7171572875", "0.282842712475", "0"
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
Sub Item50()
With Extrude
 .Reset
 .Name "E4_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.6924085502", "0.307591449816", "0"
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
Sub Item51()
With Extrude
 .Reset
 .Name "E4_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.6924085502", "0.307591449816", "0"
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
Sub Item52()
With Extrude
 .Reset
 .Name "E4_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-24.2828427125", "-0.282842712475", "0"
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
Sub Item53()
With Extrude
 .Reset
 .Name "E5_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.535"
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
Sub Item54()
With Extrude
 .Reset
 .Name "E5_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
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
Sub Item55()
With Extrude
 .Reset
 .Name "E5_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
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
Sub Item56()
With Extrude
 .Reset
 .Name "E5_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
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
Sub Item57()
With Extrude
 .Reset
 .Name "E5_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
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
Sub Item58()
With Extrude
 .Reset
 .Name "E5_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "23.7171572875", "0.282842712475", "0"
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
Sub Item59()
With Extrude
 .Reset
 .Name "E5_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.6924085502", "0.307591449816", "0"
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
Sub Item60()
With Extrude
 .Reset
 .Name "E5_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.6924085502", "0.307591449816", "0"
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
Sub Item61()
With Extrude
 .Reset
 .Name "E5_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24.2828427125", "-0.282842712475", "0"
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
Sub Item62()
With Extrude
 .Reset
 .Name "E5_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "24.2828427125", "0.282842712475", "0"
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
Sub Item63()
With Extrude
 .Reset
 .Name "E5_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24.3075914498", "0.307591449816", "0"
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
Sub Item64()
With Extrude
 .Reset
 .Name "E5_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "24.3075914498", "0.307591449816", "0"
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
Sub Item65()
With Extrude
 .Reset
 .Name "E5_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.7171572875", "-0.282842712475", "0"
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
Sub Item66()
With Extrude
 .Reset
 .Name "E6_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.535"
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
Sub Item67()
With Extrude
 .Reset
 .Name "E6_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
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
Sub Item68()
With Extrude
 .Reset
 .Name "E6_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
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
Sub Item69()
With Extrude
 .Reset
 .Name "E6_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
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
Sub Item70()
With Extrude
 .Reset
 .Name "E6_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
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
Sub Item71()
With Extrude
 .Reset
 .Name "E6_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "71.7171572875", "0.282842712475", "0"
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
Sub Item72()
With Extrude
 .Reset
 .Name "E6_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "71.6924085502", "0.307591449816", "0"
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
Sub Item73()
With Extrude
 .Reset
 .Name "E6_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "71.6924085502", "0.307591449816", "0"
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
Sub Item74()
With Extrude
 .Reset
 .Name "E6_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72.2828427125", "-0.282842712475", "0"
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
Sub Item75()
With Extrude
 .Reset
 .Name "E6_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "72.2828427125", "0.282842712475", "0"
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
Sub Item76()
With Extrude
 .Reset
 .Name "E6_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72.3075914498", "0.307591449816", "0"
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
Sub Item77()
With Extrude
 .Reset
 .Name "E6_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "72.3075914498", "0.307591449816", "0"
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
Sub Item78()
With Extrude
 .Reset
 .Name "E6_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "71.7171572875", "-0.282842712475", "0"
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
Sub Item79()
With Extrude
 .Reset
 .Name "E7_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.535"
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
Sub Item80()
With Extrude
 .Reset
 .Name "E7_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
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
Sub Item81()
With Extrude
 .Reset
 .Name "E7_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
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
Sub Item82()
With Extrude
 .Reset
 .Name "E7_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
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
Sub Item83()
With Extrude
 .Reset
 .Name "E7_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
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
Sub Item84()
With Extrude
 .Reset
 .Name "E7_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "119.717157288", "0.282842712475", "0"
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
Sub Item85()
With Extrude
 .Reset
 .Name "E7_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "119.69240855", "0.307591449816", "0"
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
Sub Item86()
With Extrude
 .Reset
 .Name "E7_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "119.69240855", "0.307591449816", "0"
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
Sub Item87()
With Extrude
 .Reset
 .Name "E7_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120.282842712", "-0.282842712475", "0"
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
Sub Item88()
With Extrude
 .Reset
 .Name "E7_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "120.282842712", "0.282842712475", "0"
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
Sub Item89()
With Extrude
 .Reset
 .Name "E7_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120.30759145", "0.307591449816", "0"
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
Sub Item90()
With Extrude
 .Reset
 .Name "E7_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "120.30759145", "0.307591449816", "0"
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
Sub Item91()
With Extrude
 .Reset
 .Name "E7_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "119.717157288", "-0.282842712475", "0"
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
Sub Item92()
With Extrude
 .Reset
 .Name "E8_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.535"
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
Sub Item93()
With Extrude
 .Reset
 .Name "E8_B1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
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
Sub Item94()
With Extrude
 .Reset
 .Name "E8_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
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
Sub Item95()
With Extrude
 .Reset
 .Name "E8_B3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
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
Sub Item96()
With Extrude
 .Reset
 .Name "E8_B4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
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
Sub Item97()
With Extrude
 .Reset
 .Name "E8_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "167.717157288", "0.282842712475", "0"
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
Sub Item98()
With Extrude
 .Reset
 .Name "E8_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "167.69240855", "0.307591449816", "0"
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
Sub Item99()
With Extrude
 .Reset
 .Name "E8_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "167.69240855", "0.307591449816", "0"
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
Sub Item100()
With Extrude
 .Reset
 .Name "E8_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168.282842712", "-0.282842712475", "0"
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
Sub Item101()
With Extrude
 .Reset
 .Name "E8_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "168.282842712", "0.282842712475", "0"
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
Sub Item102()
With Extrude
 .Reset
 .Name "E8_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168.30759145", "0.307591449816", "0"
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
Sub Item103()
With Extrude
 .Reset
 .Name "E8_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "168.30759145", "0.307591449816", "0"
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
Sub Item104()
With Extrude
 .Reset
 .Name "E8_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "167.717157288", "-0.282842712475", "0"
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
Sub Item105()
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
 .Point "218", "-50"
 .LineTo "218", "50"
 .LineTo "-218", "50"
 .LineTo "-218", "-50"
 .LineTo "218", "-50"
 .Create
End With
End Sub
Sub Item106()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item107()
Solver.FrequencyRange "3.2", "5.2"
End Sub
Sub Item108()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item109()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-164.2046044", "3.2049615", "0.0000000"
    .SetP2 "False", "-164.2046044", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item110()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-165.1662696", "-3.4241646", "0.0000000"
    .SetP2 "False", "-165.1662696", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item111()
With DiscretePort
    .Reset
    .PortNumber "3"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-116.2046044", "3.2049615", "0.0000000"
    .SetP2 "False", "-116.2046044", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item112()
With DiscretePort
    .Reset
    .PortNumber "4"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-117.1662696", "-3.4241646", "0.0000000"
    .SetP2 "False", "-117.1662696", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item113()
With DiscretePort
    .Reset
    .PortNumber "5"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-68.2046044", "3.2049615", "0.0000000"
    .SetP2 "False", "-68.2046044", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item114()
With DiscretePort
    .Reset
    .PortNumber "6"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-69.1662696", "-3.4241646", "0.0000000"
    .SetP2 "False", "-69.1662696", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item115()
With DiscretePort
    .Reset
    .PortNumber "7"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-20.2046044", "3.2049615", "0.0000000"
    .SetP2 "False", "-20.2046044", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item116()
With DiscretePort
    .Reset
    .PortNumber "8"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-21.1662696", "-3.4241646", "0.0000000"
    .SetP2 "False", "-21.1662696", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item117()
With DiscretePort
    .Reset
    .PortNumber "9"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "27.7953956", "3.2049615", "0.0000000"
    .SetP2 "False", "27.7953956", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item118()
With DiscretePort
    .Reset
    .PortNumber "10"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "26.8337304", "-3.4241646", "0.0000000"
    .SetP2 "False", "26.8337304", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item119()
With DiscretePort
    .Reset
    .PortNumber "11"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "75.7953956", "3.2049615", "0.0000000"
    .SetP2 "False", "75.7953956", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item120()
With DiscretePort
    .Reset
    .PortNumber "12"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "74.8337304", "-3.4241646", "0.0000000"
    .SetP2 "False", "74.8337304", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item121()
With DiscretePort
    .Reset
    .PortNumber "13"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "123.7953956", "3.2049615", "0.0000000"
    .SetP2 "False", "123.7953956", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item122()
With DiscretePort
    .Reset
    .PortNumber "14"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "122.8337304", "-3.4241646", "0.0000000"
    .SetP2 "False", "122.8337304", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item123()
With DiscretePort
    .Reset
    .PortNumber "15"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "171.7953956", "3.2049615", "0.0000000"
    .SetP2 "False", "171.7953956", "3.2049615", "0.7000000"
    .Create
End With
End Sub
Sub Item124()
With DiscretePort
    .Reset
    .PortNumber "16"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "170.8337304", "-3.4241646", "0.0000000"
    .SetP2 "False", "170.8337304", "-3.4241646", "0.7000000"
    .Create
End With
End Sub
Sub Item125()
With Monitor
    .Reset
    .Name "farfield (f=3.59)"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "3.59"
    .Create
End With
End Sub
Sub Item126()
With Monitor
    .Reset
    .Name "farfield (f=4.215)"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "4.215"
    .Create
End With
End Sub
Sub Item127()
With Monitor
    .Reset
    .Name "farfield (f=4.875)"
    .Dimension "Volume"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "4.875"
    .Create
End With
End Sub
Sub Item128()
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
Call Item24
Call Item25
Call Item26
Call Item27
Call Item28
Call Item29
Call Item30
Call Item31
Call Item32
Call Item33
Call Item34
Call Item35
Call Item36
Call Item37
Call Item38
Call Item39
Call Item40
Call Item41
Call Item42
Call Item43
Call Item44
Call Item45
Call Item46
Call Item47
Call Item48
Call Item49
Call Item50
Call Item51
Call Item52
Call Item53
Call Item54
Call Item55
Call Item56
Call Item57
Call Item58
Call Item59
Call Item60
Call Item61
Call Item62
Call Item63
Call Item64
Call Item65
Call Item66
Call Item67
Call Item68
Call Item69
Call Item70
Call Item71
Call Item72
Call Item73
Call Item74
Call Item75
Call Item76
Call Item77
Call Item78
Call Item79
Call Item80
Call Item81
Call Item82
Call Item83
Call Item84
Call Item85
Call Item86
Call Item87
Call Item88
Call Item89
Call Item90
Call Item91
Call Item92
Call Item93
Call Item94
Call Item95
Call Item96
Call Item97
Call Item98
Call Item99
Call Item100
Call Item101
Call Item102
Call Item103
Call Item104
Call Item105
Call Item106
Call Item107
Call Item108
Call Item109
Call Item110
Call Item111
Call Item112
Call Item113
Call Item114
Call Item115
Call Item116
Call Item117
Call Item118
Call Item119
Call Item120
Call Item121
Call Item122
Call Item123
Call Item124
Call Item125
Call Item126
Call Item127
Call Item128
End Sub
