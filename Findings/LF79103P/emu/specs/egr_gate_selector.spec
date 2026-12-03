# EGR gate selector 0x37C0B bit6: permit p3, not an independent enable.
# r7 is FFF8ABB6; state FFF85226. Upper limit 0x3511C = 250,
# held hysteresis 0x34930 = 5, so held upper bound is 255.
# All cases execute stock FUN_0010A02C; other gates pass unless stated.
case selector_0_fresh_249
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 249
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_0_fresh_250
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 250
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_0_fresh_251
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 251
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 0
end
case selector_0_fresh_255
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 255
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 0
end
case selector_0_held_249
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 249
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_0_held_250
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 250
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_0_held_251
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 251
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_0_held_255
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 255
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_1_fresh_249
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 249
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_1_fresh_250
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 250
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_1_fresh_251
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 251
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF85226 1 0
end
case selector_1_fresh_255
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 255
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF85226 1 0
end
case selector_1_held_249
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 249
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_1_held_250
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 250
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_1_held_251
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 251
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case selector_1_held_255
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 255
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 1
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 1
end
case enable_off_selector_0
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 0
reg r7 249
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF85226 1 1
end
case enable_off_selector_1
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 249
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 0
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF85226 1 1
end
case diagnostic_bypass
pc 0x10A02C
reg r15 0xFFF9EF20
reg r6 1
reg r7 255
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 0
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 22 1
stackarg 23 3
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF85226 1 0
watch 0xFFF85226 0xFFF85227
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF85226 1 0
end
