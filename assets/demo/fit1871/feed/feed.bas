Sub Main()
Call Batch0
Call Batch200
Call Batch400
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "E1_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B0", "UAD_Array:E1_B0_C0"
End Sub
Sub Item3()
With Extrude
 .Reset
 .Name "E1_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B0", "UAD_Array:E1_B0_C1"
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "E1_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B0", "UAD_Array:E1_B0_C2"
End Sub
Sub Item5()
With Extrude
 .Reset
 .Name "E1_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B0", "UAD_Array:E1_B0_C3"
End Sub
Sub Item6()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item7()
With Extrude
 .Reset
 .Name "E1_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B1", "UAD_Array:E1_B1_C0"
End Sub
Sub Item8()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item9()
With Extrude
 .Reset
 .Name "E1_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B2", "UAD_Array:E1_B2_C0"
End Sub
Sub Item10()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item11()
With Extrude
 .Reset
 .Name "E1_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B3", "UAD_Array:E1_B3_C0"
End Sub
Sub Item12()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item13()
With Extrude
 .Reset
 .Name "E1_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B4", "UAD_Array:E1_B4_C0"
End Sub
Sub Item14()
With Extrude
 .Reset
 .Name "E1_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item15()
With Extrude
 .Reset
 .Name "E1_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B5_Slice1"
End Sub
Sub Item16()
With Extrude
 .Reset
 .Name "E1_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B5_Slice2"
End Sub
Sub Item17()
With Extrude
 .Reset
 .Name "E1_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B5_Slice3"
End Sub
Sub Item18()
With Extrude
 .Reset
 .Name "E1_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B5_Slice4"
End Sub
Sub Item19()
With Extrude
 .Reset
 .Name "E1_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B5_Slice5"
End Sub
Sub Item20()
With Extrude
 .Reset
 .Name "E1_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B5_Slice6"
End Sub
Sub Item21()
With Extrude
 .Reset
 .Name "E1_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item22()
With Extrude
 .Reset
 .Name "E1_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E1_B6", "UAD_Array:E1_B6_Slice1"
End Sub
Sub Item23()
With Extrude
 .Reset
 .Name "E1_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item24()
With Extrude
 .Reset
 .Name "E1_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E1_B7", "UAD_Array:E1_B7_Slice1"
End Sub
Sub Item25()
With Extrude
 .Reset
 .Name "E1_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item26()
With Extrude
 .Reset
 .Name "E1_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E1_B8", "UAD_Array:E1_B8_Slice1"
End Sub
Sub Item27()
With Extrude
 .Reset
 .Name "E1_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E1_B8", "UAD_Array:E1_B8_Slice2"
End Sub
Sub Item28()
With Extrude
 .Reset
 .Name "E1_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E1_B8", "UAD_Array:E1_B8_Slice3"
End Sub
Sub Item29()
With Extrude
 .Reset
 .Name "E1_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E1_B8", "UAD_Array:E1_B8_Slice4"
End Sub
Sub Item30()
With Extrude
 .Reset
 .Name "E1_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item31()
With Extrude
 .Reset
 .Name "E1_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B9_Slice1"
End Sub
Sub Item32()
With Extrude
 .Reset
 .Name "E1_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B9_Slice2"
End Sub
Sub Item33()
With Extrude
 .Reset
 .Name "E1_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B9_Slice3"
End Sub
Sub Item34()
With Extrude
 .Reset
 .Name "E1_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B9_Slice4"
End Sub
Sub Item35()
With Extrude
 .Reset
 .Name "E1_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B9_Slice5"
End Sub
Sub Item36()
With Extrude
 .Reset
 .Name "E1_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B9_Slice6"
End Sub
Sub Item37()
With Extrude
 .Reset
 .Name "E1_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item38()
With Extrude
 .Reset
 .Name "E1_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E1_B10", "UAD_Array:E1_B10_Slice1"
End Sub
Sub Item39()
With Extrude
 .Reset
 .Name "E1_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item40()
With Extrude
 .Reset
 .Name "E1_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E1_B11", "UAD_Array:E1_B11_Slice1"
End Sub
Sub Item41()
With Extrude
 .Reset
 .Name "E1_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item42()
With Extrude
 .Reset
 .Name "E1_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E1_B12", "UAD_Array:E1_B12_Slice1"
End Sub
Sub Item43()
With Extrude
 .Reset
 .Name "E1_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E1_B12", "UAD_Array:E1_B12_Slice2"
End Sub
Sub Item44()
With Extrude
 .Reset
 .Name "E1_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E1_B12", "UAD_Array:E1_B12_Slice3"
End Sub
Sub Item45()
With Extrude
 .Reset
 .Name "E1_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E1_B12", "UAD_Array:E1_B12_Slice4"
End Sub
Sub Item46()
With Extrude
 .Reset
 .Name "E1_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E1_B12", "UAD_Array:E1_B12_Slice5"
End Sub
Sub Item47()
With Extrude
 .Reset
 .Name "E1_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B13"
End Sub
Sub Item48()
With Extrude
 .Reset
 .Name "E1_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E1_B5", "UAD_Array:E1_B14"
End Sub
Sub Item49()
With Extrude
 .Reset
 .Name "E1_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B15"
End Sub
Sub Item50()
With Extrude
 .Reset
 .Name "E1_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E1_B9", "UAD_Array:E1_B16"
End Sub
Sub Item51()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item52()
With Extrude
 .Reset
 .Name "E2_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B0", "UAD_Array:E2_B0_C0"
End Sub
Sub Item53()
With Extrude
 .Reset
 .Name "E2_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B0", "UAD_Array:E2_B0_C1"
End Sub
Sub Item54()
With Extrude
 .Reset
 .Name "E2_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B0", "UAD_Array:E2_B0_C2"
End Sub
Sub Item55()
With Extrude
 .Reset
 .Name "E2_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B0", "UAD_Array:E2_B0_C3"
End Sub
Sub Item56()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item57()
With Extrude
 .Reset
 .Name "E2_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B1", "UAD_Array:E2_B1_C0"
End Sub
Sub Item58()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item59()
With Extrude
 .Reset
 .Name "E2_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B2", "UAD_Array:E2_B2_C0"
End Sub
Sub Item60()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item61()
With Extrude
 .Reset
 .Name "E2_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B3", "UAD_Array:E2_B3_C0"
End Sub
Sub Item62()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item63()
With Extrude
 .Reset
 .Name "E2_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B4", "UAD_Array:E2_B4_C0"
End Sub
Sub Item64()
With Extrude
 .Reset
 .Name "E2_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item65()
With Extrude
 .Reset
 .Name "E2_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B5_Slice1"
End Sub
Sub Item66()
With Extrude
 .Reset
 .Name "E2_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B5_Slice2"
End Sub
Sub Item67()
With Extrude
 .Reset
 .Name "E2_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B5_Slice3"
End Sub
Sub Item68()
With Extrude
 .Reset
 .Name "E2_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B5_Slice4"
End Sub
Sub Item69()
With Extrude
 .Reset
 .Name "E2_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B5_Slice5"
End Sub
Sub Item70()
With Extrude
 .Reset
 .Name "E2_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B5_Slice6"
End Sub
Sub Item71()
With Extrude
 .Reset
 .Name "E2_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item72()
With Extrude
 .Reset
 .Name "E2_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E2_B6", "UAD_Array:E2_B6_Slice1"
End Sub
Sub Item73()
With Extrude
 .Reset
 .Name "E2_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item74()
With Extrude
 .Reset
 .Name "E2_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E2_B7", "UAD_Array:E2_B7_Slice1"
End Sub
Sub Item75()
With Extrude
 .Reset
 .Name "E2_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item76()
With Extrude
 .Reset
 .Name "E2_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E2_B8", "UAD_Array:E2_B8_Slice1"
End Sub
Sub Item77()
With Extrude
 .Reset
 .Name "E2_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E2_B8", "UAD_Array:E2_B8_Slice2"
End Sub
Sub Item78()
With Extrude
 .Reset
 .Name "E2_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E2_B8", "UAD_Array:E2_B8_Slice3"
End Sub
Sub Item79()
With Extrude
 .Reset
 .Name "E2_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E2_B8", "UAD_Array:E2_B8_Slice4"
End Sub
Sub Item80()
With Extrude
 .Reset
 .Name "E2_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item81()
With Extrude
 .Reset
 .Name "E2_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B9_Slice1"
End Sub
Sub Item82()
With Extrude
 .Reset
 .Name "E2_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B9_Slice2"
End Sub
Sub Item83()
With Extrude
 .Reset
 .Name "E2_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B9_Slice3"
End Sub
Sub Item84()
With Extrude
 .Reset
 .Name "E2_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B9_Slice4"
End Sub
Sub Item85()
With Extrude
 .Reset
 .Name "E2_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B9_Slice5"
End Sub
Sub Item86()
With Extrude
 .Reset
 .Name "E2_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B9_Slice6"
End Sub
Sub Item87()
With Extrude
 .Reset
 .Name "E2_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item88()
With Extrude
 .Reset
 .Name "E2_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E2_B10", "UAD_Array:E2_B10_Slice1"
End Sub
Sub Item89()
With Extrude
 .Reset
 .Name "E2_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item90()
With Extrude
 .Reset
 .Name "E2_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E2_B11", "UAD_Array:E2_B11_Slice1"
End Sub
Sub Item91()
With Extrude
 .Reset
 .Name "E2_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item92()
With Extrude
 .Reset
 .Name "E2_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E2_B12", "UAD_Array:E2_B12_Slice1"
End Sub
Sub Item93()
With Extrude
 .Reset
 .Name "E2_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E2_B12", "UAD_Array:E2_B12_Slice2"
End Sub
Sub Item94()
With Extrude
 .Reset
 .Name "E2_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E2_B12", "UAD_Array:E2_B12_Slice3"
End Sub
Sub Item95()
With Extrude
 .Reset
 .Name "E2_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E2_B12", "UAD_Array:E2_B12_Slice4"
End Sub
Sub Item96()
With Extrude
 .Reset
 .Name "E2_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E2_B12", "UAD_Array:E2_B12_Slice5"
End Sub
Sub Item97()
With Extrude
 .Reset
 .Name "E2_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B13"
End Sub
Sub Item98()
With Extrude
 .Reset
 .Name "E2_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E2_B5", "UAD_Array:E2_B14"
End Sub
Sub Item99()
With Extrude
 .Reset
 .Name "E2_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B15"
End Sub
Sub Item100()
With Extrude
 .Reset
 .Name "E2_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E2_B9", "UAD_Array:E2_B16"
End Sub
Sub Item101()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item102()
With Extrude
 .Reset
 .Name "E3_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B0", "UAD_Array:E3_B0_C0"
End Sub
Sub Item103()
With Extrude
 .Reset
 .Name "E3_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B0", "UAD_Array:E3_B0_C1"
End Sub
Sub Item104()
With Extrude
 .Reset
 .Name "E3_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B0", "UAD_Array:E3_B0_C2"
End Sub
Sub Item105()
With Extrude
 .Reset
 .Name "E3_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B0", "UAD_Array:E3_B0_C3"
End Sub
Sub Item106()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item107()
With Extrude
 .Reset
 .Name "E3_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B1", "UAD_Array:E3_B1_C0"
End Sub
Sub Item108()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item109()
With Extrude
 .Reset
 .Name "E3_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B2", "UAD_Array:E3_B2_C0"
End Sub
Sub Item110()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item111()
With Extrude
 .Reset
 .Name "E3_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B3", "UAD_Array:E3_B3_C0"
End Sub
Sub Item112()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item113()
With Extrude
 .Reset
 .Name "E3_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B4", "UAD_Array:E3_B4_C0"
End Sub
Sub Item114()
With Extrude
 .Reset
 .Name "E3_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item115()
With Extrude
 .Reset
 .Name "E3_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B5_Slice1"
End Sub
Sub Item116()
With Extrude
 .Reset
 .Name "E3_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B5_Slice2"
End Sub
Sub Item117()
With Extrude
 .Reset
 .Name "E3_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B5_Slice3"
