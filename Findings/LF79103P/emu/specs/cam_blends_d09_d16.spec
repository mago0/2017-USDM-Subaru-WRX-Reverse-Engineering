# CAM / D-09..D-16 (CAMPAIGN.md section 4.1): blends and the 1x/2x flag in the cam-target parent.
# The parent starts at 0x16203C (movmu.l r8,@-r15; GBR = 0xFFF890EC). That start was missing from
# data/functions.csv (added 2026-12-02; 0x161FC8 is a separate 19-instruction function), which is why the
# decompiler scan finds no caller of the blends FUN_00164518 (intake) and FUN_00168370 (exhaust).
# 0x1623AC-0x1623B2: mov.l -> 0xFFF8AE6E; mov.b @r4,r0; tst #0x80,r0; movrt r1 (a boolean argument).
# State: RAM filled with 0x10 (with all-zero RAM the flag has no visible effect).
# Intake frame at 0x164518: r15 = 0xFFF9EE54; param_9 = n4 (0xFFF9EE64); param_15 = n10 (0xFFF9EE7C).

case flag_clear    # FFF8AE6E bit7 = 0
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
mem 0xFFF8AE6E 1 0x10
maxsteps 3000000
watch 0xFFF8BFB0 0xFFF8C040
expectend RETURNED
expect 0xFFF8C000 2 0xF0E7
expect 0xFFF8BFB4 2 0x0007
end

case flag_set    # bit7 = 1: intake and exhaust outputs switch to other values
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
mem 0xFFF8AE6E 1 0x90
maxsteps 3000000
watch 0xFFF8BFB0 0xFFF8C040
expectend RETURNED
expect 0xFFF8C000 2 0xF347
expect 0xFFF8BFB4 2 0x0036
end

case ab_w0    # A/B weight 0: all on one side
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
poke 0x164518 mem 0xFFF9EE7C 4 0
maxsteps 3000000
watch 0xFFF8BFB0 0xFFF8C040
expectend RETURNED
expect 0xFFF8C020 2 0xF0E7
expect 0xFFF8C022 2 0x0
end

case ab_w4000    # -2899 / -966 (linear, sum -3865)
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
poke 0x164518 mem 0xFFF9EE7C 4 0x4000
maxsteps 3000000
watch 0xFFF8BFB0 0xFFF8C040
expectend RETURNED
expect 0xFFF8C020 2 0xF4AD
expect 0xFFF8C022 2 0xFC3A
end

case ab_w8000    # -1932 / -1933
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
poke 0x164518 mem 0xFFF9EE7C 4 0x8000
maxsteps 3000000
watch 0xFFF8BFB0 0xFFF8C040
expectend RETURNED
expect 0xFFF8C020 2 0xF874
expect 0xFFF8C022 2 0xF873
end

case ab_wffff    # weight 0xFFFF: all on the other side (u16/65535)
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
poke 0x164518 mem 0xFFF9EE7C 4 0xFFFF
maxsteps 3000000
watch 0xFFF8BFB0 0xFFF8C040
expectend RETURNED
expect 0xFFF8C020 2 0x0
expect 0xFFF8C022 2 0xF0E7
end

case tgv_arg    # FFF8BA80 reaches the intake blend as param_9
pc 0x16203C
fill 0xFFF80000 0x1E000 0x10
mem 0xFFF8BA80 2 0x1234
stopat 0x164518
maxsteps 3000000
watch 0 1
expectend STOPAT
expect 0xFFF9EE64 4 0x1234
end
