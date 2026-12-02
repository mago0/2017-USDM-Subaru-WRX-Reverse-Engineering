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

# Y-axis identity: FFF8ABB6 = high byte of the engine load FFF8B3E6 (FUN_000C76B8: bsr FUN_000C7760 at 0xC76C6 writes
# B3E6, bsr FUN_000C7754 at 0xC7702 stores B3E6 >> 8 to ABB6). B3E6 is the Base Timing load input (S0) and is
#   B3E6 = clamp((FFF8C910 / 1280) / (cal 0x22BE2 * 0.161625) * 200000 / (FFF8D424 * 0.1953125), 0, 255.996) * 256
# with cal 0x22BE2 = 16000: 16000 * 0.161625 = 2586 = 2000 * 1.293, i.e. load % = 100 * air per rev / (2.0 L / 2 *
# 1.293 g/L). The definitions' axis scaling (x %, or x * 0.012929 g/rev) is the same quantity. FFF8C910 = float
# FFF8C914 * 1280 (FUN_0012C0B0, end of the air-mass model task FUN_0012B96C); its unit (air mass per minute) is
# inferred from these constants, not measured. FFF8D424 = RPM raw (x 0.1953125).
case load_50pct_2000rpm    # C910 = 1293 * 1280, 2000 rpm -> 50.00 %
pc 0xC76B8
mem 0xFFF8D424 2 10240
mem 0xFFF8C910 4 1655040
watch 0xFFF8B3E6 0xFFF8B3E8
watch 0xFFF8ABB6 0xFFF8ABB7
expectend RETURNED
expect 0xFFF8B3E6 2 0x3200
expect 0xFFF8ABB6 1 0x32
end

case load_same_air_4000rpm    # same air per minute at twice the rpm -> half the load (25 %)
pc 0xC76B8
mem 0xFFF8D424 2 20480
mem 0xFFF8C910 4 1655040
watch 0xFFF8B3E6 0xFFF8B3E8
watch 0xFFF8ABB6 0xFFF8ABB7
expectend RETURNED
expect 0xFFF8B3E6 2 0x1900
expect 0xFFF8ABB6 1 0x19
end

case load_rpm_zero    # rpm 0 -> load 0 (no division)
pc 0xC76B8
mem 0xFFF8D424 2 0
mem 0xFFF8C910 4 1655040
watch 0xFFF8B3E6 0xFFF8B3E8
watch 0xFFF8ABB6 0xFFF8ABB7
expectend RETURNED
expect 0xFFF8B3E6 2 0x0000
expect 0xFFF8ABB6 1 0x00
end

case load_saturated    # clamp at 255.996 % -> 0xFFFF, axis byte 0xFF
pc 0xC76B8
mem 0xFFF8D424 2 10240
mem 0xFFF8C910 4 0x7FFFFFFF
watch 0xFFF8B3E6 0xFFF8B3E8
watch 0xFFF8ABB6 0xFFF8ABB7
expectend RETURNED
expect 0xFFF8B3E6 2 0xFFFF
expect 0xFFF8ABB6 1 0xFF
end
