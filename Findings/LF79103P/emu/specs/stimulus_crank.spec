# Stimulus: ignition on and a starter pulse drive the engine-state machine FFF893FB to crank (2).
# Tasks after boot: FUN_000899E8 (OS table 0x1E4818), FUN_00089DB8 (OS table 0x1E2DA8; runs the switch latch
# FUN_000776D4 and the state machine FUN_000775FA -> FUN_000774AE), FUN_0008AB2C, FUN_0008A0F4 (OS task entry).
# FUN_000776D4: FFF8A830 bit1 = FFF8A83C bit0 (ignition), bit0 = FFF8A837 bit0 (starter); FFF88B7B keeps the
# previous FFF8A830 for edge detection. Neither input byte is written by these tasks, so 'pin' sets them before
# every task entry (RAM-level stimulus; the port/interrupt path that fills them is not modelled yet).
# Observed: 4 (off; ignition still 0 on the first pass) -> 1 (key-on) -> 2 (crank) on the starter's rising edge
# at entry 12. The pulse FFF8C770 stays 0: crank fuel needs speed/temperature inputs not yet stimulated.
case ignition_starter_to_crank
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
call 0x899E8
call 0x89DB8
call 0x8AB2C
call 0x8A0F4
repeat 30
maxsteps 20000000
watch 0xFFF893FB 0xFFF893FC
expectend RETURNED
expect 0xFFF893FB 1 2
expectmask 0xFFF8A830 1 0x03 0x03
end
