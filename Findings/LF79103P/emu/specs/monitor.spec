# MONITOR / D-63, D-64, G-15..G-18: stock lookup identity and main/model comparison.
# Four pairs: tolerance 3 raw counts; mismatch counters are tested before increment (20 -> status).
# Arm is active-low FFF88F08 bit0; readiness byte FFF9DD61 must exceed 76.
# No stubs, ROM overrides or faults on a car. P0606 index 702 is checked at the real scheduler callsite.
# The chained tests supply that independently verified argument at the synthetic call boundary.

case ch1_d3_count20
pc 0x189FD8
reg r4 16003
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E8 2 20
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch1_d4_count19
pc 0x189FD8
reg r4 16004
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E8 2 19
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch1_d4_count20
pc 0x189FD8
reg r4 16004
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E8 2 20
expect 0xFFF9E000 1 1
expectend RETURNED
end

case ch1_d-4_count20
pc 0x189FD8
reg r4 15996
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E8 2 20
expect 0xFFF9E000 1 1
expectend RETURNED
end

case ch2_d3_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16003
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E4 2 20
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch2_d4_count19
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16004
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E4 2 19
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch2_d4_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16004
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E4 2 20
expect 0xFFF9E000 1 2
expectend RETURNED
end

case ch2_d-4_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 15996
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E4 2 20
expect 0xFFF9E000 1 2
expectend RETURNED
end

case ch3_d3_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16003
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E6 2 20
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch3_d4_count19
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16004
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E6 2 19
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch3_d4_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16004
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E6 2 20
expect 0xFFF9E000 1 3
expectend RETURNED
end

case ch3_d-4_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 15996
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E6 2 20
expect 0xFFF9E000 1 3
expectend RETURNED
end

case ch4_d3_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16003
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E2 2 20
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch4_d4_count19
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16004
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E2 2 19
expect 0xFFF9E000 1 128
expectend RETURNED
end

case ch4_d4_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 16004
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E2 2 20
expect 0xFFF9E000 1 4
expectend RETURNED
end

case ch4_d-4_count20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 1
stackarg 4 15996
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E2 2 20
expect 0xFFF9E000 1 4
expectend RETURNED
end

case stale_20
pc 0x189FD8
reg r4 16000
reg r5 16000
reg r6 16000
reg r7 16000
stackarg 0 16000
stackarg 1 16000
stackarg 2 0
stackarg 3 0
stackarg 4 16000
stackarg 5 16000
stackarg 6 0xFFF9E000
mem 0xFFF874E0 2 20
expect 0xFFF9E000 1 5
expectend RETURNED
end

case full_load_0
pc 0x18B4BC
reg r4 0
reg r5 0
reg r6 0xFFF9E000
logcall 0x1B0520
expect 0xFFF9E000 2 17428
expectcall 0x1B0520 0x18B4D0 0x6B9B0
expectend RETURNED
end

case full_load_16384
pc 0x18B4BC
reg r4 0
reg r5 16384
reg r6 0xFFF9E000
logcall 0x1B0520
expect 0xFFF9E000 2 23899
expectcall 0x1B0520 0x18B4D0 0x6B9B0
expectend RETURNED
end

case full_load_32768
pc 0x18B4BC
reg r4 0
reg r5 32768
reg r6 0xFFF9E000
logcall 0x1B0520
expect 0xFFF9E000 2 30370
expectcall 0x1B0520 0x18B4D0 0x6B9B0
expectend RETURNED
end

case throttle_minimum
pc 0x18F974
reg r4 0
reg r5 16000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0xFFF9E000
stackarg 7 0xFFF9E010
stackarg 8 0xFFF9E020
stackarg 9 0xFFF9E030
stackarg 10 0xFFF9E040
stackarg 11 0xFFF9E050
stackarg 12 0xFFF9E060
stackarg 13 0xFFF9E070
stackarg 14 0xFFF9E080
stackarg 15 0xFFF9E090
stackarg 16 0xFFF9E0A0
stackarg 17 0xFFF9E0B0
stackarg 18 0xFFF9E0C0
stackarg 19 0xFFF9E0D0
stackarg 20 0xFFF9E0E0
stackarg 21 0xFFF9E0F0
stackarg 22 0xFFF9E100
stackarg 23 0xFFF9E110
stackarg 24 0xFFF9E120
stackarg 25 0xFFF9E130
logcall 0x1B0520
logcall 0x1B354C
expect 0xFFF9E020 2 0
expect 0xFFF9E030 2 0
expect 0xFFF9E0F0 2 0
expect 0xFFF9E100 2 0
expectend RETURNED
expectcall 0x1B354C 0x18FA0A 0x6C1D8
expectcall 0x1B354C 0x18FA1E 0x6C1C4
expectcall 0x1B354C 0x18FA8A 0x6C160
expectcall 0x1B354C 0x18FA9E 0x6C14C
expectcall 0x1B0520 0x18F9C0 0x6C1EC
end

