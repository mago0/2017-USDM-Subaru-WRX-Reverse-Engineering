# Fuel-cut sources in the final pulse stage FUN_000E3B48 (called from FUN_000D63A4 for FFF8C770):
# the pulse is forced to 0 when p8 = FFF8ABFD bit3, or p11 = FFF8AC04 bit7, or (state FFF893FB == 2 and
# FFF8C720 == 0). FFF893F6 bit0 in state 1/2 substitutes FFF8C70C for the pulse (not a cut).
#   FFF8AC04 bit7 = FUN_000E4A68(FFF893E3 bit1, FFF81276): passes bit1 only when FFF81276 == 0xA5,
#     else 0. FFF893E3 bit1 is set by FUN_0009051E when mode FFF8AE8F == 10 (a test / diagnostic mode).
#   FFF8ABFD bit3 = FUN_000E4EA8(FFF88F74 bit0, FFF8AC02 bit5, FFF88F73 bit0, FFF8AC02 bit4, FFF806C4,
#     FFF806C2, FFF806C3); the counters/state FFF806C2..C4 are copied from FFF80BEC/BED/BEA
#     (FUN_00079B3E). Candidate for the guide's "fault-latched cut"; what latches it is not established.
# Engine state FFF893FB (FUN_000774AE): 1 key-on, 2 crank, 3 run, 4 off; FUN_000E24FC gives fuel 0
# outside states 2 and 3.

case pulse_base    # no cut flag: pulse follows C750
pc 0xD63A4
mem 0xFFF8C750 4 8000
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 0x1F3F
end

case pulse_cut_abfd    # FFF8ABFD bit3: pulse 0
pc 0xD63A4
mem 0xFFF8C750 4 8000
mem 0xFFF8ABFD 1 0x08
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 0
end

case pulse_cut_ac04    # FFF8AC04 bit7: pulse 0
pc 0xD63A4
mem 0xFFF8C750 4 8000
mem 0xFFF8AC04 1 0x80
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 0
end

case gate_a5_open    # FFF81276 == 0xA5: output = argument
pc 0xE4A68
reg r4 1
reg r5 0xFFFFFFA5
reg r6 0xFFF9E800
mem 0xFFF9E800 1 0x55
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 1
end

case gate_a5_closed    # any other key: output 0
pc 0xE4A68
reg r4 1
reg r5 0x5A
reg r6 0xFFF9E800
mem 0xFFF9E800 1 0x55
watch 0xFFF9E800 0xFFF9E801
expectend RETURNED
expect 0xFFF9E800 1 0
end
