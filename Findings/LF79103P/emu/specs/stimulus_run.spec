# Stimulus: ignition, starter pulse and an engine-speed byte drive the engine-state machine to run (3).
# As stimulus_crank.spec, plus FFF8D432 = 0x80 from task entry 16. FUN_0007764E counts FFF8D552 up while
# FFF8D432 >= 0x40 (0x28 in another temperature branch); FUN_00077372 sets FFF8D554 bit7 when the count reaches
# lookup(desc 0x6D074, FFF8D435) or FFF8D42C reaches 0xFF; FUN_000774AE then goes 2 -> 3.
# Observed: FFF893FB 4 -> 1 -> 2 -> 3. The pulse FFF8C770 is still 0: the run-state fuel path multiplies by the
# float C71C (FUN_000E245C over FFF8B3EC, FFF8B956, FFF8ACCD, FFF8AC3C, FFF814A6, FFF8AC0A), which these
# stimuli leave at 0. FFF99846 is watched over the whole run (bit1 search).
case ignition_starter_speed_to_run
pc 0x8A0F4
boot
bootuntil 0x1E1950
iostub 0xFFFE6030 0x03
iostub 0xFFFFD003 0x08
iostub 0xFFFFFF92 0x04
iostub 0xFFFFB803 0xA0
iostub 0xFFFFB003 0xA0
iocounter 0xFFFFF220 4 1
iostub 0xFFFFE802 0x01
iostub 0xFFFFE807 0x01
reg r2 0
entryframe 0 0 ret
stackguard
pin 0xFFF8A83C 1 0x01
pin 0xFFF8A837 1 0x00 0 12
pin 0xFFF8A837 1 0x01 12 1000
pin 0xFFF8D432 1 0x80 16 100000
call 0x899E8
call 0x89DB8
call 0x8AB2C
call 0x8A0F4
repeat 60
maxsteps 60000000
watch 0xFFF893FB 0xFFF893FC
watch 0xFFF99846 0xFFF99847
expectend RETURNED
expect 0xFFF893FB 1 3
expectmask 0xFFF8D554 1 0x80 0x80
end
