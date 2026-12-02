# PEDAL / D-62: Accelerator Pedal Scaling 0x62AA6 shapes the pedal before the Requested Torque maps.
# Pedal task FUN_000AFB10 (cross-decoded with FUN_000B01AE / FUN_000B01F0 / FUN_000B17F8, 0 mismatches):
#   sensor 1: FFF88FE4 = max(0, FFF88FDE - learned zero FFF88FD0) * 0xFFFF / 0x635F (FUN_000B01AE); the zero is learned by
#     FUN_000B00AC and starts at 0x684 on the first call (FFF88FC8 bit0 clear), which these cases use
#   sensor 2: FFF88FE2 = max(0, FFF88FE0 - 0xA65) * 0xFFFF / 0x635F (FUN_000B01F0)
#   FFF88FD6 = Pedal Scaling(FE4) (desc 0x72EBC: data 0x62AA6, axis 0x62AC6); FFF88FDC = Pedal Scaling(FE2) (desc 0x72EC8: the same
#     data with the axis copy 0x62AE6, identical values)
#   no fault (FFF8A810 bits 5/4, FFF8A811 bit2 clear): FFF89276 = FE6 * FD6 / 255; FFF88DEE = min(89276, FFF8C1CE)
#   sensor-1 fault (A810 bit5) with FFF81096 bit7: FD6 = 0x2666 (15 %), FFF89276 = min(FD6, FDC); both faulted: 0xF1A
#   Monitor: FUN_000B17F8 forms FFF89372 the same way (input of the Requested Torque (Monitor) maps)
#   FFF88DEE is the pedal (X) input of the 8 Requested Torque maps: FUN_000CD818 loads it (literal 0xCE1A0) and passes it
#   to FUN_000CA6A4 etc., which hands it to the lookup as r6 (case rq_lookup_pedal_arg).
# Stock table: identity from 655 (1 %) up; inputs 59-590 give 164 (0.25 %) - a small floor.
# The raw-sensor readers FUN_000B0232 / FUN_000B0276 are stubbed so FFF88FDE / FFF88FE0 can be set.

