# Validation status: the gaps REA 7.0.0 itself documents (as of 2026-12-01)

The upstream sources checked were:
- `morluto/rea` at tag `rea-agents-7.0.0`, `docs/providers/raw-binary.md` (§ Limitations, the arch table and lane notes);
- the limitation strings in `src/ghidra/GhidraRawBinaryLanguage.ts`;
- the 30 newest open issues and 15 newest open PRs on `morluto/rea`. None mention SuperH, SH-2A, ECU ROMs, or raw-binary vector-table/entry detection; they are about MCP budgets, schemas and other providers.

Our work covered here:
- `mago0/rea@sh2a-headerless`, commit `e46d509` (the only commit past the 7.0.0 tag);
- this branch: `dd462f8`, `4649e7b`, `46739e6` and `9a0c1a1`;
- BigOne `~/Projects/personal/car_tuning`, read only. That folder holds no REA install, runs or validation files. The pi session there researched REA's README at 2026-11-30 11:38–11:40 PM EST and raised the same open question: could REA raw-load a headerless SH-2A image with a caller-set language, base and vectors? The sections below answer it.

## Validated or fixed

| # | REA-flagged gap | Status | Evidence |
|---|---|---|---|
| 1 | Raw-binary `architecture` was limited to x86, x86_64, arm, arm64, 6502, m68k and 8051. There was no SuperH. | **Fixed + validated** | `e46d509`: `superh` → `SuperH:BE:32:SH-2A` (id checked in Ghidra 12.2 `superh.ldefs`). `src/domain/rawBinarySuperH.test.ts` plus ~763 related tests pass. [`analyze_overview.json`](sample-output/analyze_overview.json) shows 7,224 procedures. |
| 2 | "Big-endian ARM is unsupported; m68k and 8051 are the big-endian families." | **Fixed for SuperH** | SH-2A is decoded big-endian. The vector words are read big-endian (`admitSuperHVectorTable`, `src/domain/rawBinary.ts`). |
| 3 | `base_address` and vector-table entry worked only for ARM M-profile, and "only the Reset vector is read". | **Fixed + cross-checked** | With `superh` + `--base-address`, vector 0 becomes the reset PC and vector 1 the SP, with even/in-image/not-in-table checks. On LF79103P that gives PC `0xe8` and SP `0xfffa0000`, the same values the separate Capstone campaign got (`vector_table.md`, `4649e7b`). See [`vector_table_0x0-0x3f.txt`](sample-output/vector_table_0x0-0x3f.txt). |
| 4 | "Independent load-image verification covers source identity, mapped file bytes, the bound language, and the caller-supplied entry." | **Validated** | `inspect-native-load-image` returns `status: verified` with all 23 checks matched. The mapping SHA-256 equals the file's `815a18b5…`, and the entry is `0xe8` with role `reset` and basis `vector-table`. See [`native_load_image.json`](sample-output/native_load_image.json). |
| 5 | Provider accuracy (pseudocode and assembly are "Ghidra-specific representations"). | **Spot-validated** | REA/Ghidra `FUN_000d1924` (570 bytes, 258 instructions) selects the same descriptors `0x65B78`, `0x65BA0` and `0x65BB4` that the Capstone trace found (`FINDINGS.md` / `egr_timing_path.md`). The reset handler `0xe8` agrees with `disassembly/reset_startup.asm`. The Hitachi banner is at `0x1ce98c` in both. |

## Started / partially covered

| # | REA-flagged gap | Status | Evidence / what remains |
|---|---|---|---|
| 6 | "Auto-analysis starts at that entry only… supply known entries through `REA_GHIDRA_SEED_FILE`" (function discovery coverage). | **Measured, not fixed** | Ghidra found 7,224 function starts and Capstone (`data/functions.csv`) found 10,528. 7,080 are shared, 144 are Ghidra-only and 3,448 are Capstone-only. Of the Capstone-only starts, 62 have ≥2 references and none fall in the calibration block. Every documented key function is found by both: `0x8A0`, `0xCA0`, `0xD1924`, `0x10922C`, `0x10A02C`, `0x10A4D4`. **Next:** re-run with the Capstone list as `REA_GHIDRA_SEED_FILE` and diff again. |
| 7 | "SRAM, peripheral and system blocks are not created… device memory maps are not modelled." | **Documented outside REA only** | `memory_map.md` / `can_diag.md` (`4649e7b`) map RAM `0xFFF80000`–`0xFFF9FFFF`, the A-DMAC alias at `0xFFF88000`, and the RCAN-TL1 band, partly empirically. None of this is fed into REA yet, so RAM and I/O references in REA output still appear as unresolved `DAT_`/pointer literals. |
| 8 | Other vectors "are neither entries nor labels"; `inspect_firmware_vector_table` decodes ARM only. | **Covered by Capstone, not REA** | `vector_table.md` decodes the table: vectors 0–15 hold `0xE8` apart from the SP. REA's vector-table tool has not been extended to SuperH. |

## Untouched

| # | REA-flagged gap | Notes |
|---|---|---|
| 9 | "Reset vectors, memory-mapped I/O, and firmware boot sequences are not emulated." | There is no emulation work. All findings are static. |
| 10 | "`architecture_variant` names only the ARM M profiles." | `superh` is fixed to SH-2A. There is no SH-1/SH-2/SH-4 variant selection, and SH-2A-FPU instruction coverage in Ghidra's `sh-2a.slaspec` has not been audited against this ROM. |
| 11 | Compiler specs "are analysis conventions… not a recovered source ABI." | Decompiled signatures are Ghidra defaults (for example, 12 guessed parameters on `FUN_000d1924`). Nothing has been checked against the real Hitachi/Renesas calling convention. |
| 12 | Upstream has real-Ghidra verifier lanes per family (for example, `scripts/verify-real-ghidra-m68k.mjs`) and notes "no source-owned `verify:ghidra:8051` lane yet". | There is no `verify:ghidra:superh` lane. The real-Ghidra evidence is a manual run whose outputs are in `sample-output/`. |
| 13 | Docs | The fork's `docs/providers/raw-binary.md` still lists the 7.0.0 architecture set. The SuperH lane is documented only in this folder's `README.md`. |

## WRX-side uncertainties (jrcrispy2 repo / RomRaider defs)

- **21 BASE-inherited tables**, including the 4 Base Timing maps: all confirmed (`dd462f8`, `FINDINGS.md`, `tools/verify_findings.py` with 0 failures).
- **EGR Enable switch "(likely)" makes the EGR-off maps live**: *UNPROVEN*. It is a traced input to the EGR-active flag `0xFFF8ADD1` bit 7 via `FUN_0010A02C` and `0x108D8A`, but it is not a hard gate (`46739e6`, `egr_timing_path.md`).
- **DTC fail-safe bits**: the shared flag `0xFFF893A0` is traced. Its setters are at `0x8F61C` and `0x8FA2E`, and one reader is at `0x121304` (`4649e7b`, `can_diag.md`).
- **Still open**: the RCAN per-channel register offsets, the physical meaning of each limp-home consumer, and peripheral names beyond the CAN, A-DMAC and port blocks.
