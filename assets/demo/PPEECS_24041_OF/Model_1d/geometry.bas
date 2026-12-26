' UAD planar reconstruction. Run once in an empty 3D project.
Sub Main()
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
 .Mue "1"
 .Kappa "0"
 .TanD "0.025"
 .TanDFreq "3.8"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
Call BuildLayer0
Call BuildLayer1
Call BuildLayer2
Call BuildLayer3
Call BuildLayer4
Call BuildLayer5
Call BuildLayer6
Call BuildLayer7
Call BuildLayer8
Call BuildLayer9
Call BuildLayer10
Call BuildLayer11
Call BuildLayer12
Call BuildLayer13
Call BuildLayer14
Call BuildLayer15
Call BuildLayer16
Call BuildLayer17
Call BuildLayer18
Call BuildLayer19
Call BuildLayer20
Call BuildLayer21
Call BuildLayer22
Call BuildLayer23
End Sub
Sub BuildLayer0()
With Brick
 .Reset
 .Name "Substrate_0"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Dielectric"
 .Xrange "-51.450000000", "51.450000000"
 .Yrange "-51.450000000", "51.450000000"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_1"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "51.450000000"
 .Yrange "50.549625000", "51.450000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_2"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-31.255875000"
 .Yrange "49.906500000", "50.549625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_3"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.741375000", "51.450000000"
 .Yrange "48.620250000", "50.549625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_4"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-31.641750000"
 .Yrange "49.520625000", "49.906500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_5"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-33.185250000"
 .Yrange "49.263375000", "49.520625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_6"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-32.284875000"
 .Yrange "47.334000000", "49.263375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_7"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-25.210500000"
 .Yrange "48.234375000", "48.620250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_8"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.953250000", "51.450000000"
 .Yrange "46.948125000", "48.620250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_9"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-25.596375000"
 .Yrange "47.591250000", "48.234375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_10"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-27.139875000"
 .Yrange "46.948125000", "47.591250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_11"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-31.255875000"
 .Yrange "45.661875000", "47.334000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_12"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.426125000", "-27.525750000"
 .Yrange "46.690875000", "46.948125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_13"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.567375000", "51.450000000"
 .Yrange "46.690875000", "46.948125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_14"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "51.450000000"
 .Yrange "46.305000000", "46.690875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_15"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.210500000", "51.450000000"
 .Yrange "46.047750000", "46.305000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_16"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "51.450000000"
 .Yrange "45.661875000", "46.047750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_17"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-33.185250000"
 .Yrange "43.732500000", "45.661875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_18"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-6.431250000"
 .Yrange "44.761500000", "45.661875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_19"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.788125000", "51.450000000"
 .Yrange "43.732500000", "45.661875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_20"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-8.360625000"
 .Yrange "44.118375000", "44.761500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_21"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.525750000", "-7.331625000"
 .Yrange "43.732500000", "44.118375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_22"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-35.114625000"
 .Yrange "43.089375000", "43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_23"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-34.471500000", "-34.214250000"
 .Yrange "43.475250000", "43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_24"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.783000000", "-7.331625000"
 .Yrange "42.832125000", "43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_25"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-4.116000000", "-0.257250000"
 .Yrange "43.475250000", "43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_26"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.000000000", "51.450000000"
 .Yrange "43.475250000", "43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_27"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "-0.257250000"
 .Yrange "42.446250000", "43.475250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_28"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.257250000", "51.450000000"
 .Yrange "41.545875000", "43.475250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_29"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-34.214250000"
 .Yrange "41.160000000", "43.089375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_30"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.641750000", "-30.355500000"
 .Yrange "42.832125000", "43.089375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_31"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.899000000", "-30.355500000"
 .Yrange "42.189000000", "42.832125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_32"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.525750000", "-7.331625000"
 .Yrange "42.446250000", "42.832125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_33"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.496750000", "-7.331625000"
 .Yrange "42.189000000", "42.446250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_34"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "-2.186625000"
 .Yrange "41.803125000", "42.446250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_35"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.571125000", "-30.355500000"
 .Yrange "41.160000000", "42.189000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_36"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.496750000", "-6.431250000"
 .Yrange "41.545875000", "42.189000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_37"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.472875000", "-2.572500000"
 .Yrange "41.545875000", "41.803125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_38"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.496750000", "-23.281125000"
 .Yrange "40.902750000", "41.545875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_39"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "-6.431250000"
 .Yrange "40.902750000", "41.545875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_40"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.900375000", "51.450000000"
 .Yrange "41.160000000", "41.545875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_41"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-28.426125000"
 .Yrange "40.902750000", "41.160000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_42"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "51.450000000"
 .Yrange "40.902750000", "41.160000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_43"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-28.168875000"
 .Yrange "39.359250000", "40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_44"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-23.281125000"
 .Yrange "40.002375000", "40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_45"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "-8.360625000"
 .Yrange "38.716125000", "40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_46"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "18.522000000"
 .Yrange "40.002375000", "40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_47"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.907875000", "51.450000000"
 .Yrange "38.716125000", "40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_48"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.596375000", "-23.281125000"
 .Yrange "39.616500000", "40.002375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_49"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "18.264750000"
 .Yrange "39.616500000", "40.002375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_50"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "16.592625000"
 .Yrange "39.359250000", "39.616500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_51"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-27.783000000"
 .Yrange "38.973375000", "39.359250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_52"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-2.572500000", "-1.286250000"
 .Yrange "38.973375000", "39.359250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_53"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "17.235750000"
 .Yrange "38.973375000", "39.359250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_54"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-27.139875000"
 .Yrange "38.073000000", "38.973375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_55"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-2.829750000", "17.621625000"
 .Yrange "37.687125000", "38.973375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_56"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "-10.290000000"
 .Yrange "37.687125000", "38.716125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_57"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.094500000", "24.310125000"
 .Yrange "37.687125000", "38.716125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_58"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.953250000", "51.450000000"
 .Yrange "36.786750000", "38.716125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_59"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-25.596375000"
 .Yrange "37.687125000", "38.073000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_60"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-6.688500000", "-5.402250000"
 .Yrange "37.429875000", "38.073000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_61"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-25.210500000"
 .Yrange "34.214250000", "37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_62"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-11.190375000"
 .Yrange "36.143625000", "37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_63"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.929375000", "17.621625000"
 .Yrange "37.044000000", "37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer1()
With Brick
 .Reset
 .Name "Ground_64"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.094500000", "22.638000000"
 .Yrange "37.429875000", "37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_65"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.074375000", "-5.402250000"
 .Yrange "37.044000000", "37.429875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_66"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.094500000", "22.380750000"
 .Yrange "36.786750000", "37.429875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_67"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.003750000", "-5.402250000"
 .Yrange "36.400875000", "37.044000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_68"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.929375000", "18.522000000"
 .Yrange "36.143625000", "37.044000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_69"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.351750000", "21.737625000"
 .Yrange "36.400875000", "36.786750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_70"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "51.450000000"
 .Yrange "36.400875000", "36.786750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_71"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-3.472875000"
 .Yrange "36.143625000", "36.400875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_72"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.567375000", "51.450000000"
 .Yrange "36.143625000", "36.400875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_73"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-11.447625000"
 .Yrange "35.757750000", "36.143625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_74"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.904125000", "-3.472875000"
 .Yrange "34.214250000", "36.143625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_75"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.929375000", "18.264750000"
 .Yrange "35.757750000", "36.143625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_76"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "51.450000000"
 .Yrange "35.757750000", "36.143625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_77"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-15.306375000"
 .Yrange "35.500500000", "35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_78"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "16.592625000"
 .Yrange "35.114625000", "35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_79"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "43.475250000"
 .Yrange "34.857375000", "35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_80"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "44.118375000", "51.450000000"
 .Yrange "33.828375000", "35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_81"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-15.049125000"
 .Yrange "33.828375000", "35.500500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_82"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-2.186625000", "-1.929375000"
 .Yrange "35.114625000", "35.500500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_83"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-2.829750000", "16.592625000"
 .Yrange "34.214250000", "35.114625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_84"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "41.545875000"
 .Yrange "34.214250000", "34.857375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_85"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-23.281125000"
 .Yrange "31.641750000", "34.214250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_86"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.904125000", "16.592625000"
 .Yrange "33.828375000", "34.214250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_87"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.994875000", "42.446250000"
 .Yrange "32.928000000", "34.214250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_88"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.974750000", "14.663250000"
 .Yrange "33.571125000", "33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_89"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "45.661875000", "49.520625000"
 .Yrange "33.571125000", "33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_90"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "49.906500000", "51.450000000"
 .Yrange "31.899000000", "33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_91"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.974750000", "14.406000000"
 .Yrange "33.185250000", "33.571125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_92"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.047750000", "49.520625000"
 .Yrange "33.185250000", "33.571125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_93"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.974750000", "15.692250000"
 .Yrange "32.284875000", "33.185250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_94"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "19.551000000"
 .Yrange "32.284875000", "33.185250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_95"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "45.661875000", "49.520625000"
 .Yrange "32.928000000", "33.185250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_96"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.380750000", "42.446250000"
 .Yrange "32.542125000", "32.928000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_97"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.047750000", "49.263375000"
 .Yrange "32.542125000", "32.928000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_98"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.638000000", "42.446250000"
 .Yrange "32.284875000", "32.542125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_99"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.047750000", "47.334000000"
 .Yrange "31.641750000", "32.542125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_100"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.447625000", "15.692250000"
 .Yrange "31.899000000", "32.284875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_101"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.335375000", "19.551000000"
 .Yrange "31.899000000", "32.284875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_102"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.023875000", "42.832125000"
 .Yrange "31.899000000", "32.284875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_103"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "15.692250000"
 .Yrange "30.998625000", "31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_104"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "19.551000000"
 .Yrange "30.998625000", "31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_105"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.638000000", "43.475250000"
 .Yrange "31.641750000", "31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_106"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "50.163750000", "51.450000000"
 .Yrange "31.641750000", "31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_107"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-27.139875000"
 .Yrange "27.783000000", "31.641750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_108"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.638000000", "26.496750000"
 .Yrange "30.998625000", "31.641750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_109"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "43.475250000"
 .Yrange "30.741375000", "31.641750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_110"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "50.806875000", "51.450000000"
 .Yrange "30.998625000", "31.641750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_111"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "21.351750000"
 .Yrange "30.741375000", "30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_112"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.023875000", "26.496750000"
 .Yrange "30.741375000", "30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_113"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "48.877500000", "51.450000000"
 .Yrange "29.455125000", "30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_114"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "21.737625000"
 .Yrange "29.712375000", "30.741375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_115"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "26.496750000"
 .Yrange "29.712375000", "30.741375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_116"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "41.545875000"
 .Yrange "30.355500000", "30.741375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_117"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "41.160000000"
 .Yrange "28.812000000", "30.355500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_118"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "21.351750000"
 .Yrange "29.455125000", "29.712375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_119"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "21.994875000"
 .Yrange "29.069250000", "29.455125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_120"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.948125000", "51.450000000"
 .Yrange "29.069250000", "29.455125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_121"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "22.380750000"
 .Yrange "28.812000000", "29.069250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_122"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.690875000", "51.450000000"
 .Yrange "28.168875000", "29.069250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_123"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "22.638000000"
 .Yrange "28.426125000", "28.812000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_124"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "39.616500000"
 .Yrange "27.783000000", "28.812000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_125"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.306375000", "23.023875000"
 .Yrange "28.168875000", "28.426125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_126"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.281125000", "23.667000000"
 .Yrange "28.168875000", "28.426125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_127"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "43.089375000", "43.732500000"
 .Yrange "28.168875000", "28.426125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer2()
With Brick
 .Reset
 .Name "Ground_128"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "24.310125000"
 .Yrange "26.496750000", "28.168875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_129"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.832125000", "44.375625000"
 .Yrange "27.783000000", "28.168875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_130"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.948125000", "51.450000000"
 .Yrange "27.783000000", "28.168875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_131"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-31.255875000"
 .Yrange "26.239500000", "27.783000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_132"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "38.330250000"
 .Yrange "27.525750000", "27.783000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_133"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "43.089375000", "44.375625000"
 .Yrange "27.525750000", "27.783000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_134"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "47.977125000", "51.450000000"
 .Yrange "25.596375000", "27.783000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_135"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "38.716125000"
 .Yrange "27.139875000", "27.525750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_136"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.832125000", "44.375625000"
 .Yrange "27.139875000", "27.525750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_137"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "38.330250000"
 .Yrange "25.853625000", "27.139875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_138"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.902750000", "44.375625000"
 .Yrange "26.239500000", "27.139875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_139"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "24.567375000"
 .Yrange "25.596375000", "26.496750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_140"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-29.455125000"
 .Yrange "25.596375000", "26.239500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_141"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "-21.094500000"
 .Yrange "24.310125000", "26.239500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_142"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.002375000", "46.305000000"
 .Yrange "24.310125000", "26.239500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_143"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "38.073000000"
 .Yrange "25.596375000", "25.853625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_144"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-36.400875000"
 .Yrange "24.953250000", "25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_145"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.757750000", "-29.455125000"
 .Yrange "23.924250000", "25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_146"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.020125000", "24.567375000"
 .Yrange "24.953250000", "25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_147"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "34.214250000"
 .Yrange "23.924250000", "25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_148"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "48.877500000", "51.450000000"
 .Yrange "25.210500000", "25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_149"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.948125000", "51.450000000"
 .Yrange "24.567375000", "25.210500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_150"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-38.073000000"
 .Yrange "24.310125000", "24.953250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_151"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.020125000", "24.310125000"
 .Yrange "24.567375000", "24.953250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_152"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.020125000", "24.567375000"
 .Yrange "24.310125000", "24.567375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_153"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "46.690875000", "51.450000000"
 .Yrange "24.310125000", "24.567375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_154"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-37.429875000"
 .Yrange "22.380750000", "24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_155"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.783000000", "-21.094500000"
 .Yrange "22.380750000", "24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_156"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.020125000", "26.496750000"
 .Yrange "23.924250000", "24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_157"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.002375000", "51.450000000"
 .Yrange "23.924250000", "24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_158"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.500500000", "-29.712375000"
 .Yrange "23.667000000", "23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_159"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.020125000", "-7.331625000"
 .Yrange "21.994875000", "23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_160"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.402250000", "26.496750000"
 .Yrange "23.667000000", "23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_161"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "34.214250000"
 .Yrange "23.667000000", "23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_162"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.259625000", "40.902750000"
 .Yrange "23.667000000", "23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_163"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.803125000", "51.450000000"
 .Yrange "22.380750000", "23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_164"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.571125000", "-30.355500000"
 .Yrange "22.638000000", "23.667000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_165"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "26.496750000"
 .Yrange "21.737625000", "23.667000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_166"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.571125000", "-32.284875000"
 .Yrange "21.737625000", "22.638000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_167"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-36.400875000"
 .Yrange "20.708625000", "22.380750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_168"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.426125000", "-17.621625000"
 .Yrange "21.994875000", "22.380750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_169"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.073000000", "51.450000000"
 .Yrange "18.264750000", "22.380750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_170"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-17.235750000"
 .Yrange "21.094500000", "21.994875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_171"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-13.762875000", "-7.331625000"
 .Yrange "21.737625000", "21.994875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_172"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.833500000", "-7.331625000"
 .Yrange "19.808250000", "21.737625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_173"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "22.638000000"
 .Yrange "17.878875000", "21.737625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_174"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.741375000", "-17.235750000"
 .Yrange "19.551000000", "21.094500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_175"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-38.073000000"
 .Yrange "20.451375000", "20.708625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_176"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-38.330250000"
 .Yrange "18.907875000", "20.451375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_177"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.447625000", "-9.904125000"
 .Yrange "19.551000000", "19.808250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_178"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.617875000"
 .Yrange "19.551000000", "19.808250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_179"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-7.717500000"
 .Yrange "19.551000000", "19.808250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_180"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.542125000", "-17.235750000"
 .Yrange "18.264750000", "19.551000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_181"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-40.259625000"
 .Yrange "18.522000000", "18.907875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_182"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-40.002375000"
 .Yrange "18.264750000", "18.522000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_183"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-39.359250000"
 .Yrange "16.335375000", "18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_184"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.786750000", "-35.114625000"
 .Yrange "17.235750000", "18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_185"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.542125000", "-15.306375000"
 .Yrange "17.878875000", "18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_186"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.828375000", "51.450000000"
 .Yrange "15.949500000", "18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_187"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.899000000", "-15.049125000"
 .Yrange "16.335375000", "17.878875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_188"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "18.522000000"
 .Yrange "15.949500000", "17.878875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_189"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.716125000", "-35.114625000"
 .Yrange "16.335375000", "17.235750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_190"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-33.185250000"
 .Yrange "14.020125000", "16.335375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_191"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.899000000", "-11.447625000"
 .Yrange "15.949500000", "16.335375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer3()
