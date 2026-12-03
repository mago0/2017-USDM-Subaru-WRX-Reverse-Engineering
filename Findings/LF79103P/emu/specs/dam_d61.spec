# DAM / D-61: stock-image integer arithmetic; no stubs, ROM overrides or forced authentication.
# FUN_000F8458 state 8: delta = signed16((gain[cell] * signed8(AD55) * 90) >> 16).
# DAM internal units are 1/256; the byte mirror FFF8123E uses 1/16 after FUN_000F85BC.
# Cell = 5 * rpm band + load band (FFF8AD4B, FUN_000F3044).
# These cases separate the signed step producer, state selection, update and byte mirror.
# State-8 clamp/hold/init tests are not claims that gain controls every DAM update state.

case positive_cell1
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 134
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 134
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case positive_cell13
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 16
expect 0xFFF84CF2 2 144
expect 0xFFF8B790 2 16
expect 0xFFF8B794 2 144
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case negative_cell1
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 242
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 65520
expect 0xFFF84CF2 2 112
expect 0xFFF8B790 2 65520
expect 0xFFF8B794 2 112
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case negative_cell13
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 242
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 65498
expect 0xFFF84CF2 2 90
expect 0xFFF8B790 2 65498
expect 0xFFF8B794 2 90
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case zero_cell
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 0
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 0
expect 0xFFF84CF2 2 128
expect 0xFFF8B790 2 0
expect 0xFFF8B794 2 128
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case zero_step
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 0
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 0
expect 0xFFF84CF2 2 128
expect 0xFFF8B790 2 0
expect 0xFFF8B794 2 128
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case upper_clamp
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 250
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 16
expect 0xFFF84CF2 2 256
expect 0xFFF8B790 2 16
expect 0xFFF8B794 2 256
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case lower_clamp
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 232
mem 0xFFF84CF2 2 4
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 65471
expect 0xFFF84CF2 2 0
expect 0xFFF8B790 2 65471
expect 0xFFF8B794 2 0
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case hold_input
pc 0xF8458
reg r4 1
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 128
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 128
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case initial_restore
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF84CF4 1 0
mem 0xFFF8123E 1 11
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 176
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 176
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case startup_override_1
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF8AD5B 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 176
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 176
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case startup_override_2
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF8AD5B 1 2
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 176
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 176
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case startup_override_3
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF8AD5B 1 3
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 176
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 176
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case reset_override
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF8AD58 1 10
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 0
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 0
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case hold_prevents_startup_override
pc 0xF8458
reg r4 1
mem 0xFFF8AD6A 1 8
mem 0xFFF8AD4B 1 1
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF8AD5B 1 1
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 6
expect 0xFFF84CF2 2 128
expect 0xFFF8B790 2 6
expect 0xFFF8B794 2 128
expectcall 0x1AF89C 0xF847E 0x68498
expectend RETURNED
end

case other_update_state_0
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 0
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF84CF0 2 7
mem 0xFFF8123D 1 2
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 7
expect 0xFFF84CF2 2 128
expect 0xFFF8B790 2 7
expect 0xFFF8B794 2 128
expectend RETURNED
end

case other_update_state_3
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 3
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF84CF0 2 7
mem 0xFFF8123D 1 2
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 7
expect 0xFFF84CF2 2 160
expect 0xFFF8B790 2 7
expect 0xFFF8B794 2 160
expectend RETURNED
end

case other_update_state_4
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 4
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF84CF0 2 7
mem 0xFFF8123D 1 2
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 7
expect 0xFFF84CF2 2 160
expect 0xFFF8B790 2 7
expect 0xFFF8B794 2 160
expectend RETURNED
end

case other_update_state_6
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 6
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF84CF0 2 7
mem 0xFFF8123D 1 2
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 7
expect 0xFFF84CF2 2 96
expect 0xFFF8B790 2 7
expect 0xFFF8B794 2 96
expectend RETURNED
end

case other_update_state_7
pc 0xF8458
reg r4 0
mem 0xFFF8AD6A 1 7
mem 0xFFF8AD4B 1 13
mem 0xFFF8AD55 1 6
mem 0xFFF84CF2 2 128
mem 0xFFF84CF4 1 1
mem 0xFFF84CF0 2 7
mem 0xFFF8123D 1 2
logcall 0x1AF89C
watch 0xFFF84CF0 0xFFF84CF5
watch 0xFFF8B790 0xFFF8B796
expect 0xFFF84CF0 2 7
expect 0xFFF84CF2 2 96
expect 0xFFF8B790 2 7
expect 0xFFF8B794 2 96
expectend RETURNED
end

