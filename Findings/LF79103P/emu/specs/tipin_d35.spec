# TIPIN / D-35: stock gate invariant and latent pulse arithmetic.
# Positive leaf pulses do not imply that the ordinary stock event can arm.
# The model-flow and leaf-input cases are compositional, not a claim that RPM alone triggers the event.
# No ROM overrides or call stubs; the only externally primed event latch case is labeled explicitly.

case model_steady
pc 0xC8248
mem 0xFFF8D424 2 10240
mem 0xFFF8D444 2 303
mem 0xFFF8D416 2 512
mem 0xFFF8404E 2 10300
mem 0xFFF84050 2 10300
mem 0xFFF84052 2 10300
mem 0xFFF84054 2 10300
mem 0xFFF84056 1 1
mem 0xFFF84057 1 1
mem 0xFFF8CC14 2 32768
expect 0xFFF8B3F8 2 10300
expect 0xFFF8B3F6 2 32768
expect 0xFFF8CC14 2 32768
expectend RETURNED
end

case model_rpm_only_rise
pc 0xC8248
mem 0xFFF8D424 2 20480
mem 0xFFF8D444 2 303
mem 0xFFF8D416 2 512
mem 0xFFF8404E 2 10300
mem 0xFFF84050 2 10300
mem 0xFFF84052 2 10300
mem 0xFFF84054 2 10300
mem 0xFFF84056 1 1
mem 0xFFF84057 1 1
mem 0xFFF8CC14 2 32768
expect 0xFFF8B3F8 2 19630
expect 0xFFF8B3F6 2 42062
expect 0xFFF8CC14 2 42062
expectend RETURNED
end

case model_rpm_only_fall
pc 0xC8248
mem 0xFFF8D424 2 5120
mem 0xFFF8D444 2 303
mem 0xFFF8D416 2 512
mem 0xFFF8404E 2 10300
mem 0xFFF84050 2 10300
mem 0xFFF84052 2 10300
mem 0xFFF84054 2 10300
mem 0xFFF84056 1 1
mem 0xFFF84057 1 1
mem 0xFFF8CC14 2 32768
expect 0xFFF8B3F8 2 5206
expect 0xFFF8B3F6 2 27693
expect 0xFFF8CC14 2 27693
expectend RETURNED
end

case model_throttle_rise
pc 0xC8248
mem 0xFFF8D424 2 10240
mem 0xFFF8D444 2 303
mem 0xFFF8D416 2 512
mem 0xFFF8404E 2 98
mem 0xFFF84050 2 98
mem 0xFFF84052 2 98
mem 0xFFF84054 2 98
mem 0xFFF84056 1 1
mem 0xFFF84057 1 1
mem 0xFFF8CC14 2 32768
expect 0xFFF8B3F8 2 10300
expect 0xFFF8B3F6 2 42931
expect 0xFFF8CC14 2 42931
expectend RETURNED
end

case model_throttle_fall
pc 0xC8248
mem 0xFFF8D424 2 10240
mem 0xFFF8D444 2 0
mem 0xFFF8D416 2 512
mem 0xFFF8404E 2 10300
mem 0xFFF84050 2 10300
mem 0xFFF84052 2 10300
mem 0xFFF84054 2 10300
mem 0xFFF84056 1 1
mem 0xFFF84057 1 1
mem 0xFFF8CC14 2 32768
expect 0xFFF8B3F8 2 98
expect 0xFFF8B3F6 2 22605
expect 0xFFF8CC14 2 22605
expectend RETURNED
end

case sample_capture
pc 0x1053D4
reg r4 42062
reg r5 1
reg r6 0xFFF9E000
mem 0xFFF850E2 1 0
mem 0xFFF850E0 2 32768
expect 0xFFF9E000 2 42062
expect 0xFFF850E0 2 42062
expectend RETURNED
end

case sample_held_high
pc 0x1053D4
reg r4 42062
reg r5 1
reg r6 0xFFF9E000
mem 0xFFF850E2 1 1
mem 0xFFF850E0 2 32768
expect 0xFFF9E000 2 32768
expect 0xFFF850E0 2 32768
expectend RETURNED
end

