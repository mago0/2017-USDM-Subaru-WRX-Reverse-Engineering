# LF79103P — Functions

The image contains **7,774 catalogued functions** (10,528 from the upstream pass, plus 1 + 291 + 21 + 339 added, minus 2,427 + 188 + 621 + 92 + 2 + 76 false entries removed) (`0x000074`–`0x1FF028`). The full list, each with how
many times it is referenced, is in `data/functions.csv` (address, ref_count). Function boundaries and
reference counts were taken from the upstream Ghidra pass (`2017_WRX_ROM_DUMP_DISASSEMBLED.txt`) and
spot-checked against our own Capstone disassembly; the ones documented below were disassembled directly
(`disassembly/*.asm`).

One entry was added on 2026-12-02 from harness evidence (missing from the upstream pass): `0x16203C`, the cam-target
parent (one static reference, a literal at `0x1E374C`; `emu/specs/cam_blends_d09_d16.spec`); its `ref_count` is that
one reference. The entry `0x08A0F0` was corrected to `0x08A0F4` on 2026-12-02: `0x8A0D0`-`0x8A0F3` is the literal pool of the
preceding function, and the task body (an OS task entry with no prologue) starts at `0x8A0F4`
(`emu/specs/selftest_task_loop.spec`).

On 2026-12-02, 291 missing function starts were added (`data/functions_added.csv`, method `tools/find_missing_functions.py`
with `emu/ghidra_scripts/LF79Flow.java`, iterated to a fixpoint in six passes). Each is a `bsr` target, a `jsr`/`jmp @Rn`
target loaded from a literal, a `movi20`/`movi20s` thunk target, or a push prologue after padding that follows a return.
The referencing code lies on a catalogued body in both decoders, and the candidate's body is identical in Ghidra SLEIGH
and Capstone, decodes fully, ends in a return or jump, contains no literal word and does not overlap catalogued code
mid-instruction. Examples: `0x13E9E0` (prologue after padding), `0x13F74C` (after the thunk at `0x13F730`). `ref_count`
for these is the number of call / jump references found. On a fresh import all 291 are Ghidra function starts (70 as thunks).

A second addition pass (2026-12-02, passes 7-10 in `data/functions_added.csv`) added 21 more. Five start points are
push prologues referenced only from ROM pointer tables, following a return and literal-pool words (kind `pointer`):
`0xCEFB0`, `0x10C7FC`, `0x115BCC` (they contain the Pedal Limits Disable reads at `0xCEFC6`, `0x10CE70` / `0x10CEF4`
and `0x115D14`) and `0x1E15F4`. The rest are their callees under the call / prologue rules above, including
`0x1E7748` (`jsr` through the literal at `0x1E1804`) and 11 `rts/n` empty stubs in rows whose siblings were already
catalogued. `0x1E0F3C`, the other caller of `0x1E7748` (literal `0x1E1120`), is not added: its body runs through the
catalogued entry `0x1E0FAA`, which is the delay slot of `jsr @r6` at `0x1E0FA8`. Two entries were removed
(`data/functions_removed_round5.csv`): `0x000DB7` (odd address; `0xDB6` and `0xDB8` are instructions inside
`FUN_00000CA0`) and `0x09EAF8` (literal word loaded at `0x9E98C` on the body of `FUN_0009D418`).

A third batch (2026-12-02, passes 11-15) added 339 and removed 76:
- The OS task table at `0x1F5B80` (61 records of 16 bytes: entry, flags `0x01000000`, priority, RAM pointer
  `FFF8FCxx`/`FFF8FDxx`; the idle loop `0x1E1950` is one of them) had 54 uncatalogued entries, including `0x1E0D16`,
  `0x1E0DC4` and `0x1E0F3C`. All 54 are added (kind `task_table`; frameless task bodies have no push prologue).
- Their callees under the call / prologue rules, to a fixpoint: 285 more, of which 169 are one-instruction `rts/n`
  stubs each called once through a literal (compiled-out callouts), and `0x78C0C` (CVN routine), `0xB8A54` and
  `0x1E23F6` (task wrappers named in the harness notes but never catalogued).
- Removed (`data/functions_removed_round6.csv`): `0x1E0FAA` (delay slot of `jsr @r6` at `0x1E0FA8`), `0x9EAF4`, and
  all 74 entries the literal-pool check flagged on the enlarged list. Each is a word loaded by a PC-relative load that
  lies on a catalogued body in both decoders. They include `0x9E054` and `0x9E894`, which are pool words inside
  `FUN_0009D418` (2,361 instructions to `0x9EAC6`, identical in both decoders), so the literal check now flags none.

