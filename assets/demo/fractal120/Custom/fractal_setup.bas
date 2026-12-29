Sub Main()
Call UADstep0
Call UADstep1
Call UADstep2
Call UADstep3
Call UADstep4
Call UADstep5
Call UADstep6
Call UADstep7
Call UADstep8
Call UADstep9
Call UADstep10
Call UADstep11
Call UADstep12
Call UADstep13
Call UADstep14
Call UADstep15
Call UADstep16
Call UADstep17
Call UADstep18
Call UADstep19
Call UADstep20
Call UADstep21
Call UADstep22
Call UADstep23
Call UADstep24
Call UADstep25
ChangeSolverType "HF Time Domain"
Solver.FrequencyRange "3.04", "4.56"
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-0.0316667", "0.0316667", "0.0000000"
    .SetP2 "False", "-0.0316667", "0.0316667", "1.6000000"
    .Create
End With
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
 .TanD "0.02"
 .TanDFreq "3.8"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
With Material
    .Reset
    .Name "UAD_PDF_Copper"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "1"
    .Mue "1"
    .Kappa "58000000"
    .Create
End With
With Brick
 .Reset
 .Name "Substrate"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Dielectric"
 .Xrange "-19.000000000", "19.000000000"
 .Yrange "-19.000000000", "19.000000000"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Xrange "-19.000000000", "19.000000000"
 .Yrange "-19.000000000", "19.000000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub UADstep1()
With Extrude
 .Reset
 .Name "Top_0"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-15", "-15"
 .LineTo "15", "-15"
 .LineTo "15", "15"
 .LineTo "-15", "15"
 .LineTo "-15", "-15"
 .Create
End With
End Sub
Sub UADstep2()
With Extrude
 .Reset
 .Name "Cut_0_0"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-8.73", "-12.0633333333"
 .LineTo "-11.27", "-12.0633333333"
 .LineTo "-11.27", "-14.6033333333"
 .LineTo "-8.73", "-14.6033333333"
 .LineTo "-8.73", "-12.0633333333"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_0"
End Sub
Sub UADstep3()
With Extrude
 .Reset
 .Name "Cut_0_1"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-12.0633333333", "-11.27"
 .LineTo "-12.0633333333", "-8.73"
 .LineTo "-14.6033333333", "-8.73"
 .LineTo "-14.6033333333", "-11.27"
 .LineTo "-12.0633333333", "-11.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_1"
End Sub
Sub UADstep4()
With Extrude
 .Reset
 .Name "Cut_0_2"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.39666666667", "-11.27"
 .LineTo "-5.39666666667", "-8.73"
 .LineTo "-7.93666666667", "-8.73"
 .LineTo "-7.93666666667", "-11.27"
 .LineTo "-5.39666666667", "-11.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_2"
End Sub
Sub UADstep5()
With Extrude
 .Reset
 .Name "Cut_0_3"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.81", "-6.19"
 .LineTo "-3.81", "-6.19"
 .LineTo "-3.81", "-13.81"
 .LineTo "3.81", "-13.81"
 .LineTo "3.81", "-6.19"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_3"
End Sub
Sub UADstep6()
With Extrude
 .Reset
 .Name "Cut_0_4"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-8.73", "-7.93666666667"
 .LineTo "-8.73", "-5.39666666667"
 .LineTo "-11.27", "-5.39666666667"
 .LineTo "-11.27", "-7.93666666667"
 .LineTo "-8.73", "-7.93666666667"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_4"
End Sub
Sub UADstep7()
With Extrude
 .Reset
 .Name "Cut_0_5"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-6.19", "-3.81"
 .LineTo "-6.19", "3.81"
 .LineTo "-13.81", "3.81"
 .LineTo "-13.81", "-3.81"
 .LineTo "-6.19", "-3.81"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_5"
End Sub
Sub UADstep8()
With Extrude
 .Reset
 .Name "Cut_0_6"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-2.06333333333", "1.27"
 .LineTo "-4.60333333333", "1.27"
 .LineTo "-4.60333333333", "-1.27"
 .LineTo "-2.06333333333", "-1.27"
 .LineTo "-2.06333333333", "1.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_6"
End Sub
Sub UADstep9()
With Extrude
 .Reset
 .Name "Cut_0_7"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-8.73", "5.39666666667"
 .LineTo "-8.73", "7.93666666667"
 .LineTo "-11.27", "7.93666666667"
 .LineTo "-11.27", "5.39666666667"
 .LineTo "-8.73", "5.39666666667"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_7"
End Sub
Sub UADstep10()
With Extrude
 .Reset
 .Name "Cut_0_8"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-12.0633333333", "8.73"
 .LineTo "-12.0633333333", "11.27"
 .LineTo "-14.6033333333", "11.27"
 .LineTo "-14.6033333333", "8.73"
 .LineTo "-12.0633333333", "8.73"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_8"
End Sub
Sub UADstep11()
With Extrude
 .Reset
 .Name "Cut_0_9"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-5.39666666667", "11.27"
 .LineTo "-7.93666666667", "11.27"
 .LineTo "-7.93666666667", "8.73"
 .LineTo "-5.39666666667", "8.73"
 .LineTo "-5.39666666667", "11.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_9"
