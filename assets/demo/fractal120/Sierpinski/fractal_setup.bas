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
    .SetP1 "False", "-0.0316667", "-0.1415865", "0.0000000"
    .SetP2 "False", "-0.0316667", "-0.1415865", "1.6000000"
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
 .Yrange "-16.990381057", "16.990381057"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Xrange "-19.000000000", "19.000000000"
 .Yrange "-16.990381057", "16.990381057"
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
 .Point "0", "12.9903810568"
 .LineTo "-15", "-12.9903810568"
 .LineTo "15", "-12.9903810568"
 .LineTo "0", "12.9903810568"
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
 .Point "-9.6", "-9.87268960314"
 .LineTo "-12.9", "-9.87268960314"
 .LineTo "-11.25", "-12.7305734356"
 .LineTo "-9.6", "-9.87268960314"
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
 .Point "-3.75", "-12.7305734356"
 .LineTo "-2.1", "-9.87268960314"
 .LineTo "-5.4", "-9.87268960314"
 .LineTo "-3.75", "-12.7305734356"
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
 .Point "-7.5", "-12.4707658145"
 .LineTo "-4.2", "-6.75499814952"
 .LineTo "-10.8", "-6.75499814952"
 .LineTo "-7.5", "-12.4707658145"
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
 .Point "6.6", "-0.519615242271"
 .LineTo "-6.6", "-0.519615242271"
 .LineTo "0", "-11.9511505722"
 .LineTo "6.6", "-0.519615242271"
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
 .Point "-7.5", "-6.23538290725"
 .LineTo "-5.85", "-3.37749907476"
 .LineTo "-9.15", "-3.37749907476"
 .LineTo "-7.5", "-6.23538290725"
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
 .Point "-3.75", "0.259807621135"
 .LineTo "-2.1", "3.11769145362"
 .LineTo "-5.4", "3.11769145362"
 .LineTo "-3.75", "0.259807621135"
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
 .Point "3.3", "6.23538290725"
 .LineTo "-3.3", "6.23538290725"
 .LineTo "0", "0.519615242271"
 .LineTo "3.3", "6.23538290725"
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
 .Point "3.75", "-12.7305734356"
 .LineTo "5.4", "-9.87268960314"
 .LineTo "2.1", "-9.87268960314"
 .LineTo "3.75", "-12.7305734356"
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
 .Point "11.25", "-12.7305734356"
 .LineTo "12.9", "-9.87268960314"
 .LineTo "9.6", "-9.87268960314"
 .LineTo "11.25", "-12.7305734356"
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
 .Point "7.5", "-12.4707658145"
 .LineTo "10.8", "-6.75499814952"
 .LineTo "4.2", "-6.75499814952"
 .LineTo "7.5", "-12.4707658145"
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
 .Point "7.5", "-6.23538290725"
 .LineTo "9.15", "-3.37749907476"
 .LineTo "5.85", "-3.37749907476"
 .LineTo "7.5", "-6.23538290725"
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
 .Point "3.75", "0.259807621135"
 .LineTo "5.4", "3.11769145362"
 .LineTo "2.1", "3.11769145362"
 .LineTo "3.75", "0.259807621135"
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
 .Point "0", "6.75499814952"
 .LineTo "1.65", "9.61288198201"
 .LineTo "-1.65", "9.61288198201"
 .LineTo "0", "6.75499814952"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_12"
End Sub
