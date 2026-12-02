# FUEL_ROLE / D-34 (CAMPAIGN.md section 4.1): aggregator output and the final hop to the
# injector pulse width logged as FFF8C772 (L24, x0.8 us).
#
# Chain from the decompiler scan and these runs:
#   FUN_000D49D0 -> aggregator FUN_000D40B4 (r7 = FFF8B69C warm-up, loaded in the jsr delay slot
#   at 0xD605E) -> u16 total FFF8B5D0 (store at 0xD43B2)
#   ... FUN_000D6F6C: FUN_000E24FC(... FFF8B690, FFF8B6E4..FFF8B6EA ...) -> FFF8C720 (fuel per
#   cylinder); FUN_000E2DEC(FFF8C720, ...) -> FFF8C750 (x1.25, split-injection share)
#   FUN_000D63A4: FUN_000E3B48(FFF8C750, ...) -> FFF8C770 (u32, store at 0x0E3C3A)
#   The logger's u16 at FFF8C772 is the low half of the u32 at FFF8C770; the high half stays 0
#   because the value is capped at 0xFFFF. Siblings: C754 -> C774 (FUN_000E3C70), C758 -> C778, ...
# Not shown here: that the total at FFF8B5D0 reaches FFF8C720 (needs an engine-running RAM state;
# with zero or uniform-filled RAM the fuel path outputs 0).

# Aggregator: the warm-up input moves the total by exactly its own delta (additive).
case agg_warmup_0
pc 0xD49D0
fill 0xFFF80000 0x1E000 0x40
poke 0xD40B4 reg r7 0
maxsteps 2000000
watch 0xFFF8B5D0 0xFFF8B5D2
expectend RETURNED
expect 0xFFF8B5D0 2 0x4240
end

case agg_warmup_400
pc 0xD49D0
fill 0xFFF80000 0x1E000 0x40
poke 0xD40B4 reg r7 0x400
maxsteps 2000000
watch 0xFFF8B5D0 0xFFF8B5D2
expectend RETURNED
expect 0xFFF8B5D0 2 0x4640
end

# Final hop, all other RAM zero: FFF8C770 = clamp(FFF8C750 - 1, 0x232, 0xFFFF); 0x232 = 562 = 0.45 ms.
case pulse_from_0
pc 0xD63A4
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 0x232
expect 0xFFF8C772 2 0x232
end

case pulse_from_1000
pc 0xD63A4
mem 0xFFF8C750 4 1000
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 999
expect 0xFFF8C772 2 999
end

case pulse_from_8000
pc 0xD63A4
mem 0xFFF8C750 4 8000
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 7999
end

case pulse_capped
pc 0xD63A4
mem 0xFFF8C750 4 0x10000
watch 0xFFF8C770 0xFFF8C774
expectend RETURNED
expect 0xFFF8C770 4 0xFFFF
expect 0xFFF8C772 2 0xFFFF
end

case pulse_only_own_cylinder    # C750 drives C770 only; C774 stays at the floor
pc 0xD63A4
mem 0xFFF8C750 4 8000
watch 0xFFF8C770 0xFFF8C778
expectend RETURNED
expect 0xFFF8C774 4 0x232
end
