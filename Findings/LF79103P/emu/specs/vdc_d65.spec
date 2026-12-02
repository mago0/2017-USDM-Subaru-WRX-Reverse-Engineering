# VDC / D-65: VDC Torque Request Correction 0x3E58C (desc 0x69AC0, lookup at 0x1260CE in FUN_00125E70, called from 0x1202B6).
# Torque words use the table axis unit (x - 10000) / 10 N m. When the lookup runs (no hold flags p6 / p7 / p11), the request is
# rebuilt from a byte: p2 (FFF8917D) * 16 + 10000, or p10 (FFF89186) * 20 + 10000 when p9 is set and p3 clear; the word
# argument p1 (FFF88C46) is NOT used on that path. Lookup input = clamp(request - p8 + 10000), floor 8000; p8 = FFF8BA9C
# (torque estimate from the torque model FUN_0011E444). FFF8917D / FFF89186 / FFF88C46 are copied from received-frame
# buffer bytes (FUN_000979E6 / FUN_00094862, with missing-frame defaults); which CAN ID fills them is not mapped.
# Stack args at entry: n0..n6 = p5..p11, n7..n15 = output pointers p12..p20 (here 0xFFF9E000 + 0x10 * k).

case c46_ignored    
pc 0x125E70
reg r4 11000
reg r5 0
reg r6 0
reg r7 10000
stackarg 0 10000
stackarg 1 0
stackarg 2 0
stackarg 3 10500
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565904
stackarg 9 4294565920
stackarg 10 4294565936
stackarg 11 4294565952
stackarg 12 4294565968
stackarg 13 4294565984
stackarg 14 4294566000
stackarg 15 4294566016
logcall 0x1AF974
watch 0xFFF9E000 0xFFF9E090
expectend RETURNED
expect 0xFFF9E050 2 0x251C
expect 0xFFF9E040 2 0x265C
end

case byte_p2    
pc 0x125E70
reg r4 0
reg r5 64
reg r6 0
reg r7 10000
stackarg 0 10000
stackarg 1 0
stackarg 2 0
stackarg 3 10000
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565904
stackarg 9 4294565920
stackarg 10 4294565936
stackarg 11 4294565952
stackarg 12 4294565968
stackarg 13 4294565984
stackarg 14 4294566000
stackarg 15 4294566016
logcall 0x1AF974
watch 0xFFF9E000 0xFFF9E090
expectend RETURNED
expect 0xFFF9E050 2 0x2B10
expect 0xFFF9E040 2 0x3132
end

case byte_p10    
pc 0x125E70
reg r4 0
reg r5 0
reg r6 0
reg r7 10000
stackarg 0 10000
stackarg 1 0
stackarg 2 0
stackarg 3 10000
stackarg 4 1
stackarg 5 64
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565904
stackarg 9 4294565920
stackarg 10 4294565936
stackarg 11 4294565952
stackarg 12 4294565968
stackarg 13 4294565984
stackarg 14 4294566000
stackarg 15 4294566016
logcall 0x1AF974
watch 0xFFF9E000 0xFFF9E090
expectend RETURNED
expect 0xFFF9E050 2 0x2C10
expect 0xFFF9E040 2 0x2710
end

case floor    
pc 0x125E70
reg r4 0
reg r5 0
reg r6 0
reg r7 10000
stackarg 0 10000
stackarg 1 0
stackarg 2 0
stackarg 3 13000
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565904
stackarg 9 4294565920
stackarg 10 4294565936
stackarg 11 4294565952
stackarg 12 4294565968
stackarg 13 4294565984
stackarg 14 4294566000
stackarg 15 4294566016
logcall 0x1AF974
watch 0xFFF9E000 0xFFF9E090
expectend RETURNED
expect 0xFFF9E050 2 0x1F40
expect 0xFFF9E040 2 0x265C
end
