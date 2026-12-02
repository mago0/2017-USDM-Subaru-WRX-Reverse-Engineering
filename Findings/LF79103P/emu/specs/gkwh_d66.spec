# GKWH / D-66: Gear Advice Consumption Map 0x3FE0A, "g/kWh (inferred)". Consumer FUN_00125288 (cross-decoded, 0 mismatches):
#   C_cur = Map(torque raw p16, rpm raw p4) (desc 0x6996C); torque N m = raw * 0.0125 - 200, rpm = raw * 0.1953125
#   P = torque * rpm / 9549.3 (kW; FFF85846 = P * 32.7675)
#   torque in the gear above / below at the same power = P * 9549.3 / rpm_gear (p11 / p10), clamped by tables 0x69980 / 0x6998C
#   C_up = Map(T_up, p11) (desc 0x69998), C_down = Map(T_down, p10) (desc 0x699AC)
#   advice = the smallest of C_cur, C_down - 2 * (3/200) C_cur, C_up + 2 * (15/100) C_cur (FFF85850 / FFF85852 = the margins)
# Fuel rate = C * P with P the same in all three gears, so comparing C compares fuel rates: C is consumption per unit
# energy. The comparisons are scale-free, so the x/32 = g/kWh scale is not fixed by the code (stock 240.7-821.5 g/kWh).
# Arguments: r4 p1 = 1 (enable), r5 p2 = 1, r6 p3 = gear above (4), r7 p4 = rpm; stack n0.. = p5..p35 (n3 p8 = gear below 2,
# n4 p9 = current gear 3, n5 p10 = rpm in the gear below, n6 p11 = rpm in the gear above, n11 p16 = torque raw, p18..p35 = outputs).

case gk_stay    # 160 N m at 2000 rpm, 2667 / 1500 rpm in the gears below / above: current gear is best
pc 0x125288
reg r4 1
reg r5 1
reg r6 4
reg r7 10240
stackarg 0 0
stackarg 1 1
stackarg 2 0
stackarg 3 2
stackarg 4 3
stackarg 5 13655
stackarg 6 7680
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 28800
stackarg 12 0
stackarg 13 4294566096
stackarg 14 4294566112
stackarg 15 4294566128
stackarg 16 4294566144
stackarg 17 4294566160
stackarg 18 4294566176
stackarg 19 4294566192
stackarg 20 4294566208
stackarg 21 4294566224
stackarg 22 4294566240
stackarg 23 4294566256
stackarg 24 4294566272
stackarg 25 4294566288
stackarg 26 4294566304
stackarg 27 4294566320
stackarg 28 4294566336
stackarg 29 4294566352
stackarg 30 4294566368
logcall 0x1B5264
maxsteps 400000
watch 0xFFF85800 0xFFF85860
expectend RETURNED
expect 0xFFF85844 2 0x1E76
expect 0xFFF85846 2 0x044A
expect 0xFFF8584A 2 0x812A
expect 0xFFF8584E 2 0x218C
expect 0xFFF85848 2 0x63FE
expect 0xFFF8584C 2 0x1FBE
expect 0xFFF85850 2 0x0074
expect 0xFFF85852 2 0xFB6F
expect 0xFFF85854 1 0x03
expect 0xFFF85855 1 0x00
end
case gk_upshift    # 40 N m at 6000 rpm, 3000 rpm in the gear above: 80 N m there costs 292.9 vs 619.3 -> upshift advised
pc 0x125288
reg r4 1
reg r5 1
reg r6 4
reg r7 30720
stackarg 0 0
stackarg 1 1
stackarg 2 0
stackarg 3 2
stackarg 4 3
stackarg 5 32767
stackarg 6 15360
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 19200
stackarg 12 0
stackarg 13 4294566096
stackarg 14 4294566112
stackarg 15 4294566128
stackarg 16 4294566144
stackarg 17 4294566160
stackarg 18 4294566176
stackarg 19 4294566192
stackarg 20 4294566208
stackarg 21 4294566224
stackarg 22 4294566240
stackarg 23 4294566256
stackarg 24 4294566272
stackarg 25 4294566288
stackarg 26 4294566304
stackarg 27 4294566320
stackarg 28 4294566336
stackarg 29 4294566352
stackarg 30 4294566368
logcall 0x1B5264
maxsteps 400000
watch 0xFFF85800 0xFFF85860
expectend RETURNED
expect 0xFFF85844 2 0x4D6A
expect 0xFFF85846 2 0x0337
expect 0xFFF8584A 2 0x577F
expect 0xFFF8584E 2 0x249E
expect 0xFFF85848 2 0x4A38
expect 0xFFF8584C 2 0x4D6A
expect 0xFFF85854 1 0x04
expect 0xFFF85855 1 0x01
expect 0xFFF85839 1 0x01
end