End Sub
Sub Item118()
With Extrude
 .Reset
 .Name "E3_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B5_Slice4"
End Sub
Sub Item119()
With Extrude
 .Reset
 .Name "E3_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B5_Slice5"
End Sub
Sub Item120()
With Extrude
 .Reset
 .Name "E3_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B5_Slice6"
End Sub
Sub Item121()
With Extrude
 .Reset
 .Name "E3_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item122()
With Extrude
 .Reset
 .Name "E3_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E3_B6", "UAD_Array:E3_B6_Slice1"
End Sub
Sub Item123()
With Extrude
 .Reset
 .Name "E3_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item124()
With Extrude
 .Reset
 .Name "E3_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E3_B7", "UAD_Array:E3_B7_Slice1"
End Sub
Sub Item125()
With Extrude
 .Reset
 .Name "E3_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item126()
With Extrude
 .Reset
 .Name "E3_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E3_B8", "UAD_Array:E3_B8_Slice1"
End Sub
Sub Item127()
With Extrude
 .Reset
 .Name "E3_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E3_B8", "UAD_Array:E3_B8_Slice2"
End Sub
Sub Item128()
With Extrude
 .Reset
 .Name "E3_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E3_B8", "UAD_Array:E3_B8_Slice3"
End Sub
Sub Item129()
With Extrude
 .Reset
 .Name "E3_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E3_B8", "UAD_Array:E3_B8_Slice4"
End Sub
Sub Item130()
With Extrude
 .Reset
 .Name "E3_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item131()
With Extrude
 .Reset
 .Name "E3_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B9_Slice1"
End Sub
Sub Item132()
With Extrude
 .Reset
 .Name "E3_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B9_Slice2"
End Sub
Sub Item133()
With Extrude
 .Reset
 .Name "E3_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B9_Slice3"
End Sub
Sub Item134()
With Extrude
 .Reset
 .Name "E3_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B9_Slice4"
End Sub
Sub Item135()
With Extrude
 .Reset
 .Name "E3_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B9_Slice5"
End Sub
Sub Item136()
With Extrude
 .Reset
 .Name "E3_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B9_Slice6"
End Sub
Sub Item137()
With Extrude
 .Reset
 .Name "E3_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item138()
With Extrude
 .Reset
 .Name "E3_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E3_B10", "UAD_Array:E3_B10_Slice1"
End Sub
Sub Item139()
With Extrude
 .Reset
 .Name "E3_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item140()
With Extrude
 .Reset
 .Name "E3_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E3_B11", "UAD_Array:E3_B11_Slice1"
End Sub
Sub Item141()
With Extrude
 .Reset
 .Name "E3_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item142()
With Extrude
 .Reset
 .Name "E3_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E3_B12", "UAD_Array:E3_B12_Slice1"
End Sub
Sub Item143()
With Extrude
 .Reset
 .Name "E3_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E3_B12", "UAD_Array:E3_B12_Slice2"
End Sub
Sub Item144()
With Extrude
 .Reset
 .Name "E3_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E3_B12", "UAD_Array:E3_B12_Slice3"
End Sub
Sub Item145()
With Extrude
 .Reset
 .Name "E3_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E3_B12", "UAD_Array:E3_B12_Slice4"
End Sub
Sub Item146()
With Extrude
 .Reset
 .Name "E3_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E3_B12", "UAD_Array:E3_B12_Slice5"
End Sub
Sub Item147()
With Extrude
 .Reset
 .Name "E3_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B13"
End Sub
Sub Item148()
With Extrude
 .Reset
 .Name "E3_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E3_B5", "UAD_Array:E3_B14"
End Sub
Sub Item149()
With Extrude
 .Reset
 .Name "E3_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B15"
End Sub
Sub Item150()
With Extrude
 .Reset
 .Name "E3_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E3_B9", "UAD_Array:E3_B16"
End Sub
Sub Item151()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item152()
With Extrude
 .Reset
 .Name "E4_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B0", "UAD_Array:E4_B0_C0"
End Sub
Sub Item153()
With Extrude
 .Reset
 .Name "E4_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B0", "UAD_Array:E4_B0_C1"
End Sub
Sub Item154()
With Extrude
 .Reset
 .Name "E4_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B0", "UAD_Array:E4_B0_C2"
End Sub
Sub Item155()
With Extrude
 .Reset
 .Name "E4_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B0", "UAD_Array:E4_B0_C3"
End Sub
Sub Item156()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item157()
With Extrude
 .Reset
 .Name "E4_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B1", "UAD_Array:E4_B1_C0"
End Sub
Sub Item158()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item159()
With Extrude
 .Reset
 .Name "E4_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B2", "UAD_Array:E4_B2_C0"
End Sub
Sub Item160()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item161()
With Extrude
 .Reset
 .Name "E4_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B3", "UAD_Array:E4_B3_C0"
End Sub
Sub Item162()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item163()
With Extrude
 .Reset
 .Name "E4_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B4", "UAD_Array:E4_B4_C0"
End Sub
Sub Item164()
With Extrude
 .Reset
 .Name "E4_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item165()
With Extrude
 .Reset
 .Name "E4_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B5_Slice1"
End Sub
Sub Item166()
With Extrude
 .Reset
 .Name "E4_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B5_Slice2"
End Sub
Sub Item167()
With Extrude
 .Reset
 .Name "E4_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B5_Slice3"
End Sub
Sub Item168()
With Extrude
 .Reset
 .Name "E4_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B5_Slice4"
End Sub
Sub Item169()
With Extrude
 .Reset
 .Name "E4_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B5_Slice5"
End Sub
Sub Item170()
With Extrude
 .Reset
 .Name "E4_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B5_Slice6"
End Sub
Sub Item171()
With Extrude
 .Reset
 .Name "E4_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item172()
With Extrude
 .Reset
 .Name "E4_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E4_B6", "UAD_Array:E4_B6_Slice1"
End Sub
Sub Item173()
With Extrude
 .Reset
 .Name "E4_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item174()
With Extrude
 .Reset
 .Name "E4_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E4_B7", "UAD_Array:E4_B7_Slice1"
End Sub
Sub Item175()
With Extrude
 .Reset
 .Name "E4_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item176()
With Extrude
 .Reset
 .Name "E4_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E4_B8", "UAD_Array:E4_B8_Slice1"
End Sub
Sub Item177()
With Extrude
 .Reset
 .Name "E4_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E4_B8", "UAD_Array:E4_B8_Slice2"
End Sub
Sub Item178()
With Extrude
 .Reset
 .Name "E4_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E4_B8", "UAD_Array:E4_B8_Slice3"
End Sub
Sub Item179()
With Extrude
 .Reset
 .Name "E4_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E4_B8", "UAD_Array:E4_B8_Slice4"
End Sub
Sub Item180()
With Extrude
 .Reset
 .Name "E4_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item181()
With Extrude
 .Reset
 .Name "E4_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B9_Slice1"
End Sub
Sub Item182()
With Extrude
 .Reset
 .Name "E4_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B9_Slice2"
End Sub
Sub Item183()
With Extrude
 .Reset
 .Name "E4_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B9_Slice3"
End Sub
Sub Item184()
With Extrude
 .Reset
 .Name "E4_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B9_Slice4"
End Sub
Sub Item185()
With Extrude
 .Reset
 .Name "E4_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B9_Slice5"
End Sub
Sub Item186()
With Extrude
 .Reset
 .Name "E4_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B9_Slice6"
End Sub
Sub Item187()
With Extrude
 .Reset
 .Name "E4_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item188()
With Extrude
 .Reset
 .Name "E4_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E4_B10", "UAD_Array:E4_B10_Slice1"
End Sub
Sub Item189()
With Extrude
 .Reset
 .Name "E4_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item190()
With Extrude
 .Reset
 .Name "E4_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E4_B11", "UAD_Array:E4_B11_Slice1"
End Sub
Sub Item191()
With Extrude
 .Reset
 .Name "E4_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item192()
With Extrude
 .Reset
 .Name "E4_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E4_B12", "UAD_Array:E4_B12_Slice1"
End Sub
Sub Item193()
With Extrude
 .Reset
 .Name "E4_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E4_B12", "UAD_Array:E4_B12_Slice2"
End Sub
Sub Item194()
With Extrude
 .Reset
 .Name "E4_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E4_B12", "UAD_Array:E4_B12_Slice3"
End Sub
Sub Item195()
With Extrude
 .Reset
 .Name "E4_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E4_B12", "UAD_Array:E4_B12_Slice4"
End Sub
Sub Item196()
With Extrude
 .Reset
 .Name "E4_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E4_B12", "UAD_Array:E4_B12_Slice5"
End Sub
Sub Item197()
With Extrude
 .Reset
 .Name "E4_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B13"
End Sub
Sub Item198()
With Extrude
 .Reset
 .Name "E4_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E4_B5", "UAD_Array:E4_B14"
End Sub
Sub Item199()
With Extrude
 .Reset
 .Name "E4_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B15"
End Sub
Sub Item200()
With Extrude
 .Reset
 .Name "E4_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "-24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E4_B9", "UAD_Array:E4_B16"
End Sub
Sub Item201()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item202()
With Extrude
 .Reset
 .Name "E5_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B0", "UAD_Array:E5_B0_C0"
End Sub
Sub Item203()
With Extrude
 .Reset
 .Name "E5_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B0", "UAD_Array:E5_B0_C1"
End Sub
Sub Item204()
With Extrude
 .Reset
 .Name "E5_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B0", "UAD_Array:E5_B0_C2"
End Sub
Sub Item205()
With Extrude
 .Reset
 .Name "E5_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B0", "UAD_Array:E5_B0_C3"
End Sub
Sub Item206()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item207()
With Extrude
 .Reset
 .Name "E5_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B1", "UAD_Array:E5_B1_C0"
End Sub
Sub Item208()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item209()
With Extrude
 .Reset
 .Name "E5_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B2", "UAD_Array:E5_B2_C0"
End Sub
Sub Item210()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item211()
With Extrude
 .Reset
 .Name "E5_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B3", "UAD_Array:E5_B3_C0"
End Sub
Sub Item212()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item213()
With Extrude
 .Reset
 .Name "E5_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B4", "UAD_Array:E5_B4_C0"
End Sub
Sub Item214()
With Extrude
 .Reset
 .Name "E5_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item215()
With Extrude
 .Reset
 .Name "E5_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B5_Slice1"
End Sub
Sub Item216()
With Extrude
 .Reset
 .Name "E5_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B5_Slice2"
End Sub
Sub Item217()
With Extrude
 .Reset
 .Name "E5_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B5_Slice3"
End Sub
Sub Item218()
With Extrude
 .Reset
 .Name "E5_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B5_Slice4"
End Sub
Sub Item219()
With Extrude
 .Reset
 .Name "E5_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B5_Slice5"
End Sub
Sub Item220()
With Extrude
 .Reset
 .Name "E5_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B5_Slice6"
End Sub
Sub Item221()
With Extrude
 .Reset
 .Name "E5_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item222()
With Extrude
 .Reset
 .Name "E5_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E5_B6", "UAD_Array:E5_B6_Slice1"
End Sub
Sub Item223()
With Extrude
 .Reset
 .Name "E5_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item224()
With Extrude
 .Reset
 .Name "E5_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E5_B7", "UAD_Array:E5_B7_Slice1"
End Sub
Sub Item225()
With Extrude
 .Reset
 .Name "E5_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item226()
With Extrude
 .Reset
 .Name "E5_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E5_B8", "UAD_Array:E5_B8_Slice1"
End Sub
Sub Item227()
With Extrude
 .Reset
 .Name "E5_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E5_B8", "UAD_Array:E5_B8_Slice2"
End Sub
Sub Item228()
With Extrude
 .Reset
 .Name "E5_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E5_B8", "UAD_Array:E5_B8_Slice3"
End Sub
Sub Item229()
With Extrude
 .Reset
 .Name "E5_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E5_B8", "UAD_Array:E5_B8_Slice4"
End Sub
Sub Item230()
With Extrude
 .Reset
 .Name "E5_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item231()
