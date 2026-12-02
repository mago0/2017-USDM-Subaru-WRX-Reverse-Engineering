# S0 harness requests for plan items D-31/D-32/D-33 (TARGET_UNKNOWN) and U-02 (ARRAY_MEMBER).
# Rows derived from these runs are in data/indirect_descriptor_refs.csv.
#
# D-31..D-33: FUN_000DE4xx selects r4 by flags held in r14 / r13 / r12 and calls jsr @r11 in every arm:
#   0xDE54C r4 = 0x669D4 (r14 != 0)  0xDE55C r4 = 0x669E0 (r14 == 0, r13 != 0)
#   0xDE56C r4 = 0x669EC (r14 == 0, r13 == 0, r12 != 0)  0xDE578 r4 = 0x669F8 (all three 0)
# Each case enters at 0xDE542 (selector registers set there), r2 = scratch for the delay-slot store,
# and stops at the call target (r11 = 0x1AF974; an earlier jsr @r11 at 0xDE534 uses descriptor 0x66A28).
# U-02: 0xAFF2A loads r4 = 0x72F10 (path: flag bit7 set at 0xAFF00, FFF8AE8B != 3; the other
# members are 0x72EEC / 0x72EF8 / 0x72F04); the lookup is jsr @r2 at 0xAFF64 with r2 = 0x7408 after
# the FFF891B8 gate chain and FFF8D424 >= cal 0x62AA4. The case enters at 0xAFF54 with r4 = 0x72F10.

case d31    # r14 != 0
pc 0xDE542
reg r2 0xFFF9E800
reg r11 0x1AF974
poke 0xDE542 reg r14 1
stopat 0x1AF974
watch 0 1
expectend STOPAT
expectreg r4 0x669D4
expectreg pr 0xDE550
end

case d32    # r14 == 0, r13 != 0
pc 0xDE542
reg r2 0xFFF9E800
reg r11 0x1AF974
poke 0xDE542 reg r14 0
poke 0xDE542 reg r13 1
stopat 0x1AF974
watch 0 1
expectend STOPAT
expectreg r4 0x669E0
expectreg pr 0xDE560
end

case d33    # r14 == 0, r13 == 0, r12 != 0
pc 0xDE542
reg r2 0xFFF9E800
reg r11 0x1AF974
poke 0xDE542 reg r14 0
poke 0xDE542 reg r13 0
poke 0xDE542 reg r12 1
stopat 0x1AF974
watch 0 1
expectend STOPAT
expectreg r4 0x669EC
expectreg pr 0xDE570
end

case u02    # descriptor 0x72F10 reaches the call at 0xAFF64 (target 0x7408)
pc 0xAFF54
reg r4 0x72F10
reg r5 0
stopat 0x7408
watch 0 1
expectend STOPAT
expectreg r4 0x72F10
expectreg pr 0xAFF68
end
