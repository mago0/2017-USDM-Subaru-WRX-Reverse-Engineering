# Validation status: LF79103P tuning scope + REA 7.0.0 documented gaps

The upstream sources checked were:
- `morluto/rea` at tag `rea-agents-7.0.0`, `docs/providers/raw-binary.md` (§ Limitations, the arch table and lane notes);
- the limitation strings in `src/ghidra/GhidraRawBinaryLanguage.ts`;
- the 30 newest open issues and 15 newest open PRs on `morluto/rea`. None mention SuperH, SH-2A, ECU ROMs, or raw-binary vector-table/entry detection; they are about MCP budgets, schemas and other providers.

Our work covered here:
- `mago0/rea@sh2a-headerless`, commit `e46d509` (the only commit past the 7.0.0 tag);
- this branch: `dd462f8`, `4649e7b`, `46739e6` and `9a0c1a1`;
- BigOne `~/Projects/personal/car_tuning`, read only. That folder holds no REA install, runs or validation files. The pi session there researched REA's README at 2026-11-30 11:38–11:40 PM EST and raised the same open question: could REA raw-load a headerless SH-2A image with a caller-set language, base and vectors? The sections below answer it.

## Scope (pruned 2026-12-01)

At the owner's direction, reverse-engineering work is limited to what's needed to build a self-authored tune
(stock values + datalogs → baseline → custom map). Only the four areas below remain priorities. Everything else is **dropped**.

### In scope

| # | Area | Status | Evidence / next step |
|---|---|---|---|
| S1 | **Calibration region `0x30000`–`0x66000`** | **Mapped.** All 1,539 defined tables are mapped (`43fe4e4`). The 21 tables inherited from `FA20DIT_BASE` are verified at their addresses, and `tools/verify_findings.py` reports 0 failures (`dd462f8`). | **Caveat:** the def tables actually span `0x1000C`–`0x6485C`. 892 tables are inside `0x30000`–`0x66000`, but **647 sit below `0x30000`**. Those include all 4 Base Timing maps (`0x1000C`/`0x1016C`/`0x102CC`/`0x1042C`), the open-loop fueling maps (e.g. `0x13DB5`, `0x193B0`) and most knock-detection and knock-correction tables (`0x21E82`–`0x2FB2A`). Their S2/S4-relevant tables are kept in scope regardless of address. **Owner decision needed:** widen S1 to `0x10000`–`0x66000`? |
| S2 | **EGR-active flag path + EGR Enable switch.** Chain: `0x037C0A` bit 5 → read at `0x108D8A` → EGR model `FUN_0010A02C` (+ hysteresis `0x10A4D4`) → EGR-active flag `0xFFF8ADD1` bit 7 → base-timing selector `FUN_000D1924` | **Traced end to end; forcing UNPROVEN** (`46739e6`, `egr_timing_path.md`). The switch *influences* the flag but is not a hard gate. The EGR-permitted flag `0xFFF8ADD2` bit 6 **is** gated directly (`0x10922C`). | REA/Ghidra and Capstone agree on `FUN_000D1924` and its descriptors `0x65B78`/`0x65BA0`/`0x65BB4` (see validated item 5 below). **Next:** prove or refute a path that sets `0xFFF8ADD1` bit 7 with the switch clear, or confirm it from a datalog with EGR Enable cleared. **Tuning rule until then:** set the EGR-off base-timing maps explicitly. |
| S3 | **Fail-safe / CEL bits + shared flag `0xFFF893A0`** | **Traced** (`4649e7b`, `can_diag.md`). Bit 0 setter at `0x8F61C`, bit 1 setter at `0x8FA2E`, about 14 readers including `0x121304`. Fail-Safe bits sit at Enabled + `0x16880`. P0400 `0x4CA82`/`0x10` is armed; P0403 `0x4CAC8`/`0x04` is already off (`dd462f8`). | **Open:** the physical meaning of each limp-home consumer of `0xFFF893A0`, i.e. what actually gets limited. |
| S4 | **MAF scaling + knock + boost.** Open items from the datalogs: part-throttle LTFT now +5–7.5% after the MAF clean; knock under partial boost at 2,200–2,900 rpm; knock near redline at full boost; per-gear boost / WGDC for the 3-port EBCS | **Tables located, not yet analysed against logs.** | MAF Sensor Scaling `0x30F64` (2D); Closed Loop Learning Step `0x56538`; Target Boost `0x31868` (3D, target torque × rpm); Boost Limit `0x31B10`; Wastegate Duty Initial/Max `0x31456`/`0x31632`; boost PI `0x313F0`/`0x313DE`; knock thresholds (Full Window `0x2F546`–`0x2F846`, Short Window `0x21E82`–`0x22182`); Knock Correction Advance Max A/B (`0x227F0`, `0x22940`, `0x2F9DA`, `0x2FB2A`); FBKC retard steps `0x22764`–`0x22767`; DAM blend maps `0x39FD4`/`0x3A134`; Timing Retard High Load per gear (1st–5th) `0x382C8`–`0x382EC`. **No per-gear boost or WGDC table exists in the defs.** Per-gear boost would need new RE or a Target Torque approach. **Next:** fit MAF Sensor Scaling to the post-clean logs; overlay the knock events on the knock threshold and timing maps. |