With Extrude
 .Reset
 .Name "E5_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B9_Slice1"
End Sub
Sub Item232()
With Extrude
 .Reset
 .Name "E5_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B9_Slice2"
End Sub
Sub Item233()
With Extrude
 .Reset
 .Name "E5_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B9_Slice3"
End Sub
Sub Item234()
With Extrude
 .Reset
 .Name "E5_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B9_Slice4"
End Sub
Sub Item235()
With Extrude
 .Reset
 .Name "E5_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B9_Slice5"
End Sub
Sub Item236()
With Extrude
 .Reset
 .Name "E5_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B9_Slice6"
End Sub
Sub Item237()
With Extrude
 .Reset
 .Name "E5_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item238()
With Extrude
 .Reset
 .Name "E5_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E5_B10", "UAD_Array:E5_B10_Slice1"
End Sub
Sub Item239()
With Extrude
 .Reset
 .Name "E5_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item240()
With Extrude
 .Reset
 .Name "E5_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E5_B11", "UAD_Array:E5_B11_Slice1"
End Sub
Sub Item241()
With Extrude
 .Reset
 .Name "E5_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item242()
With Extrude
 .Reset
 .Name "E5_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E5_B12", "UAD_Array:E5_B12_Slice1"
End Sub
Sub Item243()
With Extrude
 .Reset
 .Name "E5_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E5_B12", "UAD_Array:E5_B12_Slice2"
End Sub
Sub Item244()
With Extrude
 .Reset
 .Name "E5_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E5_B12", "UAD_Array:E5_B12_Slice3"
End Sub
Sub Item245()
With Extrude
 .Reset
 .Name "E5_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E5_B12", "UAD_Array:E5_B12_Slice4"
End Sub
Sub Item246()
With Extrude
 .Reset
 .Name "E5_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E5_B12", "UAD_Array:E5_B12_Slice5"
End Sub
Sub Item247()
With Extrude
 .Reset
 .Name "E5_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B13"
End Sub
Sub Item248()
With Extrude
 .Reset
 .Name "E5_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E5_B5", "UAD_Array:E5_B14"
End Sub
Sub Item249()
With Extrude
 .Reset
 .Name "E5_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B15"
End Sub
Sub Item250()
With Extrude
 .Reset
 .Name "E5_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "24", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E5_B9", "UAD_Array:E5_B16"
End Sub
Sub Item251()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item252()
With Extrude
 .Reset
 .Name "E6_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B0", "UAD_Array:E6_B0_C0"
End Sub
Sub Item253()
With Extrude
 .Reset
 .Name "E6_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B0", "UAD_Array:E6_B0_C1"
End Sub
Sub Item254()
With Extrude
 .Reset
 .Name "E6_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B0", "UAD_Array:E6_B0_C2"
End Sub
Sub Item255()
With Extrude
 .Reset
 .Name "E6_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B0", "UAD_Array:E6_B0_C3"
End Sub
Sub Item256()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item257()
With Extrude
 .Reset
 .Name "E6_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B1", "UAD_Array:E6_B1_C0"
End Sub
Sub Item258()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item259()
With Extrude
 .Reset
 .Name "E6_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B2", "UAD_Array:E6_B2_C0"
End Sub
Sub Item260()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item261()
With Extrude
 .Reset
 .Name "E6_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B3", "UAD_Array:E6_B3_C0"
End Sub
Sub Item262()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item263()
With Extrude
 .Reset
 .Name "E6_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B4", "UAD_Array:E6_B4_C0"
End Sub
Sub Item264()
With Extrude
 .Reset
 .Name "E6_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item265()
With Extrude
 .Reset
 .Name "E6_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B5_Slice1"
End Sub
Sub Item266()
With Extrude
 .Reset
 .Name "E6_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B5_Slice2"
End Sub
Sub Item267()
With Extrude
 .Reset
 .Name "E6_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B5_Slice3"
End Sub
Sub Item268()
With Extrude
 .Reset
 .Name "E6_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B5_Slice4"
End Sub
Sub Item269()
With Extrude
 .Reset
 .Name "E6_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B5_Slice5"
End Sub
Sub Item270()
With Extrude
 .Reset
 .Name "E6_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B5_Slice6"
End Sub
Sub Item271()
With Extrude
 .Reset
 .Name "E6_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item272()
With Extrude
 .Reset
 .Name "E6_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E6_B6", "UAD_Array:E6_B6_Slice1"
End Sub
Sub Item273()
With Extrude
 .Reset
 .Name "E6_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item274()
With Extrude
 .Reset
 .Name "E6_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E6_B7", "UAD_Array:E6_B7_Slice1"
End Sub
Sub Item275()
With Extrude
 .Reset
 .Name "E6_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item276()
With Extrude
 .Reset
 .Name "E6_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E6_B8", "UAD_Array:E6_B8_Slice1"
End Sub
Sub Item277()
With Extrude
 .Reset
 .Name "E6_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E6_B8", "UAD_Array:E6_B8_Slice2"
End Sub
Sub Item278()
With Extrude
 .Reset
 .Name "E6_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E6_B8", "UAD_Array:E6_B8_Slice3"
End Sub
Sub Item279()
With Extrude
 .Reset
 .Name "E6_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E6_B8", "UAD_Array:E6_B8_Slice4"
End Sub
Sub Item280()
With Extrude
 .Reset
 .Name "E6_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item281()
With Extrude
 .Reset
 .Name "E6_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B9_Slice1"
End Sub
Sub Item282()
With Extrude
 .Reset
 .Name "E6_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B9_Slice2"
End Sub
Sub Item283()
With Extrude
 .Reset
 .Name "E6_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B9_Slice3"
End Sub
Sub Item284()
With Extrude
 .Reset
 .Name "E6_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B9_Slice4"
End Sub
Sub Item285()
With Extrude
 .Reset
 .Name "E6_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B9_Slice5"
End Sub
Sub Item286()
With Extrude
 .Reset
 .Name "E6_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B9_Slice6"
End Sub
Sub Item287()
With Extrude
 .Reset
 .Name "E6_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item288()
With Extrude
 .Reset
 .Name "E6_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E6_B10", "UAD_Array:E6_B10_Slice1"
End Sub
Sub Item289()
With Extrude
 .Reset
 .Name "E6_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item290()
With Extrude
 .Reset
 .Name "E6_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E6_B11", "UAD_Array:E6_B11_Slice1"
End Sub
Sub Item291()
With Extrude
 .Reset
 .Name "E6_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item292()
With Extrude
 .Reset
 .Name "E6_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E6_B12", "UAD_Array:E6_B12_Slice1"
End Sub
Sub Item293()
With Extrude
 .Reset
 .Name "E6_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E6_B12", "UAD_Array:E6_B12_Slice2"
End Sub
Sub Item294()
With Extrude
 .Reset
 .Name "E6_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E6_B12", "UAD_Array:E6_B12_Slice3"
End Sub
Sub Item295()
With Extrude
 .Reset
 .Name "E6_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E6_B12", "UAD_Array:E6_B12_Slice4"
End Sub
Sub Item296()
With Extrude
 .Reset
 .Name "E6_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E6_B12", "UAD_Array:E6_B12_Slice5"
End Sub
Sub Item297()
With Extrude
 .Reset
 .Name "E6_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B13"
End Sub
Sub Item298()
With Extrude
 .Reset
 .Name "E6_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E6_B5", "UAD_Array:E6_B14"
End Sub
Sub Item299()
With Extrude
 .Reset
 .Name "E6_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B15"
End Sub
Sub Item300()
With Extrude
 .Reset
 .Name "E6_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "72", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E6_B9", "UAD_Array:E6_B16"
End Sub
Sub Item301()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item302()
With Extrude
 .Reset
 .Name "E7_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B0", "UAD_Array:E7_B0_C0"
End Sub
Sub Item303()
With Extrude
 .Reset
 .Name "E7_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B0", "UAD_Array:E7_B0_C1"
End Sub
Sub Item304()
With Extrude
 .Reset
 .Name "E7_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B0", "UAD_Array:E7_B0_C2"
End Sub
Sub Item305()
With Extrude
 .Reset
 .Name "E7_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B0", "UAD_Array:E7_B0_C3"
End Sub
Sub Item306()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item307()
With Extrude
 .Reset
 .Name "E7_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B1", "UAD_Array:E7_B1_C0"
End Sub
Sub Item308()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item309()
With Extrude
 .Reset
 .Name "E7_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B2", "UAD_Array:E7_B2_C0"
End Sub
Sub Item310()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item311()
With Extrude
 .Reset
 .Name "E7_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B3", "UAD_Array:E7_B3_C0"
End Sub
Sub Item312()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item313()
With Extrude
 .Reset
 .Name "E7_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B4", "UAD_Array:E7_B4_C0"
End Sub
Sub Item314()
With Extrude
 .Reset
 .Name "E7_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item315()
With Extrude
 .Reset
 .Name "E7_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B5_Slice1"
End Sub
Sub Item316()
With Extrude
 .Reset
 .Name "E7_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B5_Slice2"
End Sub
Sub Item317()
With Extrude
 .Reset
 .Name "E7_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B5_Slice3"
End Sub
Sub Item318()
With Extrude
 .Reset
 .Name "E7_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B5_Slice4"
End Sub
Sub Item319()
With Extrude
 .Reset
 .Name "E7_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B5_Slice5"
End Sub
Sub Item320()
With Extrude
 .Reset
 .Name "E7_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B5_Slice6"
End Sub
Sub Item321()
With Extrude
 .Reset
 .Name "E7_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item322()
With Extrude
 .Reset
 .Name "E7_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E7_B6", "UAD_Array:E7_B6_Slice1"
End Sub
Sub Item323()
With Extrude
 .Reset
 .Name "E7_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item324()
With Extrude
 .Reset
 .Name "E7_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E7_B7", "UAD_Array:E7_B7_Slice1"
End Sub
Sub Item325()
With Extrude
 .Reset
 .Name "E7_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item326()
With Extrude
 .Reset
 .Name "E7_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E7_B8", "UAD_Array:E7_B8_Slice1"
End Sub
Sub Item327()
With Extrude
 .Reset
 .Name "E7_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E7_B8", "UAD_Array:E7_B8_Slice2"
End Sub
Sub Item328()
With Extrude
 .Reset
 .Name "E7_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E7_B8", "UAD_Array:E7_B8_Slice3"
End Sub
Sub Item329()
With Extrude
 .Reset
 .Name "E7_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E7_B8", "UAD_Array:E7_B8_Slice4"
End Sub
Sub Item330()
With Extrude
 .Reset
 .Name "E7_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item331()
With Extrude
 .Reset
 .Name "E7_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B9_Slice1"
End Sub
Sub Item332()
With Extrude
 .Reset
 .Name "E7_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B9_Slice2"
End Sub
Sub Item333()
With Extrude
 .Reset
 .Name "E7_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B9_Slice3"
End Sub
Sub Item334()
With Extrude
 .Reset
 .Name "E7_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B9_Slice4"
End Sub
Sub Item335()
With Extrude
 .Reset
 .Name "E7_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B9_Slice5"
End Sub
Sub Item336()
With Extrude
 .Reset
 .Name "E7_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B9_Slice6"
End Sub
Sub Item337()
With Extrude
 .Reset
 .Name "E7_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item338()
With Extrude
 .Reset
 .Name "E7_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E7_B10", "UAD_Array:E7_B10_Slice1"
End Sub
Sub Item339()
With Extrude
 .Reset
 .Name "E7_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item340()
With Extrude
 .Reset
 .Name "E7_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E7_B11", "UAD_Array:E7_B11_Slice1"
End Sub
Sub Item341()
With Extrude
 .Reset
 .Name "E7_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item342()
With Extrude
 .Reset
 .Name "E7_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E7_B12", "UAD_Array:E7_B12_Slice1"
End Sub
Sub Item343()
With Extrude
 .Reset
 .Name "E7_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E7_B12", "UAD_Array:E7_B12_Slice2"
End Sub
Sub Item344()
With Extrude
 .Reset
 .Name "E7_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E7_B12", "UAD_Array:E7_B12_Slice3"