With Brick
 .Reset
 .Name "Ground_192"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.239500000", "28.426125000"
 .Yrange "15.949500000", "16.335375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_193"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.255875000", "-11.190375000"
 .Yrange "15.692250000", "15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_194"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "18.264750000"
 .Yrange "15.692250000", "15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_195"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "28.426125000"
 .Yrange "14.020125000", "15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_196"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.214250000", "51.450000000"
 .Yrange "15.692250000", "15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_197"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.741375000", "-11.190375000"
 .Yrange "15.306375000", "15.692250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_198"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.116000000", "16.592625000"
 .Yrange "11.833500000", "15.692250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_199"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "51.450000000"
 .Yrange "14.663250000", "15.692250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_200"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.542125000", "-11.190375000"
 .Yrange "14.406000000", "15.306375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_201"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.757750000", "51.450000000"
 .Yrange "12.090750000", "14.663250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_202"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.928000000", "-11.190375000"
 .Yrange "14.020125000", "14.406000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_203"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-11.190375000"
 .Yrange "8.617875000", "14.020125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_204"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.994875000", "28.426125000"
 .Yrange "12.476625000", "14.020125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_205"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "32.284875000"
 .Yrange "12.090750000", "12.476625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_206"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "32.542125000"
 .Yrange "8.617875000", "12.090750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_207"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "51.450000000"
 .Yrange "11.833500000", "12.090750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_208"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.116000000", "8.617875000"
 .Yrange "7.974750000", "11.833500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_209"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.073000000", "51.450000000"
 .Yrange "10.804500000", "11.833500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_210"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.973375000", "51.450000000"
 .Yrange "9.003750000", "10.804500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_211"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.828375000", "36.400875000"
 .Yrange "9.261000000", "10.290000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_212"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.828375000", "37.429875000"
 .Yrange "8.360625000", "9.261000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_213"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.359250000", "51.450000000"
 .Yrange "8.617875000", "9.003750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_214"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-7.717500000"
 .Yrange "8.360625000", "8.617875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_215"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "32.928000000"
 .Yrange "8.360625000", "8.617875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_216"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.902750000", "44.375625000"
 .Yrange "7.974750000", "8.617875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_217"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "44.761500000", "51.450000000"
 .Yrange "7.074375000", "8.617875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_218"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-7.331625000"
 .Yrange "3.858750000", "8.360625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_219"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "37.429875000"
 .Yrange "7.974750000", "8.360625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_220"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "37.429875000"
 .Yrange "7.331625000", "7.974750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_221"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.902750000", "42.446250000"
 .Yrange "7.074375000", "7.974750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_222"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "38.330250000"
 .Yrange "7.074375000", "7.331625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_223"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "38.716125000"
 .Yrange "6.431250000", "7.074375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_224"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "45.661875000", "51.450000000"
 .Yrange "6.431250000", "7.074375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_225"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "38.330250000"
 .Yrange "5.788125000", "6.431250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_226"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "44.118375000", "51.450000000"
 .Yrange "4.501875000", "6.431250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_227"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "36.400875000"
 .Yrange "4.116000000", "5.788125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_228"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "43.732500000", "51.450000000"
 .Yrange "4.116000000", "4.501875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_229"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "36.400875000"
 .Yrange "3.858750000", "4.116000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_230"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.803125000", "51.450000000"
 .Yrange "3.215625000", "4.116000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_231"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-15.049125000"
 .Yrange "0.900375000", "3.858750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_232"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "34.214250000"
 .Yrange "3.215625000", "3.858750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_233"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "35.500500000"
 .Yrange "1.286250000", "3.215625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_234"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.073000000", "39.616500000"
 .Yrange "2.572500000", "3.215625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_235"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.189000000", "51.450000000"
 .Yrange "2.829750000", "3.215625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_236"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.832125000", "51.450000000"
 .Yrange "1.286250000", "2.829750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_237"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "37.044000000"
 .Yrange "2.186625000", "2.572500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_238"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.687125000", "39.616500000"
 .Yrange "2.186625000", "2.572500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_239"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "39.616500000"
 .Yrange "1.543500000", "2.186625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_240"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.757750000", "39.616500000"
 .Yrange "1.286250000", "1.543500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_241"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "41.160000000"
 .Yrange "-0.643125000", "1.286250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_242"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "43.089375000", "51.450000000"
 .Yrange "0.900375000", "1.286250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_243"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-41.160000000"
 .Yrange "-0.000000000", "0.900375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_244"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-15.049125000"
 .Yrange "0.257250000", "0.900375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_245"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "44.118375000", "51.450000000"
 .Yrange "0.257250000", "0.900375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_246"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.645500000", "-15.049125000"
 .Yrange "-0.643125000", "0.257250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_247"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.803125000", "51.450000000"
 .Yrange "-0.643125000", "0.257250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_248"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-42.832125000"
 .Yrange "-0.257250000", "-0.000000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_249"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-43.089375000"
 .Yrange "-0.643125000", "-0.257250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_250"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-42.446250000"
 .Yrange "-0.900375000", "-0.643125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_251"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-15.049125000"
 .Yrange "-0.900375000", "-0.643125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_252"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "51.450000000"
 .Yrange "-3.472875000", "-0.643125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_253"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-42.189000000"
 .Yrange "-2.572500000", "-0.900375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_254"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.645500000", "-15.049125000"
 .Yrange "-1.286250000", "-0.900375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_255"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.716125000", "-35.114625000"
 .Yrange "-2.186625000", "-1.286250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer4()
With Brick
 .Reset
 .Name "Ground_256"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-34.857375000", "-15.049125000"
 .Yrange "-2.829750000", "-1.286250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_257"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.716125000", "-37.429875000"
 .Yrange "-2.829750000", "-2.186625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_258"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-41.160000000"
 .Yrange "-4.116000000", "-2.572500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_259"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.330250000", "-37.687125000"
 .Yrange "-3.215625000", "-2.829750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_260"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-34.214250000", "-15.049125000"
 .Yrange "-3.215625000", "-2.829750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_261"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.571125000", "-15.049125000"
 .Yrange "-3.472875000", "-3.215625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_262"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.757750000", "-15.049125000"
 .Yrange "-3.858750000", "-3.472875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_263"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "51.450000000"
 .Yrange "-7.974750000", "-3.472875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_264"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.757750000", "-15.306375000"
 .Yrange "-4.116000000", "-3.858750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_265"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-43.089375000"
 .Yrange "-5.788125000", "-4.116000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_266"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.757750000", "-23.281125000"
 .Yrange "-5.402250000", "-4.116000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_267"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.687125000", "-37.429875000"
 .Yrange "-5.788125000", "-5.402250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_268"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.143625000", "-23.281125000"
 .Yrange "-5.788125000", "-5.402250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_269"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-43.475250000"
 .Yrange "-6.045375000", "-5.788125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_270"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.687125000", "-23.281125000"
 .Yrange "-7.074375000", "-5.788125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_271"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-45.018750000"
 .Yrange "-6.688500000", "-6.045375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_272"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-44.118375000"
 .Yrange "-8.617875000", "-6.688500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_273"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-40.259625000"
 .Yrange "-7.717500000", "-6.688500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_274"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.044000000", "-23.281125000"
 .Yrange "-7.331625000", "-7.074375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_275"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.786750000", "-23.281125000"
 .Yrange "-7.717500000", "-7.331625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_276"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.475250000", "-40.259625000"
 .Yrange "-8.360625000", "-7.717500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_277"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.786750000", "-19.551000000"
 .Yrange "-8.360625000", "-7.717500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_278"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.717500000", "-3.472875000"
 .Yrange "-7.974750000", "-7.717500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_279"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.974750000", "-3.472875000"
 .Yrange "-11.447625000", "-7.974750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_280"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "8.360625000", "51.450000000"
 .Yrange "-8.360625000", "-7.974750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_281"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-40.002375000"
 .Yrange "-8.617875000", "-8.360625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_282"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.786750000", "-33.185250000"
 .Yrange "-9.003750000", "-8.360625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_283"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.899000000", "-19.551000000"
 .Yrange "-11.833500000", "-8.360625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_284"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.833500000", "51.450000000"
 .Yrange "-14.020125000", "-8.360625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_285"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-38.330250000"
 .Yrange "-10.547250000", "-8.617875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_286"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.757750000", "-33.185250000"
 .Yrange "-9.904125000", "-9.003750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_287"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-37.429875000"
 .Yrange "-11.447625000", "-10.547250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_288"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-35.500500000"
 .Yrange "-11.833500000", "-11.447625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_289"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "-3.472875000"
 .Yrange "-15.306375000", "-11.447625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_290"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-35.114625000"
 .Yrange "-15.692250000", "-11.833500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_291"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.641750000", "-19.551000000"
 .Yrange "-12.090750000", "-11.833500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_292"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.783000000", "-21.094500000"
 .Yrange "-13.762875000", "-12.090750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_293"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.783000000", "-21.351750000"
 .Yrange "-14.020125000", "-13.762875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_294"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.783000000", "-25.210500000"
 .Yrange "-15.949500000", "-14.020125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_295"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.833500000", "33.571125000"
 .Yrange "-15.049125000", "-14.020125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_296"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.828375000", "51.450000000"
 .Yrange "-15.949500000", "-14.020125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_297"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.833500000", "31.255875000"
 .Yrange "-15.306375000", "-15.049125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_298"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "-3.215625000"
 .Yrange "-15.692250000", "-15.306375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_299"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.833500000", "31.641750000"
 .Yrange "-15.692250000", "-15.306375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_300"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-33.185250000"
 .Yrange "-17.878875000", "-15.692250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_301"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "4.501875000"
 .Yrange "-17.621625000", "-15.692250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_302"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.833500000", "32.542125000"
 .Yrange "-15.949500000", "-15.692250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_303"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "32.542125000"
 .Yrange "-17.621625000", "-15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_304"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.757750000", "39.616500000"
 .Yrange "-16.592625000", "-15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_305"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.002375000", "51.450000000"
 .Yrange "-17.878875000", "-15.949500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_306"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "39.359250000"
 .Yrange "-16.978500000", "-16.592625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_307"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.757750000", "38.973375000"
 .Yrange "-17.235750000", "-16.978500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_308"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.757750000", "37.429875000"
 .Yrange "-17.878875000", "-17.235750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_309"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "4.501875000"
 .Yrange "-21.351750000", "-17.621625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_310"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "33.571125000"
 .Yrange "-17.878875000", "-17.621625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_311"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-33.571125000"
 .Yrange "-18.264750000", "-17.878875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_312"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.335375000", "33.571125000"
 .Yrange "-18.264750000", "-17.878875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_313"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "37.429875000"
 .Yrange "-18.264750000", "-17.878875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_314"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.259625000", "51.450000000"
 .Yrange "-18.264750000", "-17.878875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_315"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-37.429875000"
 .Yrange "-21.994875000", "-18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_316"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "33.571125000"
 .Yrange "-18.907875000", "-18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_317"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.902750000", "51.450000000"
 .Yrange "-18.522000000", "-18.264750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_318"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.359250000", "51.450000000"
 .Yrange "-18.907875000", "-18.522000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_319"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "33.185250000"
 .Yrange "-19.165125000", "-18.907875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer5()
With Brick
 .Reset
 .Name "Ground_320"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.973375000", "51.450000000"
 .Yrange "-20.451375000", "-18.907875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_321"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "31.641750000"
 .Yrange "-20.708625000", "-19.165125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_322"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "8.360625000", "12.476625000"
 .Yrange "-19.808250000", "-19.551000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_323"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "12.476625000"
 .Yrange "-21.351750000", "-19.808250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_324"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.044000000", "51.450000000"
 .Yrange "-21.994875000", "-20.451375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_325"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "31.255875000"
 .Yrange "-21.094500000", "-20.708625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_326"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "29.455125000"
 .Yrange "-21.994875000", "-21.094500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_327"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "4.501875000"
 .Yrange "-23.667000000", "-21.351750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_328"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "14.406000000"
 .Yrange "-22.638000000", "-21.351750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_329"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "34.214250000"
 .Yrange "-21.737625000", "-21.351750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_330"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.928000000", "34.214250000"
 .Yrange "-22.638000000", "-21.737625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_331"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-41.160000000"
 .Yrange "-23.667000000", "-21.994875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_332"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.994875000", "28.426125000"
 .Yrange "-23.924250000", "-21.994875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_333"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.073000000", "51.450000000"
 .Yrange "-23.924250000", "-21.994875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_334"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "14.663250000"
 .Yrange "-23.023875000", "-22.638000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_335"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.998625000", "34.214250000"
 .Yrange "-23.667000000", "-22.638000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_336"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "14.406000000"
 .Yrange "-23.667000000", "-23.023875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_337"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-39.359250000"
 .Yrange "-23.924250000", "-23.667000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_338"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.571125000", "-31.255875000"
 .Yrange "-25.210500000", "-23.667000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_339"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "14.663250000"
 .Yrange "-23.924250000", "-23.667000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_340"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.098250000", "36.400875000"
 .Yrange "-25.596375000", "-23.667000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_341"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-46.047750000"
 .Yrange "-24.310125000", "-23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_342"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.661875000", "-39.359250000"
 .Yrange "-25.853625000", "-23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_343"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.924250000", "14.406000000"
 .Yrange "-24.310125000", "-23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_344"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.994875000", "27.783000000"
 .Yrange "-24.310125000", "-23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_345"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.330250000", "38.716125000"
 .Yrange "-24.310125000", "-23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_346"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.973375000", "51.450000000"
 .Yrange "-24.567375000", "-23.924250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_347"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-46.305000000"
 .Yrange "-24.953250000", "-24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_348"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "14.663250000"
 .Yrange "-24.953250000", "-24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_349"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.994875000", "24.310125000"
 .Yrange "-25.853625000", "-24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_350"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.429875000", "37.687125000"
 .Yrange "-24.567375000", "-24.310125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_351"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.044000000", "51.450000000"
 .Yrange "-25.596375000", "-24.567375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_352"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-48.234375000"
 .Yrange "-25.596375000", "-24.953250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_353"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "14.406000000"
 .Yrange "-25.210500000", "-24.953250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_354"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.828375000", "-31.255875000"
 .Yrange "-25.596375000", "-25.210500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_355"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "14.663250000"
 .Yrange "-25.596375000", "-25.210500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_356"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-47.334000000"
 .Yrange "-27.525750000", "-25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_357"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.687125000", "-31.255875000"
 .Yrange "-27.139875000", "-25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_358"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "16.592625000"
 .Yrange "-28.168875000", "-25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_359"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.098250000", "51.450000000"
 .Yrange "-25.853625000", "-25.596375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_360"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-40.259625000"
 .Yrange "-26.882625000", "-25.853625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_361"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "51.450000000"
 .Yrange "-27.525750000", "-25.853625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_362"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-40.645500000"
 .Yrange "-27.139875000", "-26.882625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_363"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-42.189000000"
 .Yrange "-27.783000000", "-27.139875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_364"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.073000000", "-31.255875000"
 .Yrange "-27.525750000", "-27.139875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_365"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-46.305000000"
 .Yrange "-29.069250000", "-27.525750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_366"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.716125000", "-27.139875000"
 .Yrange "-28.426125000", "-27.525750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_367"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "51.450000000"
 .Yrange "-31.255875000", "-27.525750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_368"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.475250000", "-42.446250000"
 .Yrange "-28.168875000", "-27.783000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_369"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "12.476625000"
 .Yrange "-29.069250000", "-28.168875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_370"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.645500000", "-27.139875000"
 .Yrange "-30.355500000", "-28.426125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_371"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-48.234375000"
 .Yrange "-30.998625000", "-29.069250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_372"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.708625000", "12.476625000"
 .Yrange "-30.998625000", "-29.069250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_373"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-23.281125000"
 .Yrange "-30.355500000", "-29.712375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_374"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.446250000", "-27.139875000"
 .Yrange "-30.741375000", "-30.355500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_375"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-22.638000000"
 .Yrange "-30.741375000", "-30.355500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_376"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-27.139875000"
 .Yrange "-31.255875000", "-30.741375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_377"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-22.380750000"
 .Yrange "-30.998625000", "-30.741375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_378"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-50.163750000"
 .Yrange "-31.255875000", "-30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_379"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.853625000", "-21.994875000"
 .Yrange "-31.255875000", "-30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_380"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.907875000", "-15.306375000"
 .Yrange "-31.899000000", "-30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_381"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.049125000", "12.476625000"
 .Yrange "-31.899000000", "-30.998625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_382"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-49.520625000"
 .Yrange "-31.641750000", "-31.255875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_383"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.690875000", "-45.404625000"
 .Yrange "-31.641750000", "-31.255875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer6()
