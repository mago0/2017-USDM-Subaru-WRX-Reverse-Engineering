# CRUISE_SEL D73..D78, unmodified native selector16FF9C and real table helpers.
# Isolated ordinary controller ABI/private cap state only; no whole-caller execution.
# No ROM overrides, call stubs, auth/key globals or RAM fills. No physical cruise/Sport/Intelligent/unit claim.
# Matrix expectations come from exact raw ROM nodes; cap oracle from native saturating arithmetic.
case node_m0_o0_y0_x0
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 4096
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y1_x1
pc 0x16FF9C
reg r4 1
reg r5 17600
reg r6 6144
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 1461
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y4_x4
pc 0x16FF9C
reg r4 1
reg r5 22400
reg r6 12288
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 8739
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y8_x8
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y12_x12
pc 0x16FF9C
reg r4 1
reg r5 35200
reg r6 28672
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 54264
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y15_x15
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y0_x15
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o0_y15_x0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 4096
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case clamp_m0_o0_0
pc 0x16FF9C
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case clamp_m0_o0_65535
pc 0x16FF9C
reg r4 1
reg r5 65535
reg r6 65535
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case node_m0_o1_y0_x0
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 4096
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y1_x1
pc 0x16FF9C
reg r4 1
reg r5 17600
reg r6 6144
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 999
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y4_x4
pc 0x16FF9C
reg r4 1
reg r5 22400
reg r6 9728
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 5534
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y8_x8
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y12_x12
pc 0x16FF9C
reg r4 1
reg r5 40000
reg r6 24576
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 23156
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y15_x15
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 34816
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y0_x15
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 34816
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m0_o1_y15_x0
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 4096
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case clamp_m0_o1_0
pc 0x16FF9C
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case clamp_m0_o1_65535
pc 0x16FF9C
reg r4 1
reg r5 65535
reg r6 65535
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case node_m2_o0_y0_x0
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 4096
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y1_x1
pc 0x16FF9C
reg r4 1
reg r5 17600
reg r6 6144
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 1461
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y4_x4
pc 0x16FF9C
reg r4 1
reg r5 22400
reg r6 12288
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 8739
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y8_x8
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y12_x12
pc 0x16FF9C
reg r4 1
reg r5 35200
reg r6 28672
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 54264
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y15_x15
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y0_x15
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 34816
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o0_y15_x0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 4096
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case clamp_m2_o0_0
pc 0x16FF9C
reg r4 1
reg r5 0
reg r6 0
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case clamp_m2_o0_65535
pc 0x16FF9C
reg r4 1
reg r5 65535
reg r6 65535
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case node_m2_o1_y0_x0
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 4096
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y1_x1
pc 0x16FF9C
reg r4 1
reg r5 17600
reg r6 6144
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 1181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y4_x4
pc 0x16FF9C
reg r4 1
reg r5 22400
reg r6 9728
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 5927
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y8_x8
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y12_x12
pc 0x16FF9C
reg r4 1
reg r5 40000
reg r6 24576
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 29290
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y15_x15
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 34816
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y0_x15
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 34816
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m2_o1_y15_x0
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 4096
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case clamp_m2_o1_0
pc 0x16FF9C
reg r4 1
reg r5 0
reg r6 0
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case clamp_m2_o1_65535
pc 0x16FF9C
reg r4 1
reg r5 65535
reg r6 65535
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case node_m3_o0_y0_x0
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 4096
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y1_x1
pc 0x16FF9C
reg r4 1
reg r5 17600
reg r6 6144
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 1604
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y4_x4
pc 0x16FF9C
reg r4 1
reg r5 22400
reg r6 12288
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 13429
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y8_x8
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y12_x12
pc 0x16FF9C
reg r4 1
reg r5 35200
reg r6 28672
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 55633
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y15_x15
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y0_x15
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 34816
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o0_y15_x0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 4096
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case clamp_m3_o0_0
pc 0x16FF9C
reg r4 1
reg r5 0
reg r6 0
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case clamp_m3_o0_65535
pc 0x16FF9C
reg r4 1
reg r5 65535
reg r6 65535
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case node_m3_o1_y0_x0
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 4096
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y1_x1
pc 0x16FF9C
reg r4 1
reg r5 17600
reg r6 6144
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 1251
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y4_x4
pc 0x16FF9C
reg r4 1
reg r5 22400
reg r6 9728
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 5872
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y8_x8
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y12_x12
pc 0x16FF9C
reg r4 1
reg r5 40000
reg r6 24576
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 34416
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y15_x15
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 34816
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y0_x15
pc 0x16FF9C
reg r4 1
reg r5 16000
reg r6 34816
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case node_m3_o1_y15_x0
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 4096
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case clamp_m3_o1_0
pc 0x16FF9C
reg r4 1
reg r5 0
reg r6 0
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case clamp_m3_o1_65535
pc 0x16FF9C
reg r4 1
reg r5 65535
reg r6 65535
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case companion_curve_m0_o0_input1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 1
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case companion_curve_m0_o0_input2560
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 2560
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case companion_curve_m0_o0_input5119
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 5119
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case companion_curve_m0_o0_input5120
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 5120
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case companion_curve_m0_o0_input35840
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 35840
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case companion_curve_m0_o0_input65535
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 65535
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case companion_curve_m0_o1_input1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 1
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case companion_curve_m0_o1_input2560
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 2560
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case companion_curve_m0_o1_input5119
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 5119
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case companion_curve_m0_o1_input5120
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 5120
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case companion_curve_m0_o1_input35840
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 35840
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case companion_curve_m0_o1_input65535
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 65535
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case companion_curve_m2_o0_input1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 1
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case companion_curve_m2_o0_input2560
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 2560
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case companion_curve_m2_o0_input5119
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 5119
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case companion_curve_m2_o0_input5120
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 5120
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case companion_curve_m2_o0_input35840
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 35840
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case companion_curve_m2_o0_input65535
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 65535
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case companion_curve_m2_o1_input1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 1
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case companion_curve_m2_o1_input2560
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 2560
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case companion_curve_m2_o1_input5119
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 5119
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case companion_curve_m2_o1_input5120
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 5120
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case companion_curve_m2_o1_input35840
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 35840
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case companion_curve_m2_o1_input65535
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 65535
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case companion_curve_m3_o0_input1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 1
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case companion_curve_m3_o0_input2560
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 2560
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case companion_curve_m3_o0_input5119
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 5119
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case companion_curve_m3_o0_input5120
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 5120
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case companion_curve_m3_o0_input35840
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 35840
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case companion_curve_m3_o0_input65535
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 65535
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case companion_curve_m3_o1_input1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 1
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case companion_curve_m3_o1_input2560
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 2560
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case companion_curve_m3_o1_input5119
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 5119
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case companion_curve_m3_o1_input5120
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 5120
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case companion_curve_m3_o1_input35840
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 35840
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case companion_curve_m3_o1_input65535
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 65535
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case mode_literal_0_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m0_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_0_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m0_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_1_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m1_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_1_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 1
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m1_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 1
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_2_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case disabled_m2_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_2_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11325
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case disabled_m2_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_3_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 35553
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case disabled_m3_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_3_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 11362
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case disabled_m3_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_4_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 4
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m4_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 4
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_4_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 4
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m4_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 4
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_19_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 19
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m19_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 19
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_19_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 19
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m19_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 19
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_127_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 127
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m127_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 127
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_127_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 127
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m127_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 127
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_128_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 128
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m128_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 128
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_128_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 128
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m128_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 128
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_255_option0
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 255
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case disabled_m255_o0
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 20480
reg r7 255
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case mode_literal_255_option1
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 11776
reg r7 255
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
expect 0xFFF9E000 2 10640
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case disabled_m255_o1
pc 0x16FF9C
reg r4 0
reg r5 28800
reg r6 11776
reg r7 255
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 0
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 0
expect 0xFFF86C88 1 1
stopat 0x1AF974
stopat 0x1B5264
expectend RETURNED
end
case cap_add26_prior0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 0
expect 0xFFF9E000 2 26
expect 0xFFF9E004 2 26
expect 0xFFF9E008 2 26
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior1
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 1
expect 0xFFF9E000 2 27
expect 0xFFF9E004 2 27
expect 0xFFF9E008 2 27
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior32742
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32742
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior32767
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32767
expect 0xFFF9E000 2 32793
expect 0xFFF9E004 2 32793
expect 0xFFF9E008 2 32793
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior32768
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 32768
expect 0xFFF9E000 2 32794
expect 0xFFF9E004 2 32794
expect 0xFFF9E008 2 32794
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior65508
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 65508
expect 0xFFF9E000 2 65534
expect 0xFFF9E004 2 65534
expect 0xFFF9E008 2 65534
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior65509
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 65509
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior65534
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 65534
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_add26_prior65535
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 65535
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case active_override_m0_o0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case active_override_m0_o1
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 34816
reg r7 0
stackarg 0 1
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700D8 0x6B31C
expectcall 0x1AF974 0x170024 0x6B390
expectend RETURNED
end
case active_override_m2_o0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 2
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700AA 0x6B358
expectcall 0x1AF974 0x16FFFE 0x6B378
expectend RETURNED
end
case active_override_m2_o1
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 34816
reg r7 2
stackarg 0 1
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700EE 0x6B344
expectcall 0x1AF974 0x170036 0x6B39C
expectend RETURNED
end
case active_override_m3_o0
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 3
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700BE 0x6B308
expectcall 0x1AF974 0x17000E 0x6B384
expectend RETURNED
end
case active_override_m3_o1
pc 0x16FF9C
reg r4 1
reg r5 64000
reg r6 34816
reg r7 3
stackarg 0 1
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 32768
expect 0xFFF9E004 2 32768
expect 0xFFF9E008 2 32768
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x1700FE 0x6B2F4
expectcall 0x1AF974 0x170042 0x6B3A8
expectend RETURNED
end
case first_enable_ignores_stale_lower_cap
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 0
mem 0xFFF86C88 1 1
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case active_but_first_capture_guard
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
mem 0xFFF86C89 1 1
mem 0xFFF86C88 1 0
mem 0xFFF86C86 2 100
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case three_native_calls_override_then_release
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
call 0x16FF9C
call 0x16FF9C
poke 0x16FF9C reg r4 1
poke 0x16FF9C reg r5 44000
poke 0x16FF9C reg r6 34816
poke 0x16FF9C reg r7 0
pin 0xFFF9F008 4 1 0 1
pin 0xFFF9F008 4 1 1 2
pin 0xFFF9F008 4 0 2 3
expect 0xFFF9E000 2 32794
expect 0xFFF9E004 2 32794
expect 0xFFF9E008 2 32794
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case cap_tracks_prior_cap_not_limited_output
pc 0x16FF9C
reg r4 1
reg r5 28800
reg r6 20480
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
call 0x16FF9C
call 0x16FF9C
poke 0x16FF9C reg r4 1
poke 0x16FF9C reg r5 28800
poke 0x16FF9C reg r6 20480
poke 0x16FF9C reg r7 0
pin 0xFFF9F008 4 1 0 1
pin 0xFFF9F008 4 1 1 2
pin 0xFFF9F008 4 0 2 3
expect 0xFFF9E000 2 30181
expect 0xFFF9E004 2 32794
expect 0xFFF9E008 2 32794
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
case three_calls_uninterrupted_first_cap_ffff
pc 0x16FF9C
reg r4 1
reg r5 44000
reg r6 34816
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
stackarg 4 0xFFF9E004
stackarg 5 0xFFF9E008
call 0x16FF9C
call 0x16FF9C
poke 0x16FF9C reg r4 1
poke 0x16FF9C reg r5 44000
poke 0x16FF9C reg r6 34816
poke 0x16FF9C reg r7 0
pin 0xFFF9F008 4 0 0 1
pin 0xFFF9F008 4 0 1 2
pin 0xFFF9F008 4 0 2 3
expect 0xFFF9E000 2 65535
expect 0xFFF9E004 2 65535
expect 0xFFF9E008 2 65535
expect 0xFFF86C89 1 1
expect 0xFFF86C88 1 1
expectcall 0x1B5264 0x170090 0x6B330
expectcall 0x1AF974 0x16FFE8 0x6B36C
expectend RETURNED
end
