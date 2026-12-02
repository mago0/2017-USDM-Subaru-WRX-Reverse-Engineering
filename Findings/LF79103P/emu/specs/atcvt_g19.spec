# ATCVT / G-19: Idle Speed Target (In Drive, AT/CVT) 0x2D33B, "never used on a manual car". Single reader FUN_00102430
# (desc 0x68B38, called from the idle task FUN_000FE91C at 0xFF99C): r4 = FFF8ADA4 bit4 (from the PREVIOUS cycle; this
# cycle's bit4 is written later, at 0x10001E); r4 == 0 -> output = r6 (the other target, GBR+0x110), r4 != 0 -> output =
# G-19(coolant FFF88DD4) << 6 (rpm raw), into FFF8B8BE.
# FFF8ADA4 bit4 = FUN_001051F4(bit0, bit2, cal 0x2ADE5 bit1) = bit0 || (!bit2 && cal); cal 0x2ADE5 = 0x07 (undefined) so
# bit1 = 1 on this ROM. bit0 = idle-state condition FUN_00103998; bit2 = latch FUN_00103AF0 (set when GBR+0x2C == +0x2E,
# cleared while bit0 is set, 0 at power-up). Neither is a transmission coding.

case gate_bit0_set    # bit0 set -> open regardless
pc 0x1051F4
reg r4 1
reg r5 1
reg r6 0
reg r7 0xFFF8ADA0
watch 0xFFF8ADA0 0xFFF8ADA1
expectend RETURNED
expect 0xFFF8ADA0 1 1
end

case gate_latch_clear_cal_set    # bit2 clear, cal bit set -> open
pc 0x1051F4
reg r4 0
reg r5 0
reg r6 1
reg r7 0xFFF8ADA0
watch 0xFFF8ADA0 0xFFF8ADA1
expectend RETURNED
expect 0xFFF8ADA0 1 1
end

case gate_latch_set    # bit2 set, bit0 clear -> closed (the stock steady state)
pc 0x1051F4
reg r4 0
reg r5 1
reg r6 1
reg r7 0xFFF8ADA0
watch 0xFFF8ADA0 0xFFF8ADA1
expectend RETURNED
expect 0xFFF8ADA0 1 0
end

case gate_cal_clear    # cal bit clear -> only bit0 opens it
pc 0x1051F4
reg r4 0
reg r5 0
reg r6 0
reg r7 0xFFF8ADA0
watch 0xFFF8ADA0 0xFFF8ADA1
expectend RETURNED
expect 0xFFF8ADA0 1 0
end

case reader_closed    # gate closed: output = r6 passthrough
pc 0x102430
reg r4 0
reg r5 0x6000
reg r6 0xB80
reg r7 0xFFF8B8BE
watch 0xFFF8B8BE 0xFFF8B8C0
expectend RETURNED
expect 0xFFF8B8BE 2 0x0B80
end

case reader_open    # gate open: G-19 cell 6 (coolant 0x6000) = 80 -> 80 << 6 = 0x1400 (1000 rpm)
pc 0x102430
reg r4 1
reg r5 0x6000
reg r6 0xB80
reg r7 0xFFF8B8BE
watch 0xFFF8B8BE 0xFFF8B8C0
expectend RETURNED
expect 0xFFF8B8BE 2 0x1400
end

case task_prev_bit4_set    # idle task with FFF8ADA4 bit4 left set by the previous cycle: the AT/CVT target is looked up
pc 0xFE91C
mem 0xFFF88DD4 2 0x6000
mem 0xFFF8ADA4 1 0x10
logcall 0x102430
maxsteps 400000
watch 0xFFF8B8BE 0xFFF8B8C0
expectend RETURNED
expectcall 0x102430 0xFF9A0 1
expect 0xFFF8B8BE 2 0x1400
end

case task_steady    # zeroed RAM: bit4 previously 0 -> passthrough; this cycle ends with ADA4 = 0x44 (bit0 0, bit2 1, bit4 0)
pc 0xFE91C
mem 0xFFF88DD4 2 0x6000
logcall 0x102430
maxsteps 400000
watch 0xFFF8ADA4 0xFFF8ADA5
expectend RETURNED
expectcall 0x102430 0xFF9A0 0
expect 0xFFF8ADA4 1 0x44
end