With Brick
 .Reset
 .Name "Ground_384"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-21.994875000"
 .Yrange "-31.899000000", "-31.255875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_385"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "51.450000000"
 .Yrange "-33.828375000", "-31.255875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_386"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-49.263375000"
 .Yrange "-33.571125000", "-31.641750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_387"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.690875000", "-45.018750000"
 .Yrange "-32.284875000", "-31.641750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_388"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-21.994875000"
 .Yrange "-32.542125000", "-31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_389"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.907875000", "-17.235750000"
 .Yrange "-32.928000000", "-31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_390"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.049125000", "8.617875000"
 .Yrange "-32.928000000", "-31.899000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_391"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-48.620250000", "-48.234375000"
 .Yrange "-32.542125000", "-32.284875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_392"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.948125000", "-45.018750000"
 .Yrange "-32.542125000", "-32.284875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_393"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-48.877500000", "-45.018750000"
 .Yrange "-33.571125000", "-32.542125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_394"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-21.094500000"
 .Yrange "-33.571125000", "-32.542125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_395"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.020125000", "8.617875000"
 .Yrange "-33.571125000", "-32.928000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_396"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-43.089375000"
 .Yrange "-35.114625000", "-33.571125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_397"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-21.351750000"
 .Yrange "-33.828375000", "-33.571125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_398"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "10.547250000"
 .Yrange "-33.828375000", "-33.571125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_399"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.949500000", "18.522000000"
 .Yrange "-35.500500000", "-33.571125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_400"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-23.023875000"
 .Yrange "-34.214250000", "-33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_401"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "3.858750000"
 .Yrange "-34.214250000", "-33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_402"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.116000000", "10.547250000"
 .Yrange "-35.757750000", "-33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_403"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "51.450000000"
 .Yrange "-37.687125000", "-33.828375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_404"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.645500000", "-23.281125000"
 .Yrange "-34.471500000", "-34.214250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_405"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "3.472875000"
 .Yrange "-34.857375000", "-34.214250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_406"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-23.281125000"
 .Yrange "-35.114625000", "-34.471500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_407"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "3.215625000"
 .Yrange "-35.114625000", "-34.857375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_408"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-23.281125000"
 .Yrange "-35.757750000", "-35.114625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_409"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "1.543500000"
 .Yrange "-35.500500000", "-35.114625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_410"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "2.572500000"
 .Yrange "-36.786750000", "-35.500500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_411"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.090750000", "18.522000000"
 .Yrange "-35.757750000", "-35.500500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_412"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-25.210500000"
 .Yrange "-36.400875000", "-35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_413"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "6.045375000", "9.646875000"
 .Yrange "-36.786750000", "-35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_414"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.833500000", "18.522000000"
 .Yrange "-37.429875000", "-35.757750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_415"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-24.310125000"
 .Yrange "-38.330250000", "-36.400875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_416"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "-20.451375000"
 .Yrange "-37.429875000", "-36.400875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_417"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.978500000", "2.572500000"
 .Yrange "-37.044000000", "-36.786750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_418"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "6.045375000", "7.974750000"
 .Yrange "-37.044000000", "-36.786750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_419"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.003750000", "9.261000000"
 .Yrange "-37.044000000", "-36.786750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_420"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.592625000", "2.572500000"
 .Yrange "-37.429875000", "-37.044000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_421"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "6.045375000", "7.331625000"
 .Yrange "-37.687125000", "-37.044000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_422"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.667000000", "-20.451375000"
 .Yrange "-38.330250000", "-37.429875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_423"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.592625000", "3.472875000"
 .Yrange "-38.973375000", "-37.429875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_424"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "22.380750000"
 .Yrange "-37.687125000", "-37.429875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_425"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "6.431250000", "7.331625000"
 .Yrange "-38.073000000", "-37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_426"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "22.638000000"
 .Yrange "-38.330250000", "-37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_427"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.239500000", "51.450000000"
 .Yrange "-38.073000000", "-37.687125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_428"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "51.450000000"
 .Yrange "-38.973375000", "-38.073000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_429"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-18.522000000"
 .Yrange "-38.716125000", "-38.330250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_430"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.261000000", "22.638000000"
 .Yrange "-38.716125000", "-38.330250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_431"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-18.264750000"
 .Yrange "-40.645500000", "-38.716125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_432"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.003750000", "22.638000000"
 .Yrange "-40.645500000", "-38.716125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_433"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "1.543500000"
 .Yrange "-39.359250000", "-38.973375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_434"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.812000000", "51.450000000"
 .Yrange "-40.645500000", "-38.973375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_435"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.949500000", "1.543500000"
 .Yrange "-39.616500000", "-39.359250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_436"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "1.543500000"
 .Yrange "-40.645500000", "-39.616500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_437"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "26.496750000"
 .Yrange "-40.645500000", "-39.616500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_438"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "1.543500000"
 .Yrange "-40.902750000", "-40.645500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_439"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.074375000", "22.638000000"
 .Yrange "-41.160000000", "-40.645500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_440"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.525750000"
 .Yrange "-41.160000000", "-40.645500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_441"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.069250000", "51.450000000"
 .Yrange "-40.902750000", "-40.645500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_442"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "-0.257250000"
 .Yrange "-41.160000000", "-40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_443"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.741375000", "34.471500000"
 .Yrange "-41.160000000", "-40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_444"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.857375000", "51.450000000"
 .Yrange "-42.832125000", "-40.902750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_445"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "0.000000000"
 .Yrange "-41.545875000", "-41.160000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_446"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.215625000", "4.501875000"
 .Yrange "-42.189000000", "-41.160000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_447"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.074375000", "27.525750000"
 .Yrange "-41.803125000", "-41.160000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
End Sub
Sub BuildLayer7()
With Brick
 .Reset
 .Name "Ground_448"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.998625000", "34.214250000"
 .Yrange "-41.803125000", "-41.160000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_449"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "0.643125000"
 .Yrange "-43.475250000", "-41.545875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_450"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "27.525750000"
 .Yrange "-42.189000000", "-41.803125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_451"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.998625000", "32.542125000"
 .Yrange "-42.832125000", "-41.803125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_452"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.829750000", "4.501875000"
 .Yrange "-42.446250000", "-42.189000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_453"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "27.783000000"
 .Yrange "-42.446250000", "-42.189000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_454"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.286250000", "4.501875000"
 .Yrange "-42.832125000", "-42.446250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_455"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.974750000", "28.426125000"
 .Yrange "-43.732500000", "-42.446250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_456"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.900375000", "4.501875000"
 .Yrange "-43.475250000", "-42.832125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_457"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.757750000", "51.450000000"
 .Yrange "-43.475250000", "-42.832125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_458"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-50.806875000", "6.688500000"
 .Yrange "-44.375625000", "-43.475250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_459"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.214250000", "51.450000000"
 .Yrange "-43.732500000", "-43.475250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_460"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.003750000", "28.426125000"
 .Yrange "-44.118375000", "-43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_461"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.828375000", "51.450000000"
 .Yrange "-45.404625000", "-43.732500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_462"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.261000000", "26.496750000"
 .Yrange "-44.375625000", "-44.118375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_463"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.192750000", "6.688500000"
 .Yrange "-45.404625000", "-44.375625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_464"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.074375000", "26.496750000"
 .Yrange "-45.404625000", "-44.375625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_465"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.192750000", "26.496750000"
 .Yrange "-46.047750000", "-45.404625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_466"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.284875000", "51.450000000"
 .Yrange "-45.661875000", "-45.404625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_467"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "51.450000000"
 .Yrange "-46.690875000", "-45.661875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_468"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.192750000", "24.567375000"
 .Yrange "-46.305000000", "-46.047750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_469"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.192750000", "25.596375000"
 .Yrange "-47.591250000", "-46.305000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_470"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.168875000", "29.455125000"
 .Yrange "-47.334000000", "-46.305000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_471"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.928000000", "51.450000000"
 .Yrange "-47.977125000", "-46.690875000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_472"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.239500000", "29.455125000"
 .Yrange "-47.591250000", "-47.334000000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_473"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.450000000", "25.596375000"
 .Yrange "-48.234375000", "-47.591250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_474"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "29.455125000"
 .Yrange "-48.234375000", "-47.591250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_475"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "51.450000000"
 .Yrange "-48.234375000", "-47.977125000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_476"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.450000000", "31.255875000"
 .Yrange "-49.263375000", "-48.234375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_477"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.928000000", "51.450000000"
 .Yrange "-48.620250000", "-48.234375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_478"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "51.450000000"
 .Yrange "-48.877500000", "-48.620250000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_479"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.828375000", "51.450000000"
 .Yrange "-49.520625000", "-48.877500000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_480"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.450000000", "31.641750000"
 .Yrange "-50.549625000", "-49.263375000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_481"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "51.450000000"
 .Yrange "-50.549625000", "-49.520625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_482"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.450000000", "51.450000000"
 .Yrange "-51.192750000", "-50.549625000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_483"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-51.450000000", "-50.806875000"
 .Yrange "-51.450000000", "-51.192750000"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_484"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-28.683375000"
 .Yrange "46.433625000", "47.334000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_485"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.841000000", "-28.683375000"
 .Yrange "46.305000000", "46.433625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_486"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.683375000"
 .Yrange "45.661875000", "46.305000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_487"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.554750000"
 .Yrange "45.533250000", "45.661875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_488"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-26.754000000"
 .Yrange "45.404625000", "45.533250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_489"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.052875000", "-23.152500000"
 .Yrange "45.404625000", "45.533250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_490"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.384500000", "-26.754000000"
 .Yrange "45.276000000", "45.404625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_491"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-23.023875000"
 .Yrange "44.632875000", "45.404625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_492"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.612750000", "-26.754000000"
 .Yrange "43.732500000", "45.276000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_493"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.310125000", "-23.023875000"
 .Yrange "44.504250000", "44.632875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_494"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-23.023875000"
 .Yrange "43.732500000", "44.504250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_495"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.612750000", "-22.123500000"
 .Yrange "43.603875000", "43.732500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_496"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.841000000", "-22.123500000"
 .Yrange "43.475250000", "43.603875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_497"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-22.123500000"
 .Yrange "42.832125000", "43.475250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_498"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.384500000", "-28.297500000"
 .Yrange "42.703500000", "42.832125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_499"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.168875000", "-22.123500000"
 .Yrange "42.703500000", "42.832125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_500"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-6.559875000", "-5.530875000"
 .Yrange "42.703500000", "42.832125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_501"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.426125000"
 .Yrange "42.317625000", "42.703500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_502"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.040250000", "-22.123500000"
 .Yrange "42.574875000", "42.703500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_503"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-6.559875000", "-5.402250000"
 .Yrange "41.803125000", "42.703500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_504"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.654375000", "-24.052875000"
 .Yrange "42.317625000", "42.574875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_505"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.168875000"
 .Yrange "41.803125000", "42.317625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_506"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.654375000", "-27.139875000"
 .Yrange "42.189000000", "42.317625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_507"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.754000000", "-24.052875000"
 .Yrange "42.189000000", "42.317625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_508"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.654375000", "-27.268500000"
 .Yrange "42.060375000", "42.189000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_509"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.625375000", "-24.052875000"
 .Yrange "42.060375000", "42.189000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_510"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.754000000", "-24.052875000"
 .Yrange "41.931750000", "42.060375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_511"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.882625000", "-24.052875000"
 .Yrange "41.803125000", "41.931750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer8()
