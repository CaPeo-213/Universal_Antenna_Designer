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
 .Origin "-30", "-30", "-0.035"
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
 .Origin "-30", "-30", "0"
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
 .Origin "-30", "-30", "1.6"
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
 .Origin "30", "-30", "-0.035"
 .Uvector "6.12323399574e-17", "1", "0"
 .Vvector "-1", "6.12323399574e-17", "0"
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
 .Origin "30", "-30", "0"
 .Uvector "6.12323399574e-17", "1", "0"
 .Vvector "-1", "6.12323399574e-17", "0"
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
 .Origin "30", "-30", "1.6"
 .Uvector "6.12323399574e-17", "1", "0"
 .Vvector "-1", "6.12323399574e-17", "0"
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
 .Origin "-30", "30", "-0.035"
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
 .Origin "-30", "30", "0"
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
 .Origin "-30", "30", "1.6"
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
 .Origin "30", "30", "-0.035"
 .Uvector "6.12323399574e-17", "1", "0"
 .Vvector "-1", "6.12323399574e-17", "0"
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
 .Origin "30", "30", "0"
 .Uvector "6.12323399574e-17", "1", "0"
 .Vvector "-1", "6.12323399574e-17", "0"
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
 .Origin "30", "30", "1.6"
 .Uvector "6.12323399574e-17", "1", "0"
 .Vvector "-1", "6.12323399574e-17", "0"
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
ChangeSolverType "HF Time Domain"
End Sub
Sub Item14()
Solver.FrequencyRange "3.6", "4"
End Sub
Sub Item15()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item16()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-48.8746448", "-30.0000000", "0.0000000"
    .SetP2 "False", "-48.8746448", "-30.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item17()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "30.0000000", "-48.8746448", "0.0000000"
    .SetP2 "False", "30.0000000", "-48.8746448", "1.6000000"
    .Create
End With
End Sub
Sub Item18()
With DiscretePort
    .Reset
    .PortNumber "3"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-48.8746448", "30.0000000", "0.0000000"
    .SetP2 "False", "-48.8746448", "30.0000000", "1.6000000"
    .Create
End With
End Sub
Sub Item19()
With DiscretePort
    .Reset
    .PortNumber "4"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "30.0000000", "11.1253552", "0.0000000"
    .SetP2 "False", "30.0000000", "11.1253552", "1.6000000"
    .Create
End With
End Sub
Sub Item20()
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
End Sub