End Sub
Sub Item345()
With Extrude
 .Reset
 .Name "E7_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E7_B12", "UAD_Array:E7_B12_Slice4"
End Sub
Sub Item346()
With Extrude
 .Reset
 .Name "E7_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E7_B12", "UAD_Array:E7_B12_Slice5"
End Sub
Sub Item347()
With Extrude
 .Reset
 .Name "E7_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B13"
End Sub
Sub Item348()
With Extrude
 .Reset
 .Name "E7_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E7_B5", "UAD_Array:E7_B14"
End Sub
Sub Item349()
With Extrude
 .Reset
 .Name "E7_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B15"
End Sub
Sub Item350()
With Extrude
 .Reset
 .Name "E7_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "120", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E7_B9", "UAD_Array:E7_B16"
End Sub
Sub Item351()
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
 .Point "-18", "-16"
 .LineTo "18", "-16"
 .LineTo "18", "16"
 .LineTo "-18", "16"
 .LineTo "-18", "-16"
 .Create
End With
End Sub
Sub Item352()
With Extrude
 .Reset
 .Name "E8_B0_C0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B0", "UAD_Array:E8_B0_C0"
End Sub
Sub Item353()
With Extrude
 .Reset
 .Name "E8_B0_C1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B0", "UAD_Array:E8_B0_C1"
End Sub
Sub Item354()
With Extrude
 .Reset
 .Name "E8_B0_C2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B0", "UAD_Array:E8_B0_C2"
End Sub
Sub Item355()
With Extrude
 .Reset
 .Name "E8_B0_C3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.96"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.455"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B0", "UAD_Array:E8_B0_C3"
End Sub
Sub Item356()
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
 .Point "4.18452803965", "6.78553390593"
 .LineTo "0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item357()
With Extrude
 .Reset
 .Name "E8_B1_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "2.23092189464"
 .LineTo "4.15425233947", "3.47542982953"
 .LineTo "3.47542982953", "4.15425233947"
 .LineTo "2.23092189464", "2.90974440458"
 .LineTo "2.90974440458", "2.23092189464"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B1", "UAD_Array:E8_B1_C0"
End Sub
Sub Item358()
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
 .Point "18", "-0.5"
 .LineTo "0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item359()
With Extrude
 .Reset
 .Name "E8_B2_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.23092189464", "-2.90974440458"
 .LineTo "3.47542982953", "-4.15425233947"
 .LineTo "4.15425233947", "-3.47542982953"
 .LineTo "2.90974440458", "-2.23092189464"
 .LineTo "2.23092189464", "-2.90974440458"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B2", "UAD_Array:E8_B2_C0"
End Sub
Sub Item360()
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
 .Point "-18", "0.5"
 .LineTo "-0.784236868157", "0.5"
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
 .Create
End With
End Sub
Sub Item361()
With Extrude
 .Reset
 .Name "E8_B3_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.15425233947", "3.47542982953"
 .LineTo "-2.90974440458", "2.23092189464"
 .LineTo "-2.23092189464", "2.90974440458"
 .LineTo "-3.47542982953", "4.15425233947"
 .LineTo "-4.15425233947", "3.47542982953"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B3", "UAD_Array:E8_B3_C0"
End Sub
Sub Item362()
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
 .Point "-4.18452803965", "-6.78553390593"
 .LineTo "-0.784236868157", "-0.5"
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
 .Create
End With
End Sub
Sub Item363()
With Extrude
 .Reset
 .Name "E8_B4_C0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.4965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "-4.15425233947"
 .LineTo "-2.23092189464", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.23092189464"
 .LineTo "-4.15425233947", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.15425233947"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B4", "UAD_Array:E8_B4_C0"
End Sub
Sub Item364()
With Extrude
 .Reset
 .Name "E8_B5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "3.75"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
End Sub
Sub Item365()
With Extrude
 .Reset
 .Name "E8_B5_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B5_Slice1"
End Sub
Sub Item366()
With Extrude
 .Reset
 .Name "E8_B5_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-0.0247487373415", "-0.590434162291"
 .LineTo "-0.590434162291", "-0.0247487373415"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B5_Slice2"
End Sub
Sub Item367()
With Extrude
 .Reset
 .Name "E8_B5_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "-11.4197745162"
 .LineTo "-6.50353590567e-18", "-0.565685424949"
 .LineTo "-0.565685424949", "-6.50353590567e-18"
 .LineTo "-11.4197745162", "-10.8540890912"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B5_Slice3"
End Sub
Sub Item368()
With Extrude
 .Reset
 .Name "E8_B5_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "18.35"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B5_Slice4"
End Sub
Sub Item369()
With Extrude
 .Reset
 .Name "E8_B5_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B5_Slice5"
End Sub
Sub Item370()
With Extrude
 .Reset
 .Name "E8_B5_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "17.65"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "6.50353590567e-18", "0.565685424949"
 .LineTo "0.565685424949", "6.50353590567e-18"
 .LineTo "11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "11.4197745162"
 .LineTo "6.50353590567e-18", "0.565685424949"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B5_Slice6"
End Sub
Sub Item371()
With Extrude
 .Reset
 .Name "E8_B6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.32860569162", "-5.71342279199"
 .LineTo "-6.30385695428", "-5.73817152933"
 .LineTo "-0.647002704786", "-0.0813172798365"
 .LineTo "-0.671751442127", "-0.0565685424949"
 .LineTo "-6.32860569162", "-5.71342279199"
 .Create
End With
End Sub
Sub Item372()
With Extrude
 .Reset
 .Name "E8_B6_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.56083873865", "-3.94565583902"
 .LineTo "-4.53609000131", "-3.97040457636"
 .LineTo "-2.41476965775", "-1.8490842328"
 .LineTo "-2.43951839509", "-1.82433549546"
 .LineTo "-4.56083873865", "-3.94565583902"
 .Create
End With
Solid.Add "UAD_Array:E8_B6", "UAD_Array:E8_B6_Slice1"
End Sub
Sub Item373()
With Extrude
 .Reset
 .Name "E8_B7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.0565685424949", "0.671751442127"
 .LineTo "0.0813172798365", "0.647002704786"
 .LineTo "5.73817152933", "6.30385695428"
 .LineTo "5.71342279199", "6.32860569162"
 .LineTo "0.0565685424949", "0.671751442127"
 .Create
End With
End Sub
Sub Item374()
With Extrude
 .Reset
 .Name "E8_B7_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.82433549546", "2.43951839509"
 .LineTo "1.8490842328", "2.41476965775"
 .LineTo "3.97040457636", "4.53609000131"
 .LineTo "3.94565583902", "4.56083873865"
 .LineTo "1.82433549546", "2.43951839509"
 .Create
End With
Solid.Add "UAD_Array:E8_B7", "UAD_Array:E8_B7_Slice1"
End Sub
Sub Item375()
With Extrude
 .Reset
 .Name "E8_B8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
End Sub
Sub Item376()
With Extrude
 .Reset
 .Name "E8_B8_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.50017856687", "-4.06586399182"
 .LineTo "-3.47542982953", "-4.09061272916"
 .LineTo "-2.90974440458", "-3.52492730421"
 .LineTo "-2.93449314192", "-3.50017856687"
 .LineTo "-3.50017856687", "-4.06586399182"
 .Create
End With
Solid.Add "UAD_Array:E8_B8", "UAD_Array:E8_B8_Slice1"
End Sub
Sub Item377()
With Extrude
 .Reset
 .Name "E8_B8_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "11.1"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "10"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E8_B8", "UAD_Array:E8_B8_Slice2"
End Sub
Sub Item378()
With Extrude
 .Reset
 .Name "E8_B8_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.9"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "9.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.50017856687", "2.93449314192"
 .LineTo "3.52492730421", "2.90974440458"
 .LineTo "4.09061272916", "3.47542982953"
 .LineTo "4.06586399182", "3.50017856687"
 .LineTo "3.50017856687", "2.93449314192"
 .Create
End With
Solid.Add "UAD_Array:E8_B8", "UAD_Array:E8_B8_Slice3"
End Sub
Sub Item379()
With Extrude
 .Reset
 .Name "E8_B8_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "8.4"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.32340187158", "2.75771644663"
 .LineTo "3.34815060892", "2.73296770929"
 .LineTo "4.26738942446", "3.65220652483"
 .LineTo "4.24264068712", "3.67695526217"
 .LineTo "3.32340187158", "2.75771644663"
 .Create
End With
Solid.Add "UAD_Array:E8_B8", "UAD_Array:E8_B8_Slice4"
End Sub
Sub Item380()
With Extrude
 .Reset
 .Name "E8_B9"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "19.75"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
End Sub
Sub Item381()
With Extrude
 .Reset
 .Name "E8_B9_Slice1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B9_Slice1"
End Sub
Sub Item382()
With Extrude
 .Reset
 .Name "E8_B9_Slice2"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.35"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "19.75"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B9_Slice2"
End Sub
Sub Item383()
With Extrude
 .Reset
 .Name "E8_B9_Slice3"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.590434162291", "-0.0247487373415"
 .LineTo "0.0247487373415", "-0.590434162291"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.590434162291", "-0.0247487373415"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B9_Slice3"
End Sub
Sub Item384()
With Extrude
 .Reset
 .Name "E8_B9_Slice4"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "0.8"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "21.1"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B9_Slice4"
End Sub
Sub Item385()
With Extrude
 .Reset
 .Name "E8_B9_Slice5"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-10.8540890912", "11.4197745162"
 .LineTo "-11.4197745162", "10.8540890912"
 .LineTo "-0.565685424949", "6.50353590567e-18"
 .LineTo "-6.50353590567e-18", "0.565685424949"
 .LineTo "-10.8540890912", "11.4197745162"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B9_Slice5"
End Sub
Sub Item386()
With Extrude
 .Reset
 .Name "E8_B9_Slice6"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "21.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.565685424949", "-6.50353590567e-18"
 .LineTo "6.50353590567e-18", "-0.565685424949"
 .LineTo "10.8540890912", "-11.4197745162"
 .LineTo "11.4197745162", "-10.8540890912"
 .LineTo "0.565685424949", "-6.50353590567e-18"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B9_Slice6"
End Sub
Sub Item387()
With Extrude
 .Reset
 .Name "E8_B10"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.71342279199", "6.32860569162"
 .LineTo "-5.73817152933", "6.30385695428"
 .LineTo "-0.0813172798365", "0.647002704786"
 .LineTo "-0.0565685424949", "0.671751442127"
 .LineTo "-5.71342279199", "6.32860569162"
 .Create
End With
End Sub
Sub Item388()
With Extrude
 .Reset
 .Name "E8_B10_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.94565583902", "4.56083873865"
 .LineTo "-3.97040457636", "4.53609000131"
 .LineTo "-1.8490842328", "2.41476965775"
 .LineTo "-1.82433549546", "2.43951839509"
 .LineTo "-3.94565583902", "4.56083873865"
 .Create
End With
Solid.Add "UAD_Array:E8_B10", "UAD_Array:E8_B10_Slice1"
End Sub
Sub Item389()
With Extrude
 .Reset
 .Name "E8_B11"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "22"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "0.671751442127", "-0.0565685424949"
 .LineTo "0.647002704786", "-0.0813172798365"
 .LineTo "6.30385695428", "-5.73817152933"
 .LineTo "6.32860569162", "-5.71342279199"
 .LineTo "0.671751442127", "-0.0565685424949"
 .Create
End With
End Sub
Sub Item390()
With Extrude
 .Reset
 .Name "E8_B11_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.5"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "22"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.43951839509", "-1.82433549546"
 .LineTo "2.41476965775", "-1.8490842328"
 .LineTo "4.53609000131", "-3.97040457636"
 .LineTo "4.56083873865", "-3.94565583902"
 .LineTo "2.43951839509", "-1.82433549546"
 .Create
End With
Solid.Add "UAD_Array:E8_B11", "UAD_Array:E8_B11_Slice1"
End Sub
Sub Item391()
With Extrude
 .Reset
 .Name "E8_B12"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.7"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "17.65"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
