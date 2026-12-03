# EGRREQ / U-03: real stock table lookup, request gates, slew and downstream use.
# FUN_00109ADC caller mode is 0. r4=FFF8ABB6, r5=FFF8D56C;
# r6=FFF8B05E bit6, r7=bit5; stackarg0=FFF8B924, stackarg1=mode.
# All cases use real stock lookups; nonuniform cells exercise downward slew without ROM edits.
# Selected reduction byte output is passed to FFF8ADDB by FUN_00108B98.
case stock_low_axes
pc 0x109ADC
reg r4 0
reg r5 0
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 0
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 255
expect 0xFFF85212 1 255
expect 0xFFF85214 1 255
end
case stock_mid_axes
pc 0x109ADC
reg r4 100
reg r5 16384
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 128
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 255
expect 0xFFF85212 1 255
expect 0xFFF85214 1 255
end
case stock_high_axes
pc 0x109ADC
reg r4 255
reg r5 65535
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 255
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 255
expect 0xFFF85212 1 255
expect 0xFFF85214 1 255
end
case request_clear_holds
pc 0x109ADC
reg r4 100
reg r5 16384
reg r6 1
reg r7 0
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 128
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 128
expect 0xFFF85212 1 128
expect 0xFFF85214 1 128
end
case sibling_clear_holds
pc 0x109ADC
reg r4 100
reg r5 16384
reg r6 0
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 128
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 128
expect 0xFFF85212 1 128
expect 0xFFF85214 1 128
end
case below_500_resets
pc 0x109ADC
reg r4 100
reg r5 16384
reg r6 1
reg r7 1
stackarg 0 499
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 128
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 255
expect 0xFFF85212 1 255
expect 0xFFF85214 1 255
end
case stock_slew_255
pc 0x109ADC
reg r4 70
reg r5 6144
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 255
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 191
expect 0xFFF85212 1 191
expect 0xFFF85214 1 191
end
case stock_slew_192
pc 0x109ADC
reg r4 70
reg r5 6144
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 192
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 128
expect 0xFFF85212 1 128
expect 0xFFF85214 1 128
end
case stock_at_table
pc 0x109ADC
reg r4 70
reg r5 6144
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 128
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 114
expect 0xFFF85212 1 114
expect 0xFFF85214 1 114
end
case stock_below_step
pc 0x109ADC
reg r4 70
reg r5 6144
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 63
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 114
expect 0xFFF85212 1 114
expect 0xFFF85214 1 114
end
case stock_zero_floor
pc 0x109ADC
reg r4 70
reg r5 6144
reg r6 1
reg r7 1
stackarg 0 500
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
mem 0xFFF85214 1 0
watch 0xFFF85210 0xFFF85216
watch 0xFFF9E000 0xFFF9E005
expectend RETURNED
expect 0xFFF9E000 1 114
expect 0xFFF85212 1 114
expect 0xFFF85214 1 114
end
case downstream_byte_255
pc 0x109298
reg r4 50
reg r5 1
reg r6 100
reg r7 100
stackarg 0 255
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xFFF9E000 0xFFF9E010
expectend RETURNED
expect 0xFFF9E004 1 39
end
case downstream_byte_128
pc 0x109298
reg r4 50
reg r5 1
reg r6 100
reg r7 100
stackarg 0 128
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xFFF9E000 0xFFF9E010
expectend RETURNED
expect 0xFFF9E004 1 19
end
case downstream_byte_0
pc 0x109298
reg r4 50
reg r5 1
reg r6 100
reg r7 100
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xFFF9E000 0xFFF9E010
expectend RETURNED
expect 0xFFF9E004 1 0
end