With Brick
 .Reset
 .Name "Pattern_512"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.554750000"
 .Yrange "41.674500000", "41.803125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_513"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.011250000", "-24.052875000"
 .Yrange "41.545875000", "41.803125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_514"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.402250000"
 .Yrange "40.902750000", "41.803125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_515"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.683375000"
 .Yrange "41.417250000", "41.674500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_516"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.268500000", "-24.052875000"
 .Yrange "41.417250000", "41.545875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_517"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.812000000"
 .Yrange "41.288625000", "41.417250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_518"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.168875000", "-28.040250000"
 .Yrange "41.288625000", "41.417250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_519"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.397125000", "-24.052875000"
 .Yrange "41.160000000", "41.417250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_520"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.940625000"
 .Yrange "41.031375000", "41.288625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_521"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.297500000", "-27.911625000"
 .Yrange "41.160000000", "41.288625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_522"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.683375000", "-27.911625000"
 .Yrange "41.031375000", "41.160000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_523"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.268500000", "-24.052875000"
 .Yrange "41.031375000", "41.160000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_524"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-27.911625000"
 .Yrange "40.902750000", "41.031375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_525"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.139875000", "-24.052875000"
 .Yrange "40.645500000", "41.031375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_526"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-27.525750000"
 .Yrange "40.774125000", "40.902750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_527"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-3.601500000"
 .Yrange "40.645500000", "40.902750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_528"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "0.000000000"
 .Yrange "40.774125000", "40.902750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_529"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-27.525750000"
 .Yrange "40.645500000", "40.774125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_530"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "0.128625000"
 .Yrange "40.645500000", "40.774125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_531"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-27.525750000"
 .Yrange "40.516875000", "40.645500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_532"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.139875000", "-25.725000000"
 .Yrange "40.516875000", "40.645500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_533"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "-3.601500000"
 .Yrange "39.102000000", "40.645500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_534"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "0.000000000"
 .Yrange "40.002375000", "40.645500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_535"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-25.853625000"
 .Yrange "40.388250000", "40.516875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_536"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-25.853625000"
 .Yrange "40.131000000", "40.388250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_537"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-25.725000000"
 .Yrange "40.002375000", "40.131000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_538"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-24.953250000"
 .Yrange "39.873750000", "40.002375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_539"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-2.829750000", "0.000000000"
 .Yrange "39.102000000", "40.002375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_540"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.413500000", "-29.455125000"
 .Yrange "39.745125000", "39.873750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_541"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-24.953250000"
 .Yrange "38.201625000", "39.873750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_542"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.413500000", "-29.583750000"
 .Yrange "39.102000000", "39.745125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_543"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.413500000", "-29.455125000"
 .Yrange "38.973375000", "39.102000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_544"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-20.322750000"
 .Yrange "38.973375000", "39.102000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_545"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "0.900375000"
 .Yrange "38.973375000", "39.102000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_546"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.413500000", "-29.583750000"
 .Yrange "38.844750000", "38.973375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_547"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-20.194125000"
 .Yrange "37.172625000", "38.973375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_548"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.331625000", "1.029000000"
 .Yrange "38.844750000", "38.973375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_549"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.413500000", "-31.255875000"
 .Yrange "37.944375000", "38.844750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_550"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-6.559875000", "1.029000000"
 .Yrange "38.201625000", "38.844750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_551"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-24.052875000"
 .Yrange "37.944375000", "38.201625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_552"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.273625000"
 .Yrange "38.073000000", "38.201625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_553"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.016375000", "1.029000000"
 .Yrange "38.073000000", "38.201625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_554"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "17.621625000"
 .Yrange "37.172625000", "38.201625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_555"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.145000000"
 .Yrange "37.687125000", "38.073000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_556"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-4.887750000", "0.900375000"
 .Yrange "37.944375000", "38.073000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_557"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.011250000", "-24.052875000"
 .Yrange "37.815750000", "37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_558"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-4.501875000", "-0.643125000"
 .Yrange "37.687125000", "37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_559"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.882625000", "-24.052875000"
 .Yrange "37.558500000", "37.815750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_560"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.016375000"
 .Yrange "37.172625000", "37.687125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_561"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-4.501875000", "-3.987375000"
 .Yrange "37.558500000", "37.687125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_562"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.472875000", "-0.643125000"
 .Yrange "37.429875000", "37.687125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_563"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.011250000", "-24.052875000"
 .Yrange "37.172625000", "37.558500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_564"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-4.373250000", "-4.116000000"
 .Yrange "37.429875000", "37.558500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_565"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-0.643125000"
 .Yrange "37.044000000", "37.429875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_566"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.011250000", "-20.194125000"
 .Yrange "36.143625000", "37.172625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_567"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.402250000"
 .Yrange "36.786750000", "37.172625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_568"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.621625000"
 .Yrange "36.272250000", "37.172625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_569"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.858750000", "-0.643125000"
 .Yrange "36.915375000", "37.044000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_570"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-4.244625000", "-0.643125000"
 .Yrange "36.529500000", "36.915375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_571"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.788125000"
 .Yrange "36.658125000", "36.786750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_572"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.145000000", "-4.887750000"
 .Yrange "36.658125000", "36.786750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_573"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-5.659500000"
 .Yrange "36.400875000", "36.658125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_574"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.145000000", "-4.759125000"
 .Yrange "36.529500000", "36.658125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_575"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.530875000", "-4.759125000"
 .Yrange "36.400875000", "36.529500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer9()
With Brick
 .Reset
 .Name "Pattern_576"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.987375000", "-0.643125000"
 .Yrange "36.143625000", "36.529500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_577"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-8.360625000", "-4.759125000"
 .Yrange "36.272250000", "36.400875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_578"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-10.290000000", "-4.244625000"
 .Yrange "36.015000000", "36.272250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_579"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "19.551000000"
 .Yrange "36.015000000", "36.272250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_580"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.252125000", "23.281125000"
 .Yrange "36.143625000", "36.272250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_581"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.882625000", "-20.194125000"
 .Yrange "36.015000000", "36.143625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_582"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.987375000", "-0.771750000"
 .Yrange "36.015000000", "36.143625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_583"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "23.281125000"
 .Yrange "35.243250000", "36.143625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_584"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-20.194125000"
 .Yrange "35.243250000", "36.015000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_585"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-10.290000000", "-2.572500000"
 .Yrange "35.243250000", "36.015000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_586"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.692250000", "19.551000000"
 .Yrange "34.342875000", "36.015000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_587"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-16.464000000"
 .Yrange "35.114625000", "35.243250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_588"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.190375000", "-1.672125000"
 .Yrange "35.114625000", "35.243250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_589"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "23.281125000"
 .Yrange "34.342875000", "35.243250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_590"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.310125000", "-16.464000000"
 .Yrange "34.986000000", "35.114625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_591"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.190375000", "-6.302625000"
 .Yrange "34.986000000", "35.114625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_592"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.659500000", "-1.672125000"
 .Yrange "33.571125000", "35.114625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_593"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-16.464000000"
 .Yrange "31.641750000", "34.986000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_594"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.190375000", "-6.431250000"
 .Yrange "34.085625000", "34.986000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_595"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.692250000", "24.181500000"
 .Yrange "34.214250000", "34.342875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_596"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "15.820875000", "24.181500000"
 .Yrange "34.085625000", "34.214250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_597"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.190375000", "-8.232000000"
 .Yrange "33.571125000", "34.085625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_598"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "24.181500000"
 .Yrange "33.571125000", "34.085625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_599"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-8.232000000"
 .Yrange "33.442500000", "33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_600"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.659500000", "-1.414875000"
 .Yrange "33.442500000", "33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_601"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.286250000", "-1.029000000"
 .Yrange "33.442500000", "33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_602"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.750250000"
 .Yrange "33.442500000", "33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_603"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.136125000", "24.181500000"
 .Yrange "33.313875000", "33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_604"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.873750000", "40.645500000"
 .Yrange "33.442500000", "33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_605"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-8.232000000"
 .Yrange "33.313875000", "33.442500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_606"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-5.659500000", "-0.771750000"
 .Yrange "33.313875000", "33.442500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_607"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.663250000", "17.878875000"
 .Yrange "33.313875000", "33.442500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_608"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.745125000", "40.902750000"
 .Yrange "32.542125000", "33.442500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_609"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-9.132375000"
 .Yrange "31.770375000", "33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_610"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-0.643125000"
 .Yrange "32.542125000", "33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_611"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.878875000"
 .Yrange "33.056625000", "33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_612"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.650625000", "22.380750000"
 .Yrange "33.056625000", "33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_613"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "18.007500000"
 .Yrange "32.928000000", "33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_614"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.650625000", "19.036500000"
 .Yrange "32.799375000", "33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_615"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.551000000", "22.380750000"
 .Yrange "32.799375000", "33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_616"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "18.136125000"
 .Yrange "32.670750000", "32.928000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_617"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.422375000", "22.380750000"
 .Yrange "32.670750000", "32.799375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_618"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "18.007500000"
 .Yrange "32.542125000", "32.670750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_619"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.293750000", "22.380750000"
 .Yrange "32.284875000", "32.670750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_620"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-0.771750000"
 .Yrange "32.413500000", "32.542125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_621"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.621625000"
 .Yrange "32.156250000", "32.542125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_622"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "40.902750000"
 .Yrange "31.641750000", "32.542125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_623"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-2.572500000"
 .Yrange "31.641750000", "32.413500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_624"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-2.443875000", "-1.414875000"
 .Yrange "32.284875000", "32.413500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_625"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.907875000", "22.380750000"
 .Yrange "31.899000000", "32.284875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_626"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.364375000"
 .Yrange "32.027625000", "32.156250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_627"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.493000000"
 .Yrange "31.899000000", "32.027625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_628"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.007500000", "18.393375000"
 .Yrange "31.899000000", "32.027625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_629"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.621625000"
 .Yrange "31.770375000", "31.899000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_630"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "18.393375000"
 .Yrange "31.770375000", "31.899000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_631"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.165125000", "22.380750000"
 .Yrange "31.641750000", "31.899000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_632"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-9.132375000"
 .Yrange "31.641750000", "31.770375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_633"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "18.393375000"
 .Yrange "31.641750000", "31.770375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_634"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-9.132375000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_635"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.003750000", "-7.717500000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_636"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.588875000", "-7.460250000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_637"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-2.701125000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_638"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.862500000", "13.119750000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_639"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "13.505625000", "18.393375000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer10()
With Brick
 .Reset
 .Name "Pattern_640"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.522000000", "18.779250000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_641"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.036500000", "22.380750000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_642"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "42.703500000"
 .Yrange "31.384500000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_643"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "45.404625000", "46.433625000"
 .Yrange "31.513125000", "31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_644"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-7.331625000"
 .Yrange "31.384500000", "31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_645"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-2.829750000"
 .Yrange "31.384500000", "31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_646"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.862500000", "18.779250000"
 .Yrange "31.255875000", "31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_647"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.165125000", "22.380750000"
 .Yrange "31.384500000", "31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_648"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "45.276000000", "46.433625000"
 .Yrange "30.612750000", "31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_649"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-7.203000000"
 .Yrange "30.484125000", "31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_650"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.907875000", "20.451375000"
 .Yrange "31.255875000", "31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_651"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.844750000", "42.703500000"
 .Yrange "29.712375000", "31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_652"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.862500000", "20.451375000"
 .Yrange "30.612750000", "31.255875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_653"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.862500000", "21.480375000"
 .Yrange "30.484125000", "30.612750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_654"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "43.475250000", "46.433625000"
 .Yrange "29.841000000", "30.612750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_655"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.293750000"
 .Yrange "30.226875000", "30.484125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_656"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.036500000", "-7.203000000"
 .Yrange "29.712375000", "30.484125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_657"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "13.891500000", "16.849875000"
 .Yrange "29.712375000", "30.484125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_658"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.364375000", "21.480375000"
 .Yrange "28.940625000", "30.484125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_659"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.422375000"
 .Yrange "30.098250000", "30.226875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_660"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.551000000"
 .Yrange "29.969625000", "30.098250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_661"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-20.194125000"
 .Yrange "29.712375000", "29.969625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_662"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.065500000", "-19.936875000"
 .Yrange "29.712375000", "29.841000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_663"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "43.346625000", "46.562250000"
 .Yrange "29.712375000", "29.841000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_664"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-19.808250000"
 .Yrange "29.583750000", "29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_665"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.036500000", "-7.331625000"
 .Yrange "29.583750000", "29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_666"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "13.891500000", "16.721250000"
 .Yrange "29.583750000", "29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_667"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "26.110875000"
 .Yrange "28.040250000", "29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_668"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.844750000", "47.334000000"
 .Yrange "29.583750000", "29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_669"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-19.679625000"
 .Yrange "28.812000000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_670"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.907875000", "-18.779250000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_671"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.264750000", "-16.464000000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_672"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.335375000", "-10.933125000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_673"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "13.891500000", "15.049125000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_674"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.464000000", "16.592625000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_675"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.844750000", "38.973375000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_676"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.616500000", "47.334000000"
 .Yrange "29.455125000", "29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_677"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.136125000", "-16.464000000"
 .Yrange "29.197875000", "29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_678"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.206750000", "-11.061750000"
 .Yrange "28.683375000", "29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_679"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "13.891500000", "14.920500000"
 .Yrange "28.812000000", "29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_680"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.745125000", "47.334000000"
 .Yrange "28.940625000", "29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_681"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.136125000", "-17.493000000"
 .Yrange "28.683375000", "29.197875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_682"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.493000000", "21.480375000"
 .Yrange "28.812000000", "28.940625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_683"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "39.616500000", "41.160000000"
 .Yrange "28.812000000", "28.940625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_684"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.417250000", "47.334000000"
 .Yrange "28.683375000", "28.940625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_685"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-19.422375000"
 .Yrange "28.683375000", "28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_686"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "13.891500000", "15.049125000"
 .Yrange "28.683375000", "28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_687"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.493000000", "22.380750000"
 .Yrange "28.683375000", "28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_688"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "41.160000000"
 .Yrange "28.297500000", "28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_689"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-19.293750000"
 .Yrange "28.297500000", "28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_690"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.206750000", "-16.078125000"
 .Yrange "28.554750000", "28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_691"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.949500000", "-11.061750000"
 .Yrange "28.554750000", "28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_692"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.293750000", "22.380750000"
 .Yrange "28.040250000", "28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_693"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.674500000", "45.661875000"
 .Yrange "28.554750000", "28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_694"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.820875000", "-11.061750000"
 .Yrange "28.426125000", "28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_695"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.803125000", "45.533250000"
 .Yrange "28.426125000", "28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_696"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.592625000", "-11.061750000"
 .Yrange "28.297500000", "28.426125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_697"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.803125000", "42.317625000"
 .Yrange "28.297500000", "28.426125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_698"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.703500000", "45.533250000"
 .Yrange "28.297500000", "28.426125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_699"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-19.422375000"
 .Yrange "28.168875000", "28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_700"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-11.061750000"
 .Yrange "27.525750000", "28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_701"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "41.288625000"
 .Yrange "28.040250000", "28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_702"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.931750000", "42.189000000"
 .Yrange "28.168875000", "28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_703"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.832125000", "45.533250000"
 .Yrange "28.168875000", "28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer11()
