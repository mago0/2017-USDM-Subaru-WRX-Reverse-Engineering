# FILM / G-02: Transient Fuel Film Target 0x3D0A6. Claim: "when it rises, the difference is added to the following
# injections and then decays". Chain (cross-decoded, 0 mismatches outside the literal pool 0x106364-0x106393):
#   FUN_001060E0 (task body) -> bsr FUN_001068F0: target = 3D lookup 0x3D0A6 (desc 0x68D14; Y = FFF8B3F0 >> 8 load,
#     X = FFF8D42C) -> FFF8B8E2; film increment = (target - previous target FFF8513E) * Injector Scaling 0x22BDE (2918) / 1279
#     * 1024 (0x3D090) / 6554 * coolant gain (0x3D146 / 0x3D126 / 0x3D136, x/64), biased 0x8000 -> FFF8513C;
#     previous target <- target. Only engine state 3 (FFF893FB) adds an increment.
#   -> FUN_00105A0C: per cylinder P[i] (FFF85114..511A) <- P[i] + increment; for cylinders in the injected mask
#     FFF8ADC2 (Transient Fuel Injected-Cylinder Mask tables 0x3CEEA..0x3CEF6, FUN_00105984) P[i] <- P[i] * k / 65536,
#     k = FFF8B8DA = coolant (0x3D00B, or 0x3CFFB while negative) * (768 + 3D 0x3CFBB) (FUN_001052B4) = 64 * 1009
#     = 0xFC40 (0.9853 per injection) -> FFF8C89C
#   -> FUN_00105ED0: x RPM gain (0x3D02B / 0x3D01B, x/128) * FFF889FA (0x80, set once by FUN_000C6F84),
#     floored at the Film Term Lower Limit 0x3D070 (0x8000 = never remove fuel) -> FFF8C8AC
#   -> FUN_00105D28: + FFF8C8B4 (other transient term) -> FFF8C8A4 (per cylinder, biased 0x8000)
#   -> FUN_000E24FC (pointer pushed at 0xD7406): running state C720 = base + 4 * (C8A4 - 0x8000), floor 0
#     (0xE266E shll2, 0xE2672 0x20000 = 4 * 0x8000) -> C750 -> pulse C770 (fuel_role_link.spec)
# Stimulus: two crank entries (state 2: FUN_00105A0C resets every state to 0x8000), then run (3); load 30 -> 80 at
# entry 10 (target 101 -> 869 raw); RPM byte 32 (RPM gain 1.0). The injected mask is recomputed inside the task
# from FFF8ADBA/ADBB, so it is set at its read (poke 0x10634E). Entry n = pc + n calls.

