# FAILSAFE / U-06 (CAMPAIGN.md section 4.1): dynamic cross-check of "rev-limit selector 0xD09BC is
# not driven by FFF893A0" and "FFF892DA bit2 is never set (limit 0x107D4 dead in stock)".
#
# Selector: called at 0xD322C from the base-timing caller 0xD29F0. With all RAM zero, the applied
# fail-safe limit words FFF8B55E / FFF8B560 are 0xFFFF (no fault). 0x7A00 = 31232 = 6100 rpm is the
# stock value of 0x107D0 / 0x107D2 / 0x107D4.
case sel_base
pc 0xD29F0
expectend RETURNED
expect 0xFFF8B55E 2 0xFFFF
expect 0xFFF8B560 2 0xFFFF
end

# FFF893A0 (any bit): nothing the caller writes changes, selector outputs included.
case sel_893a0_bit0
pc 0xD29F0
mem 0xFFF893A0 1 0x01
expectend RETURNED
samewrites sel_base
end

case sel_893a0_bit1
pc 0xD29F0
mem 0xFFF893A0 1 0x02
expectend RETURNED
samewrites sel_base
end

case sel_893a0_all
pc 0xD29F0
mem 0xFFF893A0 1 0xFF
expectend RETURNED
samewrites sel_base
end

# Positive controls: the sibling flags named by the static trace do drive the selector.
case sel_8926a_bit7    # P0087/P0088 rail-pressure flag -> 0x107D0
pc 0xD29F0
mem 0xFFF8926A 1 0x80
expectend RETURNED
expect 0xFFF8B55E 2 0x7A00
expect 0xFFF8B560 2 0x7A00
end

case sel_892da_bit1    # P062D/P2146 injector-driver flag -> 0x107D2
pc 0xD29F0
mem 0xFFF892DA 1 0x02
expectend RETURNED
expect 0xFFF8B55E 2 0x7A00
expect 0xFFF8B560 2 0x7A00
end

case sel_892da_bit2    # the "unused" flag: the selector does read it (-> 0x107D4) when set
pc 0xD29F0
mem 0xFFF892DA 1 0x04
expectend RETURNED
expect 0xFFF8B55E 2 0x7A00
expect 0xFFF8B560 2 0x7A00
end

# Evaluator FUN_0008E7EA (DTC/fail-safe flags). Entry gate: FFF99809 bit3 (or FFF8B251 == 0xA5);
# otherwise it only clears its flag bytes. It writes FFF892DA only by a whole-byte clear on the
# ungated path and bset.b #0 / #1 / #3 at 0x8F810 / 0x8F86A / 0x8F8FE. Bit2 is not set even with
# every RAM byte, the DTC-enable block 0x4CA70 and the fail-safe block 0x632F0 set to 0xFF.
case ev_all_inputs_set
pc 0x8E7EA
fill 0xFFF80000 0x1F000 0xFF
fill 0x4CA70 0x100 0xFF
fill 0x632F0 0x100 0xFF
mem 0xFFF892DA 1 0x00
mem 0xFFF99809 1 0x08
watch 0xFFF892DA 0xFFF892DB
expectend RETURNED
expect 0xFFF892DA 1 0x0B
end

case ev_bit2_preserved    # bit2 starts clear, every other bit set: bit2 stays clear
pc 0x8E7EA
fill 0xFFF80000 0x1F000 0xFF
fill 0x4CA70 0x100 0xFF
fill 0x632F0 0x100 0xFF
mem 0xFFF892DA 1 0xFB
mem 0xFFF99809 1 0x08
watch 0xFFF892DA 0xFFF892DB
expectend RETURNED
expect 0xFFF892DA 1 0xFB
end

case ev_stock_dtc_live    # stock enables, all DTC status and live flags set: bits 0, 1, 3
pc 0x8E7EA
fill 0xFFF81300 0x200 0xFF
fill 0xFFF8A000 0x400 0xFF
mem 0xFFF99809 1 0x08
watch 0xFFF892DA 0xFFF892DB
expectend RETURNED
expect 0xFFF892DA 1 0x0B
end
