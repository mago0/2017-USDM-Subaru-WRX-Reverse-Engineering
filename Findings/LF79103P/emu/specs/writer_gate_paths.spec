# Revalidation of existing task-gate writers, stock ROM only; no stubs, ROM overrides or auth/key input.
# 938A fragment starts after unrelated task calls, replays the real pointer/helper/store sequence,
# and stops immediately after the write. r13 is the actual prologue mask read from stock literal 1E2668.
# This does not claim full task/scheduler reachability. The 92DB cases isolate the local state-machine contract;
# its bit7 precondition is not a key-auth model or a whole-vehicle operating-state claim.
case rpm_gate_0_0
pc 0x1E2580
reg r13 4293394431
mem 0xFFF8938A 1 21
mem 0xFFF8D424 2 0
stopat 0x1E25AC
expect 0xFFF8938A 1 21
expectreg r14 0xFFF8938A
expectreg r0 0
expectend STOPAT
end

case rpm_gate_0_65534
pc 0x1E2580
reg r13 4293394431
mem 0xFFF8938A 1 21
mem 0xFFF8D424 2 65534
stopat 0x1E25AC
expect 0xFFF8938A 1 21
expectreg r14 0xFFF8938A
expectreg r0 0
expectend STOPAT
end

case rpm_gate_0_65535
pc 0x1E2580
reg r13 4293394431
mem 0xFFF8938A 1 21
mem 0xFFF8D424 2 65535
stopat 0x1E25AC
expect 0xFFF8938A 1 149
expectreg r14 0xFFF8938A
expectreg r0 1
expectend STOPAT
end

case rpm_gate_1_64510
pc 0x1E2580
reg r13 4293394431
mem 0xFFF8938A 1 149
mem 0xFFF8D424 2 64510
stopat 0x1E25AC
expect 0xFFF8938A 1 21
expectreg r14 0xFFF8938A
expectreg r0 0
expectend STOPAT
end

case rpm_gate_1_64511
pc 0x1E2580
reg r13 4293394431
mem 0xFFF8938A 1 149
mem 0xFFF8D424 2 64511
stopat 0x1E25AC
expect 0xFFF8938A 1 149
expectreg r14 0xFFF8938A
expectreg r0 1
expectend STOPAT
end

case rpm_gate_1_64512
pc 0x1E2580
reg r13 4293394431
mem 0xFFF8938A 1 149
mem 0xFFF8D424 2 64512
stopat 0x1E25AC
expect 0xFFF8938A 1 149
expectreg r14 0xFFF8938A
expectreg r0 1
expectend STOPAT
end

case request_state_disabled_retains_bit6
pc 0x8B9C4
mem 0xFFF892DB 1 85
mem 0xFFF89309 1 7
mem 0xFFF8930A 1 25
mem 0xFFF8ADDA 1 0
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 85
expect 0xFFF89309 1 0
expect 0xFFF8930A 1 0
expect 0xFFF8930C 2 0
expectend RETURNED
end

case request_state_below_set_count
pc 0x8B9C4
mem 0xFFF892DB 1 149
mem 0xFFF89309 1 7
mem 0xFFF8930A 1 24
mem 0xFFF8ADDA 1 0
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 149
expect 0xFFF89309 1 7
expect 0xFFF8930A 1 25
expect 0xFFF8930C 2 0
expectend RETURNED
end

case request_state_set_at_count25
pc 0x8B9C4
mem 0xFFF892DB 1 149
mem 0xFFF89309 1 7
mem 0xFFF8930A 1 25
mem 0xFFF8ADDA 1 0
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 213
expect 0xFFF89309 1 4
expect 0xFFF8930A 1 26
expect 0xFFF8930C 2 1
expectend RETURNED
end

case request_state_state4_hold26
pc 0x8B9C4
mem 0xFFF892DB 1 213
mem 0xFFF89309 1 4
mem 0xFFF8930A 1 26
mem 0xFFF8ADDA 1 0
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 213
expect 0xFFF89309 1 4
expect 0xFFF8930A 1 27
expect 0xFFF8930C 2 1
expectend RETURNED
end

case request_state_state4_to5_at27
pc 0x8B9C4
mem 0xFFF892DB 1 213
mem 0xFFF89309 1 4
mem 0xFFF8930A 1 27
mem 0xFFF8ADDA 1 0
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 213
expect 0xFFF89309 1 5
expect 0xFFF8930A 1 28
expect 0xFFF8930C 2 1
expectend RETURNED
end

case request_state_state5_hold31
pc 0x8B9C4
mem 0xFFF892DB 1 213
mem 0xFFF89309 1 5
mem 0xFFF8930A 1 31
mem 0xFFF8ADDA 1 1
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 213
expect 0xFFF89309 1 5
expect 0xFFF8930A 1 32
expect 0xFFF8930C 2 1
expectend RETURNED
end

case request_state_clear_at_count32
pc 0x8B9C4
mem 0xFFF892DB 1 213
mem 0xFFF89309 1 5
mem 0xFFF8930A 1 32
mem 0xFFF8ADDA 1 1
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 149
expect 0xFFF89309 1 6
expect 0xFFF8930A 1 0
expect 0xFFF8930C 2 2
expectend RETURNED
end

case request_state_counter_saturates
pc 0x8B9C4
mem 0xFFF892DB 1 213
mem 0xFFF89309 1 5
mem 0xFFF8930A 1 255
mem 0xFFF8ADDA 1 0
mem 0xFFF88DAC 2 0
expect 0xFFF892DB 1 213
expect 0xFFF89309 1 5
expect 0xFFF8930A 1 255
expect 0xFFF8930C 2 1
expectend RETURNED
end

case request_state_two_calls_to_set
pc 0x8B9C4
mem 0xFFF892DB 1 0x95
mem 0xFFF89309 1 7
mem 0xFFF8930A 1 24
call 0x8B9C4
expect 0xFFF892DB 1 0xD5
expect 0xFFF89309 1 4
expect 0xFFF8930A 1 26
expectend RETURNED
end

case egr_writer_dirty_request_clears
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 499
mem 0xFFF8B05E 1 0x20
expectmask 0xFFF8B05E 1 0x20 0
expectend RETURNED
end

case egr_initializer_clears_dirty_request
pc 0x146880
mem 0xFFF8B05E 1 0xFF
expectmask 0xFFF8B05E 1 0x20 0
expectend RETURNED
end
