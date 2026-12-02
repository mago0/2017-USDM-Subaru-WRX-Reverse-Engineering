# S0 harness requests, round 2 (data/s0_harness_requests.csv, 40 rows). Verdicts in data/harness_request_verdicts.csv;
# descriptor rows appended to data/indirect_descriptor_refs.csv. One case per selector arm or access.
# Argument convention: r4..r7 = params 1..4; stackarg n = param n+5. logcall/expectcall record PR at routine entry.

case d8054_p6_0_p13_0    # FUN_000D8054 lookup path: param_6 = 0, param_13 = 0
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x0
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd84a2 0x65ff8
end

case d8054_p6_0_p13_1    # FUN_000D8054 lookup path: param_6 = 0, param_13 = 1
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd84b8 0x66004
end

case d8054_p6_0_p13_2    # FUN_000D8054 lookup path: param_6 = 0, param_13 = 2
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x2
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd84ce 0x66010
end

case d8054_p6_0_p13_3    # FUN_000D8054 lookup path: param_6 = 0, param_13 = 3
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x3
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd84f6 0x6601c
end

case d8054_p6_0_p13_4    # FUN_000D8054 lookup path: param_6 = 0, param_13 = 4
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x4
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd8502 0x66028
end

case d8054_p6_1_p13_0    # FUN_000D8054 lookup path: param_6 = 1, param_13 = 0
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x0
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd8444 0x65fbc
end

case d8054_p6_1_p13_1    # FUN_000D8054 lookup path: param_6 = 1, param_13 = 1
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd845a 0x65fc8
end

case d8054_p6_1_p13_2    # FUN_000D8054 lookup path: param_6 = 1, param_13 = 2
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x2
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd8470 0x65fd4
end

case d8054_p6_1_p13_3    # FUN_000D8054 lookup path: param_6 = 1, param_13 = 3
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x3
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd8486 0x65fe0
end

case d8054_p6_1_p13_4    # FUN_000D8054 lookup path: param_6 = 1, param_13 = 4
pc 0xd8054
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x4
stackarg 10 0xfff9e800
stackarg 11 0xfff9e804
stackarg 12 0xfff9e808
stackarg 13 0xfff9e80c
watch 0 1
expectcall 0x1AF974 0xd8492 0x65fec
end

case d7abc_p6_0_p14_0    # FUN_000D7ABC: param_6 = 0, param_14 = 0
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x0
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f44 0x65ea4
end

case d7abc_p6_0_p14_1    # FUN_000D7ABC: param_6 = 0, param_14 = 1
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x1
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f5a 0x65eb0
end

case d7abc_p6_0_p14_2    # FUN_000D7ABC: param_6 = 0, param_14 = 2
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x2
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f86 0x65ebc
end

case d7abc_p6_0_p14_3    # FUN_000D7ABC: param_6 = 0, param_14 = 3
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x3
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f9c 0x65ec8
end

case d7abc_p6_0_p14_4    # FUN_000D7ABC: param_6 = 0, param_14 = 4
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x0
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x4
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7fa8 0x65ed4
end

case d7abc_p6_1_p14_0    # FUN_000D7ABC: param_6 = 1, param_14 = 0
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x0
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7ee6 0x65e68
end

case d7abc_p6_1_p14_1    # FUN_000D7ABC: param_6 = 1, param_14 = 1
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x1
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7efc 0x65e74
end

case d7abc_p6_1_p14_2    # FUN_000D7ABC: param_6 = 1, param_14 = 2
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x2
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f12 0x65e80
end

case d7abc_p6_1_p14_3    # FUN_000D7ABC: param_6 = 1, param_14 = 3
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x3
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f28 0x65e8c
end

case d7abc_p6_1_p14_4    # FUN_000D7ABC: param_6 = 1, param_14 = 4
pc 0xd7abc
reg r4 0xff
reg r5 0x0
reg r6 0xff
reg r7 0xff
stackarg 1 0x1
stackarg 6 0x1
stackarg 7 0x1
stackarg 8 0x1
stackarg 9 0x4
stackarg 11 0xfff9e800
stackarg 12 0xfff9e804
stackarg 13 0xfff9e808
stackarg 14 0xfff9e80c
stackarg 15 0xfff9e810
watch 0 1
expectcall 0x1AF974 0xd7f34 0x65e98
end

case de08e    # FUN_000DDE20 (entry; 0xDDE18 in functions.csv is a literal-pool word) (args 1): jsr @r2 at 0xDE08E -> 0x1B0BE4 with 0x6696C
pc 0xDDE20
reg r4 1
reg r5 1
reg r6 1
reg r7 1
stackarg 0 1
stackarg 1 1
stackarg 2 1
stackarg 3 1
stackarg 4 1
stackarg 5 1
stackarg 6 1
stackarg 7 1
stackarg 8 1
stackarg 9 1
stackarg 10 1
stackarg 11 1
maxsteps 500000
watch 0 1
expectcall 0x1B0BE4 0xDE092 0x6696C
end