End Sub
Sub UADstep12()
With Extrude
 .Reset
 .Name "Cut_0_10"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "3.81", "6.19"
 .LineTo "3.81", "13.81"
 .LineTo "-3.81", "13.81"
 .LineTo "-3.81", "6.19"
 .LineTo "3.81", "6.19"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_10"
End Sub
Sub UADstep13()
With Extrude
 .Reset
 .Name "Cut_0_11"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-8.73", "12.0633333333"
 .LineTo "-8.73", "14.6033333333"
 .LineTo "-11.27", "14.6033333333"
 .LineTo "-11.27", "12.0633333333"
 .LineTo "-8.73", "12.0633333333"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_11"
End Sub
Sub UADstep14()
With Extrude
 .Reset
 .Name "Cut_0_12"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "11.27", "-12.0633333333"
 .LineTo "8.73", "-12.0633333333"
 .LineTo "8.73", "-14.6033333333"
 .LineTo "11.27", "-14.6033333333"
 .LineTo "11.27", "-12.0633333333"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_12"
End Sub
Sub UADstep15()
With Extrude
 .Reset
 .Name "Cut_0_13"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "7.93666666667", "-11.27"
 .LineTo "7.93666666667", "-8.73"
 .LineTo "5.39666666667", "-8.73"
 .LineTo "5.39666666667", "-11.27"
 .LineTo "7.93666666667", "-11.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_13"
End Sub
Sub UADstep16()
With Extrude
 .Reset
 .Name "Cut_0_14"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "14.6033333333", "-11.27"
 .LineTo "14.6033333333", "-8.73"
 .LineTo "12.0633333333", "-8.73"
 .LineTo "12.0633333333", "-11.27"
 .LineTo "14.6033333333", "-11.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_14"
End Sub
Sub UADstep17()
With Extrude
 .Reset
 .Name "Cut_0_15"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "11.27", "-5.39666666667"
 .LineTo "8.73", "-5.39666666667"
 .LineTo "8.73", "-7.93666666667"
 .LineTo "11.27", "-7.93666666667"
 .LineTo "11.27", "-5.39666666667"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_15"
End Sub
Sub UADstep18()
With Extrude
 .Reset
 .Name "Cut_0_16"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.27", "-4.60333333333"
 .LineTo "1.27", "-2.06333333333"
 .LineTo "-1.27", "-2.06333333333"
 .LineTo "-1.27", "-4.60333333333"
 .LineTo "1.27", "-4.60333333333"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_16"
End Sub
Sub UADstep19()
With Extrude
 .Reset
 .Name "Cut_0_17"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "4.60333333333", "-1.27"
 .LineTo "4.60333333333", "1.27"
 .LineTo "2.06333333333", "1.27"
 .LineTo "2.06333333333", "-1.27"
 .LineTo "4.60333333333", "-1.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_17"
End Sub
Sub UADstep20()
With Extrude
 .Reset
 .Name "Cut_0_18"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "13.81", "3.81"
 .LineTo "6.19", "3.81"
 .LineTo "6.19", "-3.81"
 .LineTo "13.81", "-3.81"
 .LineTo "13.81", "3.81"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_18"
End Sub
Sub UADstep21()
With Extrude
 .Reset
 .Name "Cut_0_19"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.27", "2.06333333333"
 .LineTo "1.27", "4.60333333333"
 .LineTo "-1.27", "4.60333333333"
 .LineTo "-1.27", "2.06333333333"
 .LineTo "1.27", "2.06333333333"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_19"
End Sub
Sub UADstep22()
With Extrude
 .Reset
 .Name "Cut_0_20"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "11.27", "5.39666666667"
 .LineTo "11.27", "7.93666666667"
 .LineTo "8.73", "7.93666666667"
 .LineTo "8.73", "5.39666666667"
 .LineTo "11.27", "5.39666666667"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_20"
End Sub
Sub UADstep23()
With Extrude
 .Reset
 .Name "Cut_0_21"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "7.93666666667", "11.27"
 .LineTo "5.39666666667", "11.27"
 .LineTo "5.39666666667", "8.73"
 .LineTo "7.93666666667", "8.73"
 .LineTo "7.93666666667", "11.27"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_21"
End Sub
Sub UADstep24()
With Extrude
 .Reset
 .Name "Cut_0_22"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "14.6033333333", "8.73"
 .LineTo "14.6033333333", "11.27"
 .LineTo "12.0633333333", "11.27"
 .LineTo "12.0633333333", "8.73"
 .LineTo "14.6033333333", "8.73"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_22"
End Sub
Sub UADstep25()
With Extrude
 .Reset
 .Name "Cut_0_23"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.5965"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "11.27", "12.0633333333"
 .LineTo "11.27", "14.6033333333"
 .LineTo "8.73", "14.6033333333"
 .LineTo "8.73", "12.0633333333"
 .LineTo "11.27", "12.0633333333"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_23"
End Sub