# entry 9 (before the step): no increment, film zero, final term = other transient only
case film_before_step
pc 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
pin 0xFFF893FB 1 2 0 2
pin 0xFFF893FB 1 3 2 99
pin 0xFFF889FA 1 0x80
pin 0xFFF8D42C 1 32
pin 0xFFF8B3F0 2 0x1E00 0 10
pin 0xFFF8B3F0 2 0x5000 10 99
poke 0x10634E mem 0xFFF8ADC2 1 1
maxsteps 5000000
watch 0xFFF85100 0xFFF85142
watch 0xFFF8B8D8 0xFFF8B8F0
watch 0xFFF8C89C 0xFFF8C8BC
expectend RETURNED
expect 0xFFF8513C 2 0x8000
expect 0xFFF85114 2 0x8000
expect 0xFFF8C8AC 2 0x8000
expect 0xFFF8C8A4 2 0x7FB2
end
# entry 10 (step): target 0x365, increment +0x111 (273) once; cylinder 0 injects (x 0.9853 -> 0x10D), cylinder 1 keeps 0x111
case film_step
pc 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
pin 0xFFF893FB 1 2 0 2
pin 0xFFF893FB 1 3 2 99
pin 0xFFF889FA 1 0x80
pin 0xFFF8D42C 1 32
pin 0xFFF8B3F0 2 0x1E00 0 10
pin 0xFFF8B3F0 2 0x5000 10 99
poke 0x10634E mem 0xFFF8ADC2 1 1
maxsteps 5000000
watch 0xFFF85100 0xFFF85142
watch 0xFFF8B8D8 0xFFF8B8F0
watch 0xFFF8C89C 0xFFF8C8BC
expectend RETURNED
expect 0xFFF8B8E2 2 0x0365
expect 0xFFF8513C 2 0x8111
expect 0xFFF8513E 2 0x0365
expect 0xFFF8B8DA 2 0xFC40
expect 0xFFF85114 2 0x810D
expect 0xFFF85116 2 0x8111
expect 0xFFF8C8A4 2 0x80BF
expect 0xFFF8C8A6 2 0x7FD9
end
# entry 11: increment back to zero (a difference, not a level); cylinder 0 decays again
case film_after_step
pc 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
pin 0xFFF893FB 1 2 0 2
pin 0xFFF893FB 1 3 2 99
pin 0xFFF889FA 1 0x80
pin 0xFFF8D42C 1 32
pin 0xFFF8B3F0 2 0x1E00 0 10
pin 0xFFF8B3F0 2 0x5000 10 99
poke 0x10634E mem 0xFFF8ADC2 1 1
maxsteps 5000000
watch 0xFFF85100 0xFFF85142
watch 0xFFF8B8D8 0xFFF8B8F0
watch 0xFFF8C89C 0xFFF8C8BC
expectend RETURNED
expect 0xFFF8513C 2 0x8000
expect 0xFFF85114 2 0x8109
expect 0xFFF85116 2 0x8111
expect 0xFFF8C8A4 2 0x80BB
end
# entry 31: 22 injections of cylinder 0 (273 -> 0xBD = 189); cylinders that did not inject hold the full 273
case film_decay_one_cylinder
pc 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
pin 0xFFF893FB 1 2 0 2
pin 0xFFF893FB 1 3 2 99
pin 0xFFF889FA 1 0x80
pin 0xFFF8D42C 1 32
pin 0xFFF8B3F0 2 0x1E00 0 10
pin 0xFFF8B3F0 2 0x5000 10 99
poke 0x10634E mem 0xFFF8ADC2 1 1
maxsteps 5000000
watch 0xFFF85100 0xFFF85142
watch 0xFFF8B8D8 0xFFF8B8F0
watch 0xFFF8C89C 0xFFF8C8BC
expectend RETURNED
expect 0xFFF85114 2 0x80BD
expect 0xFFF85116 2 0x8111
expect 0xFFF8C8AC 2 0x80BD
expect 0xFFF8C8A4 2 0x806F
expect 0xFFF8C8A6 2 0x7FD9
end
# entry 31, all four cylinders inject every entry: all decay alike
case film_decay_all
pc 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
pin 0xFFF893FB 1 2 0 2
pin 0xFFF893FB 1 3 2 99
pin 0xFFF889FA 1 0x80
pin 0xFFF8D42C 1 32
pin 0xFFF8B3F0 2 0x1E00 0 10
pin 0xFFF8B3F0 2 0x5000 10 99
poke 0x10634E mem 0xFFF8ADC2 1 0x0F
maxsteps 5000000
watch 0xFFF85100 0xFFF85142
watch 0xFFF8B8D8 0xFFF8B8F0
watch 0xFFF8C89C 0xFFF8C8BC
expectend RETURNED
expect 0xFFF85114 2 0x80BD
expect 0xFFF85116 2 0x80BD
expect 0xFFF85118 2 0x80BD
expect 0xFFF8511A 2 0x80BD
expect 0xFFF8C8A4 2 0x806F
expect 0xFFF8C8A6 2 0x806F
expect 0xFFF8C8A8 2 0x806F
expect 0xFFF8C8AA 2 0x806F
end
# load back to 30 at entry 20: increment -0x111; stored film goes below zero and decays toward it, but the applied
# term is floored at the lower limit (0x8000), so no fuel is removed
case film_fall
pc 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
call 0x1060E0
pin 0xFFF893FB 1 2 0 2
pin 0xFFF893FB 1 3 2 99
pin 0xFFF889FA 1 0x80
pin 0xFFF8D42C 1 32
pin 0xFFF8B3F0 2 0x1E00 0 10
pin 0xFFF8B3F0 2 0x5000 10 20
pin 0xFFF8B3F0 2 0x1E00 20 99
poke 0x10634E mem 0xFFF8ADC2 1 1
maxsteps 5000000
watch 0xFFF85100 0xFFF85142
watch 0xFFF8B8D8 0xFFF8B8F0
watch 0xFFF8C89C 0xFFF8C8BC
expectend RETURNED
expect 0xFFF8513C 2 0x8000
expect 0xFFF85114 2 0x7FE4
expect 0xFFF85116 2 0x8000
expect 0xFFF8C8AC 2 0x8000
expect 0xFFF8C8A4 2 0x7FB2
end
# Injection link: FUN_000E24FC running state, B6E6 = 0x1000 (fuel_role_link.spec case run_b6e6_1000):
# C720 = 0x1000 + 4 * (C8A4 - 0x8000)
case inj_film_zero
pc 0xD6F6C
call 0xD63A4
mem 0xFFF893FB 1 3
mem 0xFFF8AE1B 1 1
mem 0xFFF8AE3C 1 1
mem 0xFFF8B690 2 0x8000
mem 0xFFF8C8A4 2 0x8000
mem 0xFFF8B6E6 2 0x1000
poke 0xE2DEC mem 0xFFF9EFCC 4 160
maxsteps 2000000
watch 0xFFF8C720 0xFFF8C724
watch 0xFFF8C750 0xFFF8C754
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C720 4 0x1000
expect 0xFFF8C750 4 0x13FF
expect 0xFFF8C772 2 0x13FE
end

case inj_film_plus_111
pc 0xD6F6C
call 0xD63A4
mem 0xFFF893FB 1 3
mem 0xFFF8AE1B 1 1
mem 0xFFF8AE3C 1 1
mem 0xFFF8B690 2 0x8000
mem 0xFFF8C8A4 2 0x8111
mem 0xFFF8B6E6 2 0x1000
poke 0xE2DEC mem 0xFFF9EFCC 4 160
maxsteps 2000000
watch 0xFFF8C720 0xFFF8C724
watch 0xFFF8C750 0xFFF8C754
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C720 4 0x1444
expect 0xFFF8C750 4 0x1954
expect 0xFFF8C772 2 0x1953
end

case inj_film_minus_100
pc 0xD6F6C
call 0xD63A4
mem 0xFFF893FB 1 3
mem 0xFFF8AE1B 1 1
mem 0xFFF8AE3C 1 1
mem 0xFFF8B690 2 0x8000
mem 0xFFF8C8A4 2 0x7F00
mem 0xFFF8B6E6 2 0x1000
poke 0xE2DEC mem 0xFFF9EFCC 4 160
maxsteps 2000000
watch 0xFFF8C720 0xFFF8C724
watch 0xFFF8C750 0xFFF8C754
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C720 4 0xC00
expect 0xFFF8C750 4 0xEFF
expect 0xFFF8C772 2 0xEFE
end

