# DASHPOT / D-57,D-58: falling feedback-enable edge captures the bounded prior correction plus residual.
# Signed /255 bounds apply during release; this is not a claim that the captured term is a pure integral.
# Unit-gain bench controls preserve the request across the modeled exit; zero release step may hold.
# Repeated-call register pokes reapply ordinary function inputs, not ROM changes. No call stubs or ROM overrides.

case capture_positive
pc 0xFB584
reg r4 3
reg r5 1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 0
mem 0xFFF84E82 2 0
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 1000
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 1000
expectend RETURNED
end

case capture_negative
pc 0xFB584
reg r4 3
reg r5 -1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 0
mem 0xFFF84E82 2 0
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 64536
expect 0xFFF9E010 2 64536
expect 0xFFF84E80 2 64536
expectend RETURNED
end

case no_falling_edge_no_capture
pc 0xFB584
reg r4 3
reg r5 1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 0
mem 0xFFF84E82 2 0
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 0
expect 0xFFF9E010 2 0
expect 0xFFF84E80 2 0
expectend RETURNED
end

case idle_still_on_no_capture
pc 0xFB584
reg r4 3
reg r5 1000
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 0
mem 0xFFF84E82 2 0
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 0
expect 0xFFF9E010 2 0
expect 0xFFF84E80 2 0
expectend RETURNED
end

case positive_two_releases
pc 0xFB584
reg r4 3
reg r5 1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 0
mem 0xFFF84E82 2 0
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
call 0xFB584
call 0xFB584
poke 0xFB584 reg r4 3
poke 0xFB584 reg r5 1000
poke 0xFB584 reg r6 0
poke 0xFB584 reg r7 0
expect 0xFFF9E000 2 986
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 986
expectend RETURNED
end

case negative_two_releases
pc 0xFB584
reg r4 3
reg r5 -1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 0
mem 0xFFF84E82 2 0
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
call 0xFB584
call 0xFB584
poke 0xFB584 reg r4 3
poke 0xFB584 reg r5 -1000
poke 0xFB584 reg r6 0
poke 0xFB584 reg r7 0
expect 0xFFF9E000 2 64574
expect 0xFFF9E010 2 64536
expect 0xFFF84E80 2 64574
expectend RETURNED
end

case positive_limit_0
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 993
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 993
expectend RETURNED
end

case positive_limit_5242
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 5242
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 498
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 498
expectend RETURNED
end

case positive_limit_10485
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 10485
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 298
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 298
expectend RETURNED
end

case positive_limit_15728
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 15728
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 98
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 98
expectend RETURNED
end

case negative_limit_0
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 64536
mem 0xFFF84E82 2 64536
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 64555
expect 0xFFF9E010 2 64536
expect 0xFFF84E80 2 64555
expectend RETURNED
end

case negative_limit_5242
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 5242
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 64536
mem 0xFFF84E82 2 64536
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 65038
expect 0xFFF9E010 2 64536
expect 0xFFF84E80 2 65038
expectend RETURNED
end

case negative_limit_10485
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 10485
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 64536
mem 0xFFF84E82 2 64536
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 0
expect 0xFFF9E010 2 64536
expect 0xFFF84E80 2 0
expectend RETURNED
end

case positive_zero_decay_holds
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 -512
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 1000
expect 0xFFF9E010 2 1000
expect 0xFFF84E80 2 1000
expectend RETURNED
end

case negative_fast_decay_reaches_zero
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 -512
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 64536
mem 0xFFF84E82 2 64536
mem 0xFFF84E84 1 0
logcall 0x1AF6D8
expect 0xFFF9E000 2 0
expect 0xFFF9E010 2 64536
expect 0xFFF84E80 2 0
expectend RETURNED
end

case repeated_capture_adds_residual
pc 0xFB584
reg r4 3
reg r5 1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 500
mem 0xFFF84E82 2 500
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 1500
expect 0xFFF9E010 2 1500
expect 0xFFF84E80 2 1500
expectend RETURNED
end

case positive_absolute_capture_cap
pc 0xFB584
reg r4 3
reg r5 1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 4500
mem 0xFFF84E82 2 4500
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 4751
expect 0xFFF9E010 2 4751
expect 0xFFF84E80 2 4751
expectend RETURNED
end

case negative_absolute_capture_cap
pc 0xFB584
reg r4 3
reg r5 -1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 63536
mem 0xFFF84E82 2 63536
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 63161
expect 0xFFF9E010 2 63161
expect 0xFFF84E80 2 63161
expectend RETURNED
end

case engine_not_running_clears
pc 0xFB584
reg r4 1
reg r5 1000
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 1
logcall 0x1AF6D8
expect 0xFFF9E000 2 0
expect 0xFFF9E010 2 0
expect 0xFFF84E80 2 0
expectend RETURNED
end

