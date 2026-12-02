# Whole-chain fuel with every OS task running after boot (stimulus at RAM level).
# OS tasks: 10 bodies reached through the OS wrappers at 0xB8A54-0xB8B74 (byte pattern 4F22 2F96 2F86 D804
# D904 490B: r8 = task body, jsr to the OS helper at 0x74): 0x1E23F6, 0x1E251C, 0x1E2564, 0x1E26E0, 0x1E3494,
# 0x1E388A, 0x1E3F5C, 0x1E43A2, 0x1E446A, 0x1E46C8; plus the dispatchers in the OS table at 0x1E926C:
# 0x1E4638, 0x1E4670, 0x1E46B8, 0x1E4732, 0x1E47D8, 0x1E47F0. 0x1E26E0 runs the CPU self-test 0xB8B94 every
# pass (cpu_selftest.spec); its FPU check needs round-to-zero arithmetic that Ghidra's float p-code does not
# model, so it is stubbed to return 0 (pass), as on a correct FPU.
# Stimulus: ignition FFF8A83C, starter pulse FFF8A837, engine-speed byte FFF8D432 (state 4 -> 1 -> 2 -> 3);
# C71C inputs FFF8B3EC, FFF8B956, FFF8ACCD, FFF8AC3C, FFF814A6, FFF8AC0A; FFF88C1E = 1; FFF846D8 = 0 (the
# initialised-data value 1 of the split-cut request ACA8 is otherwise kept, because FFF8AE34 stays 0); FFF8AE38
# poked to 1 at the entry of its consumer FUN_00119F7C, which then sets the split enable FFF8AE3C itself.
# Result: per-cylinder fuel FFF8C720 is non-zero (crank fuel decaying 0x1928 -> 0x906 over 25 passes) and the
# split output FFF8C750 follows it (C720 - 1). The final pulse FFF8C770 stays 0 because the cut flag FFF8ABFD
# bit3 (immobilizer-like key-authentication cut, see CAMPAIGN.md) is set: no key authentication is modelled and
# that path is out of scope. The C750 -> C770 stage with that cut clear is shown in fuel_role_link.spec.
# FFF99846 is watched for the whole run: none of the 16 task bodies (or their callees) writes it.
case all_tasks_whole_chain
pc 0x1e23f6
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
stub 0xB8B94 0
pin 0xFFF8A83C 1 0x01
pin 0xFFF8A837 1 0x00 0 48
pin 0xFFF8A837 1 0x01 48 100000
pin 0xFFF8D432 1 0x80 64 100000
pin 0xFFF8B3EC 2 1000
pin 0xFFF8B956 2 0x4000
pin 0xFFF8ACCD 1 0x80
pin 0xFFF8AC3C 1 0
pin 0xFFF814A6 2 0x9000
pin 0xFFF8AC0A 1 8
pin 0xFFF88C1E 1 1
poke 0x119F7C mem 0xFFF8AE38 1 1
pin 0xFFF846D8 1 0
call 0x1e251c
call 0x1e2564
call 0x1e26e0
call 0x1e3494
call 0x1e388a
call 0x1e3f5c
call 0x1e43a2
call 0x1e446a
call 0x1e46c8
call 0x1e4638
call 0x1e4670
call 0x1e46b8
call 0x1e4732
call 0x1e47d8
call 0x1e47f0
call 0x1e23f6
repeat 25
maxsteps 80000000
watch 0xFFF99846 0xFFF99847
watch 0xFFF8C720 0xFFF8C724
watch 0xFFF8C750 0xFFF8C754
expectend RETURNED
expect 0xFFF893FB 1 3
expect 0xFFF8C720 4 0x906
expect 0xFFF8C750 4 0x905
expect 0xFFF8C770 4 0
expectmask 0xFFF8ABFD 1 0x08 0x08
expect 0xFFF99846 1 0
end