On 2026-12-02, 2,427 entries were removed because they are literal-pool words, not code: a PC-relative load
in another function reads each of them as data, in both Ghidra SLEIGH and Capstone, and no call reaches them
(list and evidence: `data/functions_removed_literal_pool.csv`; method: `emu/ghidra_scripts/LF79FalseEntries.java`).
A second pass on WS2's list (`data/s0_false_entries.csv`) removed 188 more: 179 literal-pool words, 8 code labels inside
`FUN_001EE31C`, and `0x8A0F4`, the tail continuation of `FUN_00089DB8` (`data/functions_removed_round2.csv`; labels
confirmed by recursive-descent reachability in both decoders, `emu/ghidra_scripts/LF79Reach.java` and
`tools/flow_reach.py`). A third pass (2026-12-02) re-ran the literal-pool rule to a fixpoint on the cleaned list and removed 621 more
(`data/functions_removed_round3.csv`, six passes). 150 flagged entries remain: 47 have a pointer or `bsr` reaching
them, and 103 form chains where the loading function is itself flagged; they are kept as ambiguous. A fourth pass on a fresh Ghidra import (7,293 seeds) removed 92 more
(`data/functions_removed_round4.csv`): 79 former chain cases now confirmed, and 13 entries with apparent references
whose loading instruction is reached by flow in both decoders (the references are coincidental constants or halves of
RAM-pointer tables). Kept as ambiguous: 23 chained entries and 2 whose loader is in no function (`0x9E2F8`,
`0x9E324`). Before these
passes, about 950 further entries looked the same but were kept because the loading function is itself flagged or something
appears to reference them. The 387 further prologue candidates created by `emu/ghidra_scripts/LF79AddFunctions.java` are not
added here.

Confidence: **Confirmed** = we disassembled it here and the behavior is read straight from the code.
**High** = traced but the role/name is inferred. **Medium** = inferred from call pattern / xrefs only.

## Core / runtime

| Address | Refs | Role | Confidence |
|---|---|---|---|
| `0x0000E8` | (vec) | **Reset entry** — clock/bus init, SR/VBR/GBR setup, calls init routines, jumps to main | Confirmed |
| `0x000CA0` | 1 | **main** — reached by `jmp` at end of reset (literal `0x268`) | Confirmed |
| `0x000290` / `0x0003DC` / `0x000464` | 3 | **Peripheral register init** — write 16-bit constants to `0xFFFE38xx` / `0xFFFFC8xx` (CPG/bus/timer config) | High |
| `0x0004A4` / `0x0004C0` | 2 | **RAM/BSS clear + data copy** (C runtime startup) | High |
| `0x0008A0` | **6872** | **Critical-section enter** — saves `SR`, forces interrupt mask, restores; the single most-called routine. Wraps protected RAM accesses everywhere | Confirmed |
| `0x000894` / `0x00089C` | 1033 / 482 | Tiny inline helpers (`extu.w`+`clipu.b` saturate-to-byte, and a constant loader) | Confirmed |
| `0x0008BA` | — | **C runtime / peripheral bring-up** (zeros a register block at a `0xFFFFxxxx` controller, seeds `0x1003` config word) | High |

## High-address Hitachi runtime library (band B, `0x1C0000`+)

These are the most-referenced functions after the critical-section helper; they sit in the
Ho7058 OS/library band and are math/library primitives (fixed-point multiply/divide, table
interpolation, memory ops) called throughout the application.

| Address | Refs | Confidence |
|---|---|---|
| `0x1AF974` | 1132 | High (library primitive) |
| `0x19C984` | 763 | High |
| `0x1C1C80` | 577 | High |
| `0x1AF6D8` / `0x1AF89C` / `0x1AF664` | 451 / 362 / 269 | High |
| `0x1B503C` / `0x1B4460` / `0x1B04BC` | 351 / 260 / 258 | High |

## Engine-management functions of interest

| Address | Role | Evidence | Confidence |
|---|---|---|---|
| `0x0D1924` | **Base-timing map selector** — clamps a sensor at RAM `0xFFF84288`, then uses the EGR-active and TGV params + a pedal-released switch to pick which base-timing map is live | `disassembly/base_timing_selector.asm` | High |
| `0x10A02C` | **EGR rate / gate computation** — large function; reads EGR calibration bytes `0x034922`–`0x034926` and many stack-passed inputs | `disassembly/egr_gate_10a02c.asm`; Ghidra xrefs to `DAT_00034922..6` | High |
| `0x08E7EA` | **DTC / fault-status clear** — gated on a flag + a mode byte == `0xA5`, then zeros the fail-safe/DTC status RAM block (writes near `0xFFF893A0`) | `disassembly/` + xref `0x8E832` writes `0xFFF893A0` | Confirmed |
| `~0x08F5C0` | **Fail-safe flag bit0 setter** — scans a DTC status×mask bitmap (byte offsets 99–102), sets/clears `0xFFF893A0` bit0, then checks EGR-enable-style bits (4,5,1) at offset 45 | `disassembly/failsafe_bit0_setter.asm` | Confirmed |
| `~0x08F9C0` | **Fail-safe flag bit1 setter** — scans bitmap offsets 97 (bits 0–2), sets/clears `0xFFF893A0` bit1 | `disassembly/failsafe_bit1_setter.asm` | Confirmed |
| `~0x121304` | **Fail-safe flag reader** — reads `0xFFF893A0` bit0, combines with `0xFFF8ADED` bit7, calls `0x128DE4` | `disassembly/failsafe_reader_121304.asm` | Confirmed |

See `can_diag.md` for the full fail-safe / DTC and CAN picture.