case sample_held_low
pc 0x1053D4
reg r4 42062
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF850E2 1 0
mem 0xFFF850E0 2 32768
expect 0xFFF9E000 2 32768
expect 0xFFF850E0 2 32768
expectend RETURNED
end

case sample_falling
pc 0x1053D4
reg r4 32768
reg r5 0
reg r6 0xFFF9E000
mem 0xFFF850E2 1 1
mem 0xFFF850E0 2 42062
expect 0xFFF9E000 2 42062
expect 0xFFF850E0 2 42062
expectend RETURNED
end

case pulse_zero_change
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 32768
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_closing
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 23474
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_opening
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 36864
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 34
expect 0xFFF850EE 2 34
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_positive_modeled_flow_leaf
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 77
expect 0xFFF850EE 2 77
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_same_cylinder_hold
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 23474
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 77
expect 0xFFF850EE 2 77
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_next_cylinder_releases
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 1
stackarg 3 4
stackarg 4 20480
stackarg 5 23474
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_not_running
pc 0x105450
reg r4 2
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expectend RETURNED
end

case pulse_wrong_mode
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 1
stackarg 4 20480
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expectend RETURNED
end

case pulse_rpm_limit
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 65280
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expectend RETURNED
end

case pulse_stock_high_rpm_gain_zero
pc 0x105450
reg r4 3
reg r5 96
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expect 0xFFF9E020 1 0
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_low_rpm_gain64
pc 0x105450
reg r4 3
reg r5 16
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 36864
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 182
expect 0xFFF850EE 2 182
expect 0xFFF9E020 1 64
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_mid_rpm_gain20
pc 0x105450
reg r4 3
reg r5 48
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 36864
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 56
expect 0xFFF850EE 2 56
expect 0xFFF9E020 1 20
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_cold_gain_zero
pc 0x105450
reg r4 3
reg r5 80
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 36864
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 36864
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 0
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expect 0xFFF9E020 1 12
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

# Stock TIPIN trigger invariant; actual reset tests clearing of a dirty private TIPIN latch.
case reset_clears_tipin_latch
pc 0xE8
reg r15 0xFFFA0000
mem 0xFFF8514B 1 1
iostub 0xFFFE6030 0x03
iostub 0xFFFFD003 0x08
iostub 0xFFFFFF92 0x04
iostub 0xFFFFB803 0xA0
iostub 0xFFFFB003 0xA0
iocounter 0xFFFFF220 4 1
iostub 0xFFFFE802 0x01
iostub 0xFFFFE807 0x01
stopat 0x1E1950
maxsteps 1000000
expect 0xFFF8514B 1 0
expectmask 0xFFF8ABFA 1 0x80 0
expect 0xFFF8B8DE 2 0
expect 0xFFF8B8E0 2 0
expectend STOPAT
end

