# Self-test: periodic task loop after a full boot (selftest_boot_full.spec stubs).
# FUN_0008A0F4 (task list: ..., D49D0 aggregator, D63A4 per-cylinder pulse, ...) is an OS task entry: it has no
# prologue, takes r2 from the OS, and ends with movmu.l @r15+,r13 + jmp @r3, i.e. it expects the OS to have pushed
# r13, r14 and PR. 'entryframe 0 0 ret' supplies that frame (the earlier entry 0x8A0F0 in data/functions.csv
# starts inside the preceding literal pool and loads r15 from data, which faulted). FUN_0008AB2C is a normal
# function. 30 iterations of both: no stack fault; with the engine state at 1 (key-on) the aggregator total
# FFF8B5D0 is 0x100 and the pulse FFF8C770 is 0 on every pass.
case task_loop_keyon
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
call 0x8AB2C
call 0x8A0F4
repeat 30
maxsteps 20000000
watch 0xFFF8B5D0 0xFFF8B5D2
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF893FB 1 1
expect 0xFFF8B5D0 2 0x100
expect 0xFFF8C770 4 0
end
