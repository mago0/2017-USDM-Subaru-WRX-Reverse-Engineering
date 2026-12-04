# CAM / D-09..D-16 (CAMPAIGN.md section 4.1): writer of the 1x/2x flag FFF8AE6E bit7.
# Found by the ROM-wide decompiler scan (LF79DecompScan.java): FUN_00120034 stores bit7 with
# bst.b #7 at 0x120C46 from the output of FUN_0012A5EC (bit6 at 0x120C02 from twin FUN_0012A564).
# FUN_0012A5EC(p1 = FFF88DEE, p2 = FFF8BAA8, p3 = FFF8AE6F bit2, p4 = FFF88DC6, p5 = FFF8AE6F bit4, out):
#   latch FFF859D2 := 1 if lookup(desc 0x69BD4, p4) <= p2 or p3 or p5
#   counter FFF859D0: reset to 0 when p1 >= 0xD999; else incremented (saturating), and if it was
#   already nonzero (p1 below 0xD999 on the previous call too) the latch is cleared
#   out := latch
# Stock lookup 0x69BD4 (axis 0x3EFEA = 17061..25933, data 0x3F00A) returns 1 for every input.

# --- latch function alone (out pointer 0xFFF9E800) ---
case lut_low
pc 0x1AF974
reg r4 0x69BD4
reg r5 0
watch 0 1
expectend RETURNED
expectreg r0 1
end

case lut_high
pc 0x1AF974
reg r4 0x69BD4
reg r5 0xFFFF
watch 0 1
expectend RETURNED
expectreg r0 1
end

case latch_set_by_p2    # p1 high, p2 = 1 >= lookup: set
pc 0x12A5EC
reg r4 0xFFFF
reg r5 1
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 1
end

case latch_not_set    # p1 high, p2 = 0 < lookup, no flags: stays 0
pc 0x12A5EC
reg r4 0xFFFF
reg r5 0
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 0
end

case latch_set_by_p3
pc 0x12A5EC
reg r4 0xFFFF
reg r6 1
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 1
end

case latch_set_by_p5
pc 0x12A5EC
reg r4 0xFFFF
stackarg 0 1
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 1
end

case latch_holds_high    # latched, p1 >= 0xD999, set condition false: stays 1
pc 0x12A5EC
reg r4 0xD999
mem 0xFFF859D2 1 1
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 1
expect 0xFFF859D0 2 0
end

case latch_grace_first_low    # latched, p1 = 0xD998 for the first time (counter 0): still 1
pc 0x12A5EC
reg r4 0xD998
mem 0xFFF859D2 1 1
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 1
expect 0xFFF859D0 2 1
end

case latch_clear_second_low    # latched, p1 below 0xD999 again (counter 1): cleared, even with p2 = 1
pc 0x12A5EC
reg r4 0xD998
reg r5 1
mem 0xFFF859D0 2 1
mem 0xFFF859D2 1 1
stackarg 1 0xFFF9E800
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 0
expect 0xFFF859D0 2 2
end

# --- in context: FUN_00120034 writes FFF8AE6E bit7 at 0x120C46 ---
case flag_set
pc 0x120034
mem 0xFFF88DEE 2 0xFFFF
mem 0xFFF8BAA8 2 1
watch 0xFFF8AE6E 0xFFF8AE6F
expectend RETURNED
expect 0xFFF8AE6E 1 0x80
end

case flag_cleared
pc 0x120034
mem 0xFFF88DEE 2 0xD998
mem 0xFFF8BAA8 2 1
mem 0xFFF859D0 2 1
mem 0xFFF859D2 1 1
mem 0xFFF8AE6E 1 0x80
watch 0xFFF8AE6E 0xFFF8AE6F
expectend RETURNED
expect 0xFFF8AE6E 1 0
end

case flag_held
pc 0x120034
mem 0xFFF88DEE 2 0xD999
mem 0xFFF859D2 1 1
mem 0xFFF8AE6E 1 0x80
watch 0xFFF8AE6E 0xFFF8AE6F
expectend RETURNED
expect 0xFFF8AE6E 1 0x80
end
