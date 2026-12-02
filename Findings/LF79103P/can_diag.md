# LF79103P — CAN and diagnostics (OBD-II / DTC / fail-safe)

Target image SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`, SH-2A big-endian,
base 0. Evidence is from our Capstone disassembly (`disassembly/*.asm`) plus cross-reference to the
upstream Ghidra pass. Confidence labels as in `FINDINGS.md`.

## 1. CAN controller

The MCU is an SH72543R (SH7254R group) with **three RCAN-TL1 channels** (Bosch 2.0B, 32 mailboxes each;
confirmed from the Renesas SH7254R datasheet). In this image the CAN registers are referenced in the
`0xFFFFD000`–`0xFFFFDFFF` peripheral band (123 literal references spread across `0xFFFFD100`–`0xFFFFDF00`,
consistent with a multi-channel RCAN mailbox + control layout), with some adjacent use at `0xFFFFE800`.

- **Update (register transcription, first pass):** the per-channel register map is now transcribed and
  machine-checked in `rcan_registers.md` (RCAN_A `0xFFFFD000`, RCAN_B `0xFFFFD800`, RCAN_C `0xFFFFE000`, same
  offsets; mailbox *n* at `+0x100 + 0x20·n`), and the ROM's use of channel A is traced: init `0x3EB8`, mailbox
  configuration `0x3CD0` with a ROM default table at `0x426C` (MB20 = RX `0x7E0`, MB21 = RX `0x7DF`, MB26 = TX
  `0x7E8`; all others inactive), polled receive `0x614`, response transmit `0x7C6`. Channels B and C show almost no
  use (only B's TEC/REC read helpers); bit-rate registers (BCR1/BCR0) were **not** found. The paragraph below is the
  earlier, coarser statement and is superseded where the two differ.
- RCAN-TL1 init follows the standard Renesas sequence (set `MCR` reset-request bit, poll `GSR` bit 3,
  clear `IRR`, program `BCR`/mailbox `LAFM`, release reset). We located the CAN register band but did
  **not** transcribe the exact per-channel MCR/GSR/BCR offsets against the SH7254R register map.
  Confidence: **Medium** (band identified), **Low** (exact register addresses / which channel is the
  powertrain bus vs. the diagnostic bus) — **superseded for register addresses by `rcan_registers.md` (High);
  which channel is which bus remains open.**
- Message data flows through the **A-DMAC alias region at `0xFFF88000`** (SH7254R default alias base):
  the RCAN mailboxes auto-copy to/from RAM there without CPU involvement, which is why `0xFFF88000`–
  `0xFFF8A000` are the hottest RAM pages in the whole image (see `memory_map.md`). Confidence: **High**.
- No ASCII UDS/OBD service strings exist in the clear (`strings.md`); diagnostics are table/numeric-driven.

## 2. DTC enable + fail-safe bitmaps (extends FINDINGS.md §2, §6)

Already confirmed in `FINDINGS.md`:
- DTC-enable bitmap base **`0x4CA70`** (103 bytes), referenced by 33 pointer literals in code.
- Fail-safe bitmap at **`0x632F0`** = enable base + `0x16880`.
- EGR DTCs: P0400 enabled bit at `0x4CA82` mask `0x10` (armed); P0403 at `0x4CAC8` mask `0x04`
  (already off); EGR master switch `0x037C0A` bit 5.

## 3. The shared fail-safe flag `0xFFF893A0` — now traced

`FINDINGS.md` noted DTC fail-safe matches all funnel into one shared flag. That flag is the RAM byte
**`0xFFF893A0`**, and it has (at least) **two independent bits**, each driven by its own evaluator:

| Bit | Set/clear site | Condition | Confidence |
|---|---|---|---|
| bit 0 | `0x08F61C` (bclr) / `0x08F626` (bset) | An unrolled sequence (`0x8F0CA`–`0x8F618`) tests a **DTC current-status bitmap** against a **fail-safe mask bitmap** byte by byte, offsets 0–102 (103 bytes; base registers reloaded at `0x8F384`); if any masked fault bit is set → bit0 = 1 | Confirmed |
| bit 1 | `0x08FA2E` (bclr) / `0x08FA38` (bset) | Same pattern on bitmap byte offset 97 (bits 0–2) | Confirmed |
| (byte) | `0x08E832` (mov.b) and `0x08E7EA` fault-clear | Whole-byte init/clear of the flag (DTC clear path, gated on mode byte `0xA5`) | Confirmed |

**Readers** (≈14 sites): a cluster in the limp-home / rev-limit block at `0x0D45B6`–`0x0D4D7A`
(`bld.b #1,@r11` and byte reads of `0xFFF893A0`), plus the reader at **`0x121304`**:

```
121304  mov.b   @r6,r0        ; r6 = 0xFFF893A0  (read fail-safe flag)
121306  tst     #1,r0         ; test bit0
121308  movrt   r6
12130a  mov.b   @(0,gbr),r0   ; GBR-relative read of 0xFFF8ADED
12130c  bld     #7,r0         ; test bit7 there
...     movi20 / movu.w @0xFFF88DD4 ; A-DMAC/sensor RAM
12132c  jsr     @FUN_00128DE4
```
So `0x121304` gates behavior on **bit0** of the shared flag combined with `0xFFF8ADED` bit7, then calls
`0x128DE4`. The earlier statement "P0400's fail-safe bit doesn't do anything EGR-specific" holds: the
fault-specific mask collapses into these one/two shared bits, and the readers are **generic** limp-home /
protection consumers, not EGR-specific. Confidence: **Confirmed** (bit layout, set/clear/read sites);
**Medium** (exact physical meaning of each limp-home consumer).

## 4. EGR timing question — advanced, not fully closed

Open question from prior work: *does clearing EGR Enable (`0x037C0A` bit 5) indirectly force the
EGR-off base-timing maps?*

What is now established:
- **Base-timing selector = `0xD1924`** (`disassembly/base_timing_selector.asm`). It reads a 16-bit input
  from RAM **`0xFFF84288`**, clamps it to ±127 with a `>>6` scale, then at `0xD198C` does
  `tst r1 / tst r7` on its EGR-active (`r1`) and TGV/pedal (`r7`) parameters to compute a selection index
  `r2` — i.e. it chooses EGR-Active-vs-Off and TGV-Open-vs-Closed base-timing maps from **RAM flags
  passed in as parameters**, not from the calibration switch directly. Confidence: **Confirmed** (control
  flow), **High** (which parameter is EGR vs TGV).
- **EGR gate = `0x10A02C`** (`disassembly/egr_gate_10a02c.asm`) consumes EGR calibration bytes
  `0x034922`–`0x034926` and produces the EGR-rate / EGR-permitted result. Confidence: **High**.
- The bit0 fail-safe setter at `0x08F62C` immediately after setting the flag reads a byte at offset 45
  and tests bits **4, 5, 1** — bit 5 lines up with the EGR-enable bit position — suggesting EGR-enable
  state and fault state are read together in the protection path. Confidence: **Medium** (bit position
  matches; the backing table was not fully resolved).

Still **open**: the exact data path from the EGR-Enable calibration switch → the "EGR active" RAM flag
that `0xD1924` reads as `r1`. The selector keys on a *runtime RAM flag*, and we have not proven that
clearing the calibration switch forces that RAM flag to the "off" state (vs. it being driven by the EGR
valve-position / flow model in `0x10A02C`). So the practical EGR-delete conclusion is unchanged from
`FINDINGS.md` §5: clearing EGR Enable gates the "EGR permitted" path, but whether it *also* swaps the
base-timing map is **not yet proven** and needs the RAM-flag producer traced end to end. Confidence:
**Unknown** for the indirect-forcing claim.

## 5. Reproduce

```
cd <repo root>              # where 2017_WRX_FA20DIT_6MTread_image.bin lives
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0xd1924 0xd1b60
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x8f5c0 0x8f6d0
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x121304 0x121400
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/memmap.py
```
