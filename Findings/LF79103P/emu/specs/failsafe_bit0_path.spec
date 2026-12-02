# FFF893A0 bit0 (DTC fail-safe group flag set by evaluator FUN_0008E7EA) - its only consumer path.
# Decompiler scan: the single reader is FUN_00120E44, passing bit0 as argument 3 of FUN_00128DE4, whose
# output is stored to FFF8919E bit0 by bst.b #0,@(2,r8) at 0x12133A (r8 = 0xFFF8919C).
# FUN_00128DE4 outputs 0 only if args 1-3 are 0, FFF88E0E > 0x6666
# and its latch FFF85922 is 0; otherwise 1. FFF8919E bit0 is read in the cam function FUN_00120034:
# FUN_00129AE0 forces FFF8AE69 bit3 to 0 when it is set (else FFF8AE69 bit3 = FFF88F24 bit0), and it is an
# input of FUN_001285EC / FUN_0012A4D4 (FFF8AE6C bits 7, 6) and of FUN_0012CAC0 (FFF8AEF3).

case flag_clear    # FFF893A0 bit0 = 0, FFF88E0E = 0x7000: FFF8919E bit0 = 0
pc 0x120E44
mem 0xFFF88E0E 2 0x7000
mem 0xFFF893A0 1 0
watch 0xFFF8919E 0xFFF8919F
expectend RETURNED
expectmask 0xFFF8919E 1 0x01 0x00
end

case flag_set    # FFF893A0 bit0 = 1: FFF8919E bit0 = 1
pc 0x120E44
mem 0xFFF88E0E 2 0x7000
mem 0xFFF893A0 1 1
watch 0xFFF8919E 0xFFF8919F
expectend RETURNED
expectmask 0xFFF8919E 1 0x01 0x01
end

case cam_passthrough    # FFF8919E bit0 = 0: FFF8AE69 bit3 follows FFF88F24 bit0 (= 1)
pc 0x120034
mem 0xFFF8919E 1 0
mem 0xFFF88F24 1 1
watch 0xFFF8AE69 0xFFF8AE6A
expectend RETURNED
expectmask 0xFFF8AE69 1 0x08 0x08
end

case cam_forced_off    # FFF8919E bit0 = 1: FFF8AE69 bit3 forced to 0
pc 0x120034
mem 0xFFF8919E 1 1
mem 0xFFF88F24 1 1
watch 0xFFF8AE69 0xFFF8AE6A
expectend RETURNED
expectmask 0xFFF8AE69 1 0x08 0x00
end
