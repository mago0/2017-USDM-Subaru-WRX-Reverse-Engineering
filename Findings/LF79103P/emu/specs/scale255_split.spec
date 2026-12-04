# SCALE255 final split check: stock-only RPM blend probes. No ROM overrides or call stubs.
# Closed weight is min(65536-w,65535), not an unconditional 65536-w: w=0 saturates.
# Independent per-term >>16 truncation leaves stock 255/255 blend at 254 for every 16-bit w.
# This witnesses blend arithmetic, not a unique allocation of the aggregate /255 among factors.
case stock_blend_0
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 0
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_1
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 1
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_2
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 2
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_255
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 255
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_256
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 256
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_257
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 257
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_258
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 258
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_32767
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 32767
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_32768
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 32768
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_32769
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 32769
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_65279
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 65279
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_65280
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 65280
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_65281
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 65281
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_65533
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 65533
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_65534
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 65534
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_blend_65535
pc 0xD8054
reg r4 255
reg r6 255
reg r7 255
stackarg 4 65535
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_product_branch_blend_0
pc 0xD8054
reg r4 255
reg r5 2
reg r6 255
reg r7 255
stackarg 4 0
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end

case stock_product_branch_blend_65535
pc 0xD8054
reg r4 255
reg r5 2
reg r6 255
reg r7 255
stackarg 4 65535
stackarg 10 0xFFF9E800
stackarg 11 0xFFF9E804
stackarg 12 0xFFF9E808
stackarg 13 0xFFF9E80C
expect 0xFFF84338 1 254
expect 0xFFF9E804 1 254
expectend RETURNED
end
