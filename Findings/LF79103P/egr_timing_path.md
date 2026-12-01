# LF79103P — Does clearing EGR Enable force the EGR-off base-timing maps?

Target image SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`, SH-2A big-endian,
base 0. All instruction bytes below are verifiable in the image (spot-checks in §6); original bin never
modified. Supporting listings: `disassembly/egr_timing_selection_tree.asm`,
`egr_state_enable_read.asm`, `egr_active_hysteresis_10a4d4.asm`, `egr_gate_10a02c.asm`,
`egr_permitted_10922c.asm`, `egr_state_reset_block.asm`.

## Verdict (short)

- **PROVEN:** The base-timing map selector chooses the EGR-off timing maps **solely** from a runtime RAM
  flag, **`0xFFF8ADD1` bit 7** ("EGR active"), and the **EGR Enable calibration switch (`0x037C0A`
  bit 5) is a genuine input** to the code that produces that flag. A complete, disassembled control/data
  path connects the switch to the map choice. So clearing EGR Enable **can** change base-timing map
  selection — the mechanism is real and traced end-to-end.
- **UNPROVEN (and most likely NOT a hard force):** That clearing EGR Enable **unconditionally forces**
  the EGR-off maps. The switch does **not** feed the "EGR active" flag through a single dominating gate.
  It enters an EGR-flow model (`FUN_0010A02C`) whose output passes a hysteresis comparator
  (`FUN_0010A4D4`). From static disassembly I cannot prove the "EGR active" flag can **never** be set
  with the switch off, and the structure (model + hysteresis, not a top-level `if (!enable) off`) argues
  against a clean unconditional force.

Net: **"clearing EGR Enable forces the EGR-off timing maps" = UNPROVEN.** The weaker, useful claim —
"clearing EGR Enable influences base-timing selection through the EGR-active flag" — is **PROVEN**.

## 1. What the selector keys off (PROVEN)

`FUN_000D1924` is the base-timing map selector (it loads the six base-timing descriptors
`0x65B78/0x65B8C/0x65BA0/0x65BB4/0x65BC8/0x65BDC`). On entry it copies its args:
`0xD1928 mov r6,r10` (param_3 → r10) and `0xD192A mov r7,r11` (param_4 → r11). The map-choice tree
(`disassembly/egr_timing_selection_tree.asm`) is:

```
d199c tst r2,r2 ; bt d19e2        ; r2 = pedal/1071E group select
d19a2 extu.b r10 ; tst r10,r10    ; r10 = EGR-active flag
d19a6 bt  d19c6                    ;   r10==0 (EGR not active) -> EGR-OFF maps
d19aa tst r11,r11 ; ...            ;   r10!=0 (EGR active)     -> EGR-ON maps (by TGV r11)
  d19ba movi20 #0x65B78  (EGR active, TGV open)
  d19ae movi20 #0x65B8C  (EGR active, TGV closed)
d19c6 tst r11,r11
  d19d6 movi20 #0x65BA0  (EGR OFF, TGV open)
  d19ca movi20 #0x65BB4  (EGR OFF, TGV closed)
```

So **r10 = param_3 picks EGR-active vs EGR-off base timing**. The single caller (via
`MOVI20S #0xD1900 + ADD #0x24` at `0xD2A84`) supplies param_3 from RAM:

```
d2a36 movi20 #0xFFF8ADD1 ; d2a3a mov.b @r6,r0 ; d2a3c tst #0x80 ; d2a3e movrt r1 ; ... d2a8a mov r1,r6
```

→ **param_3 = (`0xFFF8ADD1` bit 7)**. param_4 (TGV) = `0xFFF8AE44` bit 4. Confidence: **Confirmed**.

## 2. Who writes the "EGR active" flag `0xFFF8ADD1` bit 7 (PROVEN)

Every writer of `0xFFF8ADD1`:
- **Set/clear bit 7 at `0x109150`**: `bst.b #7,@r14` (r14 = `0xFFF8ADD1`). The stored value is
  `bld.b #0,@(0x1C,r15)` at `0x10914A` — bit 0 of a local.
- **Clear bit 7 at `0x109C9A`**: `and.b #0x7F,@(r0,gbr)` inside the EGR-state reset block (§5).

That local `@(0x1C,r15)` is written by **`FUN_0010A4D4`**, called at `0x109142` with `r6 = r15+0x1C`
(output pointer). Confidence: **Confirmed**.

## 3. The hysteresis gate `FUN_0010A4D4` (PROVEN)

