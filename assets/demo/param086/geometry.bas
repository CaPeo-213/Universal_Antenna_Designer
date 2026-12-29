Sub Main()
Call UADstep0
Call UADstep1
Call UADstep2
Call UADstep3
Call UADstep4
Call UADstep5
Call UADstep6
Call UADstep7
End Sub
Sub UADstep0()
If Not DoesParameterExist("W") Then StoreDoubleParameter "W", 7.5
If Not DoesParameterExist("L") Then StoreDoubleParameter "L", 13
End Sub
Sub UADstep1()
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
 .TanD "0.025"
 .TanDFreq "3.8"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
With Brick
 .Reset
 .Name "Substrate"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Dielectric"
 .Xrange "-25.000000000", "25.000000000"
 .Yrange "-15.000000000", "15.000000000"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
End Sub
Sub UADstep2()
With Extrude
 .Reset
 .Name "Top_0"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.875", "13.75"
 .LineTo "-23.75", "13.75"
 .LineTo "-23.75", "-12.625"
 .LineTo "3.875", "-12.625"
 .LineTo "3.875", "13.75"
 .Create
End With
End Sub
Sub UADstep3()
With Extrude
 .Reset
 .Name "Cut_0_0"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-17.125+0.5*W", "2.625-0.5*L"
 .LineTo "-17.125+0.5*W", "2.625+0.5*L"
 .LineTo "-15.25", "2.625+0.5*L"
 .LineTo "-15.25", "-2.5"
 .LineTo "-19.25", "-2.5"
 .LineTo "-19.25", "2.625+0.5*L"
 .LineTo "-17.125-0.5*W", "2.625+0.5*L"
 .LineTo "-17.125-0.5*W", "2.625-0.5*L"
 .LineTo "-17.125+0.5*W", "2.625-0.5*L"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_0"
End Sub
Sub UADstep4()
With Extrude
 .Reset
 .Name "Cut_0_1"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-8.75", "-3.75"
 .LineTo "-0.375", "-3.75"
 .LineTo "-0.375", "-1.25"
 .LineTo "-6.125", "-1.25"
 .LineTo "-6.125", "10"
 .LineTo "-8.75", "10"
 .LineTo "-8.75", "-3.75"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_1"
End Sub
Sub UADstep5()
With Cylinder
 .Reset
 .Name "Top_1"
 .Component "UAD_PDF"
 .Material "PEC"
 .Axis "z"
 .OuterRadius "5.68045137765"
 .InnerRadius "0"
 .Xcenter "11.9375"
 .Ycenter "8.0625"
 .Zrange "1.6", "1.635"
 .Segments "0"
 .Create
End With
End Sub
Sub UADstep6()
With Extrude
 .Reset
 .Name "Top_2"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.25", "-6.375"
 .LineTo "18.2303882829", "-5.82167628538"
 .LineTo "18.1623682344", "-5.27219923799"
 .LineTo "18.0464631017", "-4.7307957352"
 .LineTo "17.8835644905", "-4.20163054826"
 .LineTo "17.6749255058", "-3.68877430461"
 .LineTo "17.4221511124", "-3.19617217441"
 .LineTo "17.1271857891", "-2.72761352212"
 .LineTo "16.79229857", "-2.28670275664"
 .LineTo "16.4200655905", "-1.87683160423"
 .LineTo "16.0133502698", "-1.50115301751"
 .LineTo "15.5752812842", "-1.16255692123"
 .LineTo "15.1092284993", "-0.863647981378"
 .LineTo "14.6187770476", "-0.606725568659"
 .LineTo "14.1076997494", "-0.393766070509"
 .LineTo "13.5799280902", "-0.226407687625"
 .LineTo "13.0395219776", "-0.105937832037"
 .LineTo "12.4906385105", "-0.0332832236273"
 .LineTo "11.9375", "-0.00900276130119"
 .LineTo "11.3843614895", "-0.0332832236273"
 .LineTo "10.8354780224", "-0.105937832037"
 .LineTo "10.2950719098", "-0.226407687625"
 .LineTo "9.76730025061", "-0.393766070509"
 .LineTo "9.25622295239", "-0.606725568659"
 .LineTo "8.76577150071", "-0.863647981378"
 .LineTo "8.29971871584", "-1.16255692123"
 .LineTo "7.86164973019", "-1.50115301751"
 .LineTo "7.45493440948", "-1.87683160423"
 .LineTo "7.08270142998", "-2.28670275664"
 .LineTo "6.74781421092", "-2.72761352212"
 .LineTo "6.45284888758", "-3.19617217441"
 .LineTo "6.20007449423", "-3.68877430461"
 .LineTo "5.99143550947", "-4.20163054826"
 .LineTo "5.82853689825", "-4.7307957352"
 .LineTo "5.71263176561", "-5.27219923799"
 .LineTo "5.64461171708", "-5.82167628538"
 .LineTo "5.625", "-6.375"
 .LineTo "18.25", "-6.375"
 .Create
End With
End Sub
Sub UADstep7()
With Extrude
 .Reset
 .Name "Top_3"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "22.25", "-13.25"
 .LineTo "22.25", "-7.375"
 .LineTo "7.5", "-13.125"
 .LineTo "7.5", "-13.25"
 .LineTo "22.25", "-13.25"
 .Create
End With
End Sub
