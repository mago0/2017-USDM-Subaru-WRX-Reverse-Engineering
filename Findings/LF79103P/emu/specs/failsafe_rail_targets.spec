# Stock-only fail-safe rail-target probes. No ROM overrides, call stubs, hardware or auth/key-state stimuli.
# FFF99846 and FFF8ABFD are not supplied. Existing evaluator enable is a raw component precondition.
# Equal A/B values are distinguished by native instruction paths, not patched calibration.
case fault_a1_b0_mode0_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode0_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 0
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode1_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode1_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 1
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode2_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode2_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode3_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 3
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode3_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 3
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode4_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode4_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 4
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode255_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 255
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_mode255_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 255
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_load0_speed255
pc 0x16CD74
reg r4 0
reg r5 255
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_load255_speed0
pc 0x16CD74
reg r4 255
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b0_load255_speed255
pc 0x16CD74
reg r4 255
reg r5 255
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode0_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode0_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 0
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode1_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode1_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 1
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode2_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode2_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode3_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 3
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode3_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 3
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode4_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode4_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 4
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode255_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 255
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_mode255_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 255
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_load0_speed255
pc 0x16CD74
reg r4 0
reg r5 255
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_load255_speed0
pc 0x16CD74
reg r4 255
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a0_b1_load255_speed255
pc 0x16CD74
reg r4 255
reg r5 255
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode0_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode0_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 0
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode1_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 1
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode1_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 1
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode2_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode2_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode3_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 3
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode3_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 3
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode4_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 4
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode4_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 4
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode255_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 255
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_mode255_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 255
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_load0_speed255
pc 0x16CD74
reg r4 0
reg r5 255
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_load255_speed0
pc 0x16CD74
reg r4 255
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case fault_a1_b1_load255_speed255
pc 0x16CD74
reg r4 255
reg r5 255
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 574
expectend RETURNED
end
case healthy_override0
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 24590
expectend RETURNED
end
case healthy_override1
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 1
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
expect 0xFFF9D000 2 16393
expectend RETURNED
end
case A_only_read
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
stopat 0x16d02c
expectreg r0 574
expectreg gbr 302144
expectend STOPAT
end
case B_only_read
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
stopat 0x16d026
expectreg r0 574
expectreg gbr 302144
expectend STOPAT
end
case both_read_before_unsigned_min
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
stopat 0x16cf14
expectreg r0 574
expectreg r6 574
expectreg gbr 302144
expectend STOPAT
end
case equal_pair_selects_B_path
pc 0x16CD74
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
watch 0xFFF9D000 0xFFF9D004
stopat 0x16d026
expectreg r0 574
expectreg gbr 302144
expectend STOPAT
end
case healthy_no_A
pc 0x16CD74
stopat 0x16d02a
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
expect 0xFFF9D000 2 24590
expectend RETURNED
end
case healthy_no_B
pc 0x16CD74
stopat 0x16d024
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
expect 0xFFF9D000 2 24590
expectend RETURNED
end
case equal_pair_no_A_final
pc 0x16CD74
stopat 0x16d02a
reg r4 0
reg r5 0
reg r6 2
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 4294561792
stackarg 15 4294561794
stackarg 16 4294561795
expect 0xFFF9D000 2 574
expectend RETURNED
end
case real_caller_flags_2
pc 0x16C518
mem 0xFFF892DA 1 2
watch 0xFFF8C062 0xFFF8C064
expect 0xFFF8C062 2 574
expectend RETURNED
end
case real_caller_flags_4
pc 0x16C518
mem 0xFFF892DA 1 4
watch 0xFFF8C062 0xFFF8C064
expect 0xFFF8C062 2 574
expectend RETURNED
end
case real_caller_flags_6
pc 0x16C518
mem 0xFFF892DA 1 6
watch 0xFFF8C062 0xFFF8C064
expect 0xFFF8C062 2 574
expectend RETURNED
end
case real_caller_no_A
pc 0x16C518
stopat 0x16d02a
expectend RETURNED
end
case real_caller_no_B
pc 0x16C518
stopat 0x16d024
expectend RETURNED
end
case eval_to_A_fff8a292_64
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xfff8a292 1 64
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_to_A_fff8a292_128
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xfff8a292 1 128
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_to_A_fff8a107_1
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xfff8a107 1 1
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_to_A_fff8a107_2
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xfff8a107 1 2
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_to_A_fff8a107_4
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xfff8a107 1 4
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_to_A_fff8a107_8
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xfff8a107 1 8
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_A_retained_active
pc 0x8E7EA
call 0x8E7EA
call 0x16C518
pin 0xFFF99809 1 8
pin 0xFFF8A292 1 64 0 1
pin 0xFFF8A292 1 0 1 3
expectmask 0xFFF892DA 1 2 2
expect 0xFFF8C062 2 574
expectend RETURNED
end
case eval_A_inactive_clear
pc 0x8E7EA
call 0x8E7EA
call 0x16C518
pin 0xFFF99809 1 8 0 1
pin 0xFFF99809 1 0 1 3
pin 0xFFF8A292 1 64
stopat 0x16D02A
expectmask 0xFFF892DA 1 2 0
expectend RETURNED
end
case eval_B_seeded_active_0
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 0
mem 0xFFF892DA 1 4
stopat 0x16D024
expectmask 0xFFF892DA 1 4 0
expectend RETURNED
end
case eval_B_seeded_active_8
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xFFF892DA 1 4
expect 0xFFF8C062 2 574
expectmask 0xFFF892DA 1 4 4
expectend RETURNED
end
case eval_known_sources_do_not_set_B
pc 0x8E7EA
call 0x16C518
mem 0xFFF99809 1 8
mem 0xFFF8A271 1 255
mem 0xFFF8A292 1 255
mem 0xFFF8A107 1 255
stopat 0x16D024
expectmask 0xFFF892DA 1 4 0
expect 0xFFF8C062 2 574
expectend RETURNED
end
