# Self-test: periodic task loop after a full boot (selftest_boot_full.spec stubs).
# FUN_00089DB8 opens with movmu.l r13,@-r15 and ends with bra 0x8A0F4: 0x8A0F4 (task list: ..., D49D0 aggregator,
# D63A4 per-cylinder pulse, ...) is its tail, which pops that frame and tail-jumps. An earlier version of this spec
# entered 0x8A0F4 directly with a synthetic frame; it is now reached through FUN_00089DB8. FUN_0008AB2C is a normal
# function. 30 passes of both: no stack fault. FUN_00089DB8 also runs the engine-state machine; with no ignition
# input it goes to 4 (off); the aggregator total FFF8B5D0 is 0x100 and the pulse FFF8C770 is 0.
case task_loop_no_ignition
pc 0x89DB8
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
stackguard
call 0x8AB2C
call 0x89DB8
repeat 30
maxsteps 20000000
watch 0xFFF8B5D0 0xFFF8B5D2
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF893FB 1 4
expect 0xFFF8B5D0 2 0x100
expect 0xFFF8C770 4 0
end