End Sub
Sub Item392()
With Extrude
 .Reset
 .Name "E8_B12_Slice1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E8_B12", "UAD_Array:E8_B12_Slice1"
End Sub
Sub Item393()
With Extrude
 .Reset
 .Name "E8_B12_Slice2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.65927759264", "3.09359216769"
 .LineTo "-3.68402632998", "3.06884343035"
 .LineTo "-3.18905158315", "2.57386868352"
 .LineTo "-3.16430284581", "2.59861742086"
 .LineTo "-3.65927759264", "3.09359216769"
 .Create
End With
Solid.Add "UAD_Array:E8_B12", "UAD_Array:E8_B12_Slice2"
End Sub
Sub Item394()
With Extrude
 .Reset
 .Name "E8_B12_Slice3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "9.75"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "7.9"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.59861742086", "-3.16430284581"
 .LineTo "2.57386868352", "-3.18905158315"
 .LineTo "3.06884343035", "-3.68402632998"
 .LineTo "3.09359216769", "-3.65927759264"
 .LineTo "2.59861742086", "-3.16430284581"
 .Create
End With
Solid.Add "UAD_Array:E8_B12", "UAD_Array:E8_B12_Slice3"
End Sub
Sub Item395()
With Extrude
 .Reset
 .Name "E8_B12_Slice4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.4"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "6.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E8_B12", "UAD_Array:E8_B12_Slice4"
End Sub
Sub Item396()
With Extrude
 .Reset
 .Name "E8_B12_Slice5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "5.8"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "0.7"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.3864853865", "-2.95217081145"
 .LineTo "2.36173664916", "-2.9769195488"
 .LineTo "3.28097546471", "-3.89615836434"
 .LineTo "3.30572420205", "-3.871409627"
 .LineTo "2.3864853865", "-2.95217081145"
 .Create
End With
Solid.Add "UAD_Array:E8_B12", "UAD_Array:E8_B12_Slice5"
End Sub
Sub Item397()
With Extrude
 .Reset
 .Name "E8_B13"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-4.04111525448", "-3.47542982953"
 .LineTo "-3.47542982953", "-4.04111525448"
 .LineTo "-2.34405897963", "-2.90974440458"
 .LineTo "-2.90974440458", "-2.34405897963"
 .LineTo "-4.04111525448", "-3.47542982953"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B13"
End Sub
Sub Item398()
With Extrude
 .Reset
 .Name "E8_B14"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.34405897963", "2.90974440458"
 .LineTo "2.90974440458", "2.34405897963"
 .LineTo "4.04111525448", "3.47542982953"
 .LineTo "3.47542982953", "4.04111525448"
 .LineTo "2.34405897963", "2.90974440458"
 .Create
End With
Solid.Add "UAD_Array:E8_B5", "UAD_Array:E8_B14"
End Sub
Sub Item399()
With Extrude
 .Reset
 .Name "E8_B15"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-3.47542982953", "4.04111525448"
 .LineTo "-4.04111525448", "3.47542982953"
 .LineTo "-2.90974440458", "2.34405897963"
 .LineTo "-2.34405897963", "2.90974440458"
 .LineTo "-3.47542982953", "4.04111525448"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B15"
End Sub
Sub Item400()
With Extrude
 .Reset
 .Name "E8_B16"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.335"
 .Twist "0"
 .Taper "0"
 .Origin "168", "0", "23.5"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.90974440458", "-2.34405897963"
 .LineTo "2.34405897963", "-2.90974440458"
 .LineTo "3.47542982953", "-4.04111525448"
 .LineTo "4.04111525448", "-3.47542982953"
 .LineTo "2.90974440458", "-2.34405897963"
 .Create
End With
Solid.Add "UAD_Array:E8_B9", "UAD_Array:E8_B16"
End Sub
Sub Item401()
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
Sub Item402()
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
With Material
 .Reset
 .Name "FeedLaminate"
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
    .Name "UAD_Feed_Copper"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "1"
    .Mue "1"
    .Kappa "58000000"
    .Create
End With
End Sub
Sub Item403()
With Extrude
 .Reset
 .Name "FeedPCB"
 .Component "UAD_Array"
 .Material "FeedLaminate"
 .Mode "Pointlist"
 .Height "0.508"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "200", "-48"
 .LineTo "200", "48"
 .LineTo "-200", "48"
 .LineTo "-200", "-48"
 .LineTo "200", "-48"
 .Create
End With
End Sub
Sub Item404()
With Extrude
 .Reset
 .Name "Tree_P45"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.543"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-164.624257864", "13.6246149973"
 .LineTo "-164.624257864", "3.87591449816"
 .LineTo "-164.875557364", "3.87591449816"
 .LineTo "-164.875557364", "2.27591449816"
 .LineTo "-163.275557364", "2.27591449816"
 .LineTo "-163.275557364", "3.87591449816"
 .LineTo "-163.526856865", "3.87591449816"
 .LineTo "-163.526856865", "12.527213999"
 .LineTo "-151.156169277", "12.527213999"
 .LineTo "-151.156169277", "12.7862433797"
 .LineTo "-140.624257864", "12.7862433797"
 .LineTo "-140.624257864", "12.527213999"
 .LineTo "-139.526856865", "12.527213999"
 .LineTo "-139.526856865", "12.7862433797"
 .LineTo "-128.994945452", "12.7862433797"
 .LineTo "-128.994945452", "12.527213999"
 .LineTo "-116.624257864", "12.527213999"
 .LineTo "-116.624257864", "3.87591449816"
 .LineTo "-116.875557364", "3.87591449816"
 .LineTo "-116.875557364", "2.27591449816"
 .LineTo "-115.275557364", "2.27591449816"
 .LineTo "-115.275557364", "3.87591449816"
 .LineTo "-115.526856865", "3.87591449816"
 .LineTo "-115.526856865", "13.6246149973"
 .LineTo "-128.994945452", "13.6246149973"
 .LineTo "-128.994945452", "13.3655856166"
 .LineTo "-139.526856865", "13.3655856166"
 .LineTo "-139.526856865", "23.527213999"
 .LineTo "-103.156169277", "23.527213999"
 .LineTo "-103.156169277", "23.7862433797"
 .LineTo "-92.6242578636", "23.7862433797"
 .LineTo "-92.6242578636", "23.527213999"
 .LineTo "-91.5268568652", "23.527213999"
 .LineTo "-91.5268568652", "23.7862433797"
 .LineTo "-80.9949454522", "23.7862433797"
 .LineTo "-80.9949454522", "23.527213999"
 .LineTo "-44.6242578636", "23.527213999"
 .LineTo "-44.6242578636", "13.3655856166"
 .LineTo "-55.1561692766", "13.3655856166"
 .LineTo "-55.1561692766", "13.6246149973"
 .LineTo "-68.6242578636", "13.6246149973"
 .LineTo "-68.6242578636", "3.87591449816"
 .LineTo "-68.8755573644", "3.87591449816"
 .LineTo "-68.8755573644", "2.27591449816"
 .LineTo "-67.2755573644", "2.27591449816"
 .LineTo "-67.2755573644", "3.87591449816"
 .LineTo "-67.5268568652", "3.87591449816"
 .LineTo "-67.5268568652", "12.527213999"
 .LineTo "-55.1561692766", "12.527213999"
 .LineTo "-55.1561692766", "12.7862433797"
 .LineTo "-44.6242578636", "12.7862433797"
 .LineTo "-44.6242578636", "12.527213999"
 .LineTo "-43.5268568652", "12.527213999"
 .LineTo "-43.5268568652", "12.7862433797"
 .LineTo "-32.9949454522", "12.7862433797"
 .LineTo "-32.9949454522", "12.527213999"
 .LineTo "-20.6242578636", "12.527213999"
 .LineTo "-20.6242578636", "3.87591449816"
 .LineTo "-20.8755573644", "3.87591449816"
 .LineTo "-20.8755573644", "2.27591449816"
 .LineTo "-19.2755573644", "2.27591449816"
 .LineTo "-19.2755573644", "3.87591449816"
 .LineTo "-19.5268568652", "3.87591449816"
 .LineTo "-19.5268568652", "13.6246149973"
 .LineTo "-32.9949454522", "13.6246149973"
 .LineTo "-32.9949454522", "13.3655856166"
 .LineTo "-43.5268568652", "13.3655856166"
 .LineTo "-43.5268568652", "24.6246149973"
 .LineTo "-80.9949454522", "24.6246149973"
 .LineTo "-80.9949454522", "24.3655856166"
 .LineTo "-91.5268568652", "24.3655856166"
 .LineTo "-91.5268568652", "34.527213999"
 .LineTo "-7.1561692766", "34.527213999"
 .LineTo "-7.1561692766", "34.7862433797"
 .LineTo "15.0050545478", "34.7862433797"
 .LineTo "15.0050545478", "34.527213999"
 .LineTo "99.3757421364", "34.527213999"
 .LineTo "99.3757421364", "24.3655856166"
 .LineTo "88.8438307234", "24.3655856166"
 .LineTo "88.8438307234", "24.6246149973"
 .LineTo "51.3757421364", "24.6246149973"
 .LineTo "51.3757421364", "13.3655856166"
 .LineTo "40.8438307234", "13.3655856166"
 .LineTo "40.8438307234", "13.6246149973"
 .LineTo "27.3757421364", "13.6246149973"
 .LineTo "27.3757421364", "3.87591449816"
 .LineTo "27.1244426356", "3.87591449816"
 .LineTo "27.1244426356", "2.27591449816"
 .LineTo "28.7244426356", "2.27591449816"
 .LineTo "28.7244426356", "3.87591449816"
 .LineTo "28.4731431348", "3.87591449816"
 .LineTo "28.4731431348", "12.527213999"
 .LineTo "40.8438307234", "12.527213999"
 .LineTo "40.8438307234", "12.7862433797"
 .LineTo "51.3757421364", "12.7862433797"
 .LineTo "51.3757421364", "12.527213999"
 .LineTo "52.4731431348", "12.527213999"
 .LineTo "52.4731431348", "12.7862433797"
 .LineTo "63.0050545478", "12.7862433797"
 .LineTo "63.0050545478", "12.527213999"
 .LineTo "75.3757421364", "12.527213999"
 .LineTo "75.3757421364", "3.87591449816"
 .LineTo "75.1244426356", "3.87591449816"
 .LineTo "75.1244426356", "2.27591449816"
 .LineTo "76.7244426356", "2.27591449816"
 .LineTo "76.7244426356", "3.87591449816"
 .LineTo "76.4731431348", "3.87591449816"
 .LineTo "76.4731431348", "13.6246149973"
 .LineTo "63.0050545478", "13.6246149973"
 .LineTo "63.0050545478", "13.3655856166"
 .LineTo "52.4731431348", "13.3655856166"
 .LineTo "52.4731431348", "23.527213999"
 .LineTo "88.8438307234", "23.527213999"
 .LineTo "88.8438307234", "23.7862433797"
 .LineTo "99.3757421364", "23.7862433797"
 .LineTo "99.3757421364", "23.527213999"
 .LineTo "100.473143135", "23.527213999"
 .LineTo "100.473143135", "23.7862433797"
 .LineTo "111.005054548", "23.7862433797"
 .LineTo "111.005054548", "23.527213999"
 .LineTo "147.375742136", "23.527213999"
 .LineTo "147.375742136", "13.3655856166"
 .LineTo "136.843830723", "13.3655856166"
 .LineTo "136.843830723", "13.6246149973"
 .LineTo "123.375742136", "13.6246149973"
 .LineTo "123.375742136", "3.87591449816"
 .LineTo "123.124442636", "3.87591449816"
 .LineTo "123.124442636", "2.27591449816"
 .LineTo "124.724442636", "2.27591449816"
 .LineTo "124.724442636", "3.87591449816"
 .LineTo "124.473143135", "3.87591449816"
 .LineTo "124.473143135", "12.527213999"
 .LineTo "136.843830723", "12.527213999"
 .LineTo "136.843830723", "12.7862433797"
 .LineTo "147.375742136", "12.7862433797"
 .LineTo "147.375742136", "12.527213999"
 .LineTo "148.473143135", "12.527213999"
 .LineTo "148.473143135", "12.7862433797"
 .LineTo "159.005054548", "12.7862433797"
 .LineTo "159.005054548", "12.527213999"
 .LineTo "171.375742136", "12.527213999"
 .LineTo "171.375742136", "3.87591449816"
 .LineTo "171.124442636", "3.87591449816"
 .LineTo "171.124442636", "2.27591449816"
 .LineTo "172.724442636", "2.27591449816"
 .LineTo "172.724442636", "3.87591449816"
 .LineTo "172.473143135", "3.87591449816"
 .LineTo "172.473143135", "13.6246149973"
 .LineTo "159.005054548", "13.6246149973"
 .LineTo "159.005054548", "13.3655856166"
 .LineTo "148.473143135", "13.3655856166"
 .LineTo "148.473143135", "24.6246149973"
 .LineTo "111.005054548", "24.6246149973"
 .LineTo "111.005054548", "24.3655856166"
 .LineTo "100.473143135", "24.3655856166"
 .LineTo "100.473143135", "35.6246149973"
 .LineTo "15.0050545478", "35.6246149973"
 .LineTo "15.0050545478", "35.3655856166"
 .LineTo "4.47314313475", "35.3655856166"
 .LineTo "4.47314313475", "43.0759144982"
 .LineTo "3.37574213642", "43.0759144982"
 .LineTo "3.37574213642", "35.3655856166"
 .LineTo "-7.1561692766", "35.3655856166"
 .LineTo "-7.1561692766", "35.6246149973"
 .LineTo "-92.6242578636", "35.6246149973"
 .LineTo "-92.6242578636", "24.3655856166"
 .LineTo "-103.156169277", "24.3655856166"
 .LineTo "-103.156169277", "24.6246149973"
 .LineTo "-140.624257864", "24.6246149973"
 .LineTo "-140.624257864", "13.3655856166"
 .LineTo "-151.156169277", "13.3655856166"
 .LineTo "-151.156169277", "13.6246149973"
 .LineTo "-164.624257864", "13.6246149973"
 .Create