With Brick
 .Reset
 .Name "Pattern_704"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-20.194125000"
 .Yrange "27.397125000", "28.168875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_705"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.574875000", "45.533250000"
 .Yrange "27.783000000", "28.168875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_706"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.293750000", "26.110875000"
 .Yrange "26.882625000", "28.040250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_707"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "41.160000000"
 .Yrange "27.911625000", "28.040250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_708"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "40.902750000"
 .Yrange "27.654375000", "27.911625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_709"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.189000000", "45.533250000"
 .Yrange "27.654375000", "27.783000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_710"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "40.516875000"
 .Yrange "27.397125000", "27.654375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_711"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.060375000", "45.533250000"
 .Yrange "27.268500000", "27.654375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_712"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-11.061750000"
 .Yrange "26.882625000", "27.525750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_713"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.288625000", "41.417250000"
 .Yrange "27.397125000", "27.525750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_714"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-21.094500000"
 .Yrange "27.139875000", "27.397125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_715"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "40.645500000"
 .Yrange "27.139875000", "27.397125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_716"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "41.160000000", "41.545875000"
 .Yrange "27.268500000", "27.397125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_717"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.774125000", "41.674500000"
 .Yrange "27.139875000", "27.268500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_718"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.189000000", "45.533250000"
 .Yrange "27.139875000", "27.268500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_719"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-20.965875000"
 .Yrange "27.011250000", "27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_720"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.422375000", "-18.907875000"
 .Yrange "26.625375000", "27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_721"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.143625000", "41.803125000"
 .Yrange "27.011250000", "27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_722"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.317625000", "45.533250000"
 .Yrange "26.882625000", "27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_723"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-20.708625000"
 .Yrange "26.110875000", "27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_724"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "41.931750000"
 .Yrange "26.882625000", "27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_725"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.235750000", "-11.061750000"
 .Yrange "25.982250000", "26.882625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_726"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "26.110875000"
 .Yrange "26.110875000", "26.882625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_727"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "42.060375000"
 .Yrange "26.625375000", "26.882625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_728"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.317625000", "43.732500000"
 .Yrange "26.754000000", "26.882625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_729"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.189000000", "43.603875000"
 .Yrange "26.625375000", "26.754000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_730"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-18.907875000"
 .Yrange "26.110875000", "26.625375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_731"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "43.732500000"
 .Yrange "26.239500000", "26.625375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_732"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "43.603875000"
 .Yrange "26.110875000", "26.239500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_733"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-17.878875000"
 .Yrange "25.081875000", "26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_734"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "29.712375000"
 .Yrange "25.982250000", "26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_735"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.243250000", "44.504250000"
 .Yrange "25.982250000", "26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_736"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-14.534625000"
 .Yrange "25.853625000", "25.982250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_737"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "29.712375000"
 .Yrange "22.380750000", "25.982250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_738"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.114625000", "40.002375000"
 .Yrange "24.953250000", "25.982250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_739"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.774125000", "44.504250000"
 .Yrange "24.181500000", "25.982250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_740"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-14.663250000"
 .Yrange "25.725000000", "25.853625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_741"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-14.791875000"
 .Yrange "25.596375000", "25.725000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_742"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-14.663250000"
 .Yrange "25.339125000", "25.596375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_743"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-14.791875000"
 .Yrange "25.210500000", "25.339125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_744"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.750250000", "-14.791875000"
 .Yrange "25.081875000", "25.210500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_745"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-14.663250000"
 .Yrange "24.181500000", "25.081875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_746"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.114625000", "38.073000000"
 .Yrange "24.181500000", "24.953250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_747"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-34.342875000", "-33.185250000"
 .Yrange "23.281125000", "24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_748"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-12.991125000"
 .Yrange "24.052875000", "24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_749"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "38.073000000"
 .Yrange "24.052875000", "24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_750"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.774125000", "45.533250000"
 .Yrange "24.052875000", "24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_751"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.911625000", "-22.123500000"
 .Yrange "22.380750000", "24.052875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_752"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-12.991125000"
 .Yrange "20.580000000", "24.052875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_753"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "37.172625000"
 .Yrange "22.380750000", "24.052875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_754"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.446250000", "45.533250000"
 .Yrange "23.924250000", "24.052875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_755"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.574875000", "45.533250000"
 .Yrange "23.152500000", "23.924250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_756"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.185250000"
 .Yrange "22.380750000", "23.281125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_757"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.574875000", "45.404625000"
 .Yrange "23.023875000", "23.152500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_758"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.574875000", "43.732500000"
 .Yrange "22.252125000", "23.023875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_759"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-31.384500000"
 .Yrange "22.252125000", "22.380750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_760"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-22.123500000"
 .Yrange "22.123500000", "22.380750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_761"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.331625000", "-7.203000000"
 .Yrange "22.252125000", "22.380750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_762"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.074375000", "-3.601500000"
 .Yrange "22.252125000", "22.380750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_763"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "38.973375000"
 .Yrange "22.252125000", "22.380750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_764"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.143625000", "-31.255875000"
 .Yrange "22.123500000", "22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_765"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "-3.601500000"
 .Yrange "18.650625000", "22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_766"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "39.102000000"
 .Yrange "22.123500000", "22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_767"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.703500000", "43.603875000"
 .Yrange "22.123500000", "22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer12()
With Brick
 .Reset
 .Name "Pattern_768"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-31.255875000"
 .Yrange "20.580000000", "22.123500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_769"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-25.725000000"
 .Yrange "21.480375000", "22.123500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_770"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "39.102000000"
 .Yrange "21.351750000", "22.123500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_771"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.484125000", "-25.725000000"
 .Yrange "21.351750000", "21.480375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_772"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-30.612750000", "-25.725000000"
 .Yrange "20.580000000", "21.351750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_773"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.011250000"
 .Yrange "20.837250000", "21.351750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_774"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "27.268500000", "39.102000000"
 .Yrange "20.451375000", "21.351750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_775"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "26.110875000"
 .Yrange "20.580000000", "20.837250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_776"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-25.725000000"
 .Yrange "20.451375000", "20.580000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_777"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-11.061750000"
 .Yrange "20.451375000", "20.580000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_778"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "26.496750000"
 .Yrange "19.679625000", "20.580000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_779"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-25.853625000"
 .Yrange "20.322750000", "20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_780"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.322750000", "-11.061750000"
 .Yrange "20.322750000", "20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_781"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "27.397125000", "38.973375000"
 .Yrange "20.322750000", "20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_782"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-34.342875000", "-26.754000000"
 .Yrange "19.679625000", "20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_783"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-11.061750000"
 .Yrange "18.650625000", "20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_784"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.297500000", "29.712375000"
 .Yrange "19.936875000", "20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_785"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.969625000", "35.371875000"
 .Yrange "19.936875000", "20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_786"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.297500000", "28.812000000"
 .Yrange "19.808250000", "19.936875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_787"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.841000000", "35.371875000"
 .Yrange "19.551000000", "19.936875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_788"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.297500000", "28.940625000"
 .Yrange "19.551000000", "19.808250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_789"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-34.342875000", "-32.799375000"
 .Yrange "19.551000000", "19.679625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_790"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.670750000", "-26.754000000"
 .Yrange "19.422375000", "19.679625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_791"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "26.625375000"
 .Yrange "19.551000000", "19.679625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_792"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-32.928000000"
 .Yrange "19.165125000", "19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_793"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "27.011250000"
 .Yrange "18.907875000", "19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_794"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.297500000", "28.812000000"
 .Yrange "19.422375000", "19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_795"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.969625000", "35.371875000"
 .Yrange "19.422375000", "19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_796"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.156250000", "-28.683375000"
 .Yrange "19.165125000", "19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_797"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.355500000", "35.371875000"
 .Yrange "19.165125000", "19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_798"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-32.799375000"
 .Yrange "19.036500000", "19.165125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_799"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.156250000", "-31.770375000"
 .Yrange "18.907875000", "19.165125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_800"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.384500000", "-28.683375000"
 .Yrange "19.036500000", "19.165125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_801"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.712375000", "35.371875000"
 .Yrange "19.036500000", "19.165125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_802"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-32.670750000"
 .Yrange "18.650625000", "19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_803"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.255875000", "-28.683375000"
 .Yrange "18.907875000", "19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_804"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "35.371875000"
 .Yrange "18.907875000", "19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_805"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.384500000", "-28.683375000"
 .Yrange "18.779250000", "18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_806"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "26.110875000"
 .Yrange "18.007500000", "18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_807"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "35.371875000"
 .Yrange "18.264750000", "18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_808"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.683375000"
 .Yrange "18.393375000", "18.779250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_809"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.185250000"
 .Yrange "18.264750000", "18.650625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_810"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-3.601500000"
 .Yrange "16.592625000", "18.650625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_811"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.899000000", "-28.683375000"
 .Yrange "18.007500000", "18.393375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_812"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.313875000"
 .Yrange "18.136125000", "18.264750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_813"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "35.371875000"
 .Yrange "18.136125000", "18.264750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_814"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.442500000"
 .Yrange "18.007500000", "18.136125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_815"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-32.928000000", "-32.413500000"
 .Yrange "17.878875000", "18.136125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_816"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "35.371875000"
 .Yrange "17.493000000", "18.136125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_817"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.313875000"
 .Yrange "17.878875000", "18.007500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_818"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.770375000", "-28.683375000"
 .Yrange "17.621625000", "18.007500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_819"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "25.210500000"
 .Yrange "17.878875000", "18.007500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_820"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-32.413500000"
 .Yrange "17.750250000", "17.878875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_821"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "25.081875000"
 .Yrange "17.750250000", "17.878875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_822"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-37.815750000"
 .Yrange "17.621625000", "17.750250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_823"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.687125000", "-32.413500000"
 .Yrange "17.621625000", "17.750250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_824"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "25.210500000"
 .Yrange "17.621625000", "17.750250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_825"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "27.525750000"
 .Yrange "17.235750000", "17.750250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_826"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-32.027625000"
 .Yrange "17.235750000", "17.621625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_827"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.641750000", "-28.683375000"
 .Yrange "17.493000000", "17.621625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_828"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "25.596375000"
 .Yrange "16.849875000", "17.621625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_829"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.899000000", "-30.484125000"
 .Yrange "17.235750000", "17.493000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_830"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.197875000", "35.371875000"
 .Yrange "16.849875000", "17.493000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_831"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-30.484125000"
 .Yrange "16.721250000", "17.235750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer13()
With Brick
 .Reset
 .Name "Pattern_832"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.982250000", "27.525750000"
 .Yrange "17.107125000", "17.235750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_833"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "27.525750000"
 .Yrange "16.721250000", "17.107125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_834"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "25.596375000"
 .Yrange "16.721250000", "16.849875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_835"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.069250000", "35.371875000"
 .Yrange "16.721250000", "16.849875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_836"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.073000000", "-29.455125000"
 .Yrange "16.592625000", "16.721250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_837"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "28.426125000"
 .Yrange "15.820875000", "16.721250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_838"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.197875000", "35.243250000"
 .Yrange "16.592625000", "16.721250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_839"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.172625000", "-34.085625000"
 .Yrange "15.692250000", "16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_840"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-29.583750000"
 .Yrange "16.464000000", "16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_841"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-3.601500000"
 .Yrange "16.464000000", "16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_842"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "31.641750000"
 .Yrange "16.464000000", "16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_843"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "35.114625000"
 .Yrange "16.464000000", "16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_844"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-29.583750000"
 .Yrange "16.335375000", "16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_845"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-3.601500000"
 .Yrange "15.049125000", "16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_846"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "31.513125000"
 .Yrange "16.335375000", "16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_847"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-29.583750000"
 .Yrange "15.049125000", "16.335375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_848"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "31.513125000"
 .Yrange "16.206750000", "16.335375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_849"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.554750000", "31.513125000"
 .Yrange "16.078125000", "16.206750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_850"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.513125000"
 .Yrange "15.949500000", "16.078125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_851"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.554750000", "31.513125000"
 .Yrange "15.820875000", "15.949500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_852"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "31.513125000"
 .Yrange "15.049125000", "15.820875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_853"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.172625000", "-34.214250000"
 .Yrange "15.563625000", "15.692250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_854"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.172625000", "-36.015000000"
 .Yrange "14.920500000", "15.563625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_855"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-29.455125000"
 .Yrange "14.920500000", "15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_856"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-28.683375000"
 .Yrange "14.920500000", "15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_857"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-3.601500000"
 .Yrange "14.920500000", "15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_858"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "3.730125000"
 .Yrange "14.920500000", "15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_859"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "14.920500000"
 .Yrange "14.920500000", "15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_860"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "31.641750000"
 .Yrange "14.920500000", "15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_861"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-33.313875000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_862"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.641750000", "-28.683375000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_863"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-14.663250000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_864"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.576250000", "-11.447625000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_865"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.319000000", "3.858750000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_866"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.663250000", "24.181500000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_867"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.310125000", "24.438750000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_868"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.725000000", "33.442500000"
 .Yrange "14.791875000", "14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_869"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.683375000"
 .Yrange "13.891500000", "14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_870"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.190375000", "3.858750000"
 .Yrange "7.588875000", "14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_871"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "24.181500000"
 .Yrange "12.991125000", "14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_872"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "33.442500000"
 .Yrange "11.319000000", "14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_873"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-30.355500000"
 .Yrange "13.762875000", "13.891500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_874"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-30.484125000"
 .Yrange "12.991125000", "13.762875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_875"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "20.580000000"
 .Yrange "12.862500000", "12.991125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_876"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "20.451375000"
 .Yrange "11.319000000", "12.862500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_877"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "20.451375000"
 .Yrange "11.061750000", "11.319000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_878"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "35.371875000"
 .Yrange "11.061750000", "11.319000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_879"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "18.650625000"
 .Yrange "9.775500000", "11.061750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_880"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "35.371875000"
 .Yrange "10.933125000", "11.061750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_881"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "35.371875000"
 .Yrange "10.290000000", "10.933125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_882"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "36.143625000"
 .Yrange "9.261000000", "10.290000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_883"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "18.522000000"
 .Yrange "8.746500000", "9.775500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_884"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "31.513125000"
 .Yrange "7.331625000", "9.261000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_885"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.143625000"
 .Yrange "9.132375000", "9.261000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_886"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.272250000"
 .Yrange "8.489250000", "9.132375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_887"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "18.650625000"
 .Yrange "7.588875000", "8.746500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_888"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "38.073000000"
 .Yrange "8.360625000", "8.489250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_889"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.774125000", "41.803125000"
 .Yrange "8.360625000", "8.489250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_890"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.214250000", "38.073000000"
 .Yrange "6.688500000", "8.360625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_891"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.774125000", "41.931750000"
 .Yrange "7.588875000", "8.360625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_892"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-11.190375000", "22.380750000"
 .Yrange "7.331625000", "7.588875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_893"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.844750000", "41.931750000"
 .Yrange "6.688500000", "7.588875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_894"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "22.380750000"
 .Yrange "5.402250000", "7.331625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_895"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.214250000", "38.201625000"
 .Yrange "6.559875000", "6.688500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer14()
With Brick
 .Reset
 .Name "Pattern_896"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.587500000", "41.931750000"
 .Yrange "6.559875000", "6.688500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_897"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "42.317625000", "42.446250000"
 .Yrange "6.559875000", "6.688500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_898"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.214250000", "42.703500000"
 .Yrange "6.431250000", "6.559875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_899"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.114625000", "42.703500000"
 .Yrange "5.788125000", "6.431250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_900"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "35.114625000", "36.529500000"
 .Yrange "5.659500000", "5.788125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_901"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.658125000", "42.703500000"
 .Yrange "5.530875000", "5.788125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_902"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.400875000"
 .Yrange "5.273625000", "5.659500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_903"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.786750000", "42.703500000"
 .Yrange "5.402250000", "5.530875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_904"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "-1.672125000"
 .Yrange "4.630500000", "5.402250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_905"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "22.380750000"
 .Yrange "3.730125000", "5.402250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_906"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.172625000", "40.902750000"
 .Yrange "5.273625000", "5.402250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_907"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.529500000"
 .Yrange "5.145000000", "5.273625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_908"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.172625000", "37.944375000"
 .Yrange "5.145000000", "5.273625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_909"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.073000000", "40.902750000"
 .Yrange "5.016375000", "5.273625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_910"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.658125000"
 .Yrange "4.759125000", "5.145000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_911"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.172625000", "37.558500000"
 .Yrange "5.016375000", "5.145000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_912"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "38.201625000", "40.902750000"
 .Yrange "4.887750000", "5.016375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_913"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "40.902750000"
 .Yrange "4.630500000", "4.887750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_914"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.272250000"
 .Yrange "4.630500000", "4.759125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_915"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "-1.929375000"
 .Yrange "4.501875000", "4.630500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_916"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.143625000"
 .Yrange "4.244625000", "4.630500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_917"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.815750000", "40.902750000"
 .Yrange "4.501875000", "4.630500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_918"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-7.460250000", "-3.601500000"
 .Yrange "3.730125000", "4.501875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_919"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.429875000", "40.902750000"
 .Yrange "4.244625000", "4.501875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_920"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "35.886375000"
 .Yrange "4.116000000", "4.244625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_921"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.529500000", "36.915375000"
 .Yrange "3.987375000", "4.244625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_922"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.558500000", "40.902750000"
 .Yrange "3.987375000", "4.244625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_923"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.015000000"
 .Yrange "3.987375000", "4.116000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_924"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.915375000"
 .Yrange "3.730125000", "3.987375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_925"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.687125000", "40.902750000"
 .Yrange "3.601500000", "3.987375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_926"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.663250000", "-2.572500000"
 .Yrange "3.601500000", "3.730125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_927"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "22.252125000"
 .Yrange "3.601500000", "3.730125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_928"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "37.429875000"
 .Yrange "3.472875000", "3.730125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_929"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-2.572500000"
 .Yrange "3.472875000", "3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_930"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "3.858750000"
 .Yrange "2.701125000", "3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_931"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.630500000", "14.920500000"
 .Yrange "1.800750000", "3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_932"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.815750000", "39.102000000"
 .Yrange "3.472875000", "3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_933"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-2.572500000"
 .Yrange "3.344250000", "3.472875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_934"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "39.102000000"
 .Yrange "2.958375000", "3.472875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_935"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-2.572500000"
 .Yrange "1.929375000", "3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_936"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "39.873750000"
 .Yrange "2.829750000", "2.958375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_937"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.513125000", "40.002375000"
 .Yrange "2.701125000", "2.829750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_938"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "1.929375000"
 .Yrange "1.929375000", "2.701125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_939"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.284875000", "35.371875000"
 .Yrange "1.800750000", "2.701125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_940"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "40.002375000"
 .Yrange "1.029000000", "2.701125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_941"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-1.672125000"
 .Yrange "0.900375000", "1.929375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_942"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.900375000", "1.929375000"
 .Yrange "1.800750000", "1.929375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_943"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.402250000", "14.920500000"
 .Yrange "1.029000000", "1.800750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_944"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.284875000", "33.442500000"
 .Yrange "0.900375000", "1.800750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_945"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-37.815750000"
 .Yrange "0.128625000", "1.029000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_946"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "14.920500000"
 .Yrange "-0.771750000", "1.029000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_947"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "40.902750000"
 .Yrange "0.771750000", "1.029000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_948"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-1.800750000"
 .Yrange "0.771750000", "0.900375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_949"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.413500000", "33.313875000"
 .Yrange "0.771750000", "0.900375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_950"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-3.601500000"
 .Yrange "-0.900375000", "0.771750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_951"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "40.902750000"
 .Yrange "-0.000000000", "0.771750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_952"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.645500000", "-40.516875000"
 .Yrange "0.128625000", "0.257250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_953"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.774125000", "-37.815750000"
 .Yrange "-0.000000000", "0.128625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_954"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.815750000"
 .Yrange "-0.771750000", "-0.000000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_955"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "37.944375000", "39.102000000"
 .Yrange "-0.900375000", "-0.000000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_956"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "40.645500000", "40.774125000"
 .Yrange "-0.128625000", "-0.000000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_957"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-36.015000000"
 .Yrange "-0.900375000", "-0.771750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_958"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-32.284875000"
 .Yrange "-0.900375000", "-0.771750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_959"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.800750000", "14.920500000"
 .Yrange "-0.900375000", "-0.771750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer15()
