# EGRVSS / D-17: stock minimum 0x35286 = 2, hysteresis 0x35287 = 1.
# Permit model parameters follow egr_permit.spec; all other gates pass, bypass = 0.
# FFF8522C stores the speed comparator result, independent of the other permit gates.
case new_speed_0
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 23 0
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF8522C 1 0
watch 0xFFF8522C 0xFFF8522D
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF8522C 1 0
end
case new_speed_1
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 23 1
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF8522C 1 0
watch 0xFFF8522C 0xFFF8522D
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF8522C 1 0
end
case new_speed_2
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 23 2
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF8522C 1 0
watch 0xFFF8522C 0xFFF8522D
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF8522C 1 1
end
case held_speed_0
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 23 0
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF8522C 1 1
watch 0xFFF8522C 0xFFF8522D
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
expect 0xFFF8522C 1 0
end
case held_speed_1
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 23 1
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF8522C 1 1
watch 0xFFF8522C 0xFFF8522D
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF8522C 1 1
end
case held_speed_2
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 3 1
stackarg 4 3
stackarg 8 0x20
stackarg 9 4
stackarg 23 2
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
mem 0xFFF8522C 1 1
watch 0xFFF8522C 0xFFF8522D
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
expect 0xFFF8522C 1 1
end
