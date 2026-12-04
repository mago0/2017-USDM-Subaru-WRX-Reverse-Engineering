# CPU self-test 0xB8B94 (called every pass from task 0x1E26E0 via FUN_000A4BFE; result r0 -> FFF89374).
# It saves every register (mov.l r15,@-r15 first), runs register-file and FPU data-path checks with fail codes
# 0x11, 0x22, ... 0x66 (bra 0xB9904 = common restore/exit; pass returns r0 = 0 via 0xB9900), restores r15 with
# mov.l @r15+,r15 and returns.
# Emulation notes: (1) Ghidra's superh.sinc stores the decremented value for 'mov.l Rn,@-Rn'; the hardware stores
# the original value, which the restore relies on. LF79Emu applies a fix-up (before it, the restore left r15 off by
# 4 and the caller returned into the stack - the 'reset' seen from task 0x1E26E0). (2) The ECU's FPU runs with
# FPSCR = 0x00040001 (RM = round to zero, DN = 1). Check 0x66 (fadd/fsub edge cases, signature 0xBF6AAAAB) and
# check 0x77 (float FPUL,FRn on large integers) pass with LF79Emu's round-to-zero / DN fix-up. (3) Check 0x88 runs
# ftrc on NaN / infinity / extreme values and saves FPSCR after each to check the exception flag and cause bits;
# SLEIGH models neither those bits nor SH's ftrc saturation results, so the test reports 0x88 in emulation. On a
# correct FPU it passes.
# Consumer: FUN_00189D8C sets FFF8B27B bit0 (fail) when FFF89374 != 0 and FFF9DD61 > 0x4C, then debounces into
# FFF8B27A / FFF8B287 (a fault code path, not an immediate reset).
case cpu_selftest
pc 0xA4BFE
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
logcall 0xB9904
maxsteps 200000
watch 0xFFF89374 0xFFF89375
expectend RETURNED
expectcall 0xB9904 0xA4C04 0xAAAAAAAA
expect 0xFFF89374 1 0x88
end
