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
With Material
    .Reset
    .Name "UAD_Array_Copper"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "1"
    .Mue "1"
    .Kappa "58000000"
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
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-105.110260188", "-23.6678256316", "-46.5197393165"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item2()
With Extrude
 .Reset
 .Name "E1_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-105.084353998", "-23.6678256316", "-46.543273745"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item3()
With Extrude
 .Reset
 .Name "E1_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-106.294543153", "-23.6678256316", "-45.443879726"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item4()
With Extrude
 .Reset
 .Name "E1_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-106.291952534", "-23.6678256316", "-45.4462331688"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E1_B2", "UAD_Array:E1_B2_C0"
End Sub
Sub Item5()
With Extrude
 .Reset
 .Name "E2_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-68.0817603061", "-23.6678256316", "-17.3841274767"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item6()
With Extrude
 .Reset
 .Name "E2_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-68.0649804122", "-23.6678256316", "-17.4148428663"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item7()
With Extrude
 .Reset
 .Name "E2_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-68.8488411678", "-23.6678256316", "-15.9799953776"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item8()
With Extrude
 .Reset
 .Name "E2_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-68.8471631784", "-23.6678256316", "-15.9830669166"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E2_B2", "UAD_Array:E2_B2_C0"
End Sub
Sub Item9()
With Extrude
 .Reset
 .Name "E3_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-23.5584044492", "-23.6678256316", "-1.96775747512"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item10()
With Extrude
 .Reset
 .Name "E3_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.5525980846", "-23.6678256316", "-2.00227248822"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item11()
With Extrude
 .Reset
 .Name "E3_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.8238382616", "-23.6678256316", "-0.389928304614"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item12()
With Extrude
 .Reset
 .Name "E3_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-23.8232576251", "-23.6678256316", "-0.393379805925"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E3_B2", "UAD_Array:E3_B2_C0"
End Sub
Sub Item13()
With Extrude
 .Reset
 .Name "E4_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "23.5584044492", "-23.6678256316", "-1.96775747512"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item14()
With Extrude
 .Reset
 .Name "E4_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.5525980846", "-23.6678256316", "-2.00227248822"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item15()
With Extrude
 .Reset
 .Name "E4_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.8238382616", "-23.6678256316", "-0.389928304614"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item16()
With Extrude
 .Reset
 .Name "E4_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "23.8232576251", "-23.6678256316", "-0.393379805925"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E4_B2", "UAD_Array:E4_B2_C0"
End Sub
Sub Item17()
With Extrude
 .Reset
 .Name "E5_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "68.0817603061", "-23.6678256316", "-17.3841274767"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item18()
With Extrude
 .Reset
 .Name "E5_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "68.0649804122", "-23.6678256316", "-17.4148428663"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item19()
With Extrude
 .Reset
 .Name "E5_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "68.8488411678", "-23.6678256316", "-15.9799953776"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item20()
With Extrude
 .Reset
 .Name "E5_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "68.8471631784", "-23.6678256316", "-15.9830669166"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E5_B2", "UAD_Array:E5_B2_C0"
End Sub
Sub Item21()
With Extrude
 .Reset
 .Name "E6_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "105.110260188", "-23.6678256316", "-46.5197393165"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item22()
With Extrude
 .Reset
 .Name "E6_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "105.084353998", "-23.6678256316", "-46.543273745"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item23()
With Extrude
 .Reset
 .Name "E6_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "106.294543153", "-23.6678256316", "-45.443879726"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item24()
With Extrude
 .Reset
 .Name "E6_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "106.291952534", "-23.6678256316", "-45.4462331688"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E6_B2", "UAD_Array:E6_B2_C0"
End Sub
Sub Item25()
With Extrude
 .Reset
 .Name "E7_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-105.110260188", "23.6678256316", "-46.5197393165"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item26()
With Extrude
 .Reset
 .Name "E7_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-105.084353998", "23.6678256316", "-46.543273745"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item27()
With Extrude
 .Reset
 .Name "E7_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-106.294543153", "23.6678256316", "-45.443879726"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item28()
