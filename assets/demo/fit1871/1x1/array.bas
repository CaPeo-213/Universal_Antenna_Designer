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
 .Origin "0", "0", "23.455"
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
 .Origin "0", "0", "23.455"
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
 .Origin "0", "0", "23.455"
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
 .Origin "0", "0", "23.455"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.4965"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.4965"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.4965"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.4965"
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
 .Origin "0", "0", "19.75"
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
 .Origin "0", "0", "18.35"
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
 .Origin "0", "0", "17.65"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "18.35"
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
 .Origin "0", "0", "17.65"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "22"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "22"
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
 .Origin "0", "0", "21.1"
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
 .Origin "0", "0", "10"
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
 .Origin "0", "0", "10"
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
 .Origin "0", "0", "9.1"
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
 .Origin "0", "0", "0.7"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "19.75"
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
 .Origin "0", "0", "19.75"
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
 .Origin "0", "0", "21.1"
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
 .Origin "0", "0", "21.1"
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
 .Origin "0", "0", "21.9"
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
 .Origin "0", "0", "21.9"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "22"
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
 .Origin "0", "0", "0"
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
 .Origin "0", "0", "22"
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
 .Origin "0", "0", "17.65"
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
 .Origin "0", "0", "7.9"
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
 .Origin "0", "0", "6.5"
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
 .Origin "0", "0", "7.9"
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
 .Origin "0", "0", "6.5"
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
 .Origin "0", "0", "0.7"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.5"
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
 .Origin "0", "0", "23.5"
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
Sub Item52()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item53()
Solver.FrequencyRange "3.2", "5.2"
End Sub
Sub Item54()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item55()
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
Sub Item56()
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
Sub Item57()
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
Sub Item58()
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
Sub Item59()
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
Sub Item60()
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
End Sub
