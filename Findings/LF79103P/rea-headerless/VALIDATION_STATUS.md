# Validation status: LF79103P tuning scope + REA 7.0.0 documented gaps

The upstream sources checked were:
- `morluto/rea` at tag `rea-agents-7.0.0`, `docs/providers/raw-binary.md` (§ Limitations, the arch table and lane notes);
- the limitation strings in `src/ghidra/GhidraRawBinaryLanguage.ts`;
- the 30 newest open issues and 15 newest open PRs on `morluto/rea`. None mention SuperH, SH-2A, ECU ROMs, or raw-binary vector-table/entry detection; they are about MCP budgets, schemas and other providers.

Our work covered here:
- `mago0/rea@sh2a-headerless`, commit `e46d509` (the only commit past the 7.0.0 tag);
- this branch: `dd462f8`, `4649e7b`, `46739e6` and `9a0c1a1`;
- BigOne `~/Projects/personal/car_tuning`, read only. That folder holds no REA install, runs or validation files. The pi session there researched REA's README at 2026-11-30 11:38–11:40 PM EST and raised the same open question: could REA raw-load a headerless SH-2A image with a caller-set language, base and vectors? The sections below answer it.

## Scope (pruned 2026-12-01, revised 2026-12-01, decisions recorded 2026-12-01)

Owner direction:
- **Priority:** the four tuning areas, for building a self-authored tune (stock values + datalogs → baseline → custom map).
- **Also in scope:** work that is a genuine improvement to REA itself, even when it isn't tuning-specific.
- **Dropped:** only reverse-engineering that serves neither mapping nor tuning.

**Owner decisions (2026-12-01), made for the goal of replacing the paid Cobb Accessport custom tune with a self-authored tune built with AI and open-source tools, covering all core tuning maps, and opening the work to the tuning community:**
1. **S1 widened: YES.** The calibration region is now `0x10000`–`0x66000` (previously `0x30000`–`0x66000`). Rationale: all four Base Timing maps (`0x1000C`–`0x1042C`), the open-loop fueling maps and most knock tables (647 tuning-relevant tables) sit below `0x30000`, and a complete self-authored tune needs them. The old "widen to `0x10000`?" question is closed.
2. **T6 and T7 kept: YES.** Function-discovery seeding (T6) and loading the RAM/register map into REA (T7) stay in scope as REA improvements, not dropped. Rationale: both strengthen the open-source REA analysis path toward the same goal.

### In scope: tuning areas (S1–S4; S1 widened 2026-12-01)

| # | Area | Status | Evidence / next step |
|---|---|---|---|
| S1 | **Calibration region `0x10000`–`0x66000`** (widened from `0x30000` on 2026-12-01) | **Mapped.** All 1,539 defined tables are mapped (`43fe4e4`). The 21 tables inherited from `FA20DIT_BASE` are verified at their addresses, and `tools/verify_findings.py` reports 0 failures (`dd462f8`). | **Resolved (2026-12-01): widened.** The def tables span `0x1000C`–`0x6485C`, so all 1,539 now fall inside S1: the 892 in `0x30000`–`0x66000`, plus the 647 below `0x30000` that the old bound excluded. Those 647 include all 4 Base Timing maps (`0x1000C`/`0x1016C`/`0x102CC`/`0x1042C`), the open-loop fueling maps (e.g. `0x13DB5`, `0x193B0`) and most knock-detection and knock-correction tables (`0x21E82`–`0x2FB2A`). |
| S2 | **EGR-active flag path + EGR Enable switch.** Chain: `0x037C0A` bit 5 → read at `0x108D8A` → EGR model `FUN_0010A02C` (+ hysteresis `0x10A4D4`) → EGR-active flag `0xFFF8ADD1` bit 7 → base-timing selector `FUN_000D1924` | **Traced end to end; forcing UNPROVEN** (`46739e6`, `egr_timing_path.md`). The switch *influences* the flag but is not a hard gate. The EGR-permitted flag `0xFFF8ADD2` bit 6 **is** gated directly (`0x10922C`). | REA/Ghidra and Capstone agree on `FUN_000D1924` and its descriptors `0x65B78`/`0x65BA0`/`0x65BB4` (see validated item 5 below). **Next:** prove or refute a path that sets `0xFFF8ADD1` bit 7 with the switch clear, or confirm it from a datalog with EGR Enable cleared. **Tuning rule until then:** set the EGR-off base-timing maps explicitly. |
| S3 | **Fail-safe / CEL bits + shared flag `0xFFF893A0`** | **Traced** (`4649e7b`, `can_diag.md`). Bit 0 setter at `0x8F61C`, bit 1 setter at `0x8FA2E`, about 14 readers including `0x121304`. Fail-Safe bits sit at Enabled + `0x16880`. P0400 `0x4CA82`/`0x10` is armed; P0403 `0x4CAC8`/`0x04` is already off (`dd462f8`). | **Open:** the physical meaning of each limp-home consumer of `0xFFF893A0`, i.e. what actually gets limited. |
| S4 | **MAF scaling + knock + boost.** Open items from the datalogs: part-throttle LTFT now +5–7.5% after the MAF clean; knock under partial boost at 2,200–2,900 rpm; knock near redline at full boost; per-gear boost / WGDC for the 3-port EBCS | **Tables located, not yet analysed against logs.** | MAF Sensor Scaling `0x30F64` (2D); Closed Loop Learning Step `0x56538`; Target Boost `0x31868` (3D, target torque × rpm); Boost Limit `0x31B10`; Wastegate Duty Initial/Max `0x31456`/`0x31632`; boost PI `0x313F0`/`0x313DE`; knock thresholds (Full Window `0x2F546`–`0x2F846`, Short Window `0x21E82`–`0x22182`); Knock Correction Advance Max A/B (`0x227F0`, `0x22940`, `0x2F9DA`, `0x2FB2A`); FBKC retard steps `0x22764`–`0x22767`; DAM blend maps `0x39FD4`/`0x3A134`; Timing Retard High Load per gear (1st–5th) `0x382C8`–`0x382EC`. **No per-gear boost or WGDC table exists in the defs.** Per-gear boost would need new RE or a Target Torque approach. **Next:** fit MAF Sensor Scaling to the post-clean logs; overlay the knock events on the knock threshold and timing maps. |