With Extrude
 .Reset
 .Name "E7_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-106.291952534", "23.6678256316", "-45.4462331688"
 .Uvector "0.672412244083", "0", "0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E7_B2", "UAD_Array:E7_B2_C0"
End Sub
Sub Item29()
With Extrude
 .Reset
 .Name "E8_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-68.0817603061", "23.6678256316", "-17.3841274767"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item30()
With Extrude
 .Reset
 .Name "E8_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-68.0649804122", "23.6678256316", "-17.4148428663"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item31()
With Extrude
 .Reset
 .Name "E8_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-68.8488411678", "23.6678256316", "-15.9799953776"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item32()
With Extrude
 .Reset
 .Name "E8_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-68.8471631784", "23.6678256316", "-15.9830669166"
 .Uvector "0.87758256189", "0", "0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E8_B2", "UAD_Array:E8_B2_C0"
End Sub
Sub Item33()
With Extrude
 .Reset
 .Name "E9_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "-23.5584044492", "23.6678256316", "-1.96775747512"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item34()
With Extrude
 .Reset
 .Name "E9_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.5525980846", "23.6678256316", "-2.00227248822"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item35()
With Extrude
 .Reset
 .Name "E9_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "-23.8238382616", "23.6678256316", "-0.389928304614"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item36()
With Extrude
 .Reset
 .Name "E9_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "-23.8232576251", "23.6678256316", "-0.393379805925"
 .Uvector "0.986143231563", "0", "0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E9_B2", "UAD_Array:E9_B2_C0"
End Sub
Sub Item37()
With Extrude
 .Reset
 .Name "E10_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "23.5584044492", "23.6678256316", "-1.96775747512"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item38()
With Extrude
 .Reset
 .Name "E10_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.5525980846", "23.6678256316", "-2.00227248822"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item39()
With Extrude
 .Reset
 .Name "E10_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "23.8238382616", "23.6678256316", "-0.389928304614"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item40()
With Extrude
 .Reset
 .Name "E10_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "23.8232576251", "23.6678256316", "-0.393379805925"
 .Uvector "0.986143231563", "0", "-0.165896132693"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E10_B2", "UAD_Array:E10_B2_C0"
End Sub
Sub Item41()
With Extrude
 .Reset
 .Name "E11_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "68.0817603061", "23.6678256316", "-17.3841274767"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item42()
With Extrude
 .Reset
 .Name "E11_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "68.0649804122", "23.6678256316", "-17.4148428663"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item43()
With Extrude
 .Reset
 .Name "E11_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "68.8488411678", "23.6678256316", "-15.9799953776"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item44()
With Extrude
 .Reset
 .Name "E11_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "68.8471631784", "23.6678256316", "-15.9830669166"
 .Uvector "0.87758256189", "0", "-0.479425538604"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E11_B2", "UAD_Array:E11_B2_C0"
End Sub
Sub Item45()
With Extrude
 .Reset
 .Name "E12_B0"
 .Component "UAD_Array"
 .Material "UAD_PDF_Dielectric"
 .Mode "Pointlist"
 .Height "1.6"
 .Twist "0"
 .Taper "0"
 .Origin "105.110260188", "23.6678256316", "-46.5197393165"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item46()
With Extrude
 .Reset
 .Name "E12_B1"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "105.084353998", "23.6678256316", "-46.543273745"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "15.6746447588"
 .LineTo "-18.515858093", "-15.6746447588"
 .LineTo "18.515858093", "-15.6746447588"
 .Create
End With
End Sub
Sub Item47()
With Extrude
 .Reset
 .Name "E12_B2"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "106.294543153", "23.6678256316", "-45.443879726"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "-9.27464475877"
 .LineTo "-1.55592155815", "-9.27464475877"
 .LineTo "-1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-15.6746447588"
 .LineTo "1.55592155815", "-9.27464475877"
 .LineTo "12.115858093", "-9.27464475877"
 .LineTo "12.115858093", "9.27464475877"
 .LineTo "-12.115858093", "9.27464475877"
 .Create
