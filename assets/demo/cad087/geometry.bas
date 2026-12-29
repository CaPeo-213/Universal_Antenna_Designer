Sub Main()
Call UADstep0
Call UADstep1
Call UADstep2
Call UADstep3
Call UADstep4
Call UADstep5
End Sub
Sub UADstep0()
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
Sub UADstep1()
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
 .Point "0", "9"
 .LineTo "-18", "8"
 .LineTo "-18", "-12"
 .LineTo "18", "-12"
 .LineTo "18", "11"
 .LineTo "4", "10"
 .LineTo "0", "9"
 .Create
End With
End Sub
Sub UADstep2()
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
 .Point "-14", "-9"
 .LineTo "-12", "-9"
 .LineTo "-12", "4"
 .LineTo "-14", "4"
 .LineTo "-14", "-9"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_0"
End Sub
Sub UADstep3()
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
 .Point "10", "-9"
 .LineTo "12", "-9"
 .LineTo "12", "4"
 .LineTo "10", "4"
 .LineTo "10", "-9"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_1"
End Sub
Sub UADstep4()
With Extrude
 .Reset
 .Name "Cut_0_2"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "2.5", "-4"
 .LineTo "2.4946473081", "-3.83649217692"
 .LineTo "2.47861215343", "-3.67368451945"
 .LineTo "2.45196320101", "-3.51227419496"
 .LineTo "2.41481456572", "-3.35295238724"
 .LineTo "2.36732532374", "-3.19640133674"
 .LineTo "2.30969883128", "-3.04329141909"
 .LineTo "2.24218185383", "-2.89427827445"
 .LineTo "2.16506350946", "-2.75"
 .LineTo "2.07867403076", "-2.61107441745"
 .LineTo "1.98338335073", "-2.47809642748"
 .LineTo "1.8795995187", "-2.35163546225"
 .LineTo "1.76776695297", "-2.23223304703"
 .LineTo "1.64836453775", "-2.1204004813"
 .LineTo "1.52190357252", "-2.01661664927"
 .LineTo "1.38892558255", "-1.92132596924"
 .LineTo "1.25", "-1.83493649054"
 .LineTo "1.10572172555", "-1.75781814617"
 .LineTo "0.956708580913", "-1.69030116872"
 .LineTo "0.803598663258", "-1.63267467626"
 .LineTo "0.647047612756", "-1.58518543428"
 .LineTo "0.48772580504", "-1.54803679899"
 .LineTo "0.32631548055", "-1.52138784657"
 .LineTo "0.163507823075", "-1.5053526919"
 .LineTo "0", "-1.5"
 .LineTo "-0.163507823075", "-1.5053526919"
 .LineTo "-0.32631548055", "-1.52138784657"
 .LineTo "-0.48772580504", "-1.54803679899"
 .LineTo "-0.647047612756", "-1.58518543428"
 .LineTo "-0.803598663258", "-1.63267467626"
 .LineTo "-0.956708580913", "-1.69030116872"
 .LineTo "-1.10572172555", "-1.75781814617"
 .LineTo "-1.25", "-1.83493649054"
 .LineTo "-1.38892558255", "-1.92132596924"
 .LineTo "-1.52190357252", "-2.01661664927"
 .LineTo "-1.64836453775", "-2.1204004813"
 .LineTo "-1.76776695297", "-2.23223304703"
 .LineTo "-1.8795995187", "-2.35163546225"
 .LineTo "-1.98338335073", "-2.47809642748"
 .LineTo "-2.07867403076", "-2.61107441745"
 .LineTo "-2.16506350946", "-2.75"
 .LineTo "-2.24218185383", "-2.89427827445"
 .LineTo "-2.30969883128", "-3.04329141909"
 .LineTo "-2.36732532374", "-3.19640133674"
 .LineTo "-2.41481456572", "-3.35295238724"
 .LineTo "-2.45196320101", "-3.51227419496"
 .LineTo "-2.47861215343", "-3.67368451945"
 .LineTo "-2.4946473081", "-3.83649217692"
 .LineTo "-2.5", "-4"
 .LineTo "-2.4946473081", "-4.16350782308"
 .LineTo "-2.47861215343", "-4.32631548055"
 .LineTo "-2.45196320101", "-4.48772580504"
 .LineTo "-2.41481456572", "-4.64704761276"
 .LineTo "-2.36732532374", "-4.80359866326"
 .LineTo "-2.30969883128", "-4.95670858091"
 .LineTo "-2.24218185383", "-5.10572172555"
 .LineTo "-2.16506350946", "-5.25"
 .LineTo "-2.07867403076", "-5.38892558255"
 .LineTo "-1.98338335073", "-5.52190357252"
 .LineTo "-1.8795995187", "-5.64836453775"
 .LineTo "-1.76776695297", "-5.76776695297"
 .LineTo "-1.64836453775", "-5.8795995187"
 .LineTo "-1.52190357252", "-5.98338335073"
 .LineTo "-1.38892558255", "-6.07867403076"
 .LineTo "-1.25", "-6.16506350946"
 .LineTo "-1.10572172555", "-6.24218185383"
 .LineTo "-0.956708580913", "-6.30969883128"
 .LineTo "-0.803598663258", "-6.36732532374"
 .LineTo "-0.647047612756", "-6.41481456572"
 .LineTo "-0.48772580504", "-6.45196320101"
 .LineTo "-0.32631548055", "-6.47861215343"
 .LineTo "-0.163507823075", "-6.4946473081"
 .LineTo "0", "-6.5"
 .LineTo "0.163507823075", "-6.4946473081"
 .LineTo "0.32631548055", "-6.47861215343"
 .LineTo "0.48772580504", "-6.45196320101"
 .LineTo "0.647047612756", "-6.41481456572"
 .LineTo "0.803598663258", "-6.36732532374"
 .LineTo "0.956708580913", "-6.30969883128"
 .LineTo "1.10572172555", "-6.24218185383"
 .LineTo "1.25", "-6.16506350946"
 .LineTo "1.38892558255", "-6.07867403076"
 .LineTo "1.52190357252", "-5.98338335073"
 .LineTo "1.64836453775", "-5.8795995187"
 .LineTo "1.76776695297", "-5.76776695297"
 .LineTo "1.8795995187", "-5.64836453775"
 .LineTo "1.98338335073", "-5.52190357252"
 .LineTo "2.07867403076", "-5.38892558255"
 .LineTo "2.16506350946", "-5.25"
 .LineTo "2.24218185383", "-5.10572172555"
 .LineTo "2.30969883128", "-4.95670858091"
 .LineTo "2.36732532374", "-4.80359866326"
 .LineTo "2.41481456572", "-4.64704761276"
 .LineTo "2.45196320101", "-4.48772580504"
 .LineTo "2.47861215343", "-4.32631548055"
 .LineTo "2.4946473081", "-4.16350782308"
 .LineTo "2.5", "-4"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_2"
End Sub
Sub UADstep5()
With Extrude
 .Reset
 .Name "Cut_0_3"
 .Component "UAD_PDF"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5", "0"
 .LineTo "-4", "0"
 .LineTo "-4", "3"
 .LineTo "4", "3"
 .LineTo "4", "0"
 .LineTo "5", "0"
 .LineTo "5", "4"
 .LineTo "-5", "4"
 .LineTo "-5", "0"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_3"
End Sub
