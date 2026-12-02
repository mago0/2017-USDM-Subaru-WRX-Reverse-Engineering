# BASETIMING / D-60 (CAMPAIGN.md section 4.1): dynamic cross-check of "clearing EGR Enable
# (0x37C0A bit5) forces the EGR-off base-timing set", and of caveat 2 (FFF99846 bit1 bypass).
#
# Task level (FUN_00108B98, all RAM zero): the run stops at the EGR model entry 0x10A02C
# (r15 = 0xFFF9EF20). Stack argument n is at 0xFFF9EF20 + 4n. Clearing 0x37C0A in emulator
# memory (stock 0x20, bit5 only) changes argument n3 from 1 to 0; no other argument of the 32
# slots changes (checked with a full-frame diff when this spec was written).
#
# Model level (FUN_0010A02C called directly): the vector below makes "EGR permitted" = 1; it was
# found by a coverage-guided search over arguments and minimised (each nonzero value is needed).
# Model argument offsets: body @(76 + 4n) after movmu.l (32 bytes) + add #-44.
#   n3  (@91)  EGR Enable bit from 0x37C0A bit5 (tested at 0x10A3BE)
#   n22 (@167) FFF99846 bit1 (tested at 0x10A33E; nonzero jumps to permitted = 1 at 0x10A49C)
#   n27 (@184) pointer to the permit output byte (here 0xFFF9EFA8)
# The emulator writes only emulator state; the ROM file is not touched.

case task_stock    # stock cal: n3 = 1
pc 0x108B98
stopat 0x10A02C
watch 0 1
expectend STOPAT
expect 0xFFF9EF2C 4 1
expect 0xFFF9EF78 4 0    # n22 = FFF99846 bit1 = 0
end

case task_egr_enable_cleared    # 0x37C0A = 0x00 in emulator memory: n3 = 0
pc 0x108B98
mem 0x37C0A 1 0x00
stopat 0x10A02C
watch 0 1
expectend STOPAT
expect 0xFFF9EF2C 4 0
end

case model_enabled    # all gates pass: permitted = 1
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 3 1
stackarg 22 0
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
end

case model_enable_cleared    # only n3 changed: permitted = 0 (the forcing claim)
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 3 0
stackarg 22 0
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end

case model_bypass_enable_cleared    # FFF99846 bit1 set: permitted = 1 despite n3 = 0 (caveat 2)
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 1 0xff
stackarg 2 0xffff
stackarg 4 0x3
stackarg 8 0x20
stackarg 9 0x4
stackarg 23 0x3
stackarg 3 0
stackarg 22 1
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
end

case model_bypass_only    # FFF99846 bit1 alone, every other argument 0: permitted = 1
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 3 0
stackarg 22 1
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 1
end

case model_all_zero    # control: nothing set: permitted = 0
pc 0x10A02C
reg r15 0xFFF9EF20
stackarg 3 0
stackarg 22 0
stackarg 27 0xFFF9EFA8
stackarg 28 0xFFF9EFA4
watch 0xFFF9EFA8 0xFFF9EFA9
expectend RETURNED
expect 0xFFF9EFA8 1 0
end
# Task level, downstream of the model: permit is stored at FFF8ADCF (store at 0x108F10) and is
# the enable argument (r4) of the EGR-active detector FUN_0010A4D4 (return address 0x109146).
case task_permit_stock    # all RAM zero: permitted = 0
pc 0x108B98
watch 0xFFF8ADCF 0xFFF8ADD0
expectend RETURNED
expect 0xFFF8ADCF 1 0
end

case task_permit_bypass    # FFF99846 = 0x02 and EGR Enable cleared: permitted = 1 (caveat 2 in the task)
pc 0x108B98
mem 0xFFF99846 1 0x02
mem 0x37C0A 1 0x00
watch 0xFFF8ADCF 0xFFF8ADD0
expectend RETURNED
expect 0xFFF8ADCF 1 1
end

case detector_enable_stock
pc 0x108B98
stopat 0x10A4D4
watch 0 1
expectend STOPAT
expectreg r4 0
expectreg pr 0x109146
end

case detector_enable_bypass
pc 0x108B98
mem 0xFFF99846 1 0x02
mem 0x37C0A 1 0x00
stopat 0x10A4D4
watch 0 1
expectend STOPAT
expectreg r4 1
end

# Base-timing caller 0xD29F0: FFF8ADD1 bit7 is the selector's r6 at 0xD1924 (no other register
# or stack word differs), and it switches the selected set state FFF8428A / FFF8428C from 0 to 1.
case selector_arg_inactive
pc 0xD29F0
stopat 0xD1924
watch 0 1
expectend STOPAT
expectreg r6 0
end

case selector_arg_active
pc 0xD29F0
mem 0xFFF8ADD1 1 0x80
stopat 0xD1924
watch 0 1
expectend STOPAT
expectreg r6 1
end

case selector_inactive
pc 0xD29F0
watch 0xFFF84288 0xFFF8428D
expectend RETURNED
expect 0xFFF8428A 1 0
expect 0xFFF8428C 1 0
end

case selector_active
pc 0xD29F0
mem 0xFFF8ADD1 1 0x80
watch 0xFFF84288 0xFFF8428D
expectend RETURNED
expect 0xFFF8428A 1 1
expect 0xFFF8428C 1 1
end
