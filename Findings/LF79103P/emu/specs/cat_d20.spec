# CAT / D-20: readiness timer and all resolved bit5 consumer classes.
# Thresholds are raw calls, compared before increment; no wall-clock cadence is assumed.
# Mode transition is stated numerically (4 -> 1), not as proof of an immediate physical heat output.
# No stubs or ROM overrides. Delay-latch probes use zero RPM to isolate rising-edge versus held behavior.

case not_yet_steady
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 149
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 150
expectend RETURNED
end

case steady_threshold
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 150
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 1
expect 0xFFF85578 2 151
expectend RETURNED
end

case small_threshold_before
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 102
stackarg 16 10205
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 79
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 80
expectend RETURNED
end

case small_threshold_at
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 102
stackarg 16 10205
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 80
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 1
expect 0xFFF85578 2 81
expectend RETURNED
end

case large_threshold_before
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 -256
stackarg 16 10000
stackarg 17 10154
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 499
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 500
expectend RETURNED
end

case large_threshold_at
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 -256
stackarg 16 10000
stackarg 17 10154
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 500
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 1
expect 0xFFF85578 2 501
expectend RETURNED
end

case idle_gate_off
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 0
expectend RETURNED
end

case inhibit18
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 1
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 0
expectend RETURNED
end

case inhibit19
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 1
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 0
expectend RETURNED
end

case invalid_change
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 -32768
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 0
expectend RETURNED
end

case not_running
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 0
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 1001
expectend RETURNED
end

case pedal_not_a_direct_gate
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 200
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 1
expect 0xFFF85578 2 1001
expectend RETURNED
end

case start_inhibit
pc 0x118E1C
reg r4 4
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 1
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 1001
expectend RETURNED
end

case wrong_mode
pc 0x118E1C
reg r4 1
reg r5 0
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 3
stackarg 2 1
stackarg 3 0
stackarg 4 20
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 1
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 10000
stackarg 17 10000
stackarg 18 0
stackarg 19 1000
stackarg 20 0
stackarg 21 0
stackarg 22 0
stackarg 23 4294565888
stackarg 24 4294565904
mem 0xFFF85578 2 1000
logcall 0x1B1A4C
watch 0xFFF85578 0xFFF8557F
expectcall 0x1B1A4C 0x118F0C 0x69628
expect 0xFFF9E000 1 0
expect 0xFFF85578 2 0
expectend RETURNED
end

case mode4_to_1_before
pc 0x118164
reg r4 3
reg r5 1
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 4
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 3
stackarg 21 1
stackarg 22 0
stackarg 23 0
stackarg 24 0
stackarg 25 0
stackarg 26 4294565888
mem 0xFFF85554 2 2
expect 0xFFF9E000 1 4
expect 0xFFF85554 2 3
expectend RETURNED
end

case mode4_to_1_at
pc 0x118164
reg r4 3
reg r5 1
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 4
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 3
stackarg 21 1
stackarg 22 0
stackarg 23 0
stackarg 24 0
stackarg 25 0
stackarg 26 4294565888
mem 0xFFF85554 2 3
expect 0xFFF9E000 1 1
expect 0xFFF85554 2 4
expectend RETURNED
end

case mode4_to_1_reset
pc 0x118164
reg r4 3
reg r5 1
reg r6 0
reg r7 20
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 4
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 3
stackarg 21 0
stackarg 22 0
stackarg 23 0
stackarg 24 0
stackarg 25 0
stackarg 26 4294565888
mem 0xFFF85554 2 10
expect 0xFFF9E000 1 4
expect 0xFFF85554 2 0
expectend RETURNED
end

case spark_event_ready_0
pc 0xD1510
reg r4 0
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1000
stackarg 3 0
stackarg 4 0
stackarg 5 0xFFF9E000
stackarg 6 0xFFF9E010
stackarg 7 0xFFF9E020
stackarg 8 0xFFF9E030
stackarg 9 0xFFF9E040
stackarg 10 0xFFF9E050
logcall 0x1B3758
expect 0xFFF9E020 1 0
expectend RETURNED
end

case fuel_event_ready_0
pc 0xE05F8
reg r4 0
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E010
stackarg 4 0xFFF9E020
stackarg 5 0xFFF9E030
stackarg 6 0xFFF9E040
stackarg 7 0xFFF9E050
logcall 0x1B3758
expect 0xFFF9E040 1 0
expectend RETURNED
end

case spark_event_ready_1
pc 0xD1510
reg r4 1
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 1000
stackarg 3 0
stackarg 4 0
stackarg 5 0xFFF9E000
stackarg 6 0xFFF9E010
stackarg 7 0xFFF9E020
stackarg 8 0xFFF9E030
stackarg 9 0xFFF9E040
stackarg 10 0xFFF9E050
logcall 0x1B3758
expect 0xFFF9E020 1 1
expectend RETURNED
end

case fuel_event_ready_1
pc 0xE05F8
reg r4 1
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E010
stackarg 4 0xFFF9E020
stackarg 5 0xFFF9E030
stackarg 6 0xFFF9E040
stackarg 7 0xFFF9E050
logcall 0x1B3758
expect 0xFFF9E040 1 1
expectend RETURNED
end

case delay_D20CC_low
pc 0xD20CC
reg r4 0
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF842A4 2 123
mem 0xFFF842A6 1 0
mem 0xFFF842A7 1 1
expect 0xFFF9E000 2 123
expect 0xFFF842A4 2 123
expectend RETURNED
end

case delay_D20CC_rising
pc 0xD20CC
reg r4 1
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF842A4 2 123
mem 0xFFF842A6 1 0
mem 0xFFF842A7 1 1
expect 0xFFF9E000 2 65535
expect 0xFFF842A4 2 65535
expectend RETURNED
end

case delay_D20CC_held
pc 0xD20CC
reg r4 1
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF842A4 2 123
mem 0xFFF842A6 1 1
mem 0xFFF842A7 1 1
expect 0xFFF9E000 2 123
expect 0xFFF842A4 2 123
expectend RETURNED
end

case delay_E0574_low
pc 0xE0574
reg r4 0
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF8456C 2 123
mem 0xFFF8456E 1 0
expect 0xFFF9E000 2 123
expect 0xFFF8456C 2 123
expectend RETURNED
end

case delay_E0574_rising
pc 0xE0574
reg r4 1
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF8456C 2 123
mem 0xFFF8456E 1 0
expect 0xFFF9E000 2 65535
expect 0xFFF8456C 2 65535
expectend RETURNED
end

case delay_E0574_held
pc 0xE0574
reg r4 1
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF8456C 2 123
mem 0xFFF8456E 1 1
expect 0xFFF9E000 2 123
expect 0xFFF8456C 2 123
expectend RETURNED
end

case delay_1180D0_low
pc 0x1180D0
reg r4 0
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF85544 2 123
mem 0xFFF85547 1 0
mem 0xFFF85546 1 1
expect 0xFFF9E000 2 123
expect 0xFFF85544 2 123
expectend RETURNED
end

case delay_1180D0_rising
pc 0x1180D0
reg r4 1
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF85544 2 123
mem 0xFFF85547 1 0
mem 0xFFF85546 1 1
expect 0xFFF9E000 2 65535
expect 0xFFF85544 2 65535
expectend RETURNED
end

case delay_1180D0_held
pc 0x1180D0
reg r4 1
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF85544 2 123
mem 0xFFF85547 1 1
mem 0xFFF85546 1 1
expect 0xFFF9E000 2 123
expect 0xFFF85544 2 123
expectend RETURNED
end
