# AXISSRC / D-56: Post-Start Idle Air Decay Delay (TGV Closed) 0x2E4C4 - "its coolant input is inferred from the sibling table".
# FUN_0010152C (called from FUN_000FE91C at 0xFFB34) reads D-56 (desc 0x689A0) and its sibling Post-Start Idle Air Decay Delay
# 0x2D824 (desc 0x68964) at 0x1017B8 / 0x1017C6 with the same registers: r5 = start type (stack arg n6, FFF8AC9B),
# r6 = X = stack arg n4 = word FFF88DD6; stack arg n3 (FFF8AE44 bit4, TGV forced closed) picks the descriptor.
# FFF88DD6 = coolant at start: FUN_0008C814 latches FFF891B0 into it on a rising edge of FFF88E6A bit3 (previous state in
# FFF891C0 bit3), or 0xB000 (70 C) when FFF891B8 bit1 (sensor fault) is set. FUN_00078D8E forms FFF891B0 = 1.6 * E70 - 4096
# from the Coolant Temp Sensor Scaling (0x625D2) output, the same formula that gives the live coolant FFF88DD4 from E78, so
# both are in the definitions' Coolant Temp axis unit (x / 409.6 - 40 C).

case latch_start_edge    # rising edge: coolant FFF891B0 latched
pc 0x8C814
mem 0xFFF88E6A 1 0x08
mem 0xFFF891C0 1 0x00
mem 0xFFF891B8 1 0x00
mem 0xFFF891B0 2 0x6000
mem 0xFFF88DD6 2 0x1111
watch 0xFFF88DD6 0xFFF88DD8
expectend RETURNED
expect 0xFFF88DD6 2 0x6000
end

case latch_sensor_fault    # sensor fault flag: default 0xB000 = 70 C
pc 0x8C814
mem 0xFFF88E6A 1 0x08
mem 0xFFF891C0 1 0x00
mem 0xFFF891B8 1 0x02
mem 0xFFF891B0 2 0x6000
mem 0xFFF88DD6 2 0x1111
watch 0xFFF88DD6 0xFFF88DD8
expectend RETURNED
expect 0xFFF88DD6 2 0xB000
end

case latch_no_edge    # bit3 already set before: no edge, value kept
pc 0x8C814
mem 0xFFF88E6A 1 0x08
mem 0xFFF891C0 1 0x08
mem 0xFFF891B8 1 0x00
mem 0xFFF891B0 2 0x6000
mem 0xFFF88DD6 2 0x1111
watch 0xFFF88DD6 0xFFF88DD8
expectend RETURNED
expect 0xFFF88DD6 2 0x1111
end

case lookup_d56_tgv_closed    # TGV closed: D-56 descriptor, X = n4 (coolant at start), r8 -> r5 in the delay slot
pc 0x10152C
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 1
stackarg 4 0x6000
stackarg 5 0
stackarg 6 2
stackarg 7 0xFFF9EE00
stackarg 8 0xFFF9EE10
stackarg 9 0xFFF9EE20
stackarg 10 0xFFF9EE30
stackarg 11 0xFFF9EE40
stackarg 12 0xFFF9EE50
stackarg 13 0xFFF9EE60
stopat 0x1017B8
maxsteps 200000
watch 0 1
expectend STOPAT
expectreg r4 0x689A0
expectreg r6 0x6000
expectreg r8 2
end

case lookup_sibling    # TGV normal: sibling 0x2D824 with the same X and start type
pc 0x10152C
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0x6000
stackarg 5 0
stackarg 6 2
stackarg 7 0xFFF9EE00
stackarg 8 0xFFF9EE10
stackarg 9 0xFFF9EE20
stackarg 10 0xFFF9EE30
stackarg 11 0xFFF9EE40
stackarg 12 0xFFF9EE50
stackarg 13 0xFFF9EE60
stopat 0x1017C6
maxsteps 200000
watch 0 1
expectend STOPAT
expectreg r4 0x68964
expectreg r6 0x6000
expectreg r8 2
end