case pedal_50pct    # 50 % pedal: identity region, passes through
pc 0xAFB10
stub 0xB0232
stub 0xB0276
mem 0xFFF88FDE 2 14387
mem 0xFFF88FE0 2 0
mem 0xFFF88FE6 1 0xFF
mem 0xFFF8C1CE 2 0xFFFF
mem 0xFFF8A810 1 0
mem 0xFFF81096 1 0
maxsteps 400000
watch 0xFFF88FD0 0xFFF88FE6
watch 0xFFF88DEE 0xFFF88DF0
watch 0xFFF89276 0xFFF89278
watch 0xFFF89372 0xFFF89374
expectend RETURNED
expect 0xFFF88FD0 2 1668
expect 0xFFF88FE4 2 32766
expect 0xFFF88FD6 2 32766
expect 0xFFF89276 2 32766
expect 0xFFF88DEE 2 32766
expect 0xFFF89372 2 32766
end
case pedal_floor    # input 298 lies in the floor band 59-590 -> 164
pc 0xAFB10
stub 0xB0232
stub 0xB0276
mem 0xFFF88FDE 2 1784
mem 0xFFF88FE0 2 0
mem 0xFFF88FE6 1 0xFF
mem 0xFFF8C1CE 2 0xFFFF
mem 0xFFF8A810 1 0
mem 0xFFF81096 1 0
maxsteps 400000
watch 0xFFF88FD0 0xFFF88FE6
watch 0xFFF88DEE 0xFFF88DF0
watch 0xFFF89276 0xFFF89278
watch 0xFFF89372 0xFFF89374
expectend RETURNED
expect 0xFFF88FE4 2 298
expect 0xFFF88FD6 2 164
expect 0xFFF88DEE 2 164
expect 0xFFF89372 2 164
end
case pedal_fe6_half    # multiplier byte FE6 = 0x80 -> x 128/255
pc 0xAFB10
stub 0xB0232
stub 0xB0276
mem 0xFFF88FDE 2 14387
mem 0xFFF88FE0 2 0
mem 0xFFF88FE6 1 0x80
mem 0xFFF8C1CE 2 0xFFFF
mem 0xFFF8A810 1 0
mem 0xFFF81096 1 0
maxsteps 400000
watch 0xFFF88FD0 0xFFF88FE6
watch 0xFFF88DEE 0xFFF88DF0
watch 0xFFF89276 0xFFF89278
watch 0xFFF89372 0xFFF89374
expectend RETURNED
expect 0xFFF88FD6 2 32766
expect 0xFFF89276 2 16447
expect 0xFFF88DEE 2 16447
expect 0xFFF89372 2 16447
end
case pedal_cap    # C1CE caps the result (min)
pc 0xAFB10
stub 0xB0232
stub 0xB0276
mem 0xFFF88FDE 2 14387
mem 0xFFF88FE0 2 0
mem 0xFFF88FE6 1 0xFF
mem 0xFFF8C1CE 2 10000
mem 0xFFF8A810 1 0
mem 0xFFF81096 1 0
maxsteps 400000
watch 0xFFF88FD0 0xFFF88FE6
watch 0xFFF88DEE 0xFFF88DF0
watch 0xFFF89276 0xFFF89278
watch 0xFFF89372 0xFFF89374
expectend RETURNED
expect 0xFFF88FD6 2 32766
expect 0xFFF89276 2 32766
expect 0xFFF88DEE 2 10000
expect 0xFFF89372 2 10000
end
case s1_fault_s2_low    # sensor 1 faulted: sensor 2 through the same data (axis copy 0x62AE6): 298 -> 164
pc 0xAFB10
stub 0xB0232
stub 0xB0276
mem 0xFFF88FDE 2 0
mem 0xFFF88FE0 2 2777
mem 0xFFF88FE6 1 0xFF
mem 0xFFF8C1CE 2 0xFFFF
mem 0xFFF8A810 1 0x20
mem 0xFFF81096 1 0x80
maxsteps 400000
watch 0xFFF88FD0 0xFFF88FE6
watch 0xFFF88DEE 0xFFF88DF0
watch 0xFFF89276 0xFFF89278
watch 0xFFF89372 0xFFF89374
expectend RETURNED
expect 0xFFF88FE2 2 298
expect 0xFFF88FDC 2 164
expect 0xFFF88FD6 2 9830
expect 0xFFF88DEE 2 164
expect 0xFFF89372 2 164
end
case s1_fault_s2_high    # sensor 1 faulted: result capped at 0x2666 (15 %)
pc 0xAFB10
stub 0xB0232
stub 0xB0276
mem 0xFFF88FDE 2 0
mem 0xFFF88FE0 2 15380
mem 0xFFF88FE6 1 0xFF
mem 0xFFF8C1CE 2 0xFFFF
mem 0xFFF8A810 1 0x20
mem 0xFFF81096 1 0x80
maxsteps 400000
watch 0xFFF88FD0 0xFFF88FE6
watch 0xFFF88DEE 0xFFF88DF0
watch 0xFFF89276 0xFFF89278
watch 0xFFF89372 0xFFF89374
expectend RETURNED
expect 0xFFF88FE2 2 32766
expect 0xFFF88FDC 2 32766
expect 0xFFF88FD6 2 9830
expect 0xFFF88DEE 2 9830
expect 0xFFF89372 2 9830
end
case rq_lookup_pedal_arg    # Requested Torque (Drive Mode 1) caller: FFF88DEE (passed in r5) reaches the 3D lookup as r6 (X, pedal)
pc 0xCA6A4
reg r4 0x1234
reg r5 32766
reg r6 0
reg r7 0xFFF9EF00
stopat 0x1B3758
watch 0 1
expectend STOPAT
expectreg r4 0x652D0
expectreg r6 32766
end