End With
End Sub
Sub Item405()
With Extrude
 .Reset
 .Name "Clear_P45_1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-163.156318549", "3.07591449816"
 .LineTo "-164.075557364", "3.9951533137"
 .LineTo "-164.99479618", "3.07591449816"
 .LineTo "-164.075557364", "2.15667568262"
 .LineTo "-163.156318549", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_1"
End Sub
Sub Item406()
With Extrude
 .Reset
 .Name "Drill_P45_1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-163.792714652", "3.07591449816"
 .LineTo "-164.075557364", "3.35875721064"
 .LineTo "-164.358400077", "3.07591449816"
 .LineTo "-164.075557364", "2.79307178569"
 .LineTo "-163.792714652", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_1"
End Sub
Sub Item407()
With Extrude
 .Reset
 .Name "Pin_P45_1"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-163.792714652", "3.07591449816"
 .LineTo "-164.075557364", "3.35875721064"
 .LineTo "-164.358400077", "3.07591449816"
 .LineTo "-164.075557364", "2.79307178569"
 .LineTo "-163.792714652", "3.07591449816"
 .Create
End With
End Sub
Sub Item408()
With Extrude
 .Reset
 .Name "Clear_P45_2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-115.156318549", "3.07591449816"
 .LineTo "-116.075557364", "3.9951533137"
 .LineTo "-116.99479618", "3.07591449816"
 .LineTo "-116.075557364", "2.15667568262"
 .LineTo "-115.156318549", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_2"
End Sub
Sub Item409()
With Extrude
 .Reset
 .Name "Drill_P45_2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-115.792714652", "3.07591449816"
 .LineTo "-116.075557364", "3.35875721064"
 .LineTo "-116.358400077", "3.07591449816"
 .LineTo "-116.075557364", "2.79307178569"
 .LineTo "-115.792714652", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_2"
End Sub
Sub Item410()
With Extrude
 .Reset
 .Name "Pin_P45_2"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-115.792714652", "3.07591449816"
 .LineTo "-116.075557364", "3.35875721064"
 .LineTo "-116.358400077", "3.07591449816"
 .LineTo "-116.075557364", "2.79307178569"
 .LineTo "-115.792714652", "3.07591449816"
 .Create
End With
End Sub
Sub Item411()
With Extrude
 .Reset
 .Name "Clear_P45_3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-67.1563185489", "3.07591449816"
 .LineTo "-68.0755573644", "3.9951533137"
 .LineTo "-68.99479618", "3.07591449816"
 .LineTo "-68.0755573644", "2.15667568262"
 .LineTo "-67.1563185489", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_3"
End Sub
Sub Item412()
With Extrude
 .Reset
 .Name "Drill_P45_3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-67.7927146519", "3.07591449816"
 .LineTo "-68.0755573644", "3.35875721064"
 .LineTo "-68.3584000769", "3.07591449816"
 .LineTo "-68.0755573644", "2.79307178569"
 .LineTo "-67.7927146519", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_3"
End Sub
Sub Item413()
With Extrude
 .Reset
 .Name "Pin_P45_3"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-67.7927146519", "3.07591449816"
 .LineTo "-68.0755573644", "3.35875721064"
 .LineTo "-68.3584000769", "3.07591449816"
 .LineTo "-68.0755573644", "2.79307178569"
 .LineTo "-67.7927146519", "3.07591449816"
 .Create
End With
End Sub
Sub Item414()
With Extrude
 .Reset
 .Name "Clear_P45_4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-19.1563185489", "3.07591449816"
 .LineTo "-20.0755573644", "3.9951533137"
 .LineTo "-20.99479618", "3.07591449816"
 .LineTo "-20.0755573644", "2.15667568262"
 .LineTo "-19.1563185489", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_4"
End Sub
Sub Item415()
With Extrude
 .Reset
 .Name "Drill_P45_4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-19.7927146519", "3.07591449816"
 .LineTo "-20.0755573644", "3.35875721064"
 .LineTo "-20.3584000769", "3.07591449816"
 .LineTo "-20.0755573644", "2.79307178569"
 .LineTo "-19.7927146519", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_4"
End Sub
Sub Item416()
With Extrude
 .Reset
 .Name "Pin_P45_4"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-19.7927146519", "3.07591449816"
 .LineTo "-20.0755573644", "3.35875721064"
 .LineTo "-20.3584000769", "3.07591449816"
 .LineTo "-20.0755573644", "2.79307178569"
 .LineTo "-19.7927146519", "3.07591449816"
 .Create
End With
End Sub
Sub Item417()
With Extrude
 .Reset
 .Name "Clear_P45_5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "28.8436814511", "3.07591449816"
 .LineTo "27.9244426356", "3.9951533137"
 .LineTo "27.00520382", "3.07591449816"
 .LineTo "27.9244426356", "2.15667568262"
 .LineTo "28.8436814511", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_5"
End Sub
Sub Item418()
With Extrude
 .Reset
 .Name "Drill_P45_5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "28.2072853481", "3.07591449816"
 .LineTo "27.9244426356", "3.35875721064"
 .LineTo "27.6415999231", "3.07591449816"
 .LineTo "27.9244426356", "2.79307178569"
 .LineTo "28.2072853481", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_5"
End Sub
Sub Item419()
With Extrude
 .Reset
 .Name "Pin_P45_5"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "28.2072853481", "3.07591449816"
 .LineTo "27.9244426356", "3.35875721064"
 .LineTo "27.6415999231", "3.07591449816"
 .LineTo "27.9244426356", "2.79307178569"
 .LineTo "28.2072853481", "3.07591449816"
 .Create
End With
End Sub
Sub Item420()
With Extrude
 .Reset
 .Name "Clear_P45_6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "76.8436814511", "3.07591449816"
 .LineTo "75.9244426356", "3.9951533137"
 .LineTo "75.00520382", "3.07591449816"
 .LineTo "75.9244426356", "2.15667568262"
 .LineTo "76.8436814511", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_6"
End Sub
Sub Item421()
With Extrude
 .Reset
 .Name "Drill_P45_6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "76.2072853481", "3.07591449816"
 .LineTo "75.9244426356", "3.35875721064"
 .LineTo "75.6415999231", "3.07591449816"
 .LineTo "75.9244426356", "2.79307178569"
 .LineTo "76.2072853481", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_6"
End Sub
Sub Item422()
With Extrude
 .Reset
 .Name "Pin_P45_6"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "76.2072853481", "3.07591449816"
 .LineTo "75.9244426356", "3.35875721064"
 .LineTo "75.6415999231", "3.07591449816"
 .LineTo "75.9244426356", "2.79307178569"
 .LineTo "76.2072853481", "3.07591449816"
 .Create
End With
End Sub
Sub Item423()
With Extrude
 .Reset
 .Name "Clear_P45_7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "124.843681451", "3.07591449816"
 .LineTo "123.924442636", "3.9951533137"
 .LineTo "123.00520382", "3.07591449816"
 .LineTo "123.924442636", "2.15667568262"
 .LineTo "124.843681451", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_7"
End Sub
Sub Item424()
With Extrude
 .Reset
 .Name "Drill_P45_7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "124.207285348", "3.07591449816"
 .LineTo "123.924442636", "3.35875721064"
 .LineTo "123.641599923", "3.07591449816"
 .LineTo "123.924442636", "2.79307178569"
 .LineTo "124.207285348", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_7"
End Sub
Sub Item425()
With Extrude
 .Reset
 .Name "Pin_P45_7"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "124.207285348", "3.07591449816"
 .LineTo "123.924442636", "3.35875721064"
 .LineTo "123.641599923", "3.07591449816"
 .LineTo "123.924442636", "2.79307178569"
 .LineTo "124.207285348", "3.07591449816"
 .Create
End With
End Sub
Sub Item426()
With Extrude
 .Reset
 .Name "Clear_P45_8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "172.843681451", "3.07591449816"
 .LineTo "171.924442636", "3.9951533137"
 .LineTo "171.00520382", "3.07591449816"
 .LineTo "171.924442636", "2.15667568262"
 .LineTo "172.843681451", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_P45_8"
End Sub
Sub Item427()
With Extrude
 .Reset
 .Name "Drill_P45_8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "172.207285348", "3.07591449816"
 .LineTo "171.924442636", "3.35875721064"
 .LineTo "171.641599923", "3.07591449816"
 .LineTo "171.924442636", "2.79307178569"
 .LineTo "172.207285348", "3.07591449816"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_P45_8"
End Sub
Sub Item428()
With Extrude
 .Reset
 .Name "Pin_P45_8"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "172.207285348", "3.07591449816"
 .LineTo "171.924442636", "3.35875721064"
 .LineTo "171.641599923", "3.07591449816"
 .LineTo "171.924442636", "2.79307178569"
 .LineTo "172.207285348", "3.07591449816"
 .Create
