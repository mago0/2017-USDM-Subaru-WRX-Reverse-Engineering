# FUEL_ROLE / D-34: link from the aggregator total FFF8B5D0 to the injector pulse FFF8C770 (logger FFF8C772).
# Chain (decompiled FUN_000D49D0 / FUN_000D6F6C / FUN_000D63A4, checked link by link below):
#   B5D0 --FUN_000E2398(fr4 = float FFF8C71C)--> B6DE = clamp(B5D0 * C71C / 256 * 1.25)
#   B6DE --FUN_000E2408(r5 = FFF8BA58)--------> B6E6 = (B6DE * BA58) >> 8
#   B6E6 --FUN_000E24FC (mode FFF8AE1B == 1, engine state FFF893FB == 3)--> C720 (fuel per cylinder)
#   C720 --FUN_000E2DEC (split share)----------> C750;  C750 --FUN_000E3B48--> C770
# In FUN_000E24FC, C720 = 0 unless FFF893FB is 2 (C720 = param_7 * 10) or 3 (running: B6E6 path when
# FFF8AE1B == 1, B6E4 when 0, B6E8 when 2, another input when 3). With zero or filled RAM the
# float factor C71C is 0, so the full one-call run gives 0; the links are therefore shown per stage.
# Float stages run with the ECU's FPSCR (round to zero, DN) via LF79Emu's FPU fix-up: the pulse is C750 - 1 in every
# case (an earlier round-to-nearest run gave 0x27FF / 0x4FFF for the last two).

case e2398    # C71C = 256.0: B6DE = 1.25 * B5D0
pc 0xE2398
reg fr4 0x43800000
reg r4 0x4240
reg r5 0xFFF8B6DE
watch 0xFFF8B6DE 0xFFF8B6E0
expectend RETURNED
expect 0xFFF8B6DE 2 0x52D0
end

case e2398_half    # C71C = 128.0: half
pc 0xE2398
reg fr4 0x43000000
reg r4 0x4240
reg r5 0xFFF8B6DE
watch 0xFFF8B6DE 0xFFF8B6E0
expectend RETURNED
expect 0xFFF8B6DE 2 0x2968
end

case e2408    # BA58 = 0x100: B6E6 = B6DE
pc 0xE2408
reg r4 0x52D0
reg r5 0x100
reg r6 0xFFF8B6E6
watch 0xFFF8B6E6 0xFFF8B6E8
expectend RETURNED
expect 0xFFF8B6E6 2 0x52D0
end

case e2408_x2    # BA58 = 0x200: doubled
pc 0xE2408
reg r4 0x52D0
reg r5 0x200
reg r6 0xFFF8B6E6
watch 0xFFF8B6E6 0xFFF8B6E8
expectend RETURNED
expect 0xFFF8B6E6 2 0xA5A0
end

case run_b6e6_1000    # running state, mode 1: C720 = B6E6; split p8 = 160 poked at E2DEC entry (C750 = 1.25 * C720)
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

case run_b6e6_2000    # running state, mode 1: C720 = B6E6; split p8 = 160 poked at E2DEC entry (C750 = 1.25 * C720)
pc 0xD6F6C
call 0xD63A4
mem 0xFFF893FB 1 3
mem 0xFFF8AE1B 1 1
mem 0xFFF8AE3C 1 1
mem 0xFFF8B690 2 0x8000
mem 0xFFF8C8A4 2 0x8000
mem 0xFFF8B6E6 2 0x2000
poke 0xE2DEC mem 0xFFF9EFCC 4 160
maxsteps 2000000
watch 0xFFF8C720 0xFFF8C724
watch 0xFFF8C750 0xFFF8C754
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C720 4 0x2000
expect 0xFFF8C750 4 0x27FF
expect 0xFFF8C772 2 0x27FE
end

case run_b6e6_4000    # running state, mode 1: C720 = B6E6; split p8 = 160 poked at E2DEC entry (C750 = 1.25 * C720)
pc 0xD6F6C
call 0xD63A4
mem 0xFFF893FB 1 3
mem 0xFFF8AE1B 1 1
mem 0xFFF8AE3C 1 1
mem 0xFFF8B690 2 0x8000
mem 0xFFF8C8A4 2 0x8000
mem 0xFFF8B6E6 2 0x4000
poke 0xE2DEC mem 0xFFF9EFCC 4 160
maxsteps 2000000
watch 0xFFF8C720 0xFFF8C724
watch 0xFFF8C750 0xFFF8C754
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C720 4 0x4000
expect 0xFFF8C750 4 0x4FFF
expect 0xFFF8C772 2 0x4FFE
end

