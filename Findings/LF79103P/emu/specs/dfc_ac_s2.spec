# DFC_AC native stock-ROM evidence; G03..G14. No ROM edits, stubs, auth/key globals or fills.
# Isolated C8948 ordinary DFC ABI inputs and private counter/cache state only; no whole caller run.
# rawac is the numeric selector p13, not proof of physical compressor engagement.
# Counts are native invocations, NOT seconds; numeric stage is NOT proof of actual cylinder actuation.
case select_g1_row1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row2_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row2_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row3_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 140
expect 0xFFF9E018 2 160
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row3_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 160
expect 0xFFF9E018 2 200
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row4_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 170
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row4_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 160
expect 0xFFF9E018 2 200
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row5_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 60
expect 0xFFF9E010 2 90
expect 0xFFF9E014 2 120
expect 0xFFF9E018 2 150
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row5_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 60
expect 0xFFF9E010 2 90
expect 0xFFF9E014 2 120
expect 0xFFF9E018 2 150
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 60
expect 0xFFF9E010 2 90
expect 0xFFF9E014 2 120
expect 0xFFF9E018 2 150
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g1_row6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 60
expect 0xFFF9E010 2 90
expect 0xFFF9E014 2 120
expect 0xFFF9E018 2 150
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case select_g2_row1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 160
expect 0xFFF9E018 2 200
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 160
expect 0xFFF9E018 2 200
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row2_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row2_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 60
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 160
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row3_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row3_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row4_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 60
expect 0xFFF9E014 2 80
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row4_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 60
expect 0xFFF9E014 2 80
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row5_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 45
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row5_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 45
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g2_row6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case select_g3_row1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 115
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row2_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 65
expect 0xFFF9E014 2 80
expect 0xFFF9E018 2 95
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row2_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row3_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row3_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row4_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row4_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row5_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row5_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 16
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g3_row6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 16
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8BC8 0x6502C
expectcall 0x1B1190 0xC8D24 0x650B8
expectend RETURNED
end
case select_g4_row1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 70
expect 0xFFF9E014 2 90
expect 0xFFF9E018 2 110
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 70
expect 0xFFF9E014 2 90
expect 0xFFF9E018 2 110
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row2_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 60
expect 0xFFF9E014 2 90
expect 0xFFF9E018 2 110
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row2_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 70
expect 0xFFF9E014 2 90
expect 0xFFF9E018 2 110
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row3_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 38
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row3_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 38
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row4_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row4_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row5_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 15
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row5_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 15
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g4_row6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8BFA 0x65040
expectcall 0x1B1190 0xC8D56 0x64FDC
expectend RETURNED
end
case select_g5_row1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row2_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 55
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row2_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 60
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row3_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 38
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row3_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 38
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row4_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row4_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row5_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row5_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g5_row6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 5
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 5
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8C2C 0x65054
expectcall 0x1B1190 0xC8D88 0x64FF0
expectend RETURNED
end
case select_g6_row1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row2_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 55
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row2_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 60
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row3_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 38
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row3_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 38
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 3
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row4_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row4_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 4
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row5_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row5_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 12
expect 0xFFF9E014 2 30
expect 0xFFF9E018 2 40
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 5
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case select_g6_row6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case gear_clamp_0_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case gear_clamp_0_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case gear_clamp_7_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 7
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 55
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case gear_clamp_7_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 7
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 60
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case gear_clamp_255_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 255
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 55
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case gear_clamp_255_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 255
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 18
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 60
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case factory_alternate_gate_max_g1_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 65535
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case factory_alternate_gate_max_g1_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 65535
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8B6A 0x64FB4
expectcall 0x1B1190 0xC8CC6 0x65090
expectend RETURNED
end
case factory_alternate_gate_max_g6_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 65535
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case factory_alternate_gate_max_g6_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 65535
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
case bin_edge_9215_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9215
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 115
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 1
expectend RETURNED
end
case bin_edge_9215_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9215
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 1
expectend RETURNED
end
case bin_edge_9216_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 65
expect 0xFFF9E014 2 80
expect 0xFFF9E018 2 95
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case bin_edge_9216_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case bin_edge_9217_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9217
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 65
expect 0xFFF9E014 2 80
expect 0xFFF9E018 2 95
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case bin_edge_9217_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9217
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case bin_edge_14335_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14335
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 65
expect 0xFFF9E014 2 80
expect 0xFFF9E018 2 95
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case bin_edge_14335_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14335
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case bin_edge_14336_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectend RETURNED
end
case bin_edge_14336_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14336
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectend RETURNED
end
case bin_edge_14337_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14337
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectend RETURNED
end
case bin_edge_14337_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 14337
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectend RETURNED
end
case bin_edge_19455_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19455
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectend RETURNED
end
case bin_edge_19455_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19455
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 3
expectend RETURNED
end
case bin_edge_19456_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectend RETURNED
end
case bin_edge_19456_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19456
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectend RETURNED
end
case bin_edge_19457_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19457
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectend RETURNED
end
case bin_edge_19457_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 19457
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectend RETURNED
end
case bin_edge_24575_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24575
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectend RETURNED
end
case bin_edge_24575_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24575
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 5
expect 0xFFF9E010 2 20
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 4
expectend RETURNED
end
case bin_edge_24576_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectend RETURNED
end
case bin_edge_24576_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24576
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectend RETURNED
end
case bin_edge_24577_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24577
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectend RETURNED
end
case bin_edge_24577_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 24577
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectend RETURNED
end
case bin_edge_29695_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29695
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectend RETURNED
end
case bin_edge_29695_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29695
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 5
expectend RETURNED
end
case bin_edge_29696_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 16
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 6
expectend RETURNED
end
case bin_edge_29696_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 16
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 6
expectend RETURNED
end
case bin_edge_29697_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29697
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 16
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 6
expectend RETURNED
end
case bin_edge_29697_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29697
stackarg 5 3
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 16
expect 0xFFF9E010 2 25
expect 0xFFF9E014 2 40
expect 0xFFF9E018 2 60
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 3
expect 0xFFF9E02C 1 6
expectend RETURNED
end
case override_uniform_rawac0
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 10
expect 0xFFF9E014 2 10
expect 0xFFF9E018 2 10
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case override_uniform_rawac1
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 10
expect 0xFFF9E010 2 10
expect 0xFFF9E014 2 10
expect 0xFFF9E018 2 10
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectend RETURNED
end
case stage_g1_r2_a0_count1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 0
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count79
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 78
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 79
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count80
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 79
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 80
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count81
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 80
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 81
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count119
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 118
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 119
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count120
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 119
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 120
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count121
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 120
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 121
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count144
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 143
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 144
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count145
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 144
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 145
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count146
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 145
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 146
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count164
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 163
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 164
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count165
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 164
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 165
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count166
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 165
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 166
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a0_count65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65534
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 145
expect 0xFFF9E018 2 165
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 0
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count79
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 78
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 79
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count80
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 79
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 80
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count81
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 80
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 81
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count119
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 118
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 119
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count120
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 119
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 120
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count121
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 120
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 121
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count149
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 148
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 149
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count150
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 149
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 150
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count151
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 150
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 151
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count189
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 188
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 189
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count190
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 189
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 190
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count191
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 190
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 191
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g1_r2_a1_count65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65534
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 80
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 2
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 0
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count14
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 13
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 14
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count15
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 14
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 15
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count16
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 15
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 16
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count29
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 28
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 29
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count30
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 29
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 30
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count31
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 30
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 31
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count49
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 48
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 49
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count50
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 49
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 50
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count51
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 50
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 51
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a0_count65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65534
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 0
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count14
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 13
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 14
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count15
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 14
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 15
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count16
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 15
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 16
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count29
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 28
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 29
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count30
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 29
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 30
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count31
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 30
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 31
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count49
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 48
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 49
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count50
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 49
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 50
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count51
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 50
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 51
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g4_r6_a1_count65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 29696
stackarg 5 4
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65534
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 15
expect 0xFFF9E010 2 30
expect 0xFFF9E014 2 50
expect 0xFFF9E018 2 50
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 4
expect 0xFFF9E02C 1 6
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 0
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count29
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 28
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 29
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count30
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 29
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 30
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count31
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 30
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 31
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count44
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 43
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 44
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count45
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 44
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 45
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count46
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 45
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 46
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count64
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 63
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 64
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count65
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 64
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count66
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 66
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count84
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 83
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 84
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count85
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 84
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 85
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count86
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 85
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 86
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a0_count65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65534
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 65
expect 0xFFF9E018 2 85
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 0
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count29
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 28
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 29
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count30
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 29
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 30
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count31
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 30
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 31
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count44
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 43
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 44
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count45
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 44
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 45
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count46
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 45
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 46
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count74
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 73
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 74
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count75
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 74
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 75
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count76
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 75
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 76
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count99
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 98
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 3
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 99
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count100
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 99
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 100
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count101
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 100
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 101
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case stage_g6_r1_a1_count65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 6
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65534
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 30
expect 0xFFF9E010 2 45
expect 0xFFF9E014 2 75
expect 0xFFF9E018 2 100
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case eligibility_p3_0
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case eligibility_p4_1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case eligibility_p5_319
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 319
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case eligibility_p5_320
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 320
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case eligibility_p5_65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 65535
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case eligibility_p6_1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 1
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_latch_phase0_prior0
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF8409A 1 0
mem 0xFFF8409C 1 0
mem 0xFFF84099 1 0
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_latch_phase0_prior1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF8409A 1 1
mem 0xFFF8409C 1 1
mem 0xFFF84099 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_latch_phase2_prior0
pc 0xC8948
reg r4 1
reg r5 2
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF8409A 1 0
mem 0xFFF8409C 1 0
mem 0xFFF84099 1 0
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_latch_phase2_prior1
pc 0xC8948
reg r4 1
reg r5 2
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF8409A 1 1
mem 0xFFF8409C 1 1
mem 0xFFF84099 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_latch_phase4_prior0
pc 0xC8948
reg r4 1
reg r5 4
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF8409A 1 0
mem 0xFFF8409C 1 0
mem 0xFFF84099 1 0
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_latch_phase4_prior1
pc 0xC8948
reg r4 1
reg r5 4
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF8409A 1 1
mem 0xFFF8409C 1 1
mem 0xFFF84099 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_age_1799
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84092 2 1798
mem 0xFFF8409A 1 1
mem 0xFFF8409C 1 1
mem 0xFFF84099 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1799
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_age_1800
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84092 2 1799
mem 0xFFF8409A 1 1
mem 0xFFF8409C 1 1
mem 0xFFF84099 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 1800
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case qual_age_65535
pc 0xC8948
reg r4 1
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84092 2 65534
mem 0xFFF8409A 1 1
mem 0xFFF8409C 1 1
mem 0xFFF84099 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 65535
expect 0xFFF9E020 1 1
expect 0xFFF9E024 1 1
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case active_saturates_ffff
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 65535
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 65535
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case request_zero_clears_active_count
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84088 2 900
mem 0xFFF84094 1 1
mem 0xFFF84095 1 1
mem 0xFFF84097 1 1
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 0
expect 0xFFF84095 1 0
expect 0xFFF84098 1 1
expectend RETURNED
end
case active_edge_cap_0
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84084 2 0
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case active_edge_cap_5
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84084 2 5
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 6
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case active_edge_cap_100
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
mem 0xFFF84084 2 100
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 21
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case native_request_sequence_1
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 1
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case native_request_sequence_20
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 1
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
expect 0xFFF9E000 1 1
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 20
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case native_request_sequence_120
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 1
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
expect 0xFFF9E000 1 2
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 120
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case native_request_sequence_190
pc 0xC8948
reg r4 1
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 1
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
expect 0xFFF9E000 1 4
expect 0xFFF9E004 1 1
expect 0xFFF9E008 2 190
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 1
expect 0xFFF9E02C 1 1
expect 0xFFF84094 1 1
expect 0xFFF84095 1 1
expect 0xFFF84098 1 1
expectend RETURNED
end
case hold_off_capture_despite_rawac_on
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 0
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
pin 0xFFF9F020 4 0 0 1
pin 0xFFF9F020 4 1 1 2
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case recapture_on_capture_control_falls
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 0
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
pin 0xFFF9F01C 4 1 0 1
pin 0xFFF9F01C 4 0 1 2
pin 0xFFF9F020 4 0 0 1
pin 0xFFF9F020 4 1 1 2
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 60
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 160
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case hold_on_capture_control_rises
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 9216
stackarg 5 2
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 0
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
pin 0xFFF9F01C 4 0 0 1
pin 0xFFF9F01C 4 1 1 2
pin 0xFFF9F020 4 0 0 1
pin 0xFFF9F020 4 1 1 2
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 80
expect 0xFFF9E014 2 100
expect 0xFFF9E018 2 120
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 2
expect 0xFFF9E02C 1 2
expectcall 0x1B1190 0xC8B96 0x64FC8
expectcall 0x1B1190 0xC8CF2 0x650A4
expectend RETURNED
end
case hold_original_gear_row_capture
pc 0xC8948
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 1
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0xfff9e000
stackarg 12 0xfff9e004
stackarg 13 0xfff9e008
stackarg 14 0xfff9e00c
stackarg 15 0xfff9e010
stackarg 16 0xfff9e014
stackarg 17 0xfff9e018
stackarg 18 0xfff9e01c
stackarg 19 0xfff9e020
stackarg 20 0xfff9e024
stackarg 21 0xfff9e028
stackarg 22 0xfff9e02c
call 0xC8948
maxsteps 1800000
poke 0xC8948 reg r4 0
poke 0xC8948 reg r5 0
poke 0xC8948 reg r6 0
poke 0xC8948 reg r7 0
pin 0xFFF9F014 4 1 0 1
pin 0xFFF9F014 4 6 1 2
pin 0xFFF9F010 4 0 0 1
pin 0xFFF9F010 4 65535 1 2
pin 0xFFF9F020 4 0 0 1
pin 0xFFF9F020 4 1 1 2
expect 0xFFF9E000 1 0
expect 0xFFF9E004 1 0
expect 0xFFF9E008 2 0
expect 0xFFF9E00C 2 20
expect 0xFFF9E010 2 120
expect 0xFFF9E014 2 150
expect 0xFFF9E018 2 190
expect 0xFFF9E01C 2 0
expect 0xFFF9E020 1 0
expect 0xFFF9E024 1 0
expect 0xFFF9E028 1 6
expect 0xFFF9E02C 1 6
expectcall 0x1B1190 0xC8C5E 0x65068
expectcall 0x1B1190 0xC8DBA 0x65004
expectend RETURNED
end