case request_adds_carry_0
pc 0x100D50
reg r4 1000
reg r5 0
reg r6 65535
reg r7 64
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
expect 0xFFF9E000 2 2000
expectend RETURNED
end

case request_adds_carry_1000
pc 0x100D50
reg r4 1000
reg r5 0
reg r6 65535
reg r7 64
stackarg 0 1
stackarg 1 0
stackarg 2 1000
stackarg 3 0xFFF9E000
expect 0xFFF9E000 2 3000
expectend RETURNED
end

case request_adds_carry_993
pc 0x100D50
reg r4 1000
reg r5 0
reg r6 65535
reg r7 64
stackarg 0 1
stackarg 1 0
stackarg 2 993
stackarg 3 0xFFF9E000
expect 0xFFF9E000 2 2993
expectend RETURNED
end

case request_adds_carry_-1000
pc 0x100D50
reg r4 1000
reg r5 0
reg r6 65535
reg r7 64
stackarg 0 1
stackarg 1 0
stackarg 2 -1000
stackarg 3 0xFFF9E000
expect 0xFFF9E000 2 1000
expectend RETURNED
end

case request_adds_carry_-3000
pc 0x100D50
reg r4 1000
reg r5 0
reg r6 65535
reg r7 64
stackarg 0 1
stackarg 1 0
stackarg 2 -3000
stackarg 3 0xFFF9E000
expect 0xFFF9E000 2 0
expectend RETURNED
end

case bounded_feedback_idle_0
pc 0xFB744
reg r4 1
reg r5 1000
reg r6 1
reg r7 1000
stackarg 0 65535
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 1
stackarg 11 0
stackarg 12 0
stackarg 13 4294565888
stackarg 14 4294565904
stackarg 15 4294565920
stackarg 16 4294565936
stackarg 17 4294565952
stackarg 18 4294565968
expect 0xFFF9E000 2 0
expectend RETURNED
end

case bounded_feedback_idle_1
pc 0xFB744
reg r4 1
reg r5 1000
reg r6 1
reg r7 1000
stackarg 0 65535
stackarg 1 1
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 1
stackarg 11 0
stackarg 12 0
stackarg 13 4294565888
stackarg 14 4294565904
stackarg 15 4294565920
stackarg 16 4294565936
stackarg 17 4294565952
stackarg 18 4294565968
expect 0xFFF9E000 2 1000
expectend RETURNED
end

case request_before_idle_exit
pc 0x100D50
reg r4 1000
reg r5 1000
reg r6 65535
reg r7 64
stackarg 0 1
stackarg 1 0
stackarg 2 0
stackarg 3 0xFFF9E000
expect 0xFFF9E000 2 3000
expectend RETURNED
end

case bounded_feedback_update_frozen
pc 0xFB744
reg r4 0
reg r5 1000
reg r6 1
reg r7 1000
stackarg 0 65535
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 1
stackarg 11 0
stackarg 12 0
stackarg 13 4294565888
stackarg 14 4294565904
stackarg 15 4294565920
stackarg 16 4294565936
stackarg 17 4294565952
stackarg 18 4294565968
mem 0xFFF84E88 2 1000
expect 0xFFF9E000 2 1000
expectend RETURNED
end

case fixed_reference_fraction_two_releases_1
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 5242
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 1000
mem 0xFFF84E82 2 1000
mem 0xFFF84E84 1 0
call 0xFB584
poke 0xFB584 reg r4 3
poke 0xFB584 reg r5 0
poke 0xFB584 reg r6 0
poke 0xFB584 reg r7 0
expect 0xFFF9E000 2 491
expect 0xFFF84E80 2 491
expect 0xFFF84E82 2 1000
expect 0xFFF84E74 2 498
expectend RETURNED
end

case fixed_reference_fraction_two_releases_-1
pc 0xFB584
reg r4 3
reg r5 0
reg r6 0
reg r7 0
stackarg 0 5242
stackarg 1 0xFFF9E000
stackarg 2 0xFFF9E010
stackarg 3 0xFFF9E020
stackarg 4 0xFFF9E030
stackarg 5 0xFFF9E040
stackarg 6 0xFFF9E050
mem 0xFFF84E80 2 -1000
mem 0xFFF84E82 2 -1000
mem 0xFFF84E84 1 0
call 0xFB584
poke 0xFB584 reg r4 3
poke 0xFB584 reg r5 0
poke 0xFB584 reg r6 0
poke 0xFB584 reg r7 0
expect 0xFFF9E000 2 65057
expect 0xFFF84E80 2 65057
expect 0xFFF84E82 2 64536
expect 0xFFF84E76 2 65038
expectend RETURNED
end