### Dropped (out of scope; no further work planned)

- Boot-sequence / reset / hardware-I/O emulation.
- Other SuperH variants (SH-1/SH-2/SH-4) and FPU instruction-decoding checks.
- Renesas calling-convention verification of Ghidra-guessed signatures.
- Improvements to REA's own vector-table tool (`inspect_firmware_vector_table` for SuperH).
- Docs cleanup (e.g. the fork's `docs/providers/raw-binary.md` architecture list).
- Any other non-tuning REA/toolchain polish: a `verify:ghidra:superh` lane, `REA_GHIDRA_SEED_FILE` function-coverage reruns, and modelling RAM/peripheral blocks in REA.

## REA-fork evidence kept (supports S1–S4)

The headerless SH-2A loader in `mago0/rea@sh2a-headerless` (`e46d509`) is **done**. It is kept only as a second
disassembler to cross-check in-scope code.

### Validated or fixed

| # | REA-flagged gap | Status | Evidence |
|---|---|---|---|
| 1 | Raw-binary `architecture` was limited to x86, x86_64, arm, arm64, 6502, m68k and 8051. There was no SuperH. | **Fixed + validated** | `e46d509`: `superh` → `SuperH:BE:32:SH-2A` (id checked in Ghidra 12.2 `superh.ldefs`). `src/domain/rawBinarySuperH.test.ts` plus ~763 related tests pass. [`analyze_overview.json`](sample-output/analyze_overview.json) shows 7,224 procedures. |
| 2 | "Big-endian ARM is unsupported; m68k and 8051 are the big-endian families." | **Fixed for SuperH** | SH-2A is decoded big-endian. The vector words are read big-endian (`admitSuperHVectorTable`, `src/domain/rawBinary.ts`). |
| 3 | `base_address` and vector-table entry worked only for ARM M-profile, and "only the Reset vector is read". | **Fixed + cross-checked** | With `superh` + `--base-address`, vector 0 becomes the reset PC and vector 1 the SP, with even/in-image/not-in-table checks. On LF79103P that gives PC `0xe8` and SP `0xfffa0000`, the same values the separate Capstone campaign got (`vector_table.md`, `4649e7b`). See [`vector_table_0x0-0x3f.txt`](sample-output/vector_table_0x0-0x3f.txt). |
| 4 | "Independent load-image verification covers source identity, mapped file bytes, the bound language, and the caller-supplied entry." | **Validated** | `inspect-native-load-image` returns `status: verified` with all 23 checks matched. The mapping SHA-256 equals the file's `815a18b5…`, and the entry is `0xe8` with role `reset` and basis `vector-table`. See [`native_load_image.json`](sample-output/native_load_image.json). |
| 5 | Provider accuracy (pseudocode and assembly are "Ghidra-specific representations"). | **Spot-validated** | REA/Ghidra `FUN_000d1924` (570 bytes, 258 instructions) selects the same descriptors `0x65B78`, `0x65BA0` and `0x65BB4` that the Capstone trace found (`FINDINGS.md` / `egr_timing_path.md`). The reset handler `0xe8` agrees with `disassembly/reset_startup.asm`. The Hitachi banner is at `0x1ce98c` in both. |

### Partially covered (now dropped unless noted)


| # | REA-flagged gap | Status | Evidence / what remains |
|---|---|---|---|
| 6 | "Auto-analysis starts at that entry only… supply known entries through `REA_GHIDRA_SEED_FILE`" (function discovery coverage). | **Measured; dropped** | Ghidra found 7,224 function starts and Capstone (`data/functions.csv`) found 10,528. 7,080 are shared, 144 are Ghidra-only and 3,448 are Capstone-only. Of the Capstone-only starts, 62 have ≥2 references and none fall in the calibration block. Every documented key function is found by both: `0x8A0`, `0xCA0`, `0xD1924`, `0x10922C`, `0x10A02C`, `0x10A4D4`. (A seeded re-run was the next step; it is now dropped.) |
| 7 | "SRAM, peripheral and system blocks are not created… device memory maps are not modelled." | **Documented outside REA; REA modelling dropped** (RAM addresses still used for S2/S3) | `memory_map.md` / `can_diag.md` (`4649e7b`) map RAM `0xFFF80000`–`0xFFF9FFFF`, the A-DMAC alias at `0xFFF88000`, and the RCAN-TL1 band, partly empirically. None of this is fed into REA yet, so RAM and I/O references in REA output still appear as unresolved `DAT_`/pointer literals. |
| 8 | Other vectors "are neither entries nor labels"; `inspect_firmware_vector_table` decodes ARM only. | **Covered by Capstone; REA tool dropped** | `vector_table.md` decodes the table: vectors 0–15 hold `0xE8` apart from the SP. REA's vector-table tool has not been extended to SuperH. |

### Previously listed as untouched — now **dropped**


| # | REA-flagged gap | Notes |
|---|---|---|
| 9 (dropped) | "Reset vectors, memory-mapped I/O, and firmware boot sequences are not emulated." | There is no emulation work. All findings are static. |
| 10 (dropped) | "`architecture_variant` names only the ARM M profiles." | `superh` is fixed to SH-2A. There is no SH-1/SH-2/SH-4 variant selection, and SH-2A-FPU instruction coverage in Ghidra's `sh-2a.slaspec` has not been audited against this ROM. |
| 11 (dropped) | Compiler specs "are analysis conventions… not a recovered source ABI." | Decompiled signatures are Ghidra defaults (for example, 12 guessed parameters on `FUN_000d1924`). Nothing has been checked against the real Hitachi/Renesas calling convention. |
| 12 (dropped) | Upstream has real-Ghidra verifier lanes per family (for example, `scripts/verify-real-ghidra-m68k.mjs`) and notes "no source-owned `verify:ghidra:8051` lane yet". | There is no `verify:ghidra:superh` lane. The real-Ghidra evidence is a manual run whose outputs are in `sample-output/`. |
| 13 (dropped) | Docs | The fork's `docs/providers/raw-binary.md` still lists the 7.0.0 architecture set. The SuperH lane is documented only in this folder's `README.md`. |

## WRX-side uncertainties (jrcrispy2 repo / RomRaider defs)

- **21 BASE-inherited tables**, including the 4 Base Timing maps: all confirmed (`dd462f8`, `FINDINGS.md`, `tools/verify_findings.py` with 0 failures).
- **EGR Enable switch "(likely)" makes the EGR-off maps live**: *UNPROVEN*. It is a traced input to the EGR-active flag `0xFFF8ADD1` bit 7 via `FUN_0010A02C` and `0x108D8A`, but it is not a hard gate (`46739e6`, `egr_timing_path.md`).
- **DTC fail-safe bits**: the shared flag `0xFFF893A0` is traced. Its setters are at `0x8F61C` and `0x8FA2E`, and one reader is at `0x121304` (`4649e7b`, `can_diag.md`).
- **Still open (in scope, S3)**: the physical meaning of each limp-home consumer of `0xFFF893A0`.
- **Dropped (non-tuning)**: the RCAN per-channel register offsets and peripheral names beyond the CAN, A-DMAC and port blocks.
