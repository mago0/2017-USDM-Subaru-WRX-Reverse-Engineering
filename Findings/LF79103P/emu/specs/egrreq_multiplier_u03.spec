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

# EGRREQ normalization and raw input identities; stock ROM only, no stubs.

case norm_companion_is_255
pc 0x109600
reg r4 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0xff
end

case norm_stock_companion_reduction_255
pc 0x109298
reg r4 50
reg r5 1
reg r6 255
reg r7 191
stackarg 0 255
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xfff9e004 0xfff9e005
expectend RETURNED
expect 0xfff9e004 1 0xbe
end

case norm_stock_companion_reduction_254
pc 0x109298
reg r4 50
reg r5 1
reg r6 255
reg r7 191
stackarg 0 254
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xfff9e004 0xfff9e005
expectend RETURNED
expect 0xfff9e004 1 0xbe
end

case norm_stock_companion_reduction_128
pc 0x109298
reg r4 50
reg r5 1
reg r6 255
reg r7 191
stackarg 0 128
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xfff9e004 0xfff9e005
expectend RETURNED
expect 0xfff9e004 1 0x5f
end

case norm_stock_companion_reduction_114
pc 0x109298
reg r4 50
reg r5 1
reg r6 255
reg r7 191
stackarg 0 114
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xfff9e004 0xfff9e005
expectend RETURNED
expect 0xfff9e004 1 0x55
end

case norm_stock_companion_reduction_0
pc 0x109298
reg r4 50
reg r5 1
reg r6 255
reg r7 191
stackarg 0 0
stackarg 1 0
stackarg 2 0xFFF9E000
stackarg 3 0xFFF9E004
stackarg 4 0xFFF9E008
stackarg 5 0xFFF9E00C
watch 0xfff9e004 0xfff9e005
expectend RETURNED
expect 0xfff9e004 1 0x0
end

case pedal_error_2000_1000
pc 0xb0544
mem 0xFFF88DEE 2 2000
mem 0xFFF88FF2 2 1000
watch 0xfff88fe8 0xfff88fea
expectend RETURNED
expect 0xfff88fe8 2 0x3e8
end

case pedal_error_1000_2000
pc 0xb0544
mem 0xFFF88DEE 2 1000
mem 0xFFF88FF2 2 2000
watch 0xfff88fe8 0xfff88fea
expectend RETURNED
expect 0xfff88fe8 2 0xfc18
end

case pedal_error_60000_0
pc 0xb0544
mem 0xFFF88DEE 2 60000
mem 0xFFF88FF2 2 0
watch 0xfff88fe8 0xfff88fea
expectend RETURNED
expect 0xfff88fe8 2 0x7fff
end

case pedal_error_0_60000
pc 0xb0544
mem 0xFFF88DEE 2 0
mem 0xFFF88FF2 2 60000
watch 0xfff88fe8 0xfff88fea
expectend RETURNED
expect 0xfff88fe8 2 0x8000
end

case positive_channel_difference_2000_1000
pc 0x8ddb0
mem 0xFFF88DCA 2 2000
mem 0xFFF8B5CC 2 1000
watch 0xfff88dcc 0xfff88dce
expectend RETURNED
expect 0xfff88dcc 2 0x3e8
end

case positive_channel_difference_1000_2000
pc 0x8ddb0
mem 0xFFF88DCA 2 1000
mem 0xFFF8B5CC 2 2000
watch 0xfff88dcc 0xfff88dce
expectend RETURNED
expect 0xfff88dcc 2 0x0
end

case iat_byte_conversion_0
pc 0x8c72a
mem 0xFFF889F2 1 0
watch 0xfff88dd8 0xfff88dda
expectend RETURNED
expect 0xfff88dd8 2 0x0
end

case iat_byte_conversion_10
pc 0x8c72a
mem 0xFFF889F2 1 10
watch 0xfff88dd8 0xfff88dda
expectend RETURNED
expect 0xfff88dd8 2 0x0
end

case iat_byte_conversion_50
pc 0x8c72a
mem 0xFFF889F2 1 50
watch 0xfff88dd8 0xfff88dda
expectend RETURNED
expect 0xfff88dd8 2 0x4000
end

case iat_byte_conversion_70
pc 0x8c72a
mem 0xFFF889F2 1 70
watch 0xfff88dd8 0xfff88dda
expectend RETURNED
expect 0xfff88dd8 2 0x6000
end

case iat_byte_conversion_90
pc 0x8c72a
mem 0xFFF889F2 1 90
watch 0xfff88dd8 0xfff88dda
expectend RETURNED
expect 0xfff88dd8 2 0x8000
end

case encoded_state_0_0_0
pc 0x11eb20
reg r4 0
reg r5 0
reg r6 0
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x0
end

case encoded_state_0_0_1
pc 0x11eb20
reg r4 0
reg r5 0
reg r6 1
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x4
end

case encoded_state_0_1_0
pc 0x11eb20
reg r4 0
reg r5 1
reg r6 0
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x2
end

case encoded_state_0_1_1
pc 0x11eb20
reg r4 0
reg r5 1
reg r6 1
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x2
end

case encoded_state_1_0_0
pc 0x11eb20
reg r4 1
reg r5 0
reg r6 0
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x0
end

case encoded_state_1_0_1
pc 0x11eb20
reg r4 1
reg r5 0
reg r6 1
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x0
end

case encoded_state_1_1_0
pc 0x11eb20
reg r4 1
reg r5 1
reg r6 0
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x0
end

case encoded_state_1_1_1
pc 0x11eb20
reg r4 1
reg r5 1
reg r6 1
reg r7 0xFFF9E000
watch 0xfff9e000 0xfff9e001
expectend RETURNED
expect 0xfff9e000 1 0x0
end

case speed_channel_copy_0
pc 0x8cb6a
mem 0xFFF99844 1 3
mem 0xFFF8CD0E 2 0
stopat 0x8CC2C
watch 0xfff8d56c 0xfff8d56e
expectend STOPAT
expect 0xfff8d56c 2 0x0
end

case speed_channel_copy_6144
pc 0x8cb6a
mem 0xFFF99844 1 3
mem 0xFFF8CD0E 2 6144
stopat 0x8CC2C
watch 0xfff8d56c 0xfff8d56e
expectend STOPAT
expect 0xfff8d56c 2 0x1800
end

case speed_channel_copy_10240
pc 0x8cb6a
mem 0xFFF99844 1 3
mem 0xFFF8CD0E 2 10240
stopat 0x8CC2C
watch 0xfff8d56c 0xfff8d56e
expectend STOPAT
expect 0xfff8d56c 2 0x2800
end

case pedal_history_shift
pc 0xAFB10
mem 0xFFF88DEE 2 0x2222
mem 0xFFF88FF0 2 0x1111
stopat 0xAFB30
watch 0xFFF88FF0 0xFFF88FF4
expectend STOPAT
expect 0xFFF88FF0 2 0x2222
expect 0xFFF88FF2 2 0x1111
end