With Brick
 .Reset
 .Name "Pattern_960"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.002375000", "-36.015000000"
 .Yrange "-2.572500000", "-0.900375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_961"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-32.156250000"
 .Yrange "-1.543500000", "-0.900375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_962"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-5.402250000"
 .Yrange "-1.672125000", "-0.900375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_963"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.672125000", "14.920500000"
 .Yrange "-1.800750000", "-0.900375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_964"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-32.156250000"
 .Yrange "-1.672125000", "-1.543500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_965"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-32.156250000"
 .Yrange "-2.572500000", "-1.672125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_966"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-4.501875000"
 .Yrange "-3.472875000", "-1.672125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_967"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.800750000", "-0.900375000"
 .Yrange "-1.800750000", "-1.672125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_968"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.800750000", "-0.771750000"
 .Yrange "-1.929375000", "-1.800750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_969"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.800750000", "14.920500000"
 .Yrange "-1.929375000", "-1.800750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_970"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-1.800750000", "-0.643125000"
 .Yrange "-2.572500000", "-1.929375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_971"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.701125000", "14.920500000"
 .Yrange "-3.601500000", "-1.929375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_972"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.002375000", "-31.513125000"
 .Yrange "-2.701125000", "-2.572500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_973"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-0.643125000"
 .Yrange "-3.344250000", "-2.572500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_974"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-31.384500000"
 .Yrange "-2.829750000", "-2.701125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_975"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-31.255875000"
 .Yrange "-3.472875000", "-2.829750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_976"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.223125000", "-20.965875000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_977"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-20.065500000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_978"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.551000000", "-19.036500000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_979"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.522000000", "-18.136125000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_980"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-17.364375000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_981"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.592625000", "-16.335375000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_982"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.692250000", "-15.435000000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_983"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-0.771750000"
 .Yrange "-3.472875000", "-3.344250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_984"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.815750000"
 .Yrange "-3.601500000", "-3.472875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_985"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.429875000", "-31.255875000"
 .Yrange "-3.601500000", "-3.472875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_986"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.737625000", "-21.480375000"
 .Yrange "-3.601500000", "-3.472875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_987"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.223125000", "0.900375000"
 .Yrange "-3.601500000", "-3.472875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_988"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.687125000"
 .Yrange "-3.730125000", "-3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_989"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.301250000", "-31.255875000"
 .Yrange "-3.730125000", "-3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_990"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.380750000", "1.029000000"
 .Yrange "-3.858750000", "-3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_991"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.701125000", "15.049125000"
 .Yrange "-3.730125000", "-3.601500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_992"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.558500000"
 .Yrange "-3.987375000", "-3.730125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_993"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.915375000", "-33.185250000"
 .Yrange "-3.858750000", "-3.730125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_994"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.460250000"
 .Yrange "-4.501875000", "-3.730125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_995"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.915375000", "-36.143625000"
 .Yrange "-3.987375000", "-3.858750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_996"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.015000000", "-33.185250000"
 .Yrange "-4.116000000", "-3.858750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_997"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "1.029000000"
 .Yrange "-5.402250000", "-3.858750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_998"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.429875000"
 .Yrange "-4.116000000", "-3.987375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_999"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.915375000", "-36.529500000"
 .Yrange "-4.116000000", "-3.987375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1000"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.301250000"
 .Yrange "-4.373250000", "-4.116000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1001"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.886375000", "-33.185250000"
 .Yrange "-4.244625000", "-4.116000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1002"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.185250000"
 .Yrange "-4.759125000", "-4.244625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1003"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.815750000"
 .Yrange "-4.887750000", "-4.373250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1004"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.672125000", "7.460250000"
 .Yrange "-5.402250000", "-4.501875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1005"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.658125000", "-33.185250000"
 .Yrange "-5.145000000", "-4.759125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1006"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-38.073000000"
 .Yrange "-5.273625000", "-4.887750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1007"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.429875000", "-37.301250000"
 .Yrange "-5.016375000", "-4.887750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1008"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.558500000", "-37.172625000"
 .Yrange "-5.145000000", "-5.016375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1009"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-37.172625000"
 .Yrange "-5.273625000", "-5.145000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1010"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.529500000", "-33.185250000"
 .Yrange "-5.402250000", "-5.145000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1011"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.172625000"
 .Yrange "-5.402250000", "-5.273625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1012"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.703500000", "-36.786750000"
 .Yrange "-5.530875000", "-5.402250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1013"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.400875000", "-33.185250000"
 .Yrange "-5.530875000", "-5.402250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1014"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "7.460250000"
 .Yrange "-7.331625000", "-5.402250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1015"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-36.786750000"
 .Yrange "-5.659500000", "-5.530875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1016"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.400875000", "-33.313875000"
 .Yrange "-5.659500000", "-5.530875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1017"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-35.114625000"
 .Yrange "-5.788125000", "-5.659500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1018"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.703500000", "-35.114625000"
 .Yrange "-5.916750000", "-5.788125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1019"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-35.114625000"
 .Yrange "-6.302625000", "-5.916750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1020"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-34.085625000"
 .Yrange "-6.431250000", "-6.302625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1021"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.703500000", "-34.085625000"
 .Yrange "-6.559875000", "-6.431250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1022"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-38.716125000"
 .Yrange "-7.331625000", "-6.559875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1023"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-34.085625000"
 .Yrange "-8.232000000", "-6.559875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer16()
With Brick
 .Reset
 .Name "Pattern_1024"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-38.844750000"
 .Yrange "-7.460250000", "-7.331625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1025"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-29.583750000"
 .Yrange "-9.132375000", "-7.331625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1026"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "11.319000000"
 .Yrange "-7.460250000", "-7.331625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1027"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-40.645500000"
 .Yrange "-8.360625000", "-7.460250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1028"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.650625000", "-7.203000000"
 .Yrange "-10.933125000", "-7.460250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1029"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "11.319000000"
 .Yrange "-14.791875000", "-7.460250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1030"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-33.185250000"
 .Yrange "-8.489250000", "-8.232000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1031"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.674500000", "-40.645500000"
 .Yrange "-8.489250000", "-8.360625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1032"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-33.185250000"
 .Yrange "-9.132375000", "-8.489250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1033"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.272250000", "-29.583750000"
 .Yrange "-10.161375000", "-9.132375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1034"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.143625000", "-35.757750000"
 .Yrange "-10.290000000", "-10.161375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1035"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.371875000", "-29.583750000"
 .Yrange "-10.290000000", "-10.161375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1036"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.583750000"
 .Yrange "-10.804500000", "-10.290000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1037"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.455125000"
 .Yrange "-10.933125000", "-10.804500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1038"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-25.853625000"
 .Yrange "-11.061750000", "-10.933125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1039"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.322750000", "-7.203000000"
 .Yrange "-11.061750000", "-10.933125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1040"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-25.725000000"
 .Yrange "-11.190375000", "-11.061750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1041"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-7.203000000"
 .Yrange "-11.190375000", "-11.061750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1042"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-25.725000000"
 .Yrange "-14.663250000", "-11.190375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1043"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-14.663250000"
 .Yrange "-12.862500000", "-11.190375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1044"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-11.576250000", "-11.190375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1045"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-11.704875000", "-11.576250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1046"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-11.962125000", "-11.704875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1047"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-12.090750000", "-11.962125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1048"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-12.991125000", "-12.090750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1049"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-14.663250000"
 .Yrange "-14.534625000", "-12.862500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1050"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.484125000", "31.513125000"
 .Yrange "-12.991125000", "-12.862500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1051"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-13.119750000", "-12.991125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1052"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.355500000", "31.513125000"
 .Yrange "-13.891500000", "-12.991125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1053"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-13.891500000", "-13.119750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1054"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-14.148750000", "-13.891500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1055"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.513125000"
 .Yrange "-14.663250000", "-13.891500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1056"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-14.277375000", "-14.148750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1057"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-14.534625000", "-14.277375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1058"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-14.534625000"
 .Yrange "-14.663250000", "-14.534625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1059"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-14.663250000", "-14.534625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1060"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-25.596375000"
 .Yrange "-14.791875000", "-14.663250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1061"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-14.663250000"
 .Yrange "-14.791875000", "-14.663250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1062"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-14.920500000", "-14.663250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1063"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "14.920500000"
 .Yrange "-14.791875000", "-14.663250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1064"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.641750000"
 .Yrange "-14.791875000", "-14.663250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1065"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.313875000", "33.442500000"
 .Yrange "-14.791875000", "-14.663250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1066"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.442500000", "-14.791875000"
 .Yrange "-14.920500000", "-14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1067"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "15.049125000"
 .Yrange "-14.920500000", "-14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1068"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "33.442500000"
 .Yrange "-14.920500000", "-14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1069"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "36.015000000", "37.172625000"
 .Yrange "-15.435000000", "-14.791875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1070"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-33.313875000", "-33.185250000"
 .Yrange "-15.049125000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1071"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.641750000", "-16.464000000"
 .Yrange "-15.049125000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1072"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-15.049125000", "-14.920500000"
 .Yrange "-15.049125000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1073"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-15.177750000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1074"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-3.730125000", "-3.601500000"
 .Yrange "-15.049125000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1075"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "14.920500000"
 .Yrange "-16.464000000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1076"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.812000000", "28.940625000"
 .Yrange "-15.049125000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1077"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "33.442500000"
 .Yrange "-15.049125000", "-14.920500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1078"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-16.464000000"
 .Yrange "-15.692250000", "-15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1079"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "33.442500000"
 .Yrange "-16.464000000", "-15.049125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1080"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-15.435000000", "-15.177750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1081"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-15.692250000", "-15.435000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1082"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.471500000", "37.172625000"
 .Yrange "-15.563625000", "-15.435000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1083"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.342875000", "37.172625000"
 .Yrange "-15.692250000", "-15.563625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1084"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.554750000"
 .Yrange "-15.820875000", "-15.692250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1085"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.426125000", "-16.464000000"
 .Yrange "-16.592625000", "-15.692250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1086"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-15.949500000", "-15.692250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1087"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "34.214250000", "37.172625000"
 .Yrange "-16.464000000", "-15.692250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer17()
With Brick
 .Reset
 .Name "Pattern_1088"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-28.683375000"
 .Yrange "-16.206750000", "-15.820875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1089"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-16.206750000", "-15.949500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1090"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-29.455125000"
 .Yrange "-16.335375000", "-16.206750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1091"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-16.464000000", "-16.206750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1092"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-31.513125000", "-29.583750000"
 .Yrange "-16.464000000", "-16.335375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1093"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.197875000"
 .Yrange "-16.592625000", "-16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1094"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-16.721250000", "-16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1095"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "16.721250000"
 .Yrange "-18.522000000", "-16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1096"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "38.073000000"
 .Yrange "-16.592625000", "-16.464000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1097"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.069250000"
 .Yrange "-17.364375000", "-16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1098"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.525750000", "-25.725000000"
 .Yrange "-16.721250000", "-16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1099"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.596375000", "-20.194125000"
 .Yrange "-16.721250000", "-16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1100"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.393375000", "-18.136125000"
 .Yrange "-16.721250000", "-16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1101"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "30.355500000", "38.073000000"
 .Yrange "-17.364375000", "-16.592625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1102"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.397125000", "-25.725000000"
 .Yrange "-16.978500000", "-16.721250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1103"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.467750000", "-20.194125000"
 .Yrange "-17.621625000", "-16.721250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1104"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-16.849875000", "-16.721250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1105"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-18.264750000", "-16.849875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1106"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.397125000", "-25.853625000"
 .Yrange "-17.107125000", "-16.978500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1107"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.397125000", "-26.754000000"
 .Yrange "-17.621625000", "-17.107125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1108"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-28.683375000"
 .Yrange "-18.136125000", "-17.364375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1109"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.812000000", "31.770375000"
 .Yrange "-17.493000000", "-17.364375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1110"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.027625000", "38.073000000"
 .Yrange "-17.621625000", "-17.364375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1111"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.770375000"
 .Yrange "-17.878875000", "-17.493000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1112"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.210500000", "-20.194125000"
 .Yrange "-17.878875000", "-17.621625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1113"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.542125000", "36.143625000"
 .Yrange "-17.750250000", "-17.621625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1114"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.542125000", "33.313875000"
 .Yrange "-17.878875000", "-17.750250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1115"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.442500000", "36.143625000"
 .Yrange "-18.007500000", "-17.750250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1116"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-20.194125000"
 .Yrange "-18.779250000", "-17.878875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1117"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "32.027625000"
 .Yrange "-18.264750000", "-17.878875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1118"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.542125000", "33.056625000"
 .Yrange "-18.007500000", "-17.878875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1119"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.542125000", "32.928000000"
 .Yrange "-18.136125000", "-18.007500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1120"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.571125000", "36.143625000"
 .Yrange "-18.136125000", "-18.007500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1121"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.455125000"
 .Yrange "-18.264750000", "-18.136125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1122"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.313875000", "36.143625000"
 .Yrange "-18.264750000", "-18.136125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1123"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.583750000"
 .Yrange "-18.907875000", "-18.264750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1124"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.232000000"
 .Yrange "-18.522000000", "-18.264750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1125"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.899000000"
 .Yrange "-18.393375000", "-18.264750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1126"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.143625000"
 .Yrange "-18.650625000", "-18.264750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1127"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.513125000"
 .Yrange "-18.779250000", "-18.393375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1128"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-19.036500000", "-18.522000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1129"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.588875000"
 .Yrange "-18.650625000", "-18.522000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1130"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.717500000", "10.418625000"
 .Yrange "-18.650625000", "-18.522000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1131"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.721250000"
 .Yrange "-18.650625000", "-18.522000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1132"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.460250000"
 .Yrange "-18.779250000", "-18.650625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1133"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "16.721250000"
 .Yrange "-19.679625000", "-18.650625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1134"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.799375000", "36.143625000"
 .Yrange "-19.036500000", "-18.650625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1135"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.882625000", "-20.194125000"
 .Yrange "-18.907875000", "-18.779250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1136"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.331625000"
 .Yrange "-18.907875000", "-18.779250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1137"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.255875000"
 .Yrange "-19.293750000", "-18.779250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1138"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "32.156250000"
 .Yrange "-18.907875000", "-18.779250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1139"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.455125000"
 .Yrange "-19.036500000", "-18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1140"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.011250000", "-20.194125000"
 .Yrange "-19.422375000", "-18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1141"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.460250000"
 .Yrange "-19.036500000", "-18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1142"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.899000000", "32.284875000"
 .Yrange "-19.036500000", "-18.907875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1143"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-30.484125000"
 .Yrange "-19.293750000", "-19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1144"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-19.293750000", "-19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1145"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "6.688500000"
 .Yrange "-19.551000000", "-19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1146"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.513125000", "32.284875000"
 .Yrange "-19.165125000", "-19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1147"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "32.928000000", "36.143625000"
 .Yrange "-19.165125000", "-19.036500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1148"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "32.284875000"
 .Yrange "-19.293750000", "-19.165125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1149"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.056625000", "36.143625000"
 .Yrange "-19.293750000", "-19.165125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1150"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-30.098250000"
 .Yrange "-19.422375000", "-19.293750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1151"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.683375000", "-28.168875000"
 .Yrange "-19.422375000", "-19.293750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer18()
