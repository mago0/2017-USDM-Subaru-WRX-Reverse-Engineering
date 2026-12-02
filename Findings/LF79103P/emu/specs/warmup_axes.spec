# FUEL_ROLE: inputs of the warm-up enrichment FUN_000DFFB0 (output FFF8B69C, the aggregator's warm-up term),
# called from FUN_000D6778. Decompiled: Warm-Up Enrichment TGV Closed (desc 0x66E9C, data 0x12FA2) and TGV Open
# (desc 0x66EB0, data 0x131A2) are 3D lookups with Y = param_6 and X = param_5 (FUN_001B13B4), blended by
# param_8: (0xFFFF - w) * closed + w * open; then x lookup(desc 0x66EC4, param_7) >> 7.
# Defs axes: X 0x12B82 "Coolant Temp" (u16 0..61440), Y 0x12B72 "Engine Load" (u8 0..140).
# Call-site sources: param_5 = FFF88DD4 (X), param_6 = FFF8ABB6 (Y), param_7 = FFF8D424, param_8 = FFF8BA80.
# Stack arguments at entry (r15 = entry SP): n0 = param_5, n1 = param_6, n2 = param_7, n3 = param_8.
case wiring
pc 0xD6778
mem 0xFFF88DD4 2 0x1234
mem 0xFFF8ABB6 1 0x56
mem 0xFFF8D424 2 0x789A
mem 0xFFF8BA80 2 0xBCDE
stopat 0xDFFB0
watch 0 1
expectend STOPAT
expect 0xFFF9EFC0 4 0x1234    # n0 = param_5 = FFF88DD4 (X)
expectmask 0xFFF9EFC4 4 0xFF 0x56    # n1 = param_6 = FFF8ABB6 (Y)
expect 0xFFF9EFC8 4 0x789A    # n2 = param_7 = FFF8D424
expect 0xFFF9EFCC 4 0xBCDE    # n3 = param_8 = FFF8BA80 (TGV weight)
end
