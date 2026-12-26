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
 .TanD "0.02"
 .TanDFreq "3.8"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Create
End With
Call BuildLayer0
End Sub
Sub BuildLayer0()
With Brick
 .Reset
 .Name "Substrate_0"
 .Component "UAD_PDF"
 .Material "UAD_PDF_Dielectric"
 .Xrange "-62.648044693", "62.648044693"
 .Yrange "-49.977653631", "49.977653631"
 .Zrange "0.000000000", "1.600000000"
 .Create
End With
With Brick
 .Reset
 .Name "Ground_1"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-62.648044693", "62.648044693"
 .Yrange "-49.977653631", "49.977653631"
 .Zrange "-0.035000000", "0.000000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_2"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.765363128", "41.765363128"
 .Yrange "41.765363128", "42.000000000"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_3"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "42.000000000"
 .Yrange "24.167597765", "41.765363128"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_4"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-23.932960894"
 .Yrange "23.932960894", "24.167597765"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_5"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.597765363", "-3.050279330"
 .Yrange "23.932960894", "24.167597765"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_6"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.050279330", "17.597765363"
 .Yrange "23.932960894", "24.167597765"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_7"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.932960894", "42.000000000"
 .Yrange "23.932960894", "24.167597765"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_8"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-24.167597765"
 .Yrange "17.597765363", "23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_9"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.363128492", "-3.284916201"
 .Yrange "17.597765363", "23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_10"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.284916201", "17.363128492"
 .Yrange "17.597765363", "23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_11"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.167597765", "42.000000000"
 .Yrange "17.597765363", "23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_12"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-23.932960894"
 .Yrange "17.363128492", "17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_13"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.597765363", "-3.050279330"
 .Yrange "17.363128492", "17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_14"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.050279330", "17.597765363"
 .Yrange "17.363128492", "17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_15"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.932960894", "42.000000000"
 .Yrange "17.363128492", "17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_16"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "42.000000000"
 .Yrange "10.324022346", "17.363128492"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_17"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-10.089385475"
 .Yrange "10.089385475", "10.324022346"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_18"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.089385475", "42.000000000"
 .Yrange "10.089385475", "10.324022346"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_19"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-10.324022346"
 .Yrange "3.284916201", "10.089385475"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_20"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.324022346", "42.000000000"
 .Yrange "3.284916201", "10.089385475"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_21"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-23.932960894"
 .Yrange "3.050279330", "3.284916201"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_22"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.597765363", "-10.324022346"
 .Yrange "3.050279330", "3.284916201"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_23"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.324022346", "17.597765363"
 .Yrange "3.050279330", "3.284916201"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_24"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.932960894", "42.000000000"
 .Yrange "3.050279330", "3.284916201"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_25"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.765363128", "-24.167597765"
 .Yrange "2.815642458", "3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_26"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.363128492", "-10.324022346"
 .Yrange "-3.050279330", "3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_27"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.324022346", "17.363128492"
 .Yrange "-3.050279330", "3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_28"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.167597765", "42.000000000"
 .Yrange "-3.050279330", "3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_29"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.368715084", "-24.167597765"
 .Yrange "2.581005587", "2.815642458"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_30"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.134078212", "-24.167597765"
 .Yrange "1.877094972", "2.581005587"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_31"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.368715084", "-24.167597765"
 .Yrange "1.642458101", "1.877094972"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_32"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-62.178770950", "-24.167597765"
 .Yrange "-1.642458101", "1.642458101"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_33"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.368715084", "-24.167597765"
 .Yrange "-1.877094972", "-1.642458101"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_34"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.134078212", "-24.167597765"
 .Yrange "-2.581005587", "-1.877094972"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_35"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-36.368715084", "-24.167597765"
 .Yrange "-2.815642458", "-2.581005587"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_36"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.765363128", "-24.167597765"
 .Yrange "-3.050279330", "-2.815642458"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_37"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-23.932960894"
 .Yrange "-3.284916201", "-3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_38"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.597765363", "-10.324022346"
 .Yrange "-3.284916201", "-3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_39"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.324022346", "17.597765363"
 .Yrange "-3.284916201", "-3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_40"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.932960894", "42.000000000"
 .Yrange "-3.284916201", "-3.050279330"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_41"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-10.324022346"
 .Yrange "-10.089385475", "-3.284916201"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_42"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.324022346", "42.000000000"
 .Yrange "-10.089385475", "-3.284916201"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_43"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-10.089385475"
 .Yrange "-10.324022346", "-10.089385475"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_44"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "10.089385475", "42.000000000"
 .Yrange "-10.324022346", "-10.089385475"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_45"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "42.000000000"
 .Yrange "-17.363128492", "-10.324022346"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_46"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-23.932960894"
 .Yrange "-17.597765363", "-17.363128492"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_47"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.597765363", "-3.050279330"
 .Yrange "-17.597765363", "-17.363128492"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_48"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.050279330", "17.597765363"
 .Yrange "-17.597765363", "-17.363128492"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_49"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.932960894", "42.000000000"
 .Yrange "-17.597765363", "-17.363128492"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_50"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-24.167597765"
 .Yrange "-23.932960894", "-17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_51"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.363128492", "-3.284916201"
 .Yrange "-23.932960894", "-17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_52"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.284916201", "17.363128492"
 .Yrange "-23.932960894", "-17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_53"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "24.167597765", "42.000000000"
 .Yrange "-23.932960894", "-17.597765363"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_54"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "-23.932960894"
 .Yrange "-24.167597765", "-23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_55"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-17.597765363", "-3.050279330"
 .Yrange "-24.167597765", "-23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_56"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "3.050279330", "17.597765363"
 .Yrange "-24.167597765", "-23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_57"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "23.932960894", "42.000000000"
 .Yrange "-24.167597765", "-23.932960894"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_58"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-42.000000000", "42.000000000"
 .Yrange "-41.765363128", "-24.167597765"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
With Brick
 .Reset
 .Name "Pattern_59"
 .Component "UAD_PDF"
 .Material "PEC"
 .Xrange "-41.765363128", "41.765363128"
 .Yrange "-42.000000000", "-41.765363128"
 .Zrange "1.600000000", "1.635000000"
 .Create
End With
End Sub