With Brick
 .Reset
 .Name "Pattern_1152"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.232000000"
 .Yrange "-19.551000000", "-19.293750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1153"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "32.670750000"
 .Yrange "-19.422375000", "-19.293750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1154"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.056625000", "36.272250000"
 .Yrange "-19.422375000", "-19.293750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1155"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.243250000", "-29.969625000"
 .Yrange "-20.194125000", "-19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1156"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.812000000", "-28.168875000"
 .Yrange "-19.679625000", "-19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1157"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.882625000", "-20.194125000"
 .Yrange "-19.551000000", "-19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1158"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "32.799375000"
 .Yrange "-19.551000000", "-19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1159"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.056625000", "36.143625000"
 .Yrange "-19.551000000", "-19.422375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1160"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.496750000", "-20.194125000"
 .Yrange "-20.322750000", "-19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1161"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-41.288625000", "-19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1162"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.460250000"
 .Yrange "-22.252125000", "-19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1163"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "34.342875000"
 .Yrange "-20.194125000", "-19.551000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1164"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-28.683375000", "-28.168875000"
 .Yrange "-19.808250000", "-19.679625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1165"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.721250000"
 .Yrange "-19.808250000", "-19.679625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1166"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-28.168875000"
 .Yrange "-20.322750000", "-19.808250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1167"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "16.721250000"
 .Yrange "-19.936875000", "-19.808250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1168"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.721250000"
 .Yrange "-20.194125000", "-19.936875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1169"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.815750000", "-37.558500000"
 .Yrange "-20.322750000", "-20.194125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1170"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-35.757750000", "-29.969625000"
 .Yrange "-20.322750000", "-20.194125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1171"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-27.525750000", "-27.397125000"
 .Yrange "-20.322750000", "-20.194125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1172"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.849875000"
 .Yrange "-20.322750000", "-20.194125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1173"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.065500000", "20.194125000"
 .Yrange "-20.322750000", "-20.194125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1174"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.496750000", "34.471500000"
 .Yrange "-20.322750000", "-20.194125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1175"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-27.268500000"
 .Yrange "-21.094500000", "-20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1176"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.496750000", "-20.322750000"
 .Yrange "-20.451375000", "-20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1177"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "20.451375000"
 .Yrange "-20.451375000", "-20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1178"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "35.371875000"
 .Yrange "-20.451375000", "-20.322750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1179"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-24.052875000"
 .Yrange "-20.708625000", "-20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1180"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.862500000", "20.451375000"
 .Yrange "-23.924250000", "-20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1181"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "30.612750000"
 .Yrange "-21.223125000", "-20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1182"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "35.371875000"
 .Yrange "-21.994875000", "-20.451375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1183"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-26.882625000", "-24.052875000"
 .Yrange "-21.094500000", "-20.708625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1184"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-24.052875000"
 .Yrange "-21.994875000", "-21.094500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1185"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "30.484125000"
 .Yrange "-21.351750000", "-21.223125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1186"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "28.940625000"
 .Yrange "-21.994875000", "-21.351750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1187"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.475250000", "-42.703500000"
 .Yrange "-22.123500000", "-21.994875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1188"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-22.123500000"
 .Yrange "-22.252125000", "-21.994875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1189"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.252125000", "28.940625000"
 .Yrange "-22.123500000", "-21.994875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1190"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "36.143625000"
 .Yrange "-22.123500000", "-21.994875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1191"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-42.574875000"
 .Yrange "-23.023875000", "-22.123500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1192"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "28.940625000"
 .Yrange "-22.252125000", "-22.123500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1193"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "36.272250000"
 .Yrange "-22.252125000", "-22.123500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1194"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.172625000", "-31.255875000"
 .Yrange "-23.924250000", "-22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1195"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.712375000", "-22.123500000"
 .Yrange "-25.853625000", "-22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1196"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "28.040250000"
 .Yrange "-23.924250000", "-22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1197"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "36.143625000"
 .Yrange "-23.152500000", "-22.252125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1198"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.574875000"
 .Yrange "-23.924250000", "-23.023875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1199"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "34.471500000"
 .Yrange "-23.281125000", "-23.152500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1200"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "33.185250000", "34.342875000"
 .Yrange "-24.181500000", "-23.281125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1201"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-40.774125000"
 .Yrange "-24.052875000", "-23.924250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1202"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-31.255875000"
 .Yrange "-24.181500000", "-23.924250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1203"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "12.862500000", "29.712375000"
 .Yrange "-24.181500000", "-23.924250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1204"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-40.645500000"
 .Yrange "-24.181500000", "-24.052875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1205"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-44.375625000", "-40.645500000"
 .Yrange "-25.467750000", "-24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1206"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-37.944375000", "-35.114625000"
 .Yrange "-24.824625000", "-24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1207"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "29.712375000"
 .Yrange "-25.081875000", "-24.181500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1208"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.073000000", "-35.114625000"
 .Yrange "-24.953250000", "-24.824625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1209"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-39.873750000", "-35.114625000"
 .Yrange "-25.081875000", "-24.953250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1210"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.002375000", "-35.114625000"
 .Yrange "-25.853625000", "-25.081875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1211"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "17.621625000"
 .Yrange "-25.596375000", "-25.081875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1212"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.878875000", "29.712375000"
 .Yrange "-25.982250000", "-25.081875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1213"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-44.504250000", "-40.645500000"
 .Yrange "-25.853625000", "-25.467750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1214"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.791875000", "16.849875000"
 .Yrange "-25.725000000", "-25.596375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1215"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "14.663250000", "16.849875000"
 .Yrange "-25.853625000", "-25.725000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer19()
With Brick
 .Reset
 .Name "Pattern_1216"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-44.504250000", "-35.114625000"
 .Yrange "-25.982250000", "-25.853625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1217"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-29.583750000", "-20.194125000"
 .Yrange "-26.110875000", "-25.853625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1218"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "17.235750000"
 .Yrange "-26.754000000", "-25.853625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1219"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-44.375625000", "-35.114625000"
 .Yrange "-26.110875000", "-25.982250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1220"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.136125000", "29.583750000"
 .Yrange "-26.110875000", "-25.982250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1221"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.603875000", "-36.015000000"
 .Yrange "-26.239500000", "-26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1222"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-20.194125000"
 .Yrange "-26.754000000", "-26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1223"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.907875000", "20.451375000"
 .Yrange "-26.496750000", "-26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1224"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.708625000", "26.110875000"
 .Yrange "-26.882625000", "-26.110875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1225"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-36.015000000"
 .Yrange "-26.496750000", "-26.239500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1226"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.603875000", "-36.015000000"
 .Yrange "-26.625375000", "-26.496750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1227"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.907875000", "19.551000000"
 .Yrange "-27.011250000", "-26.496750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1228"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-43.732500000", "-42.189000000"
 .Yrange "-26.754000000", "-26.625375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1229"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.060375000", "-36.015000000"
 .Yrange "-26.754000000", "-26.625375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1230"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.317625000"
 .Yrange "-27.011250000", "-26.754000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1231"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.931750000", "-36.015000000"
 .Yrange "-26.882625000", "-26.754000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1232"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-19.293750000"
 .Yrange "-27.783000000", "-26.754000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1233"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.190375000", "17.621625000"
 .Yrange "-27.011250000", "-26.754000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1234"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.803125000", "-36.015000000"
 .Yrange "-27.011250000", "-26.882625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1235"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.837250000", "26.110875000"
 .Yrange "-27.011250000", "-26.882625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1236"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.189000000"
 .Yrange "-27.139875000", "-27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1237"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.545875000", "-40.774125000"
 .Yrange "-27.139875000", "-27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1238"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.645500000", "-37.815750000"
 .Yrange "-27.139875000", "-27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1239"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "17.621625000"
 .Yrange "-27.397125000", "-27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1240"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "21.223125000", "26.110875000"
 .Yrange "-27.139875000", "-27.011250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1241"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.060375000"
 .Yrange "-27.525750000", "-27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1242"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.545875000", "-41.160000000"
 .Yrange "-27.268500000", "-27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1243"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.516875000", "-37.815750000"
 .Yrange "-27.397125000", "-27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1244"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "26.110875000"
 .Yrange "-28.040250000", "-27.139875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1245"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.417250000", "-41.160000000"
 .Yrange "-27.397125000", "-27.268500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1246"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.815750000"
 .Yrange "-27.911625000", "-27.397125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1247"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.849875000"
 .Yrange "-28.297500000", "-27.397125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1248"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.446250000"
 .Yrange "-27.654375000", "-27.525750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1249"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.574875000"
 .Yrange "-28.040250000", "-27.654375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1250"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-23.924250000"
 .Yrange "-27.911625000", "-27.783000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1251"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.380750000", "-19.293750000"
 .Yrange "-27.911625000", "-27.783000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1252"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.288625000", "-37.815750000"
 .Yrange "-28.168875000", "-27.911625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1253"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-25.982250000", "-24.052875000"
 .Yrange "-29.583750000", "-27.911625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1254"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.293750000"
 .Yrange "-28.554750000", "-27.911625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1255"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.404625000", "-42.832125000"
 .Yrange "-28.426125000", "-28.040250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1256"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "26.110875000"
 .Yrange "-28.168875000", "-28.040250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1257"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.189000000", "-41.803125000"
 .Yrange "-28.297500000", "-28.168875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1258"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.160000000", "-37.815750000"
 .Yrange "-28.554750000", "-28.168875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1259"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.293750000", "26.110875000"
 .Yrange "-28.554750000", "-28.168875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1260"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.446250000", "-41.803125000"
 .Yrange "-28.426125000", "-28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1261"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "15.820875000"
 .Yrange "-28.426125000", "-28.297500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1262"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-45.533250000", "-41.674500000"
 .Yrange "-28.554750000", "-28.426125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1263"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "15.949500000"
 .Yrange "-28.554750000", "-28.426125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1264"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-47.334000000", "-41.417250000"
 .Yrange "-28.683375000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1265"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.031375000", "-37.815750000"
 .Yrange "-28.812000000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1266"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-17.493000000"
 .Yrange "-28.812000000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1267"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-14.020125000"
 .Yrange "-28.683375000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1268"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.078125000"
 .Yrange "-28.683375000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1269"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.621625000", "18.136125000"
 .Yrange "-28.683375000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1270"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.422375000", "26.110875000"
 .Yrange "-28.683375000", "-28.554750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1271"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-47.334000000", "-41.288625000"
 .Yrange "-28.812000000", "-28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1272"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-13.762875000"
 .Yrange "-28.812000000", "-28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1273"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "11.061750000", "16.335375000"
 .Yrange "-29.455125000", "-28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1274"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.493000000", "18.136125000"
 .Yrange "-28.940625000", "-28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1275"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.551000000", "26.110875000"
 .Yrange "-28.812000000", "-28.683375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1276"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-47.334000000", "-39.745125000"
 .Yrange "-29.455125000", "-28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1277"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.351750000", "-17.493000000"
 .Yrange "-30.355500000", "-28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1278"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.791875000", "-13.762875000"
 .Yrange "-29.455125000", "-28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1279"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.808250000", "26.110875000"
 .Yrange "-29.583750000", "-28.812000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer20()