case no_arm_from_zero_context_0
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 0
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_1
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 1
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_2
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 2
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_3
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 3
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_4
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 4
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_5
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 5
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_6
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 6
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_7
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 7
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_8
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 8
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_9
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 9
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_10
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 10
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_11
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 11
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_12
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 12
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_13
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 13
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_14
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 14
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_15
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 15
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_16
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 16
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_17
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 17
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_18
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 18
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_19
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 19
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_20
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 20
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_21
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 21
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_22
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 22
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_23
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 23
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_24
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 24
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_25
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 25
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_26
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 26
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_27
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 27
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_28
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 28
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_29
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 29
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_30
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 30
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_31
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 31
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_32
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 32
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_33
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 33
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_34
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 34
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_35
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 35
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_36
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 36
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_37
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 37
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_38
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 38
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_39
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 39
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_40
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 40
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_41
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 41
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_42
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 42
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_43
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 43
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_44
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 44
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_45
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 45
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_46
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 46
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_47
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 47
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_48
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 48
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_49
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 49
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_50
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 50
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_51
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 51
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_52
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 52
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_53
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 53
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_54
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 54
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_55
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 55
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_56
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 56
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_57
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 57
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_58
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 58
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_59
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 59
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_60
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 60
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_61
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 61
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_62
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 62
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_63
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 63
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_64
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 64
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_65
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 65
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_66
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 66
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_67
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 67
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_68
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 68
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_69
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 69
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_70
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 70
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_71
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 71
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_72
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 72
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_73
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 73
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_74
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 74
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_75
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 75
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_76
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 76
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_77
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 77
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_78
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 78
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_79
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 79
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_80
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 80
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_81
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 81
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_82
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 82
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_83
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 83
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_84
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 84
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_85
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 85
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_86
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 86
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_87
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 87
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_88
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 88
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_89
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 89
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_90
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 90
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_91
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 91
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_92
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 92
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_93
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 93
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_94
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 94
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_95
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 95
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_96
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 96
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_97
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 97
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_98
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 98
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_99
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 99
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_100
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 100
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_101
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 101
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_102
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 102
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_103
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 103
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_104
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 104
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_105
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 105
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_106
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 106
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_107
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 107
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_108
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 108
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_109
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 109
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_110
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 110
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_111
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 111
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_112
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 112
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_113
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 113
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_114
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 114
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_115
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 115
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_116
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 116
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_117
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 117
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_118
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 118
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_119
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 119
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_120
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 120
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_121
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 121
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_122
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 122
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_123
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 123
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_124
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 124
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_125
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 125
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_126
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 126
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_127
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 127
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_128
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 128
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_129
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 129
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_130
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 130
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_131
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 131
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_132
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 132
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_133
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 133
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_134
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 134
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_135
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 135
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_136
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 136
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_137
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 137
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_138
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 138
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_139
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 139
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_140
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 140
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_141
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 141
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_142
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 142
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_143
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 143
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_144
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 144
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_145
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 145
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_146
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 146
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_147
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 147
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_148
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 148
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_149
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 149
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_150
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 150
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_151
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 151
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_152
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 152
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_153
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 153
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_154
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 154
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_155
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 155
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_156
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 156
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_157
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 157
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_158
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 158
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_159
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 159
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_160
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 160
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_161
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 161
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_162
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 162
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_163
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 163
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_164
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 164
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_165
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 165
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_166
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 166
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_167
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 167
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_168
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 168
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_169
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 169
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_170
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 170
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_171
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 171
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_172
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 172
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_173
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 173
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_174
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 174
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_175
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 175
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_176
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 176
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_177
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 177
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_178
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 178
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_179
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 179
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_180
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 180
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_181
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 181
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_182
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 182
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_183
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 183
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_184
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 184
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_185
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 185
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_186
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 186
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_187
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 187
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_188
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 188
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_189
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 189
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_190
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 190
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_191
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 191
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_192
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 192
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_193
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 193
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_194
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 194
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_195
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 195
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_196
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 196
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_197
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 197
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_198
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 198
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_199
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 199
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_200
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 200
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_201
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 201
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_202
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 202
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_203
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 203
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_204
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 204
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_205
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 205
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_206
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 206
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_207
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 207
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_208
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 208
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_209
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 209
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_210
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 210
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_211
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 211
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_212
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 212
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_213
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 213
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_214
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 214
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_215
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 215
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_216
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 216
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_217
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 217
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_218
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 218
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_219
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 219
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_220
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 220
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_221
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 221
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_222
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 222
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_223
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 223
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_224
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 224
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_225
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 225
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_226
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 226
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_227
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 227
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_228
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 228
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_229
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 229
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_230
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 230
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_231
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 231
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_232
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 232
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_233
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 233
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_234
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 234
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_235
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 235
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_236
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 236
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_237
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 237
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_238
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 238
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_239
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 239
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_240
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 240
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_241
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 241
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_242
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 242
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_243
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 243
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_244
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 244
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_245
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 245
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_246
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 246
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_247
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 247
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_248
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 248
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_249
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 249
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_250
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 250
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_251
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 251
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_252
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 252
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_253
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 253
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_254
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 254
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case no_arm_from_zero_context_255
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 255
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 0
expect 0xFFF9E000 1 0
expect 0xFFF8514B 1 0
expectend RETURNED
end