End With
End Sub
Sub Item429()
With Extrude
 .Reset
 .Name "Tree_M45"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.543"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-82.2147046498", "-24.0045110763"
 .LineTo "-82.2147046498", "-24.263540457"
 .LineTo "-92.7466160628", "-24.263540457"
 .LineTo "-92.7466160628", "-24.0045110763"
 .LineTo "-93.8440170611", "-24.0045110763"
 .LineTo "-93.8440170611", "-24.263540457"
 .LineTo "-104.375928474", "-24.263540457"
 .LineTo "-104.375928474", "-24.0045110763"
 .LineTo "-140.746616063", "-24.0045110763"
 .LineTo "-140.746616063", "-13.8428826939"
 .LineTo "-130.21470465", "-13.8428826939"
 .LineTo "-130.21470465", "-14.1019120746"
 .LineTo "-116.746616063", "-14.1019120746"
 .LineTo "-116.746616063", "-4.35321157546"
 .LineTo "-116.495316562", "-4.35321157546"
 .LineTo "-116.495316562", "-2.75321157546"
 .LineTo "-118.095316562", "-2.75321157546"
 .LineTo "-118.095316562", "-4.35321157546"
 .LineTo "-117.844017061", "-4.35321157546"
 .LineTo "-117.844017061", "-13.0045110763"
 .LineTo "-130.21470465", "-13.0045110763"
 .LineTo "-130.21470465", "-13.263540457"
 .LineTo "-140.746616063", "-13.263540457"
 .LineTo "-140.746616063", "-13.0045110763"
 .LineTo "-141.844017061", "-13.0045110763"
 .LineTo "-141.844017061", "-13.263540457"
 .LineTo "-152.375928474", "-13.263540457"
 .LineTo "-152.375928474", "-13.0045110763"
 .LineTo "-164.746616063", "-13.0045110763"
 .LineTo "-164.746616063", "-4.35321157546"
 .LineTo "-164.495316562", "-4.35321157546"
 .LineTo "-164.495316562", "-2.75321157546"
 .LineTo "-166.095316562", "-2.75321157546"
 .LineTo "-166.095316562", "-4.35321157546"
 .LineTo "-165.844017061", "-4.35321157546"
 .LineTo "-165.844017061", "-14.1019120746"
 .LineTo "-152.375928474", "-14.1019120746"
 .LineTo "-152.375928474", "-13.8428826939"
 .LineTo "-141.844017061", "-13.8428826939"
 .LineTo "-141.844017061", "-25.1019120746"
 .LineTo "-104.375928474", "-25.1019120746"
 .LineTo "-104.375928474", "-24.8428826939"
 .LineTo "-93.8440170611", "-24.8428826939"
 .LineTo "-93.8440170611", "-36.1019120746"
 .LineTo "-8.37592847415", "-36.1019120746"
 .LineTo "-8.37592847415", "-35.8428826939"
 .LineTo "2.15598293887", "-35.8428826939"
 .LineTo "2.15598293887", "-43.5532115755"
 .LineTo "3.2533839372", "-43.5532115755"
 .LineTo "3.2533839372", "-35.8428826939"
 .LineTo "13.7852953502", "-35.8428826939"
 .LineTo "13.7852953502", "-36.1019120746"
 .LineTo "99.2533839372", "-36.1019120746"
 .LineTo "99.2533839372", "-24.8428826939"
 .LineTo "109.78529535", "-24.8428826939"
 .LineTo "109.78529535", "-25.1019120746"
 .LineTo "147.253383937", "-25.1019120746"
 .LineTo "147.253383937", "-13.8428826939"
 .LineTo "157.78529535", "-13.8428826939"
 .LineTo "157.78529535", "-14.1019120746"
 .LineTo "171.253383937", "-14.1019120746"
 .LineTo "171.253383937", "-4.35321157546"
 .LineTo "171.504683438", "-4.35321157546"
 .LineTo "171.504683438", "-2.75321157546"
 .LineTo "169.904683438", "-2.75321157546"
 .LineTo "169.904683438", "-4.35321157546"
 .LineTo "170.155982939", "-4.35321157546"
 .LineTo "170.155982939", "-13.0045110763"
 .LineTo "157.78529535", "-13.0045110763"
 .LineTo "157.78529535", "-13.263540457"
 .LineTo "147.253383937", "-13.263540457"
 .LineTo "147.253383937", "-13.0045110763"
 .LineTo "146.155982939", "-13.0045110763"
 .LineTo "146.155982939", "-13.263540457"
 .LineTo "135.624071526", "-13.263540457"
 .LineTo "135.624071526", "-13.0045110763"
 .LineTo "123.253383937", "-13.0045110763"
 .LineTo "123.253383937", "-4.35321157546"
 .LineTo "123.504683438", "-4.35321157546"
 .LineTo "123.504683438", "-2.75321157546"
 .LineTo "121.904683438", "-2.75321157546"
 .LineTo "121.904683438", "-4.35321157546"
 .LineTo "122.155982939", "-4.35321157546"
 .LineTo "122.155982939", "-14.1019120746"
 .LineTo "135.624071526", "-14.1019120746"
 .LineTo "135.624071526", "-13.8428826939"
 .LineTo "146.155982939", "-13.8428826939"
 .LineTo "146.155982939", "-24.0045110763"
 .LineTo "109.78529535", "-24.0045110763"
 .LineTo "109.78529535", "-24.263540457"
 .LineTo "99.2533839372", "-24.263540457"
 .LineTo "99.2533839372", "-24.0045110763"
 .LineTo "98.1559829389", "-24.0045110763"
 .LineTo "98.1559829389", "-24.263540457"
 .LineTo "87.6240715259", "-24.263540457"
 .LineTo "87.6240715259", "-24.0045110763"
 .LineTo "51.2533839372", "-24.0045110763"
 .LineTo "51.2533839372", "-13.8428826939"
 .LineTo "61.7852953502", "-13.8428826939"
 .LineTo "61.7852953502", "-14.1019120746"
 .LineTo "75.2533839372", "-14.1019120746"
 .LineTo "75.2533839372", "-4.35321157546"
 .LineTo "75.504683438", "-4.35321157546"
 .LineTo "75.504683438", "-2.75321157546"
 .LineTo "73.904683438", "-2.75321157546"
 .LineTo "73.904683438", "-4.35321157546"
 .LineTo "74.1559829389", "-4.35321157546"
 .LineTo "74.1559829389", "-13.0045110763"
 .LineTo "61.7852953502", "-13.0045110763"
 .LineTo "61.7852953502", "-13.263540457"
 .LineTo "51.2533839372", "-13.263540457"
 .LineTo "51.2533839372", "-13.0045110763"
 .LineTo "50.1559829389", "-13.0045110763"
 .LineTo "50.1559829389", "-13.263540457"
 .LineTo "39.6240715259", "-13.263540457"
 .LineTo "39.6240715259", "-13.0045110763"
 .LineTo "27.2533839372", "-13.0045110763"
 .LineTo "27.2533839372", "-4.35321157546"
 .LineTo "27.504683438", "-4.35321157546"
 .LineTo "27.504683438", "-2.75321157546"
 .LineTo "25.904683438", "-2.75321157546"
 .LineTo "25.904683438", "-4.35321157546"
 .LineTo "26.1559829389", "-4.35321157546"
 .LineTo "26.1559829389", "-14.1019120746"
 .LineTo "39.6240715259", "-14.1019120746"
 .LineTo "39.6240715259", "-13.8428826939"
 .LineTo "50.1559829389", "-13.8428826939"
 .LineTo "50.1559829389", "-25.1019120746"
 .LineTo "87.6240715259", "-25.1019120746"
 .LineTo "87.6240715259", "-24.8428826939"
 .LineTo "98.1559829389", "-24.8428826939"
 .LineTo "98.1559829389", "-35.0045110763"
 .LineTo "13.7852953502", "-35.0045110763"
 .LineTo "13.7852953502", "-35.263540457"
 .LineTo "-8.37592847415", "-35.263540457"
 .LineTo "-8.37592847415", "-35.0045110763"
 .LineTo "-92.7466160628", "-35.0045110763"
 .LineTo "-92.7466160628", "-24.8428826939"
 .LineTo "-82.2147046498", "-24.8428826939"
 .LineTo "-82.2147046498", "-25.1019120746"
 .LineTo "-44.7466160628", "-25.1019120746"
 .LineTo "-44.7466160628", "-13.8428826939"
 .LineTo "-34.2147046498", "-13.8428826939"
 .LineTo "-34.2147046498", "-14.1019120746"
 .LineTo "-20.7466160628", "-14.1019120746"
 .LineTo "-20.7466160628", "-4.35321157546"
 .LineTo "-20.495316562", "-4.35321157546"
 .LineTo "-20.495316562", "-2.75321157546"
 .LineTo "-22.095316562", "-2.75321157546"
 .LineTo "-22.095316562", "-4.35321157546"
 .LineTo "-21.8440170611", "-4.35321157546"
 .LineTo "-21.8440170611", "-13.0045110763"
 .LineTo "-34.2147046498", "-13.0045110763"
 .LineTo "-34.2147046498", "-13.263540457"
 .LineTo "-44.7466160628", "-13.263540457"
 .LineTo "-44.7466160628", "-13.0045110763"
 .LineTo "-45.8440170611", "-13.0045110763"
 .LineTo "-45.8440170611", "-13.263540457"
 .LineTo "-56.3759284741", "-13.263540457"
 .LineTo "-56.3759284741", "-13.0045110763"
 .LineTo "-68.7466160628", "-13.0045110763"
 .LineTo "-68.7466160628", "-4.35321157546"
 .LineTo "-68.495316562", "-4.35321157546"
 .LineTo "-68.495316562", "-2.75321157546"
 .LineTo "-70.095316562", "-2.75321157546"
 .LineTo "-70.095316562", "-4.35321157546"
 .LineTo "-69.8440170611", "-4.35321157546"
 .LineTo "-69.8440170611", "-14.1019120746"
 .LineTo "-56.3759284741", "-14.1019120746"
 .LineTo "-56.3759284741", "-13.8428826939"
 .LineTo "-45.8440170611", "-13.8428826939"
 .LineTo "-45.8440170611", "-24.0045110763"
 .LineTo "-82.2147046498", "-24.0045110763"
 .Create
End With
End Sub
Sub Item430()
With Extrude
 .Reset
 .Name "Clear_M45_1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-165.295316562", "-4.472450391"
 .LineTo "-164.376077746", "-3.55321157546"
 .LineTo "-165.295316562", "-2.63397275992"
 .LineTo "-166.214555378", "-3.55321157546"
 .LineTo "-165.295316562", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_1"
End Sub
Sub Item431()
With Extrude
 .Reset
 .Name "Drill_M45_1"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-165.295316562", "-3.83605428794"
 .LineTo "-165.012473849", "-3.55321157546"
 .LineTo "-165.295316562", "-3.27036886299"
 .LineTo "-165.578159274", "-3.55321157546"
 .LineTo "-165.295316562", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_1"
End Sub
Sub Item432()
With Extrude
 .Reset
 .Name "Pin_M45_1"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-165.295316562", "-3.83605428794"
 .LineTo "-165.012473849", "-3.55321157546"
 .LineTo "-165.295316562", "-3.27036886299"
 .LineTo "-165.578159274", "-3.55321157546"
 .LineTo "-165.295316562", "-3.83605428794"
 .Create
End With
End Sub
Sub Item433()
With Extrude
 .Reset
 .Name "Clear_M45_2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-117.295316562", "-4.472450391"
 .LineTo "-116.376077746", "-3.55321157546"
 .LineTo "-117.295316562", "-2.63397275992"
 .LineTo "-118.214555378", "-3.55321157546"
 .LineTo "-117.295316562", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_2"
End Sub
Sub Item434()
With Extrude
 .Reset
 .Name "Drill_M45_2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-117.295316562", "-3.83605428794"
 .LineTo "-117.012473849", "-3.55321157546"
 .LineTo "-117.295316562", "-3.27036886299"
 .LineTo "-117.578159274", "-3.55321157546"
 .LineTo "-117.295316562", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_2"
End Sub
Sub Item435()
With Extrude
 .Reset
 .Name "Pin_M45_2"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-117.295316562", "-3.83605428794"
 .LineTo "-117.012473849", "-3.55321157546"
 .LineTo "-117.295316562", "-3.27036886299"
 .LineTo "-117.578159274", "-3.55321157546"
 .LineTo "-117.295316562", "-3.83605428794"
 .Create
End With
End Sub
Sub Item436()
With Extrude
 .Reset
 .Name "Clear_M45_3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-69.295316562", "-4.472450391"
 .LineTo "-68.3760777464", "-3.55321157546"
 .LineTo "-69.295316562", "-2.63397275992"
 .LineTo "-70.2145553775", "-3.55321157546"
 .LineTo "-69.295316562", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_3"
End Sub
Sub Item437()
With Extrude
 .Reset
 .Name "Drill_M45_3"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-69.295316562", "-3.83605428794"
 .LineTo "-69.0124738495", "-3.55321157546"
 .LineTo "-69.295316562", "-3.27036886299"
 .LineTo "-69.5781592744", "-3.55321157546"
 .LineTo "-69.295316562", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_3"