With Brick
 .Reset
 .Name "Pattern_1280"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "17.364375000", "18.136125000"
 .Yrange "-29.069250000", "-28.940625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1281"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "18.136125000"
 .Yrange "-29.455125000", "-29.069250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1282"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-47.334000000", "-39.616500000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1283"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-38.973375000", "-38.844750000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1284"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-16.592625000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1285"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-14.920500000", "-13.762875000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1286"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.933125000", "16.464000000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1287"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "18.264750000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1288"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "18.907875000", "19.036500000"
 .Yrange "-29.583750000", "-29.455125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1289"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-47.334000000", "-47.205375000"
 .Yrange "-29.712375000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1290"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.433625000", "-43.218000000"
 .Yrange "-29.712375000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1291"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-38.844750000"
 .Yrange "-29.712375000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1292"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-16.721250000", "-13.762875000"
 .Yrange "-30.355500000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1293"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "19.036500000"
 .Yrange "-30.355500000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1294"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.936875000", "20.065500000"
 .Yrange "-29.712375000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1295"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.194125000", "22.509375000"
 .Yrange "-29.712375000", "-29.583750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1296"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.305000000", "-43.346625000"
 .Yrange "-29.841000000", "-29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1297"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.703500000", "-38.844750000"
 .Yrange "-29.969625000", "-29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1298"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "22.380750000"
 .Yrange "-29.969625000", "-29.712375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1299"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.305000000", "-43.475250000"
 .Yrange "-30.612750000", "-29.841000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1300"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.551000000", "20.194125000"
 .Yrange "-29.969625000", "-29.841000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1301"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-38.844750000"
 .Yrange "-30.226875000", "-29.969625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1302"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.422375000", "22.380750000"
 .Yrange "-30.098250000", "-29.969625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1303"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.293750000", "22.380750000"
 .Yrange "-30.226875000", "-30.098250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1304"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.832125000", "-38.716125000"
 .Yrange "-31.255875000", "-30.226875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1305"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "19.422375000", "22.380750000"
 .Yrange "-30.484125000", "-30.226875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1306"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-21.351750000", "-12.991125000"
 .Yrange "-30.612750000", "-30.355500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1307"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "19.293750000"
 .Yrange "-30.484125000", "-30.355500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1308"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "22.380750000"
 .Yrange "-31.384500000", "-30.484125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1309"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-46.305000000", "-45.147375000"
 .Yrange "-31.513125000", "-30.612750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1310"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-12.991125000"
 .Yrange "-31.127250000", "-30.612750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1311"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-18.907875000"
 .Yrange "-31.255875000", "-31.127250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1312"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.779250000", "-12.991125000"
 .Yrange "-31.513125000", "-31.127250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1313"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.703500000", "-38.716125000"
 .Yrange "-31.384500000", "-31.255875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1314"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-20.451375000", "-19.036500000"
 .Yrange "-31.384500000", "-31.255875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1315"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.703500000", "-37.815750000"
 .Yrange "-31.513125000", "-31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1316"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.036500000"
 .Yrange "-31.770375000", "-31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1317"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.829750000", "3.858750000"
 .Yrange "-31.513125000", "-31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1318"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "7.331625000", "24.181500000"
 .Yrange "-31.513125000", "-31.384500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1319"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.815750000"
 .Yrange "-32.413500000", "-31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1320"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.393375000", "-14.534625000"
 .Yrange "-31.641750000", "-31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1321"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.701125000", "3.858750000"
 .Yrange "-32.284875000", "-31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1322"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.261000000", "15.049125000"
 .Yrange "-31.641750000", "-31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1323"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "24.181500000"
 .Yrange "-34.986000000", "-31.513125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1324"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.393375000", "-14.663250000"
 .Yrange "-31.770375000", "-31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1325"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "9.261000000", "14.920500000"
 .Yrange "-33.056625000", "-31.641750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1326"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-18.907875000"
 .Yrange "-32.284875000", "-31.770375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1327"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.393375000", "-17.878875000"
 .Yrange "-31.899000000", "-31.770375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1328"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.493000000", "-14.791875000"
 .Yrange "-31.899000000", "-31.770375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1329"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.264750000", "-18.007500000"
 .Yrange "-32.027625000", "-31.899000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1330"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.235750000", "-14.663250000"
 .Yrange "-32.027625000", "-31.899000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1331"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-14.534625000"
 .Yrange "-32.156250000", "-32.027625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1332"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-14.663250000"
 .Yrange "-32.542125000", "-32.156250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1333"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.293750000"
 .Yrange "-32.670750000", "-32.284875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1334"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.900375000", "3.858750000"
 .Yrange "-32.413500000", "-32.284875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1335"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-37.944375000"
 .Yrange "-32.542125000", "-32.413500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1336"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "3.858750000"
 .Yrange "-33.056625000", "-32.413500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1337"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-40.902750000", "-39.745125000"
 .Yrange "-33.313875000", "-32.542125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1338"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.136125000", "-14.663250000"
 .Yrange "-32.799375000", "-32.542125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1339"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.422375000"
 .Yrange "-32.799375000", "-32.670750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1340"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-22.252125000", "-19.551000000"
 .Yrange "-33.056625000", "-32.799375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1341"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.036500000", "-18.650625000"
 .Yrange "-33.056625000", "-32.799375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1342"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.007500000", "-14.663250000"
 .Yrange "-32.928000000", "-32.799375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1343"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-14.663250000"
 .Yrange "-33.056625000", "-32.928000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer21()
With Brick
 .Reset
 .Name "Pattern_1344"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.052875000", "-18.264750000"
 .Yrange "-33.185250000", "-33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1345"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-14.534625000"
 .Yrange "-33.185250000", "-33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1346"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "5.530875000"
 .Yrange "-33.185250000", "-33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1347"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "8.360625000", "14.920500000"
 .Yrange "-33.313875000", "-33.056625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1348"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-18.136125000"
 .Yrange "-33.571125000", "-33.185250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1349"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-14.663250000"
 .Yrange "-33.313875000", "-33.185250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1350"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "5.659500000"
 .Yrange "-33.313875000", "-33.185250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1351"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.878875000", "-16.464000000"
 .Yrange "-33.442500000", "-33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1352"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.672125000", "5.659500000"
 .Yrange "-34.986000000", "-33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1353"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "8.232000000", "11.319000000"
 .Yrange "-34.085625000", "-33.313875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1354"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-18.007500000", "-16.464000000"
 .Yrange "-33.571125000", "-33.442500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1355"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-16.464000000"
 .Yrange "-34.085625000", "-33.571125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1356"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-24.181500000", "-15.692250000"
 .Yrange "-34.214250000", "-34.085625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1357"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "6.431250000", "11.319000000"
 .Yrange "-34.342875000", "-34.085625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1358"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.281125000", "-20.194125000"
 .Yrange "-35.243250000", "-34.214250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1359"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.422375000", "-15.563625000"
 .Yrange "-36.015000000", "-34.214250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1360"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "6.302625000", "11.319000000"
 .Yrange "-34.986000000", "-34.342875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1361"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "1.672125000", "11.319000000"
 .Yrange "-35.243250000", "-34.986000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1362"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "25.982250000"
 .Yrange "-35.114625000", "-34.986000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1363"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "16.592625000", "26.110875000"
 .Yrange "-35.243250000", "-35.114625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1364"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-23.281125000", "-22.123500000"
 .Yrange "-36.143625000", "-35.243250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1365"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.701125000", "10.418625000"
 .Yrange "-35.757750000", "-35.243250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1366"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "26.110875000"
 .Yrange "-36.015000000", "-35.243250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1367"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.701125000", "4.244625000"
 .Yrange "-35.886375000", "-35.757750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1368"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.373250000", "10.418625000"
 .Yrange "-36.143625000", "-35.757750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1369"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "2.572500000", "4.116000000"
 .Yrange "-36.015000000", "-35.886375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1370"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-19.422375000", "-14.791875000"
 .Yrange "-36.143625000", "-36.015000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1371"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "3.987375000"
 .Yrange "-36.143625000", "-36.015000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1372"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "27.011250000"
 .Yrange "-37.044000000", "-36.015000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1373"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-14.663250000"
 .Yrange "-37.044000000", "-36.143625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1374"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "4.116000000"
 .Yrange "-36.400875000", "-36.143625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1375"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.759125000", "8.489250000"
 .Yrange "-36.400875000", "-36.143625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1376"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "4.244625000"
 .Yrange "-36.915375000", "-36.400875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1377"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.887750000", "5.273625000"
 .Yrange "-36.529500000", "-36.400875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1378"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.659500000", "8.489250000"
 .Yrange "-36.529500000", "-36.400875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1379"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.887750000", "5.016375000"
 .Yrange "-36.658125000", "-36.529500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1380"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.788125000", "8.489250000"
 .Yrange "-36.658125000", "-36.529500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1381"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.402250000", "8.489250000"
 .Yrange "-37.172625000", "-36.658125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1382"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "3.858750000"
 .Yrange "-37.301250000", "-36.915375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1383"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-14.791875000"
 .Yrange "-37.172625000", "-37.044000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1384"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "23.795625000"
 .Yrange "-37.172625000", "-37.044000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1385"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.011250000"
 .Yrange "-37.815750000", "-37.044000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1386"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.621625000", "-16.464000000"
 .Yrange "-37.944375000", "-37.172625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1387"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.016375000", "8.489250000"
 .Yrange "-37.558500000", "-37.172625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1388"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "20.322750000", "22.380750000"
 .Yrange "-38.973375000", "-37.172625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1389"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "3.472875000"
 .Yrange "-37.429875000", "-37.301250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1390"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "3.601500000"
 .Yrange "-37.687125000", "-37.429875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1391"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.116000000", "4.501875000"
 .Yrange "-37.558500000", "-37.429875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1392"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.858750000", "4.501875000"
 .Yrange "-37.687125000", "-37.558500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1393"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.145000000", "8.489250000"
 .Yrange "-37.944375000", "-37.558500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1394"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.771750000", "4.501875000"
 .Yrange "-37.815750000", "-37.687125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1395"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.771750000", "4.630500000"
 .Yrange "-37.944375000", "-37.815750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1396"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "4.759125000", "4.887750000"
 .Yrange "-37.944375000", "-37.815750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1397"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.052875000", "28.812000000"
 .Yrange "-37.944375000", "-37.815750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1398"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "32.413500000"
 .Yrange "-37.944375000", "-37.815750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1399"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.493000000", "-16.464000000"
 .Yrange "-38.073000000", "-37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1400"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "5.016375000"
 .Yrange "-38.201625000", "-37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1401"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.273625000", "8.489250000"
 .Yrange "-38.073000000", "-37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1402"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.052875000", "28.940625000"
 .Yrange "-38.073000000", "-37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1403"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "31.384500000", "32.542125000"
 .Yrange "-38.844750000", "-37.944375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1404"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.145000000", "6.559875000"
 .Yrange "-38.201625000", "-38.073000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1405"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.953250000", "28.940625000"
 .Yrange "-39.359250000", "-38.073000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1406"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "6.559875000"
 .Yrange "-38.844750000", "-38.201625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1407"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.900375000", "7.460250000"
 .Yrange "-38.973375000", "-38.844750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer22()
With Brick
 .Reset
 .Name "Pattern_1408"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "32.542125000"
 .Yrange "-38.973375000", "-38.844750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1409"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.128625000", "2.958375000"
 .Yrange "-39.102000000", "-38.973375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1410"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "7.460250000"
 .Yrange "-40.645500000", "-38.973375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1411"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.583750000", "32.542125000"
 .Yrange "-39.487875000", "-38.973375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1412"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.000000000", "2.829750000"
 .Yrange "-39.873750000", "-39.102000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1413"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.953250000", "28.812000000"
 .Yrange "-39.487875000", "-39.359250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1414"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.953250000", "28.940625000"
 .Yrange "-39.616500000", "-39.487875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1415"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.455125000", "32.542125000"
 .Yrange "-39.616500000", "-39.487875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1416"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.953250000", "29.069250000"
 .Yrange "-39.745125000", "-39.616500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1417"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "29.197875000", "33.185250000"
 .Yrange "-39.745125000", "-39.616500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1418"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.953250000", "33.442500000"
 .Yrange "-39.873750000", "-39.745125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1419"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "0.000000000", "1.029000000"
 .Yrange "-40.131000000", "-39.873750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1420"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "33.442500000"
 .Yrange "-40.516875000", "-39.873750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1421"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.128625000", "1.029000000"
 .Yrange "-40.259625000", "-40.131000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1422"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.257250000", "1.029000000"
 .Yrange "-40.388250000", "-40.259625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1423"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-0.128625000", "1.029000000"
 .Yrange "-40.774125000", "-40.388250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1424"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "25.853625000", "27.268500000"
 .Yrange "-40.645500000", "-40.516875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1425"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "27.525750000", "33.442500000"
 .Yrange "-40.774125000", "-40.516875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1426"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.601500000", "8.489250000"
 .Yrange "-40.774125000", "-40.645500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1427"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.052875000", "27.268500000"
 .Yrange "-40.902750000", "-40.645500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1428"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.402250000", "8.489250000"
 .Yrange "-41.803125000", "-40.774125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1429"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.040250000", "31.641750000"
 .Yrange "-40.902750000", "-40.774125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1430"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.268500000"
 .Yrange "-41.031375000", "-40.902750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1431"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.040250000", "31.513125000"
 .Yrange "-41.031375000", "-40.902750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1432"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.397125000"
 .Yrange "-41.160000000", "-41.031375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1433"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.040250000", "28.426125000"
 .Yrange "-41.160000000", "-41.031375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1434"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.940625000", "31.513125000"
 .Yrange "-41.160000000", "-41.031375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1435"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.525750000"
 .Yrange "-41.417250000", "-41.160000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1436"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.040250000", "28.297500000"
 .Yrange "-41.288625000", "-41.160000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1437"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.812000000", "31.513125000"
 .Yrange "-41.288625000", "-41.160000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1438"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-41.417250000", "-41.288625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1439"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.513125000"
 .Yrange "-41.674500000", "-41.288625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1440"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-43.089375000", "-41.417250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1441"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.397125000"
 .Yrange "-41.545875000", "-41.417250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1442"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.011250000"
 .Yrange "-41.931750000", "-41.545875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1443"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.554750000", "31.513125000"
 .Yrange "-41.803125000", "-41.674500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1444"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "5.402250000", "6.559875000"
 .Yrange "-42.703500000", "-41.803125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1445"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.297500000", "31.513125000"
 .Yrange "-42.189000000", "-41.803125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1446"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "26.882625000"
 .Yrange "-42.060375000", "-41.931750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1447"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "26.754000000"
 .Yrange "-42.446250000", "-42.060375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1448"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "27.268500000", "27.783000000"
 .Yrange "-42.189000000", "-42.060375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1449"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "27.139875000", "27.783000000"
 .Yrange "-42.317625000", "-42.189000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1450"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.426125000", "31.513125000"
 .Yrange "-42.317625000", "-42.189000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1451"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "27.783000000"
 .Yrange "-42.446250000", "-42.317625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1452"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.554750000", "31.513125000"
 .Yrange "-42.574875000", "-42.317625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1453"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.924250000", "27.783000000"
 .Yrange "-42.574875000", "-42.446250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1454"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "28.297500000"
 .Yrange "-42.703500000", "-42.574875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1455"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.426125000", "31.513125000"
 .Yrange "-42.703500000", "-42.574875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1456"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "29.712375000"
 .Yrange "-43.346625000", "-42.703500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1457"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-43.346625000", "-43.089375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1458"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-43.603875000", "-43.346625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1459"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "29.841000000"
 .Yrange "-43.475250000", "-43.346625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1460"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "22.123500000", "30.612750000"
 .Yrange "-43.603875000", "-43.475250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1461"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-44.504250000", "-43.603875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1462"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.023875000", "26.110875000"
 .Yrange "-43.732500000", "-43.603875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1463"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.754000000", "30.612750000"
 .Yrange "-43.732500000", "-43.603875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1464"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.152500000", "26.110875000"
 .Yrange "-44.504250000", "-43.732500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1465"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "30.612750000"
 .Yrange "-45.147375000", "-43.732500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1466"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-7.974750000"
 .Yrange "-44.761500000", "-44.504250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1467"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.152500000", "24.181500000"
 .Yrange "-45.276000000", "-44.504250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1468"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-45.533250000", "-44.761500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1469"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "26.882625000", "31.513125000"
 .Yrange "-45.276000000", "-45.147375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1470"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.554750000", "31.513125000"
 .Yrange "-45.404625000", "-45.276000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1471"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "31.513125000"
 .Yrange "-46.305000000", "-45.404625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
Sub BuildLayer23()
With Brick
 .Reset
 .Name "Pattern_1472"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-45.661875000", "-45.533250000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1473"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-45.919125000", "-45.661875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1474"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-7.974750000"
 .Yrange "-46.047750000", "-45.919125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1475"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-46.176375000", "-46.047750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1476"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.232000000"
 .Yrange "-46.305000000", "-46.176375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1477"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.232000000"
 .Yrange "-46.433625000", "-46.305000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1478"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "28.683375000", "29.583750000"
 .Yrange "-46.433625000", "-46.305000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1479"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-46.690875000", "-46.433625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1480"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-46.819500000", "-46.690875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1481"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-7.974750000"
 .Yrange "-47.076750000", "-46.819500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1482"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-47.205375000", "-47.076750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1483"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-47.334000000", "-47.205375000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1484"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-7.974750000"
 .Yrange "-47.462625000", "-47.334000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1485"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.103375000"
 .Yrange "-47.719875000", "-47.462625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1486"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-47.848500000", "-47.719875000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1487"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-7.974750000"
 .Yrange "-47.977125000", "-47.848500000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1488"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.103375000"
 .Yrange "-48.105750000", "-47.977125000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1489"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.389625000", "-8.232000000"
 .Yrange "-48.491625000", "-48.105750000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_1490"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-9.261000000", "-8.232000000"
 .Yrange "-51.450000000", "-48.491625000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
