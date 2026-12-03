# SCALE255 / D-23, D-24 (CAMPAIGN.md section 4.1): open/closed RPM-multiplier blend in the
# primary cranking-fuel function FUN_000D8054 (logical extent 0xD8054-0xD8590; functions.csv splits it
# at 0xD828C). Blend = (min(65536-w,65535) * closed >> 16) + (w * open >> 16), w = param_9;
# closed = desc 0x65F1C, open = desc 0x65F30 (u8 tables, first row all 255 in stock), stored to
# FFF84338 (= FFF8CBF9 on the first call). The product branch (param_2 == 2) multiplies six factors
# and scales by 0x2E808080 = 1/(255 * 2^26): one factor of 255 in the whole denominator, so at most
# one byte factor can be a true /255 (static verdict REFUTED for "all three are /255").
# Arguments: r4 = param_1 ... r7 = param_4; param_5.. on the stack (n0 = param_5, n4 = param_9,
# n5 = param_10, n10..n13 = output pointers).

case blend_w0    # all closed: 0xFFFF * 255 >> 16 = 254 (tops out at 254)
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 0x0
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
watch 0xFFF84338 0xFFF84339
expectend RETURNED
expect 0xFFF84338 1 0xfe
expect 0xFFF9E804 1 0xfe
end

case blend_wmid    # 127 + 127 = 254
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 0x8000
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
watch 0xFFF84338 0xFFF84339
expectend RETURNED
expect 0xFFF84338 1 0xfe
expect 0xFFF9E804 1 0xfe
end

case blend_wmax    # 1 * 255 >> 16 = 0, plus 0xFFFF * 255 >> 16 = 254
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 0xffff
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
watch 0xFFF84338 0xFFF84339
expectend RETURNED
expect 0xFFF84338 1 0xfe
expect 0xFFF9E804 1 0xfe
end

case blend_linear    # closed cell patched to 200 in emulator memory: 100 + 127 = 227
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 0x8000
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
mem 0x12A52 1 200
watch 0xFFF84338 0xFFF84339
expectend RETURNED
expect 0xFFF84338 1 0xe3
expect 0xFFF9E804 1 0xe3
end
case blend_side    # w = 0 with the 0x65F1C cell at 200: 0xFFFF * 200 >> 16 = 199, so 0x65F1C carries the saturated closed weight
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 0x0
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
mem 0x12A52 1 200
watch 0xFFF84338 0xFFF84339
expectend RETURNED
expect 0xFFF84338 1 199
end