case throttle_maximum
pc 0x18F974
reg r4 0
reg r5 27200
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0xFFF9E000
stackarg 7 0xFFF9E010
stackarg 8 0xFFF9E020
stackarg 9 0xFFF9E030
stackarg 10 0xFFF9E040
stackarg 11 0xFFF9E050
stackarg 12 0xFFF9E060
stackarg 13 0xFFF9E070
stackarg 14 0xFFF9E080
stackarg 15 0xFFF9E090
stackarg 16 0xFFF9E0A0
stackarg 17 0xFFF9E0B0
stackarg 18 0xFFF9E0C0
stackarg 19 0xFFF9E0D0
stackarg 20 0xFFF9E0E0
stackarg 21 0xFFF9E0F0
stackarg 22 0xFFF9E100
stackarg 23 0xFFF9E110
stackarg 24 0xFFF9E120
stackarg 25 0xFFF9E130
logcall 0x1B0520
logcall 0x1B354C
expect 0xFFF9E020 2 65535
expect 0xFFF9E030 2 65535
expect 0xFFF9E0F0 2 65535
expect 0xFFF9E100 2 65535
expectend RETURNED
expectcall 0x1B354C 0x18FA0A 0x6C1D8
expectcall 0x1B354C 0x18FA1E 0x6C1C4
expectcall 0x1B354C 0x18FA8A 0x6C160
expectcall 0x1B354C 0x18FA9E 0x6C14C
expectcall 0x1B0520 0x18F9C0 0x6C1EC
end

case wrapper_clean
pc 0x18A2C8
mem 0xFFF8B578 2 16000
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 0
mem 0xFFF9DD61 1 77
expectmask 0xFFF8B27F 1 1 0
expectend RETURNED
end

case wrapper_mismatch_enabled
pc 0x18A2C8
mem 0xFFF8B578 2 16004
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 0
mem 0xFFF9DD61 1 77
expectmask 0xFFF8B27F 1 1 1
expectend RETURNED
end

case wrapper_mismatch_not_armed
pc 0x18A2C8
mem 0xFFF8B578 2 16004
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 1
mem 0xFFF9DD61 1 77
expectmask 0xFFF8B27F 1 1 0
expectend RETURNED
end

case wrapper_mismatch_before_ready
pc 0x18A2C8
mem 0xFFF8B578 2 16004
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 0
mem 0xFFF9DD61 1 76
expectmask 0xFFF8B27F 1 1 0
expectend RETURNED
end

case aggregate_latch_sets
pc 0x18AD90
reg r4 0
reg r5 0
reg r6 0
reg r7 1
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF87514 1 0
expect 0xFFF9E000 1 1
expectend RETURNED
end

case aggregate_latch_stays_set
pc 0x18AD90
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF87514 1 1
expect 0xFFF9E000 1 1
expectend RETURNED
end

case aggregate_latch_clear_initial
pc 0x18AD90
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF87514 1 0
expect 0xFFF9E000 1 0
expectend RETURNED
end

# Mismatch-to-P0606 queue proof with the real diagnostic dispatcher.
case mismatch_to_dtc_queue
pc 0x18A2C8
call 0x18AC20
call 0xB13F8
call 0xA175C
poke 0xA175C reg r4 702
mem 0xFFF8B578 2 16004
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 0
mem 0xFFF9DD61 1 77
expectmask 0xFFF8B27F 1 1 1
expectmask 0xFFF8B288 1 1 1
expectmask 0xFFF8A6F0 1 8 8
expect 0xFFF8A2E8 1 2
expect 0xFFF8A2E9 1 0x57
expect 0xFFF8A2EA 1 0x40
expectend RETURNED
end
case scheduled_p0606_dispatch
pc 0x1E288C
reg r12 0xA175C
mem 0xFFF8A6F0 1 8
mem 0xFFF8A701 1 1
logcall 0xA175C
stopat 0x1E2894
expectcall 0xA175C 0x1E2894 702
expect 0xFFF8A2E8 1 2
expect 0xFFF8A2E9 1 0x57
expect 0xFFF8A2EA 1 0x40
expectend STOPAT
end

# Mismatch-to-P0606 queue proof with the real diagnostic dispatcher.
case mismatch_to_current_fault
pc 0x18A2C8
call 0x18AC20
call 0xB13F8
call 0xA175C
call 0xA1FF0
call 0x8E7EA
poke 0xA175C reg r4 702
mem 0xFFF8B578 2 16004
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 0
mem 0xFFF9DD61 1 77
mem 0xFFF99809 1 8
expectmask 0xFFF8B27F 1 1 1
expectmask 0xFFF8B288 1 1 1
expectmask 0xFFF8A6F0 1 8 8
expectmask 0xFFF813B7 1 0x40 0x40
expectmask 0xFFF8935C 1 0x80 0x80
expectmask 0xFFF893A0 1 1 1
expectend RETURNED
end
# Mismatch-to-P0606 queue proof with the real diagnostic dispatcher.
case matched_no_current_fault
pc 0x18A2C8
call 0x18AC20
call 0xB13F8
call 0xA175C
call 0xA1FF0
call 0x8E7EA
poke 0xA175C reg r4 702
mem 0xFFF8B578 2 16000
mem 0xFFF8C20C 2 16000
mem 0xFFF8B28A 1 1
mem 0xFFF874E8 2 20
mem 0xFFF88F08 1 0
mem 0xFFF9DD61 1 77
mem 0xFFF99809 1 8
expectmask 0xFFF8B27F 1 1 0
expectmask 0xFFF8B288 1 1 0
expectmask 0xFFF8A6F0 1 8 0
expectmask 0xFFF813B7 1 0x40 0
expectmask 0xFFF8935C 1 0x80 0
expectmask 0xFFF893A0 1 1 0
expectend RETURNED
end