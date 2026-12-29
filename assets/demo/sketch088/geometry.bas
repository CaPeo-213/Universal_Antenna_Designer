Sub Main()
Call UADstep0
Call UADstep1
Call UADstep2
Call UADstep3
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
 .Xrange "-40.000000000", "40.000000000"
 .Yrange "-25.000000000", "25.000000000"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Xrange "-40.000000000", "40.000000000"
 .Yrange "-25.000000000", "25.000000000"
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
 .Point "-27", "-12"
 .LineTo "-3", "-12"
 .LineTo "-3", "12"
 .LineTo "-27", "12"
 .LineTo "-27", "-12"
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
 .Point "-11.008564307", "0.261612516921"
 .LineTo "-11.0342205545", "0.52210476888"
 .LineTo "-11.0768588784", "0.780361288065"
 .LineTo "-11.1362966948", "1.03527618041"
 .LineTo "-11.212279482", "1.28575786121"
 .LineTo "-11.30448187", "1.53073372946"
 .LineTo "-11.4125090339", "1.76915476088"
 .LineTo "-11.5358983849", "2"
 .LineTo "-11.6741215508", "2.22228093208"
 .LineTo "-11.8265866388", "2.43504571603"
 .LineTo "-11.9926407701", "2.6373832604"
 .LineTo "-12.1715728753", "2.82842712475"
 .LineTo "-12.3626167396", "3.00735922992"
 .LineTo "-12.564954284", "3.17341336116"
 .LineTo "-12.7777190679", "3.32587844921"
 .LineTo "-13", "3.46410161514"
 .LineTo "-13.2308452391", "3.58749096613"
 .LineTo "-13.4692662705", "3.69551813005"
 .LineTo "-13.7142421388", "3.78772051798"
 .LineTo "-13.9647238196", "3.86370330516"
 .LineTo "-14.2196387119", "3.92314112161"
 .LineTo "-14.4778952311", "3.9657794455"
 .LineTo "-14.7383874831", "3.99143569295"
 .LineTo "-15", "4"
 .LineTo "-15.2616125169", "3.99143569295"
 .LineTo "-15.5221047689", "3.9657794455"
 .LineTo "-15.7803612881", "3.92314112161"
 .LineTo "-16.0352761804", "3.86370330516"
 .LineTo "-16.2857578612", "3.78772051798"
 .LineTo "-16.5307337295", "3.69551813005"
 .LineTo "-16.7691547609", "3.58749096613"
 .LineTo "-17", "3.46410161514"
 .LineTo "-17.2222809321", "3.32587844921"
 .LineTo "-17.435045716", "3.17341336116"
 .LineTo "-17.6373832604", "3.00735922992"
 .LineTo "-17.8284271247", "2.82842712475"
 .LineTo "-18.0073592299", "2.6373832604"
 .LineTo "-18.1734133612", "2.43504571603"
 .LineTo "-18.3258784492", "2.22228093208"
 .LineTo "-18.4641016151", "2"
 .LineTo "-18.5874909661", "1.76915476088"
 .LineTo "-18.69551813", "1.53073372946"
 .LineTo "-18.787720518", "1.28575786121"
 .LineTo "-18.8637033052", "1.03527618041"
 .LineTo "-18.9231411216", "0.780361288065"
 .LineTo "-18.9657794455", "0.52210476888"
 .LineTo "-18.991435693", "0.261612516921"
 .LineTo "-19", "-4.89858719659e-16"
 .LineTo "-18.991435693", "-0.261612516921"
 .LineTo "-18.9657794455", "-0.52210476888"
 .LineTo "-18.9231411216", "-0.780361288065"
 .LineTo "-18.8637033052", "-1.03527618041"
 .LineTo "-18.787720518", "-1.28575786121"
 .LineTo "-18.69551813", "-1.53073372946"
 .LineTo "-18.5874909661", "-1.76915476088"
 .LineTo "-18.4641016151", "-2"
 .LineTo "-18.3258784492", "-2.22228093208"
 .LineTo "-18.1734133612", "-2.43504571603"
 .LineTo "-18.0073592299", "-2.6373832604"
 .LineTo "-17.8284271247", "-2.82842712475"
 .LineTo "-17.6373832604", "-3.00735922992"
 .LineTo "-17.435045716", "-3.17341336116"
 .LineTo "-17.2222809321", "-3.32587844921"
 .LineTo "-17", "-3.46410161514"
 .LineTo "-16.7691547609", "-3.58749096613"
 .LineTo "-16.5307337295", "-3.69551813005"
 .LineTo "-16.2857578612", "-3.78772051798"
 .LineTo "-16.0352761804", "-3.86370330516"
 .LineTo "-15.7803612881", "-3.92314112161"
 .LineTo "-15.5221047689", "-3.9657794455"
 .LineTo "-15.2616125169", "-3.99143569295"
 .LineTo "-15", "-4"
 .LineTo "-14.7383874831", "-3.99143569295"
 .LineTo "-14.4778952311", "-3.9657794455"
 .LineTo "-14.2196387119", "-3.92314112161"
 .LineTo "-13.9647238196", "-3.86370330516"
 .LineTo "-13.7142421388", "-3.78772051798"
 .LineTo "-13.4692662705", "-3.69551813005"
 .LineTo "-13.2308452391", "-3.58749096613"
 .LineTo "-13", "-3.46410161514"
 .LineTo "-12.7777190679", "-3.32587844921"
 .LineTo "-12.564954284", "-3.17341336116"
 .LineTo "-12.3626167396", "-3.00735922992"
 .LineTo "-12.1715728753", "-2.82842712475"
 .LineTo "-11.9926407701", "-2.6373832604"
 .LineTo "-11.8265866388", "-2.43504571603"
 .LineTo "-11.6741215508", "-2.22228093208"
 .LineTo "-11.5358983849", "-2"
 .LineTo "-11.4125090339", "-1.76915476088"
 .LineTo "-11.30448187", "-1.53073372946"
 .LineTo "-11.212279482", "-1.28575786121"
 .LineTo "-11.1362966948", "-1.03527618041"
 .LineTo "-11.0768588784", "-0.780361288065"
 .LineTo "-11.0342205545", "-0.52210476888"
 .LineTo "-11.008564307", "-0.261612516921"
 .LineTo "-11", "0"
 .LineTo "-11.008564307", "0.261612516921"
 .Create
End With
Solid.Subtract "UAD_PDF:Top_0", "UAD_PDF:Cut_0_0"
End Sub
Sub UADstep3()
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
 .Point "26", "-4"
 .LineTo "26", "4"
 .LineTo "5", "4"
 .LineTo "5", "-4"
 .LineTo "26", "-4"
 .Create
End With
End Sub
