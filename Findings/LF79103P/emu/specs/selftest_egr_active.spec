# Self-test: EGR-active hysteresis detector FUN_0010A4D4 (disassembly/egr_active_hysteresis_10a4d4.asm).
# r4 = permit, r5 = target EGR rate (FFF8ADD9 in the caller), r6 = output byte pointer.
# State byte FFF85230; stock cal 0x350C0 (hysteresis) = 6, 0x350C1 (threshold) = 38.
# Expected: inactive -> active needs rate >= 38/2 = 19; active stays while rate >= (38-6)/2 = 16;
# output = (rate test) AND permit; state = rate test (independent of permit).

case off_below          # state 0, rate 18 -> out 0, state 0
pc 0x10A4D4
reg r4 1
reg r5 18
reg r6 0xFFF9E000
watch 0xFFF85230 0xFFF85231
watch 0xFFF9E000 0xFFF9E001
expectend RETURNED
expect 0xFFF9E000 1 0
expect 0xFFF85230 1 0
end

case off_at_threshold   # state 0, rate 19 -> out 1, state 1
pc 0x10A4D4
reg r4 1
reg r5 19
reg r6 0xFFF9E000
watch 0xFFF85230 0xFFF85231
watch 0xFFF9E000 0xFFF9E001
expectend RETURNED
expect 0xFFF9E000 1 1
expect 0xFFF85230 1 1
end

case on_in_band         # state 1, rate 16 -> out 1, state 1
pc 0x10A4D4
reg r4 1
reg r5 16
reg r6 0xFFF9E000
mem 0xFFF85230 1 1
watch 0xFFF85230 0xFFF85231
watch 0xFFF9E000 0xFFF9E001
expectend RETURNED
expect 0xFFF9E000 1 1
expect 0xFFF85230 1 1
end

case on_below_band      # state 1, rate 15 -> out 0, state 0
pc 0x10A4D4
reg r4 1
reg r5 15
reg r6 0xFFF9E000
mem 0xFFF85230 1 1
watch 0xFFF85230 0xFFF85231
watch 0xFFF9E000 0xFFF9E001
expectend RETURNED
expect 0xFFF9E000 1 0
expect 0xFFF85230 1 0
end

case no_permit          # state 0, rate 40, permit 0 -> out 0, state 1
pc 0x10A4D4
reg r4 0
reg r5 40
reg r6 0xFFF9E000
watch 0xFFF85230 0xFFF85231
watch 0xFFF9E000 0xFFF9E001
expectend RETURNED
expect 0xFFF9E000 1 0
expect 0xFFF85230 1 1
end