case externally_primed_latch_can_persist
pc 0x106D40
reg r4 3
reg r5 20480
reg r6 255
reg r7 65535
stackarg 0 4
stackarg 1 255
stackarg 2 0
stackarg 3 32767
stackarg 4 0
stackarg 5 0xFFF9E000
mem 0xFFF85148 1 1
mem 0xFFF85149 1 0
mem 0xFFF8514A 1 1
mem 0xFFF8514B 1 1
expect 0xFFF9E000 1 1
expect 0xFFF8514B 1 1
expectend RETURNED
end

case pulse_zero_gain_current_cylinder_holds
pc 0x105450
reg r4 3
reg r5 96
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 0
stackarg 3 4
stackarg 4 20480
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 77
expect 0xFFF850EE 2 77
expect 0xFFF9E020 1 0
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case pulse_zero_gain_new_cylinder_zero
pc 0x105450
reg r4 3
reg r5 96
reg r6 1024
reg r7 128
stackarg 0 0
stackarg 1 49152
stackarg 2 1
stackarg 3 4
stackarg 4 20480
stackarg 5 42062
stackarg 6 128
stackarg 7 0xFFF9E000
stackarg 8 0xFFF9E010
stackarg 9 0xFFF9E020
stackarg 10 0xFFF9E030
mem 0xFFF850EE 2 77
mem 0xFFF850F0 1 0
logcall 0x1B0320
expect 0xFFF9E000 2 0
expect 0xFFF850EE 2 0
expect 0xFFF9E020 1 0
expectcall 0x1B0320 0x1054A6 0x68BFC
expectend RETURNED
end

case opening_change_steady
pc 0x77EDC
mem 0xFFF8D444 2 256
mem 0xFFF8D447 1 64
mem 0xFFF8D448 1 64
mem 0xFFF8D449 1 64
mem 0xFFF8D44A 1 64
mem 0xFFF8D44B 1 64
mem 0xFFF8D44C 1 64
expect 0xFFF8D447 1 64
expect 0xFFF8D452 1 128
expectend RETURNED
end

case opening_change_opening
pc 0x77EDC
mem 0xFFF8D444 2 384
mem 0xFFF8D447 1 64
mem 0xFFF8D448 1 64
mem 0xFFF8D449 1 64
mem 0xFFF8D44A 1 64
mem 0xFFF8D44B 1 64
mem 0xFFF8D44C 1 64
expect 0xFFF8D447 1 96
expect 0xFFF8D452 1 160
expectend RETURNED
end

case opening_change_closing
pc 0x77EDC
mem 0xFFF8D444 2 128
mem 0xFFF8D447 1 64
mem 0xFFF8D448 1 64
mem 0xFFF8D449 1 64
mem 0xFFF8D44A 1 64
mem 0xFFF8D44B 1 64
mem 0xFFF8D44C 1 64
expect 0xFFF8D447 1 32
expect 0xFFF8D452 1 96
expectend RETURNED
end

case opening_change_opening_clamp
pc 0x77EDC
mem 0xFFF8D444 2 704
mem 0xFFF8D447 1 0
mem 0xFFF8D448 1 0
mem 0xFFF8D449 1 0
mem 0xFFF8D44A 1 0
mem 0xFFF8D44B 1 0
mem 0xFFF8D44C 1 0
expect 0xFFF8D447 1 176
expect 0xFFF8D452 1 255
expectend RETURNED
end

case opening_change_closing_clamp
pc 0x77EDC
mem 0xFFF8D444 2 0
mem 0xFFF8D447 1 176
mem 0xFFF8D448 1 176
mem 0xFFF8D449 1 176
mem 0xFFF8D44A 1 176
mem 0xFFF8D44B 1 176
mem 0xFFF8D44C 1 176
expect 0xFFF8D447 1 0
expect 0xFFF8D452 1 0
expectend RETURNED
end

case opening_change_initialize
pc 0x7824A
expect 0xFFF8D452 1 128
expect 0xFFF8D453 1 128
expect 0xFFF8D454 2 32768
expect 0xFFF8D458 1 128
expectend RETURNED
end