`disassembly/egr_active_hysteresis_10a4d4.asm`. Its result (written to the caller's `@(0x1C,r15)`):

```
10a512 movt r2            ; r2 = sensor-vs-threshold comparison (param_2 against cal @0x35090)
10a514 tst r2,r2 ; bt 10a520 (r6=0)   ; threshold not met -> result 0
10a51a tst r1,r1 ; bt 10a520           ; r1 = param_1 = (0xFFF8ADCF bit0); if 0 -> result 0
10a51e mov #1,r6                        ; else result 1
10a520 mov.b r6,@r7                     ; store EGR-active result
```

So **EGR-active = (threshold crossed) AND (`0xFFF8ADCF` bit 0)**. The gate moved to `0xFFF8ADCF` bit 0.
Confidence: **Confirmed**.

## 4. `0xFFF8ADCF` bit 0 and where EGR Enable enters (PROVEN that it enters; model-dependent thereafter)

`0xFFF8ADCF` bit 0 is **set at `0x108F10`** (`bst.b #0,@r11`) with the value `bld.b #0,@(0x14,r15)`
(`0x108F0A`). That local is the bit-0 result of **`FUN_0010A02C`** — the EGR-rate/gate model — called
at `0x108EF8` (`disassembly/egr_gate_10a02c.asm`; it reads EGR cal bytes `0x34920`–`0x34926`).

Crucially, in the **same function** (`FUN_00108B98`) that drives all of this, the EGR Enable switch is
read and turned into a boolean input (`disassembly/egr_state_enable_read.asm`):

```
108d8a mov.b @r14,r0       ; r14 = 0x037C0A  (EGR Enable calibration byte)
108d8c tst #0x20,r0        ; test bit5
108d8e movrt r2            ; r2 = 1 when EGR Enable is CLEAR (disabled)
108d90 mov.b r2,@(0x30,r15); capture as a local, fed into the EGR model below
```

So **EGR Enable (`0x037C0A` bit 5) is a real, captured input** to the pipeline that produces the
EGR-active flag. Confidence: **Confirmed** that it is an input. What I could **not** establish
statically is that this input *dominates* — `FUN_0010A02C` blends it with float sensor/model math
(airflow, the `0x852xx` state, cal thresholds), so I cannot prove its output (and thus EGR-active) is
forced to 0 whenever the switch is clear. Confidence on the forcing step: **Unknown**.

## 5. The EGR-state reset block (related, not a clean enable gate)

`disassembly/egr_state_reset_block.asm` (`0x109C50`–`0x109CD4`) mass-clears the whole EGR runtime state
in one place: `0xFFF8ADCF` bit0/bit1 (`0x109C5A/5C`), **`0xFFF8ADD1` bit7** (`0x109C9A`, the EGR-active
flag), **`0xFFF8ADD2` bit6** (`0x109C9E`, EGR-permitted), `0xFFF8ADD0` bit7 (`0x109CA4`), plus the
`0xFFF8B9xx` and `0xFFF8ADD4..ADDB` working set. This is the "EGR fully off / reset" path — reaching it
**would** force EGR-off maps — but its entry is a multi-condition state-machine branch, **not** a plain
`if (EGR Enable == 0)` test, so it does not by itself prove the forcing claim either.

## 6. Separately: the EGR-permitted flag (context)

`FUN_0010922C` (`disassembly/egr_permitted_10922c.asm`, `0x10922C`–`0x109290`) computes the
**EGR-permitted** flag `0xFFF8ADD2` bit 6: it reads EGR Enable `0x037C0A` bit 5 (`0x109248`), combines
it (via `FUN_0010A52C`) with `0xFFF892DB` bit 7 and others, and `bst.b #6` stores the result at
`0x109282`. That flag is a **different** bit from the base-timing "EGR active" flag (`0xADD2` bit6 vs
`0xADD1` bit7) and is consumed elsewhere (read at `0x1E5840`). So EGR Enable clearly gates
*EGR-permitted*; the base-timing path is the separate chain in §1–§4.

## 7. Reproduce / byte spot-checks

```
cd <repo root>
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0xd198c 0xd1a02
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x108d8a 0x108f24
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x10a4d4 0x10a52a
```
Verified instruction words: `0x037C0A`=0x20 (bit5 set); `0x108D8A`=0x60E0, `0x108D8C`=0xC820;
`0x108F10`=0x3B09/0x2000; `0x109150`=0x3E79/0x2000; `0x10A514`=0x2228; `0xD19A4`=0x2AA8.

## 8. Practical takeaway for the tune

For an EGR delete, do **not** rely on the EGR Enable switch to also swap in the EGR-off base-timing maps
— that linkage is not proven and the code path argues it is model/condition-dependent, not a hard
force. Treat base-timing (EGR-off vs EGR-active maps `0x65BA0/0x65BB4` vs `0x65B78/0x65B8C`) as a
separate calibration decision from the EGR Enable switch, and set the timing maps explicitly rather than
assuming disabling EGR migrates timing for you.
