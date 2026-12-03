# Stock REVCUT reset component and native caller. No ROM edits/overrides or call stubs.
# Registers/stackargs are the isolated component ABI; whole-caller cases use its real input RAM.
# No authentication/key-state stimuli; FFF99846 and FFF8ABFD remain unsupplied.
# Output/latch assertions are software contracts, not injector/fuel-return or physical-time claims.
# Two native-read STOPAT cases and two matched unvisited-site controls identify equal-valued fields.
case edge_r0_m39602_l0_mode0
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r0_m39602_l0_mode1
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r0_m39602_l1_mode0
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r0_m39602_l1_mode1
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r0_m39603_l0_mode0
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r0_m39603_l0_mode1
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r0_m39603_l1_mode0
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r0_m39603_l1_mode1
pc 0xC9EC4
reg r4 0
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34303_m39602_l0_mode0
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r34303_m39602_l0_mode1
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r34303_m39602_l1_mode0
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r34303_m39602_l1_mode1
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r34303_m39603_l0_mode0
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r34303_m39603_l0_mode1
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case edge_r34303_m39603_l1_mode0
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34303_m39603_l1_mode1
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39602_l0_mode0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39602_l0_mode1
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39602_l1_mode0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39602_l1_mode1
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39603_l0_mode0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39603_l0_mode1
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39603_l1_mode0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34304_m39603_l1_mode1
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39602_l0_mode0
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39602_l0_mode1
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39602_l1_mode0
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39602_l1_mode1
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39603_l0_mode0
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39603_l0_mode1
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39603_l1_mode0
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r34305_m39603_l1_mode1
pc 0xC9EC4
reg r4 34305
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39602_l0_mode0
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39602_l0_mode1
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39602_l1_mode0
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39602_l1_mode1
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39603_l0_mode0
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39603_l0_mode1
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39603_l1_mode0
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case edge_r65535_m39603_l1_mode1
pc 0xC9EC4
reg r4 65535
reg r5 30000
reg r6 10000
reg r7 39603
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case speed_mode0_0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case speed_mode0_254
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 254
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case speed_mode0_255
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 255
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case speed_mode1_0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case speed_mode1_254
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 254
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case speed_mode1_255
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 255
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 1
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case bound_p1000_o10000
pc 0xC9EC4
reg r4 34304
reg r5 1000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 1000
expectend RETURNED
end
case bound_p30000_o0
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 0
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case bound_p30000_o31999
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 31999
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 1
expectend RETURNED
end
case bound_p30000_o32000
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 32000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 0
expectend RETURNED
end
case bound_p30000_o32001
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 32001
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 0
expectend RETURNED
end
case release_other_request_0
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case release_other_request_1
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 1
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case both_requests_prior1000
pc 0xC9EC4
reg r4 34304
reg r5 1000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 1
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case both_requests_prior30000
pc 0xC9EC4
reg r4 34304
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 1
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 0
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF9E000 2 22000
expectend RETURNED
end
case identity_full_entry_read
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
stopat 0xC9F4A
expectreg gbr 0x24316
expectreg r0 0xFFFF8600
expectend STOPAT
end
case identity_full_reset_read
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
stopat 0xC9F5C
expectreg gbr 0x24316
expectreg r0 0xFFFF8600
expectend STOPAT
end
case negative_stage_entry_site
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
stopat 0xC9F48
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case negative_stage_reset_site
pc 0xC9EC4
reg r4 34303
reg r5 30000
reg r6 10000
reg r7 39602
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
mem 0xFFF840C4 1 0
mem 0xFFF840C5 1 1
stopat 0xC9F5A
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF9E000 2 30000
expectend RETURNED
end
case caller_r34303_m39602_l1
pc 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39602
mem 0xFFF840C5 1 1
pin 0xFFF8D424 2 34303 0 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF8B492 2 30000
expectend RETURNED
end
case caller_r34304_m39602_l0
pc 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39602
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34304 0 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
case caller_r34303_m39603_l1
pc 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39603
mem 0xFFF840C5 1 1
pin 0xFFF8D424 2 34303 0 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
case caller_r34303_m39603_l0
pc 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39603
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34303 0 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF8B492 2 30000
expectend RETURNED
end
case falling_prefix1_map39602
pc 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39602
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34305 0 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
case falling_prefix2_map39602
pc 0xCD818
call 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39602
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34305 0 1
pin 0xFFF8D424 2 34304 1 2
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
case falling_prefix3_map39602
pc 0xCD818
call 0xCD818
call 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39602
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34305 0 1
pin 0xFFF8D424 2 34304 1 2
pin 0xFFF8D424 2 34303 2 3
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 0
expect 0xFFF8B492 2 30000
expectend RETURNED
end
case falling_prefix1_map39603
pc 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39603
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34305 0 1
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
case falling_prefix2_map39603
pc 0xCD818
call 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39603
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34305 0 1
pin 0xFFF8D424 2 34304 1 2
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
case falling_prefix3_map39603
pc 0xCD818
call 0xCD818
call 0xCD818
mem 0xFFF8B54E 2 30000
mem 0xFFF8B576 2 10000
mem 0xFFF89384 2 39603
mem 0xFFF840C5 1 0
pin 0xFFF8D424 2 34305 0 1
pin 0xFFF8D424 2 34304 1 2
pin 0xFFF8D424 2 34303 2 3
expect 0xFFF840C4 1 1
expect 0xFFF840C5 1 1
expect 0xFFF8B492 2 22000
expectend RETURNED
end
