Sub Main()
Call UADstep0
Call UADstep1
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
    .SetP1 "False", "-11.2489333", "0.0318667", "0.0000000"
    .SetP2 "False", "-11.2489333", "0.0318667", "1.6000000"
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
 .Xrange "-19.120000000", "19.120000000"
 .Yrange "-19.120000000", "19.120000000"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Copper"
 .Xrange "-19.120000000", "19.120000000"
 .Yrange "-19.120000000", "19.120000000"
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
 .Point "-7.62", "-14.88"
 .LineTo "-15.12", "-14.88"
 .LineTo "-15.12", "-15.12"
 .LineTo "-15", "-15.12"
 .LineTo "-7.38", "-15.12"
 .LineTo "-7.38", "-11.13"
 .LineTo "-14.88", "-11.13"
 .LineTo "-14.88", "-7.62"
 .LineTo "3.63", "-7.62"
 .LineTo "3.63", "-11.13"
 .LineTo "-3.87", "-11.13"
 .LineTo "-3.87", "-15.12"
 .LineTo "15.12", "-15.12"
 .LineTo "15.12", "-11.13"
 .LineTo "7.62", "-11.13"
 .LineTo "7.62", "-7.62"
 .LineTo "15.12", "-7.62"
 .LineTo "15.12", "-3.63"
 .LineTo "7.62", "-3.63"
 .LineTo "7.62", "-0.12"
 .LineTo "15.12", "-0.12"
 .LineTo "15.12", "3.87"
 .LineTo "-3.87", "3.87"
 .LineTo "-3.87", "-0.12"
 .LineTo "3.63", "-0.12"
 .LineTo "3.63", "-3.63"
 .LineTo "-14.88", "-3.63"
 .LineTo "-14.88", "-0.12"
 .LineTo "-7.38", "-0.12"
 .LineTo "-7.38", "3.87"
 .LineTo "-14.88", "3.87"
 .LineTo "-14.88", "7.38"
 .LineTo "-7.38", "7.38"
 .LineTo "-7.38", "11.37"
 .LineTo "-14.88", "11.37"
 .LineTo "-14.88", "14.88"
 .LineTo "3.63", "14.88"
 .LineTo "3.63", "11.37"
 .LineTo "-3.87", "11.37"
 .LineTo "-3.87", "7.38"
 .LineTo "15.12", "7.38"
 .LineTo "15.12", "11.37"
 .LineTo "7.62", "11.37"
 .LineTo "7.62", "14.88"
 .LineTo "15.12", "14.88"
 .LineTo "15.12", "15.12"
 .LineTo "15", "15.12"
 .LineTo "7.38", "15.12"
 .LineTo "7.38", "11.13"
 .LineTo "14.88", "11.13"
 .LineTo "14.88", "7.62"
 .LineTo "-3.63", "7.62"
 .LineTo "-3.63", "11.13"
 .LineTo "3.87", "11.13"
 .LineTo "3.87", "15.12"
 .LineTo "-15.12", "15.12"
 .LineTo "-15.12", "11.13"
 .LineTo "-7.62", "11.13"
 .LineTo "-7.62", "7.62"
 .LineTo "-15.12", "7.62"
 .LineTo "-15.12", "3.63"
 .LineTo "-7.62", "3.63"
 .LineTo "-7.62", "0.12"
 .LineTo "-15.12", "0.12"
 .LineTo "-15.12", "-3.87"
 .LineTo "3.87", "-3.87"
 .LineTo "3.87", "0.12"
 .LineTo "-3.63", "0.12"
 .LineTo "-3.63", "3.63"
 .LineTo "14.88", "3.63"
 .LineTo "14.88", "0.12"
 .LineTo "7.38", "0.12"
 .LineTo "7.38", "-3.87"
 .LineTo "14.88", "-3.87"
 .LineTo "14.88", "-7.38"
 .LineTo "7.38", "-7.38"
 .LineTo "7.38", "-11.37"
 .LineTo "14.88", "-11.37"
 .LineTo "14.88", "-14.88"
 .LineTo "-3.63", "-14.88"
 .LineTo "-3.63", "-11.37"
 .LineTo "3.87", "-11.37"
 .LineTo "3.87", "-7.38"
 .LineTo "-15.12", "-7.38"
 .LineTo "-15.12", "-11.37"
 .LineTo "-7.62", "-11.37"
 .LineTo "-7.62", "-14.88"
 .Create
End With
End Sub
