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
 .TanDFreq "0.9205"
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
 .Xrange "-55.243311246", "55.243311246"
 .Yrange "-28.914584184", "28.914584184"
 .Zrange "0.000000000", "1.600000000"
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
 .Point "-1.8414437082", "-1.95819907523"
 .LineTo "-1.8414437082", "1.95819907523"
 .LineTo "-48.8570277474", "21.6553780084"
 .LineTo "-48.8570277474", "-21.6553780084"
 .LineTo "-1.8414437082", "-1.95819907523"
 .Create
End With
End Sub
Sub UADstep2()
With Extrude
 .Reset
 .Name "Top_1"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Mode "Pointlist"
 .Height "0.035"
 .Twist "0"
 .Taper "0"
 .Origin "0", "0", "1.6"
 .Uvector "1", "0", "0"
 .Vvector "0", "1", "0"
 .Point "1.8414437082", "-1.95819907523"
 .LineTo "48.8570277474", "-21.6553780084"
 .LineTo "48.8570277474", "21.6553780084"
 .LineTo "1.8414437082", "1.95819907523"
 .LineTo "1.8414437082", "-1.95819907523"
 .Create
End With
End Sub