### In scope: REA toolchain improvements (restored 2026-12-01)

These items live in the `mago0/rea` fork (`sh2a-headerless`, currently `e46d509`). There is still no upstream PR.

| # | Improvement | Current status | Evidence / next step |
|---|---|---|---|
| T1 | **Repeatable automated test lane** (`verify:ghidra:superh`, modelled on upstream `scripts/verify-real-ghidra-m68k.mjs`) | **Not started.** Unit and boundary tests exist (`src/domain/rawBinarySuperH.test.ts` plus ~763 related tests pass), but the real-Ghidra evidence comes from a manual run (`sample-output/`). | **Next:** add a script that builds a small synthetic SH-2A image (vector table + known code), runs `analyze`, `function` and `inspect-native-load-image` through real Ghidra, and asserts the entry, language and `verified` status. Wire it up as `npm run verify:ghidra:superh`. |
| T2 | **FPU instruction decoding.** How fully Ghidra's `sh-2a.slaspec` decodes the SH72543R's SH-2A-FPU instructions (`fmov`, `fmul`, `fadd`, `flds`/`fsts`, `float`/`ftrc`, `fcmp`, FPSCR access) | **Not started.** | **Next:** scan the ROM for FPU opcodes with Capstone, then compare against Ghidra's listing for undecoded or `halt_baddata` sites. Limit the audit to this ROM (SH-2A-FPU only). |
| T3 | **Renesas calling-convention verification** of Ghidra-guessed signatures | **Not started.** Decompiled signatures are Ghidra `default`-cspec guesses (for example, 12 parameters on `FUN_000d1924`). | **Next:** check `superh2a.cspec` against the Renesas SH C ABI. Arguments go in R4–R7 then the stack, with FR4–FR11 for floats; the return is in R0 or FR0; R8–R14 are callee-saved. Validate it on documented functions (`0xD1924`, `0x10A02C`, `0x8A0`). |
| T4 | **REA's vector-table tool made non-ARM-only** (`inspect_firmware_vector_table` should decode SH-2A tables) | **Partial.** Admission already reads SH-2A vectors 0/1 (`admitSuperHVectorTable`, `e46d509`). The full table is decoded only by Capstone (`vector_table.md`); in this ROM, vectors 0–15 hold `0xE8` apart from the SP. | **Next:** add a SuperH big-endian layout (power-on PC/SP, manual-reset PC/SP, the general and slot illegal-instruction slots, address error, interrupt vectors) to the vector-table parser, with tests. |
| T5 | **Fork docs list the correct architecture set** (`docs/providers/raw-binary.md`) | **Not started.** The doc still lists the 7.0.0 set. The SuperH lane is documented only in `rea-headerless/README.md`. | **Next:** add `superh` to the architecture and language tables, document `--base-address` plus the SuperH vector-table entry, and add the SuperH limitations. |
| T6 | **Function-discovery coverage** (`REA_GHIDRA_SEED_FILE`) | **Measured.** Ghidra found 7,224 function starts and Capstone found 10,528. 7,080 are shared, 144 are Ghidra-only and 3,448 are Capstone-only (62 of those have ≥2 references). All key functions (`0x8A0`, `0xCA0`, `0xD1924`, `0x10922C`, `0x10A02C`, `0x10A4D4`) are found by both. | **Kept in scope (owner decision 2026-12-01).** Lower priority than the tuning areas. **Next:** re-run seeded with `data/functions.csv` and diff. |
| T7 | **RAM and peripheral blocks for SuperH raw loads** | **Documented outside REA only.** `memory_map.md`/`can_diag.md` (`4649e7b`) map RAM `0xFFF80000`–`0xFFF9FFFF`, the A-DMAC alias at `0xFFF88000` and the RCAN-TL1 band. REA output still shows those references unresolved. | **Kept in scope (owner decision 2026-12-01).** Lower priority than the tuning areas; it also helps S2/S3 readability. **Next:** an optional caller-supplied memory-block list for raw loads. |

