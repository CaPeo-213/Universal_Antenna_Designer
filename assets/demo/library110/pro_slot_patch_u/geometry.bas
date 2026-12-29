Sub Main()
Call UADstep0
Call UADstep1
Call UADstep2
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
 .Xrange "-18.515858093", "18.515858093"
 .Yrange "-15.674644759", "15.674644759"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Xrange "-18.515858093", "18.515858093"
 .Yrange "-15.674644759", "15.674644759"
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
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_0"
End Sub
