# Restricted producer coverage: all five CURRENT ABI inputs remain zero.
# Saved ordinary selector bytes test pointer-output copy/retention, NOT nonzero creation or lifecycle/key state.
# No contact/history globals, authentication fields, ROM overrides, call stubs or RAM fills supplied.
case fuel_zero_inputs_retains_0
pc 0xE20FC
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845F0 1 0
mem 0xFFF9E000 1 170
expect 0xFFF845F0 1 0
expect 0xFFF9E000 1 0
expect 0xFFF845F1 1 0
expect 0xFFF845F2 1 0
expect 0xFFF845F3 1 0
expectend RETURNED
end
case fuel_zero_inputs_retains_1
pc 0xE20FC
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845F0 1 1
mem 0xFFF9E000 1 170
expect 0xFFF845F0 1 1
expect 0xFFF9E000 1 1
expect 0xFFF845F1 1 0
expect 0xFFF845F2 1 0
expect 0xFFF845F3 1 0
expectend RETURNED
end
case fuel_zero_inputs_retains_2
pc 0xE20FC
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845F0 1 2
mem 0xFFF9E000 1 170
expect 0xFFF845F0 1 2
expect 0xFFF9E000 1 2
expect 0xFFF845F1 1 0
expect 0xFFF845F2 1 0
expect 0xFFF845F3 1 0
expectend RETURNED
end
case fuel_zero_inputs_retains_3
pc 0xE20FC
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845F0 1 3
mem 0xFFF9E000 1 170
expect 0xFFF845F0 1 3
expect 0xFFF9E000 1 3
expect 0xFFF845F1 1 0
expect 0xFFF845F2 1 0
expect 0xFFF845F3 1 0
expectend RETURNED
end
case fuel_zero_inputs_retains_4
pc 0xE20FC
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845F0 1 4
mem 0xFFF9E000 1 170
expect 0xFFF845F0 1 4
expect 0xFFF9E000 1 4
expect 0xFFF845F1 1 0
expect 0xFFF845F2 1 0
expect 0xFFF845F3 1 0
expectend RETURNED
end
case fuel_zero_inputs_retains_255
pc 0xE20FC
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845F0 1 255
mem 0xFFF9E000 1 170
expect 0xFFF845F0 1 255
expect 0xFFF9E000 1 255
expect 0xFFF845F1 1 0
expect 0xFFF845F2 1 0
expect 0xFFF845F3 1 0
expectend RETURNED
end
case aux_zero_inputs_retains_0
pc 0xE2020
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845ED 1 0
mem 0xFFF9E000 1 170
expect 0xFFF845ED 1 0
expect 0xFFF9E000 1 0
expect 0xFFF845EE 1 0
expect 0xFFF845EF 1 0
expect 0xFFF845EC 1 0
expectend RETURNED
end
case aux_zero_inputs_retains_1
pc 0xE2020
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845ED 1 1
mem 0xFFF9E000 1 170
expect 0xFFF845ED 1 1
expect 0xFFF9E000 1 1
expect 0xFFF845EE 1 0
expect 0xFFF845EF 1 0
expect 0xFFF845EC 1 0
expectend RETURNED
end
case aux_zero_inputs_retains_2
pc 0xE2020
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845ED 1 2
mem 0xFFF9E000 1 170
expect 0xFFF845ED 1 2
expect 0xFFF9E000 1 2
expect 0xFFF845EE 1 0
expect 0xFFF845EF 1 0
expect 0xFFF845EC 1 0
expectend RETURNED
end
case aux_zero_inputs_retains_3
pc 0xE2020
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845ED 1 3
mem 0xFFF9E000 1 170
expect 0xFFF845ED 1 3
expect 0xFFF9E000 1 3
expect 0xFFF845EE 1 0
expect 0xFFF845EF 1 0
expect 0xFFF845EC 1 0
expectend RETURNED
end
case aux_zero_inputs_retains_4
pc 0xE2020
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845ED 1 4
mem 0xFFF9E000 1 170
expect 0xFFF845ED 1 4
expect 0xFFF9E000 1 4
expect 0xFFF845EE 1 0
expect 0xFFF845EF 1 0
expect 0xFFF845EC 1 0
expectend RETURNED
end
case aux_zero_inputs_retains_255
pc 0xE2020
reg r4 0
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0xFFF9E000
mem 0xFFF845ED 1 255
mem 0xFFF9E000 1 170
expect 0xFFF845ED 1 255
expect 0xFFF9E000 1 255
expect 0xFFF845EE 1 0
expect 0xFFF845EF 1 0
expect 0xFFF845EC 1 0
expectend RETURNED
end