### Dropped (out of scope: serves neither mapping nor tuning)

- Boot-sequence / reset / hardware-I/O emulation. All findings so far are static. (This is separate from the function-level Ghidra P-code emulation planned in `../OPEN_QUESTIONS_PLAN.md` D0/D1, which stays in scope behind its §1.1 delay-slot gate.)
- Exploring other SuperH variants (SH-1/SH-2/SH-4) beyond what this ROM needs. `superh` stays fixed to `SuperH:BE:32:SH-2A`.

## REA-fork evidence

The headerless SH-2A loader in `mago0/rea@sh2a-headerless` (`e46d509`) is done. It serves as a second disassembler for
cross-checking the S1–S4 code and as the base for T1–T7.

### Done: validated or fixed (supports S1–S4 and T1–T7)

| # | REA-flagged gap | Status | Evidence |
|---|---|---|---|
| 1 | Raw-binary `architecture` was limited to x86, x86_64, arm, arm64, 6502, m68k and 8051. There was no SuperH. | **Fixed + validated** | `e46d509`: `superh` → `SuperH:BE:32:SH-2A` (id checked in Ghidra 12.2 `superh.ldefs`). `src/domain/rawBinarySuperH.test.ts` plus ~763 related tests pass. [`analyze_overview.json`](sample-output/analyze_overview.json) shows 7,224 procedures. |
| 2 | "Big-endian ARM is unsupported; m68k and 8051 are the big-endian families." | **Fixed for SuperH** | SH-2A is decoded big-endian. The vector words are read big-endian (`admitSuperHVectorTable`, `src/domain/rawBinary.ts`). |
| 3 | `base_address` and vector-table entry worked only for ARM M-profile, and "only the Reset vector is read". | **Fixed + cross-checked** | With `superh` + `--base-address`, vector 0 becomes the reset PC and vector 1 the SP, with even/in-image/not-in-table checks. On LF79103P that gives PC `0xe8` and SP `0xfffa0000`, the same values the separate Capstone campaign got (`vector_table.md`, `4649e7b`). See [`vector_table_0x0-0x3f.txt`](sample-output/vector_table_0x0-0x3f.txt). |
| 4 | "Independent load-image verification covers source identity, mapped file bytes, the bound language, and the caller-supplied entry." | **Validated** | `inspect-native-load-image` returns `status: verified` with all 23 checks matched. The mapping SHA-256 equals the file's `815a18b5…`, and the entry is `0xe8` with role `reset` and basis `vector-table`. See [`native_load_image.json`](sample-output/native_load_image.json). |
| 5 | Provider accuracy (pseudocode and assembly are "Ghidra-specific representations"). | **Spot-validated** | REA/Ghidra `FUN_000d1924` (570 bytes, 258 instructions) selects the same descriptors `0x65B78`, `0x65BA0` and `0x65BB4` that the Capstone trace found (`FINDINGS.md` / `egr_timing_path.md`). The reset handler `0xe8` agrees with `disassembly/reset_startup.asm`. The Hitachi banner is at `0x1ce98c` in both. |


## WRX-side uncertainties (jrcrispy2 repo / RomRaider defs)

- **21 BASE-inherited tables**, including the 4 Base Timing maps: all confirmed (`dd462f8`, `FINDINGS.md`, `tools/verify_findings.py` with 0 failures).
- **EGR Enable switch "(likely)" makes the EGR-off maps live**: *UNPROVEN*. It is a traced input to the EGR-active flag `0xFFF8ADD1` bit 7 via `FUN_0010A02C` and `0x108D8A`, but it is not a hard gate (`46739e6`, `egr_timing_path.md`).
- **DTC fail-safe bits**: the shared flag `0xFFF893A0` is traced. Its setters are at `0x8F61C` and `0x8FA2E`, and one reader is at `0x121304` (`4649e7b`, `can_diag.md`).
- **Still open (in scope, S3)**: the physical meaning of each limp-home consumer of `0xFFF893A0`.
- **Dropped (non-tuning)**: the RCAN per-channel register offsets and peripheral names beyond the CAN, A-DMAC and port blocks.