case ef96c    # entry 0xEF74C (fill 0x00, args 0xFF): jsr/n @r2 at 0xEF96C, r2 = 0x1B0320, r4 = 0x67E34
pc 0xEF74C
reg r4 0xFF
reg r5 0xFF
reg r6 0xFF
reg r7 0xFF
stackarg 0 0xFF
stackarg 1 0xFF
stackarg 2 0xFF
stackarg 3 0xFF
stackarg 4 0xFF
stackarg 5 0xFF
stackarg 6 0xFF
stackarg 7 0xFF
stackarg 8 0xFF
stackarg 9 0xFF
stackarg 10 0xFF
stackarg 11 0xFF
maxsteps 500000
stopat 0xEF96C
watch 0 1
expectend STOPAT
expectreg r2 0x1B0320
expectreg r4 0x67E34
end

case u02_pass_b70_m30    # FFF8AE6B bit7 = 0, FFF8AE8B == 3: 0; FFF891B8 gate chain pass
pc 0xAFB10
fill 0xFFF80000 0x1E000 0x0
mem 0xFFF8D424 2 0xFFFF
mem 0xFFF8AE6B 1 0
mem 0xFFF8AE8B 1 0
maxsteps 500000
watch 0 1
expectcall 0x7408 0xaff68 0x72ef8
end

case u02_pass_b70_m31    # FFF8AE6B bit7 = 0, FFF8AE8B == 3: 1; FFF891B8 gate chain pass
pc 0xAFB10
fill 0xFFF80000 0x1E000 0x0
mem 0xFFF8D424 2 0xFFFF
mem 0xFFF8AE6B 1 0
mem 0xFFF8AE8B 1 3
maxsteps 500000
watch 0 1
expectcall 0x7408 0xaff68 0x72eec
end

case u02_pass_b71_m30    # FFF8AE6B bit7 = 1, FFF8AE8B == 3: 0; FFF891B8 gate chain pass
pc 0xAFB10
fill 0xFFF80000 0x1E000 0x0
mem 0xFFF8D424 2 0xFFFF
mem 0xFFF8AE6B 1 128
mem 0xFFF8AE8B 1 0
maxsteps 500000
watch 0 1
expectcall 0x7408 0xaff68 0x72f10
end

case u02_pass_b71_m31    # FFF8AE6B bit7 = 1, FFF8AE8B == 3: 1; FFF891B8 gate chain pass
pc 0xAFB10
fill 0xFFF80000 0x1E000 0x0
mem 0xFFF8D424 2 0xFFFF
mem 0xFFF8AE6B 1 128
mem 0xFFF8AE8B 1 3
maxsteps 500000
watch 0 1
expectcall 0x7408 0xaff68 0x72f04
end

case u02_fail_b70_m30    # FFF8AE6B bit7 = 0, FFF8AE8B == 3: 0; FFF891B8 gate chain fail
pc 0xAFB10
fill 0xFFF80000 0x1E000 0xff
mem 0xFFF8AE6B 1 0
mem 0xFFF8AE8B 1 0
maxsteps 500000
watch 0 1
expectcall 0x7408 0xb008a 0x72ed4
end

case u02_fail_b70_m31    # FFF8AE6B bit7 = 0, FFF8AE8B == 3: 1; FFF891B8 gate chain fail
pc 0xAFB10
fill 0xFFF80000 0x1E000 0xff
mem 0xFFF8AE6B 1 0
mem 0xFFF8AE8B 1 3
maxsteps 500000
watch 0 1
expectcall 0x7408 0xb008a 0x72ed4
end

case u02_fail_b71_m30    # FFF8AE6B bit7 = 1, FFF8AE8B == 3: 0; FFF891B8 gate chain fail
pc 0xAFB10
fill 0xFFF80000 0x1E000 0xff
mem 0xFFF8AE6B 1 128
mem 0xFFF8AE8B 1 0
maxsteps 500000
watch 0 1
expectcall 0x7408 0xb008a 0x72ee0
end

case u02_fail_b71_m31    # FFF8AE6B bit7 = 1, FFF8AE8B == 3: 1; FFF891B8 gate chain fail
pc 0xAFB10
fill 0xFFF80000 0x1E000 0xff
mem 0xFFF8AE6B 1 128
mem 0xFFF8AE8B 1 3
maxsteps 500000
watch 0 1
expectcall 0x7408 0xb008a 0x72ee0
end

