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
 .TanDFreq "3.8"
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
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-138.062316184", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "E1_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-138.062316184", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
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
 .Origin "-138.062316184", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "E2_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-98.6159401316", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item5()
With Extrude
 .Reset
 .Name "E2_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-98.6159401316", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item6()
With Extrude
 .Reset
 .Name "E2_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-98.6159401316", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item7()
With Extrude
 .Reset
 .Name "E3_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-59.1695640789", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item8()
With Extrude
 .Reset
 .Name "E3_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-59.1695640789", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item9()
With Extrude
 .Reset
 .Name "E3_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-59.1695640789", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item10()
With Extrude
 .Reset
 .Name "E4_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-19.7231880263", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item11()
With Extrude
 .Reset
 .Name "E4_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-19.7231880263", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item12()
With Extrude
 .Reset
 .Name "E4_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-19.7231880263", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item13()
With Extrude
 .Reset
 .Name "E5_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "19.7231880263", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item14()
With Extrude
 .Reset
 .Name "E5_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "19.7231880263", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item15()
With Extrude
 .Reset
 .Name "E5_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "19.7231880263", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item16()
With Extrude
 .Reset
 .Name "E6_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "59.1695640789", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item17()
With Extrude
 .Reset
 .Name "E6_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "59.1695640789", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item18()
With Extrude
 .Reset
 .Name "E6_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "59.1695640789", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item19()
With Extrude
 .Reset
 .Name "E7_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "98.6159401316", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item20()
With Extrude
 .Reset
 .Name "E7_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "98.6159401316", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item21()
With Extrude
 .Reset
 .Name "E7_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "98.6159401316", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item22()
With Extrude
 .Reset
 .Name "E8_B0"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "138.062316184", "0", "-0.035"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item23()
With Extrude
 .Reset
 .Name "E8_B1"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "138.062316184", "0", "0"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "21.715858093"
 .LineTo "-18.8746447588", "-21.715858093"
 .LineTo "18.8746447588", "-21.715858093"
 .Create
End With
End Sub
Sub Item24()
With Extrude
 .Reset
 .Name "E8_B2"
 .Component "UAD_Array"
 .Material "PEC"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "138.062316184", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "-18.8746447588", "-1.55592155815"
 .LineTo "-9.27464475877", "-1.55592155815"
 .LineTo "-9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "-12.115858093"
 .LineTo "9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "12.115858093"
 .LineTo "-9.27464475877", "1.55592155815"
 .LineTo "-18.8746447588", "1.55592155815"
 .LineTo "-18.8746447588", "-1.55592155815"
 .Create
End With
End Sub
Sub Item25()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item26()
Solver.FrequencyRange "3.04", "4.56"
End Sub
Sub Item27()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item28()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-156.9369609", "0.0000000", "0.0000000"
    .SetP2 "False", "-156.9369609", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item29()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-117.4905849", "0.0000000", "0.0000000"
    .SetP2 "False", "-117.4905849", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item30()
With DiscretePort
    .Reset
    .PortNumber "3"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-78.0442088", "0.0000000", "0.0000000"
    .SetP2 "False", "-78.0442088", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item31()
With DiscretePort
    .Reset
    .PortNumber "4"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-38.5978328", "0.0000000", "0.0000000"
    .SetP2 "False", "-38.5978328", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item32()
With DiscretePort
    .Reset
    .PortNumber "5"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "0.8485433", "0.0000000", "0.0000000"
    .SetP2 "False", "0.8485433", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item33()
With DiscretePort
    .Reset
    .PortNumber "6"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "40.2949193", "0.0000000", "0.0000000"
    .SetP2 "False", "40.2949193", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item34()
With DiscretePort
    .Reset
    .PortNumber "7"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "79.7412954", "0.0000000", "0.0000000"
    .SetP2 "False", "79.7412954", "0.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item35()
With DiscretePort
    .Reset
    .PortNumber "8"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "119.1876714", "0.0000000", "0.0000000"
    .SetP2 "False", "119.1876714", "0.0000000", "1.6000000"
    .Create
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
End Sub