End Sub
Sub Item438()
With Extrude
 .Reset
 .Name "Pin_M45_3"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-69.295316562", "-3.83605428794"
 .LineTo "-69.0124738495", "-3.55321157546"
 .LineTo "-69.295316562", "-3.27036886299"
 .LineTo "-69.5781592744", "-3.55321157546"
 .LineTo "-69.295316562", "-3.83605428794"
 .Create
End With
End Sub
Sub Item439()
With Extrude
 .Reset
 .Name "Clear_M45_4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-21.295316562", "-4.472450391"
 .LineTo "-20.3760777464", "-3.55321157546"
 .LineTo "-21.295316562", "-2.63397275992"
 .LineTo "-22.2145553775", "-3.55321157546"
 .LineTo "-21.295316562", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_4"
End Sub
Sub Item440()
With Extrude
 .Reset
 .Name "Drill_M45_4"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-21.295316562", "-3.83605428794"
 .LineTo "-21.0124738495", "-3.55321157546"
 .LineTo "-21.295316562", "-3.27036886299"
 .LineTo "-21.5781592744", "-3.55321157546"
 .LineTo "-21.295316562", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_4"
End Sub
Sub Item441()
With Extrude
 .Reset
 .Name "Pin_M45_4"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-21.295316562", "-3.83605428794"
 .LineTo "-21.0124738495", "-3.55321157546"
 .LineTo "-21.295316562", "-3.27036886299"
 .LineTo "-21.5781592744", "-3.55321157546"
 .LineTo "-21.295316562", "-3.83605428794"
 .Create
End With
End Sub
Sub Item442()
With Extrude
 .Reset
 .Name "Clear_M45_5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "26.704683438", "-4.472450391"
 .LineTo "27.6239222536", "-3.55321157546"
 .LineTo "26.704683438", "-2.63397275992"
 .LineTo "25.7854446225", "-3.55321157546"
 .LineTo "26.704683438", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_5"
End Sub
Sub Item443()
With Extrude
 .Reset
 .Name "Drill_M45_5"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "26.704683438", "-3.83605428794"
 .LineTo "26.9875261505", "-3.55321157546"
 .LineTo "26.704683438", "-3.27036886299"
 .LineTo "26.4218407256", "-3.55321157546"
 .LineTo "26.704683438", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_5"
End Sub
Sub Item444()
With Extrude
 .Reset
 .Name "Pin_M45_5"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "26.704683438", "-3.83605428794"
 .LineTo "26.9875261505", "-3.55321157546"
 .LineTo "26.704683438", "-3.27036886299"
 .LineTo "26.4218407256", "-3.55321157546"
 .LineTo "26.704683438", "-3.83605428794"
 .Create
End With
End Sub
Sub Item445()
With Extrude
 .Reset
 .Name "Clear_M45_6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "74.704683438", "-4.472450391"
 .LineTo "75.6239222536", "-3.55321157546"
 .LineTo "74.704683438", "-2.63397275992"
 .LineTo "73.7854446225", "-3.55321157546"
 .LineTo "74.704683438", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_6"
End Sub
Sub Item446()
With Extrude
 .Reset
 .Name "Drill_M45_6"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "74.704683438", "-3.83605428794"
 .LineTo "74.9875261505", "-3.55321157546"
 .LineTo "74.704683438", "-3.27036886299"
 .LineTo "74.4218407256", "-3.55321157546"
 .LineTo "74.704683438", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_6"
End Sub
Sub Item447()
With Extrude
 .Reset
 .Name "Pin_M45_6"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "74.704683438", "-3.83605428794"
 .LineTo "74.9875261505", "-3.55321157546"
 .LineTo "74.704683438", "-3.27036886299"
 .LineTo "74.4218407256", "-3.55321157546"
 .LineTo "74.704683438", "-3.83605428794"
 .Create
End With
End Sub
Sub Item448()
With Extrude
 .Reset
 .Name "Clear_M45_7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "122.704683438", "-4.472450391"
 .LineTo "123.623922254", "-3.55321157546"
 .LineTo "122.704683438", "-2.63397275992"
 .LineTo "121.785444622", "-3.55321157546"
 .LineTo "122.704683438", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_7"
End Sub
Sub Item449()
With Extrude
 .Reset
 .Name "Drill_M45_7"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "122.704683438", "-3.83605428794"
 .LineTo "122.987526151", "-3.55321157546"
 .LineTo "122.704683438", "-3.27036886299"
 .LineTo "122.421840726", "-3.55321157546"
 .LineTo "122.704683438", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_7"
End Sub
Sub Item450()
With Extrude
 .Reset
 .Name "Pin_M45_7"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "122.704683438", "-3.83605428794"
 .LineTo "122.987526151", "-3.55321157546"
 .LineTo "122.704683438", "-3.27036886299"
 .LineTo "122.421840726", "-3.55321157546"
 .LineTo "122.704683438", "-3.83605428794"
 .Create
End With
End Sub
Sub Item451()
With Extrude
 .Reset
 .Name "Clear_M45_8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "1.02"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.01"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "170.704683438", "-4.472450391"
 .LineTo "171.623922254", "-3.55321157546"
 .LineTo "170.704683438", "-2.63397275992"
 .LineTo "169.785444622", "-3.55321157546"
 .LineTo "170.704683438", "-4.472450391"
 .Create
End With
Solid.Subtract "UAD_Array:Reflector_0", "UAD_Array:Clear_M45_8"
End Sub
Sub Item452()
With Extrude
 .Reset
 .Name "Drill_M45_8"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.528"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.518"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "170.704683438", "-3.83605428794"
 .LineTo "170.987526151", "-3.55321157546"
 .LineTo "170.704683438", "-3.27036886299"
 .LineTo "170.421840726", "-3.55321157546"
 .LineTo "170.704683438", "-3.83605428794"
 .Create
End With
Solid.Subtract "UAD_Array:FeedPCB", "UAD_Array:Drill_M45_8"
End Sub
Sub Item453()
With Extrude
 .Reset
 .Name "Pin_M45_8"
 .Component "UAD_Array"
 .Material "UAD_Feed_Copper"
 .Mode "Pointlist"
 .Height "2.208"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "-1.508"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "170.704683438", "-3.83605428794"
 .LineTo "170.987526151", "-3.55321157546"
 .LineTo "170.704683438", "-3.27036886299"
 .LineTo "170.421840726", "-3.55321157546"
 .LineTo "170.704683438", "-3.83605428794"
 .Create
End With
End Sub
Sub Item454()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item455()
Solver.FrequencyRange "3.2", "5.2"
End Sub
Sub Item456()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item457()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "3.9244426", "43.0759145", "-1.0000000"
    .SetP2 "False", "3.9244426", "43.0759145", "-1.5080000"
    .Create
End With
End Sub
Sub Item458()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "2.7046834", "-43.5532116", "-1.0000000"
    .SetP2 "False", "2.7046834", "-43.5532116", "-1.5080000"
    .Create
End With
End Sub
Sub Item459()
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
Sub Item460()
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
Sub Item461()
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
Sub Item462()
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
Call Item129
Call Item130
Call Item131
Call Item132
Call Item133
Call Item134
Call Item135
Call Item136
Call Item137
Call Item138
Call Item139
Call Item140
Call Item141
Call Item142
Call Item143
Call Item144
Call Item145
Call Item146
Call Item147
Call Item148
Call Item149
Call Item150
Call Item151
Call Item152
Call Item153
Call Item154
Call Item155
Call Item156
Call Item157
Call Item158
Call Item159
Call Item160
Call Item161
Call Item162
Call Item163
Call Item164
Call Item165
Call Item166
Call Item167
Call Item168
Call Item169
Call Item170
Call Item171
Call Item172
Call Item173
Call Item174
Call Item175
Call Item176
Call Item177
Call Item178
Call Item179
Call Item180
Call Item181
Call Item182
Call Item183
Call Item184
Call Item185
Call Item186
Call Item187
Call Item188
Call Item189
Call Item190
Call Item191
Call Item192
Call Item193
Call Item194
Call Item195
Call Item196
Call Item197
Call Item198
Call Item199
End Sub
Sub Batch200()
Call Item200
Call Item201
Call Item202
Call Item203
Call Item204
Call Item205
Call Item206
Call Item207
Call Item208
Call Item209
Call Item210
Call Item211
Call Item212
Call Item213
Call Item214
Call Item215
Call Item216
Call Item217
Call Item218
Call Item219
Call Item220
Call Item221
Call Item222
Call Item223
Call Item224
Call Item225
Call Item226
Call Item227
Call Item228
Call Item229
Call Item230
Call Item231
Call Item232
Call Item233
Call Item234
Call Item235
Call Item236
Call Item237
Call Item238
Call Item239
Call Item240
Call Item241
Call Item242
Call Item243
Call Item244
Call Item245
Call Item246
Call Item247
Call Item248
Call Item249
Call Item250
Call Item251
Call Item252
Call Item253
Call Item254
Call Item255
Call Item256
Call Item257
Call Item258
Call Item259
Call Item260
Call Item261
Call Item262
Call Item263
Call Item264
Call Item265
Call Item266
Call Item267
Call Item268
Call Item269
Call Item270
Call Item271
Call Item272
Call Item273
Call Item274
Call Item275
Call Item276
Call Item277
Call Item278
Call Item279
Call Item280
Call Item281
Call Item282
Call Item283
Call Item284
Call Item285
Call Item286
Call Item287
Call Item288
Call Item289
Call Item290
Call Item291
Call Item292
Call Item293
Call Item294
Call Item295
Call Item296
Call Item297
Call Item298
Call Item299
Call Item300
Call Item301
Call Item302
Call Item303
Call Item304
Call Item305
Call Item306
Call Item307
Call Item308
Call Item309
Call Item310
Call Item311
Call Item312
Call Item313
Call Item314
Call Item315
Call Item316
Call Item317
Call Item318
Call Item319
Call Item320
Call Item321
Call Item322
Call Item323
Call Item324
Call Item325
Call Item326
Call Item327
Call Item328
Call Item329
Call Item330
Call Item331
Call Item332
Call Item333
Call Item334
Call Item335
Call Item336
Call Item337
Call Item338
Call Item339
Call Item340
Call Item341
Call Item342
Call Item343
Call Item344
Call Item345
Call Item346
Call Item347
Call Item348
Call Item349
Call Item350
Call Item351
Call Item352
Call Item353
Call Item354
Call Item355
Call Item356
Call Item357
Call Item358
Call Item359
Call Item360
Call Item361
Call Item362
Call Item363
Call Item364
Call Item365
Call Item366
Call Item367
Call Item368
Call Item369
Call Item370
Call Item371
Call Item372
Call Item373
Call Item374
Call Item375
Call Item376
Call Item377
Call Item378
Call Item379
Call Item380
Call Item381
Call Item382
Call Item383
Call Item384
Call Item385
Call Item386
Call Item387
Call Item388
Call Item389
Call Item390
Call Item391
Call Item392
Call Item393
Call Item394
Call Item395
Call Item396
Call Item397
Call Item398
Call Item399
End Sub
Sub Batch400()
Call Item400
Call Item401
Call Item402
Call Item403
Call Item404
Call Item405
Call Item406
Call Item407
Call Item408
Call Item409
Call Item410
Call Item411
Call Item412
Call Item413
Call Item414
Call Item415
Call Item416
Call Item417
Call Item418
Call Item419
Call Item420
Call Item421
Call Item422
Call Item423
Call Item424
Call Item425
Call Item426
Call Item427
Call Item428
Call Item429
Call Item430
Call Item431
Call Item432
Call Item433
Call Item434
Call Item435
Call Item436
Call Item437
Call Item438
Call Item439
Call Item440
Call Item441
Call Item442
Call Item443
Call Item444
Call Item445
Call Item446
Call Item447
Call Item448
Call Item449
Call Item450
Call Item451
Call Item452
Call Item453
Call Item454
Call Item455
Call Item456
Call Item457
Call Item458
Call Item459
Call Item460
Call Item461
Call Item462
End Sub
