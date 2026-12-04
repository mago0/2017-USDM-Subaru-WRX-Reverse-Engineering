# EGRREQ / U-03 (CAMPAIGN.md section 4.1): setter of the EGR request flag FFF8B05E bit5.
# FUN_001469C0 stores bit5 with bst.b #5,@(0,r12) at 0x146C04 from the output of FUN_00146F50,
# which is the AND of six conditions (decompiled; each knocked out below):
#   1  lookup(desc 0x6A7C4, FFF88DD8) <= FFF88DCC < 0xCCCE   (stock lookup = 0xA3D everywhere;
#      hysteresis once true: lookup - 0xA3D .. 0xD70B; state FFF86220)
#   2  |FFF88FE8| + 1 < 0xC5                                  (when the last argument is 0)
#   3  FFF8D56C < 0x2801                                      (hysteresis 0x2A01; states FFF86223/24)
#   4  lookup(0x6A7DC, FFF8D56C) <= FFF8ABB6 <= lookup(0x6A7D0, FFF8D56C)   (stock 40..217; +-8 once true)
#   5  FFF88DD4 > 0x7FFF and (FFF8AE59 > 3, or FFF88E6A bit7 set and 2 < FFF8ABC1 < 6)
#   6  FFF8B924 > 499
# Clear: bclr.b #5 at 0x14688C in FUN_00146880 (with bits 0, 2, 3, 6, 7).
case all_pass    # all six conditions hold
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x20
end

case ko1_c88dcc_low    # FFF88DCC below lookup 2621
pc 0x1469C0
mem 0xFFF88DCC 2 2620
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko1_c88dcc_high    # FFF88DCC at the upper limit
pc 0x1469C0
mem 0xFFF88DCC 2 0xCCCE
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko2_c88fe8    # |FFF88FE8| + 1 >= 0xC5
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 196
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko3_cd56c    # FFF8D56C >= 0x2801
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x2801
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko4_abb6_low    # FFF8ABB6 below band 40
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 39
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko4_abb6_high    # FFF8ABB6 above band 217
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 218
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko5_c88dd4    # FFF88DD4 not > 0x7FFF
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x7FFF
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko5_ae59    # FFF8AE59 not > 3
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 3
mem 0xFFF8B924 2 500
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end

case ko6_b924    # FFF8B924 not > 499
pc 0x1469C0
mem 0xFFF88DCC 2 0x8000
mem 0xFFF88DD4 2 0x8000
mem 0xFFF8D56C 2 0x1000
mem 0xFFF8ABB6 1 100
mem 0xFFF8AE59 1 4
mem 0xFFF8B924 2 499
mem 0xFFF88FE8 2 0
watch 0xFFF8B05E 0xFFF8B05F
expectend RETURNED
expectmask 0xFFF8B05E 1 0x20 0x00
end
