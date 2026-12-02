# EGR-enable permit FUN_0010A02C (FAILSAFE_STATE_MACHINE.md section 8 dependency): every gate, one knockout each.
# Parameters: p1..p4 = r4..r7; p(k) for k >= 5 = stack argument n(k-5) at entry (r15 = 0xFFF9EF20).
# Call-site sources (decompiled FUN_00108B98; ROM bits folded to constants by the decompiler):
#   p1 FFF8D435   p2 FFF8D56C   p3 0x37C0B bit6 (cal)   p4 FFF8ABB6   p5 FFF88A3B bit5   p6 FFF889F2
#   p7 FFF9DD61   p8 0x37C0A bit5 (cal, EGR Enable)    p9 FFF99844   p10 local   p11 FFF8D44C  p12 FFF8D447
#   p13 FFF8ADDC  p14 FFF8AE1F  p15 FFF889F6  p16 const 0  p17 p18 locals
#   p19 FFF891B8 bit1  p20 FFF8926A bit0  p21 FFF891B8 bit2  p22 FFF891B8 bit7  p23 FFF8926A bit3
#   p24 FFF891B8 bit6  p25 FFF891B9 bit5  p26 FFF891BA bit1  p27 FFF99846 bit1 (bypass)
#   p28 FFF99835 (vehicle speed)  p29 FFF8ADD1 bit6  p30 FFF818FC  p31 FFF895B8  p32 permit out
# Permit = p27, or: p1 <= 0xFA (0xFF held) and (p3 == 0 or p4 <= 0xFA (0xFF held)) and p7 > 0x7F (cal 0x34931)
#   and p6 >= 0x34 (0x32 held) and p9 == 3 and p8 and not p10-latch and (p16 or not p5) and p17..p26 all 0
#   and p14 > 3 and p15-window(p13) and p28 >= 2 (1 held; cal 0x35286/0x35287) and not p29
#   and lookup(desc 0x68F5C, p31) <= p30.

case pass_p3_set    # stock p3 = 1 with FFF8ABB6 = 0: permitted
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0x1
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
end

case p3_set_abb6_high    # p3 = 1 adds FFF8ABB6 <= 0xFA: 0xFE fails
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0x1
reg r7 0xfe
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p3_clear_abb6_high    # 0x37C0B bit6 clear removes that gate: permitted (not a second enable)
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0x0
reg r7 0xfe
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
end

case p1_high    # FFF8D435 > 0xFA
pc 0x10A02C
reg r15 0xFFF9EF20
reg r4 0xfb
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p5_set    # FFF88A3B bit5 set (p16 = 0)
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 0 0x1
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p6_low    # FFF889F2 < 0x34
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0x33
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p7_low    # FFF9DD61 <= 0x7F
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0x7f
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p8_clear    # EGR Enable 0x37C0A bit5 clear
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x0
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p9_not3    # FFF99844 != 3
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x2
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p10_set    # p10 set: latch output 1 blocks permit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 5 0x1
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p14_low    # FFF8AE1F <= 3
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x3
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p17_set    # local set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 12 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p18_set    # local set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 13 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p19_set    # FFF891B8 bit1 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 14 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p20_set    # FFF8926A bit0 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 15 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p21_set    # FFF891B8 bit2 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 16 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p22_set    # FFF891B8 bit7 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 17 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p23_set    # FFF8926A bit3 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 18 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p24_set    # FFF891B8 bit6 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 19 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p25_set    # FFF891B9 bit5 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 20 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p26_set    # FFF891BA bit1 set: inhibit
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 21 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p28_slow    # vehicle speed FFF99835 < 2 km/h (EGRVSS)
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x1
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p29_set    # FFF8ADD1 bit6 set
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x1
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 24 0x1
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case p27_bypass_all_fail    # FFF99846 bit1 bypasses every other gate
pc 0x10A02C
reg r15 0xFFF9EF20
reg r4 0xfb
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0x0
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 12 0x1
stackarg 22 0x1
stackarg 23 0x3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
end
