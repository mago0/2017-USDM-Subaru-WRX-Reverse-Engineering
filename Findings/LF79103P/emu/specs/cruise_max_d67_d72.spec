# CRUISE_MAX / D-67..D-72: Cruise Maximum Speed tables. Selector FUN_00173170(r4 option, r5 alternate, r6 meter code,
# r7 units; output pointer at @(4,r15) after its sts.l pr, i.e. stack arg 0 at entry):
#   r4 && r5 -> km/h 0x4BE1C (desc 0x6B5E4) / mph 0x4BE3C (0x6B5F0); r4 only -> km/h 0x4BE5C (0x6B5CC) / mph 0x4BE7C (0x6B5D8);
#   neither -> km/h 0x4BDDC (0x6B5FC) / mph 0x4BDFC (0x6B608); km/h when r7 == 0. Each is a 2D lookup by the code byte.
# Called by the cruise task FUN_0016D648 (0x16DAA4) with r4 = FFF81274 bit4, r5 = FFF8B119 bit2, r6 = FFF8AE56, r7 = FFF8AE71
# bit0; result -> FFF8C0B2, then compared as an upper bound against the cruise vehicle speed FFF8C0B6 (FUN_00173288: Cruise
# Vehicle Speed from CAN Speed 0x4B08C, filtered) in FUN_00173F6C / FUN_001767C4 / FUN_00176998.
# All six tables are in km/h (x/128); the mph-meter table holds whole-mph limits (71 / 90 mph = 0x391F / 0x4868).

case sel_kmh_code2    # table 0x4bddc[2] = 18560 (145.00 km/h)
pc 0x173170
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x4880
end

case sel_mph_code2    # table 0x4bdfc[2] = 18536 (144.81 km/h)
pc 0x173170
reg r4 0
reg r5 0
reg r6 2
reg r7 1
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x4868
end

case sel_kmh_opt_code9    # table 0x4be5c[9] = 18560 (145.00 km/h)
pc 0x173170
reg r4 1
reg r5 0
reg r6 9
reg r7 0
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x4880
end

case sel_mph_opt_code9    # table 0x4be7c[9] = 18560 (145.00 km/h)
pc 0x173170
reg r4 1
reg r5 0
reg r6 9
reg r7 1
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x4880
end

case sel_kmh_opt_alt_code4    # table 0x4be1c[4] = 25600 (200.00 km/h)
pc 0x173170
reg r4 1
reg r5 1
reg r6 4
reg r7 0
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x6400
end

case sel_mph_opt_alt_code4    # table 0x4be3c[4] = 25600 (200.00 km/h)
pc 0x173170
reg r4 1
reg r5 1
reg r6 4
reg r7 1
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x6400
end

case sel_kmh_code0    # table 0x4bddc[0] = 14592 (114.00 km/h)
pc 0x173170
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x3900
end

case sel_mph_code0    # table 0x4bdfc[0] = 14623 (114.24 km/h)
pc 0x173170
reg r4 0
reg r5 0
reg r6 0
reg r7 1
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x391f
end

case sel_kmh_code4    # table 0x4bddc[4] = 32000 (250.00 km/h)
pc 0x173170
reg r4 0
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0xFFF8C0B2
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x7d00
end

case task_kmh_code0    # cruise task: flags clear -> km/h table [0] = 0x3900 (114 km/h) in FFF8C0B2
pc 0x16D648
logcall 0x173170
maxsteps 2000000
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expectcall 0x173170 0x16DAA8 0
expect 0xFFF8C0B2 2 0x3900
end

case task_mph_code2    # cruise task: units bit FFF8AE71 bit0 set, code 2 -> mph table [2] = 0x4868 (90 mph)
pc 0x16D648
mem 0xFFF8AE71 1 1
mem 0xFFF8AE56 1 2
logcall 0x173170
maxsteps 2000000
watch 0xFFF8C0B2 0xFFF8C0B4
expectend RETURNED
expect 0xFFF8C0B2 2 0x4868
end