End With
End Sub
Sub Item48()
With Extrude
 .Reset
 .Name "E12_B2_C0"
 .Component "UAD_Array"
 .Material "UAD_Array_Copper"
 .Mode "Pointlist"
 .Height "0.042"
 .Twist "0"
 .Taper "0"
 .Origin "106.291952534", "23.6678256316", "-45.4462331688"
 .Uvector "0.672412244083", "0", "-0.740176853196"
 .Vvector "0", "1", "0"
 .Point "-6.48198407974", "4.63732237938"
 .LineTo "-6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "-5.14742784112"
 .LineTo "6.48198407974", "4.63732237938"
 .LineTo "5.14923968951", "4.63732237938"
 .LineTo "5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "-4.12721691765"
 .LineTo "-5.14923968951", "4.63732237938"
 .LineTo "-6.48198407974", "4.63732237938"
 .Create
End With
Solid.Subtract "UAD_Array:E12_B2", "UAD_Array:E12_B2_C0"
End Sub
Sub Item49()
ChangeSolverType "HF Time Domain"
End Sub
Sub Item50()
Solver.FrequencyRange "3.04", "4.56"
End Sub
Sub Item51()
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With
End Sub
Sub Item52()
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-105.0583840", "-38.7546712", "-46.4626351"
    .SetP2 "False", "-106.2426669", "-38.7546712", "-45.3867755"
    .Create
End With
End Sub
Sub Item53()
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-68.0140553", "-38.7546712", "-17.3471401"
    .SetP2 "False", "-68.7811362", "-38.7546712", "-15.9430080"
    .Create
End With
End Sub
Sub Item54()
With DiscretePort
    .Reset
    .PortNumber "3"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-23.4823241", "-38.7546712", "-1.9549587"
    .SetP2 "False", "-23.7477579", "-38.7546712", "-0.3771295"
    .Create
End With
End Sub
Sub Item55()
With DiscretePort
    .Reset
    .PortNumber "4"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "23.6344848", "-38.7546712", "-1.9805563"
    .SetP2 "False", "23.8999186", "-38.7546712", "-0.4027271"
    .Create
End With
End Sub
Sub Item56()
With DiscretePort
    .Reset
    .PortNumber "5"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "68.1494653", "-38.7546712", "-17.4211149"
    .SetP2 "False", "68.9165461", "-38.7546712", "-16.0169828"
    .Create
End With
End Sub
Sub Item57()
With DiscretePort
    .Reset
    .PortNumber "6"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "105.1621364", "-38.7546712", "-46.5768435"
    .SetP2 "False", "106.3464194", "-38.7546712", "-45.5009839"
    .Create
End With
End Sub
Sub Item58()
With DiscretePort
    .Reset
    .PortNumber "7"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-105.0583840", "8.5809801", "-46.4626351"
    .SetP2 "False", "-106.2426669", "8.5809801", "-45.3867755"
    .Create
End With
End Sub
Sub Item59()
With DiscretePort
    .Reset
    .PortNumber "8"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-68.0140553", "8.5809801", "-17.3471401"
    .SetP2 "False", "-68.7811362", "8.5809801", "-15.9430080"
    .Create
End With
End Sub
Sub Item60()
With DiscretePort
    .Reset
    .PortNumber "9"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "-23.4823241", "8.5809801", "-1.9549587"
    .SetP2 "False", "-23.7477579", "8.5809801", "-0.3771295"
    .Create
End With
End Sub
Sub Item61()
With DiscretePort
    .Reset
    .PortNumber "10"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "23.6344848", "8.5809801", "-1.9805563"
    .SetP2 "False", "23.8999186", "8.5809801", "-0.4027271"
    .Create
End With
End Sub
Sub Item62()
With DiscretePort
    .Reset
    .PortNumber "11"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "68.1494653", "8.5809801", "-17.4211149"
    .SetP2 "False", "68.9165461", "8.5809801", "-16.0169828"
    .Create
End With
End Sub
Sub Item63()
With DiscretePort
    .Reset
    .PortNumber "12"
    .Type "SParameter"
    .Impedance "50"
    .Voltage "1"
    .Current "1"
    .SetP1 "False", "105.1621364", "8.5809801", "-46.5768435"
    .SetP2 "False", "106.3464194", "8.5809801", "-45.5009839"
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
End Sub
