# Self-test: full power-on boot to the OS idle loop with a minimal peripheral model.
# Reset 0xE8 -> main 0xCA0 -> init -> OS idle loop at 0x1E1950 (increments FFF8CDF0 while waiting for
# interrupts). Peripheral waits the boot code polls, and the stub that releases each:
#   0xFFFE6030 bits 1, 0 set           (status poll at 0x1D8E20)
#   0xFFFFD003 bit3 (RCAN-A GSR)       (0x3ED2, RCAN-A init FUN_00003EB8)
#   0xFFFFFF92 bit2                    (0xB89A2)
#   0xFFFFB803 bits 7, 5               (0x1D1C7E / 0x1D1CA0)
#   0xFFFFB003 bits 7, 5               (0x1D8DB2 / 0x1D8DD6)
#   0xFFFFF220 free-running counter    (delay loop 0x1D8DE4: waits for +3)
#   0xFFFFE802 bit0, 0xFFFFE806 != 0   (0x1DA952, 0x1DAE3E)
# Peripheral names are not asserted; these are the minimum values that let the boot code proceed.
# After boot: the initialised-data copy FUN_0008A4BC has run (RAM descriptor FFF85A04 = ROM 0x1F23FC) and
# the engine state FFF893FB = 1 (key-on). Stock image: 537,079 instructions.
case boot_to_idle
pc 0x1E1950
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
maxsteps 1
watch 0 1
expect 0xFFF85A04 4 0x10000000
expect 0xFFF85A08 4 0x00040E24
expect 0xFFF85A0C 4 0x00033DE6
expect 0xFFF893FB 1 1
end