case idle_mode3    # entry 0x100FCC, mode 3: implicit-axis 0x75CC with the table address in r4
pc 0x100FCC
reg r4 3
reg r5 3
reg r6 3
reg r7 3
stackarg 0 3
stackarg 1 3
stackarg 2 3
stackarg 3 3
stackarg 4 3
stackarg 5 3
stackarg 6 3
stackarg 7 3
stackarg 8 3
stackarg 9 3
stackarg 10 3
stackarg 11 3
stackarg 12 3
stackarg 13 3
stackarg 14 3
stackarg 15 3
stackarg 16 3
stackarg 17 3
stackarg 18 3
stackarg 19 3
stackarg 20 3
stackarg 21 3
stackarg 22 3
stackarg 23 3
maxsteps 200000
watch 0 1
expectcall 0x75CC 0x10127e 0x2c0fa
end

case idle_mode4    # entry 0x100FCC, mode 4: implicit-axis 0x75CC with the table address in r4
pc 0x100FCC
reg r4 4
reg r5 4
reg r6 4
reg r7 4
stackarg 0 4
stackarg 1 4
stackarg 2 4
stackarg 3 4
stackarg 4 4
stackarg 5 4
stackarg 6 4
stackarg 7 4
stackarg 8 4
stackarg 9 4
stackarg 10 4
stackarg 11 4
stackarg 12 4
stackarg 13 4
stackarg 14 4
stackarg 15 4
stackarg 16 4
stackarg 17 4
stackarg 18 4
stackarg 19 4
stackarg 20 4
stackarg 21 4
stackarg 22 4
stackarg 23 4
maxsteps 200000
watch 0 1
expectcall 0x75CC 0x101206 0x2c1fa
expectcall 0x75CC 0x10128c 0x2c11a
end

case idle_mode5    # entry 0x100FCC, mode 5: implicit-axis 0x75CC with the table address in r4
pc 0x100FCC
reg r4 5
reg r5 5
reg r6 5
reg r7 5
stackarg 0 5
stackarg 1 5
stackarg 2 5
stackarg 3 5
stackarg 4 5
stackarg 5 5
stackarg 6 5
stackarg 7 5
stackarg 8 5
stackarg 9 5
stackarg 10 5
stackarg 11 5
stackarg 12 5
stackarg 13 5
stackarg 14 5
stackarg 15 5
stackarg 16 5
stackarg 17 5
stackarg 18 5
stackarg 19 5
stackarg 20 5
stackarg 21 5
stackarg 22 5
stackarg 23 5
maxsteps 200000
watch 0 1
expectcall 0x75CC 0x101226 0x2c21a
expectcall 0x75CC 0x10129a 0x2c13a
end

case idle_mode6    # entry 0x100FCC, mode 6: implicit-axis 0x75CC with the table address in r4
pc 0x100FCC
reg r4 6
reg r5 6
reg r6 6
reg r7 6
stackarg 0 6
stackarg 1 6
stackarg 2 6
stackarg 3 6
stackarg 4 6
stackarg 5 6
stackarg 6 6
stackarg 7 6
stackarg 8 6
stackarg 9 6
stackarg 10 6
stackarg 11 6
stackarg 12 6
stackarg 13 6
stackarg 14 6
stackarg 15 6
stackarg 16 6
stackarg 17 6
stackarg 18 6
stackarg 19 6
stackarg 20 6
stackarg 21 6
stackarg 22 6
stackarg 23 6
maxsteps 200000
watch 0 1
expectcall 0x75CC 0x101238 0x2c23a
expectcall 0x75CC 0x1012a8 0x2c15a
end

case maf    # FUN_00079D40: jsr @r6 at 0x79D64 -> 0x6A74 with the MAF scaling table 0x30F64 in r4
pc 0x79D40
watch 0 1
expectcall 0x6A74 0x79D68 0x30F64
end

case rail_offset    # FUN_0007A8CC: jsr @r2 at 0x7AA2E -> 0x684C with descriptor 0x6D12C (+0 = data 0x643D0)
pc 0x7A8CC
watch 0 1
expectcall 0x684C 0x7AA32 0x6D12C
end

case p0088_limit    # 0x82E46 loads 0x62BB8; the delay slot of jsr @r2 (0x82E48) reads it into r4 (0x600E)
pc 0x82E40
stopat 0x6E04
watch 0 1
expectend STOPAT
expectreg r4 0x600E
end

case ram_descriptor    # FUN_0008A4BC copies ROM 0x1F09F8.. to RAM 0xFFF84000..0xFFF88982; FFF85A04 = ROM 0x1F23FC
pc 0x8A4BC
watch 0xFFF85A04 0xFFF85A10
expectend RETURNED
expect 0xFFF85A04 4 0x10000000
expect 0xFFF85A08 4 0x00040E24
expect 0xFFF85A0C 4 0x00033DE6
end