case learning_step_5
pc 0xF3CFC
mem 0xFFF8AD4A 1 5
expect 0xFFF8AD55 1 6
expect 0xFFF84A44 1 6
expectend RETURNED
end

case learning_step_6
pc 0xF3CFC
mem 0xFFF8AD4A 1 6
expect 0xFFF8AD55 1 3
expect 0xFFF84A44 1 3
expectend RETURNED
end

case learning_step_8
pc 0xF3CFC
mem 0xFFF8AD4A 1 8
expect 0xFFF8AD55 1 233
expect 0xFFF84A44 1 233
expectend RETURNED
end

case learning_step_9
pc 0xF3CFC
mem 0xFFF8AD4A 1 9
expect 0xFFF8AD55 1 232
expect 0xFFF84A44 1 232
expectend RETURNED
end

case learning_step_10
pc 0xF3CFC
mem 0xFFF8AD4A 1 10
expect 0xFFF8AD55 1 242
expect 0xFFF84A44 1 242
expectend RETURNED
end

case coarse_mirror_0
pc 0xF85BC
mem 0xFFF8B794 2 0
expect 0xFFF8123E 1 0
expectend RETURNED
end

case coarse_mirror_128
pc 0xF85BC
mem 0xFFF8B794 2 128
expect 0xFFF8123E 1 8
expectend RETURNED
end

case coarse_mirror_255
pc 0xF85BC
mem 0xFFF8B794 2 255
expect 0xFFF8123E 1 15
expectend RETURNED
end

case coarse_mirror_256
pc 0xF85BC
mem 0xFFF8B794 2 256
expect 0xFFF8123E 1 16
expectend RETURNED
end

case cell_lowest
pc 0xF3044
mem 0xFFF8D56C 2 0
mem 0xFFF8B3E6 2 0
expect 0xFFF8AD4B 1 0
expectend RETURNED
end

case cell_load1
pc 0xF3044
mem 0xFFF8D56C 2 0
mem 0xFFF8B3E6 2 12288
expect 0xFFF8AD4B 1 1
expectend RETURNED
end

case cell_middle
pc 0xF3044
mem 0xFFF8D56C 2 16384
mem 0xFFF8B3E6 2 24576
expect 0xFFF8AD4B 1 7
expectend RETURNED
end

case cell_highest
pc 0xF3044
mem 0xFFF8D56C 2 65535
mem 0xFFF8B3E6 2 65535
expect 0xFFF8AD4B 1 34
expectend RETURNED
end

case mode_off
pc 0xF85E4
reg r4 0
reg r5 0
reg r6 0
mem 0xFFF8AD8F 1 0
expect 0xFFF8AD6A 1 0
expectend RETURNED
end

case mode_fine_learning
pc 0xF85E4
reg r4 0
reg r5 0
reg r6 0
mem 0xFFF8AD8F 1 1
expect 0xFFF8AD6A 1 8
expectend RETURNED
end

case mode_inhibit
pc 0xF85E4
reg r4 0
reg r5 1
reg r6 0
mem 0xFFF8AD8F 1 1
expect 0xFFF8AD6A 1 2
expectend RETURNED
end

case timing_normalization_0_hold_0
pc 0xF3320
reg r4 0
reg r5 0
mem 0xFFF8123E 1 0
mem 0xFFF8AD64 1 64
expect 0xFFF8AD4D 1 0
expectend RETURNED
end

case timing_normalization_8_hold_0
pc 0xF3320
reg r4 0
reg r5 0
mem 0xFFF8123E 1 8
mem 0xFFF8AD64 1 64
expect 0xFFF8AD4D 1 32
expectend RETURNED
end

case timing_normalization_16_hold_0
pc 0xF3320
reg r4 0
reg r5 0
mem 0xFFF8123E 1 16
mem 0xFFF8AD64 1 64
expect 0xFFF8AD4D 1 64
expectend RETURNED
end

case timing_normalization_16_hold_1
pc 0xF3320
reg r4 1
reg r5 0
mem 0xFFF8123E 1 16
mem 0xFFF8AD64 1 64
expect 0xFFF8AD4D 1 0
expectend RETURNED
end
