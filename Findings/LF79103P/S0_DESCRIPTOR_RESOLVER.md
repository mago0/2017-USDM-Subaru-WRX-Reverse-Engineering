# S0 descriptor resolver: design (WS2)

Status: design, 2026-12-02. Owner: workstream WS2, branch `ws/descriptor-resolver`.
Scope: plan item **S0** (`OPEN_QUESTIONS_PLAN.md` §2) and `CAMPAIGN.md` §7.1 WS2.
The stock image (`2017_WRX_FA20DIT_6MTread_image.bin`, SHA-256 `815a18b5…9d9dab`) is read-only input. The tool
never writes to it, never produces a ROM image and never talks to a vehicle or a flasher.

## 1. Goal

For any table in `LF79103P_table_map.csv`, resolve the chain

    data address -> descriptor (kind, dims, axis pointers) -> loading sites -> lookup routine -> axis-input / output RAM

and give one verdict per table: **VERIFIED**, **MISMATCH** or **UNRESOLVED**. The WS1 write pipeline reads this verdict
before it accepts any edit. The resolver must:

1. Confirm that the address is the start of an object that a descriptor points to, not an arbitrary offset.
2. Check the axis lengths, strides and types against the definition and the bytes (table-vs-ROM structure), and check
   for table overlaps and the total size.
3. Mark indirect (pointer-relative, indexed or computed) references UNRESOLVED. It never guesses. The harness thread
   resolves indirect references and publishes them in a CSV (§7).
4. Pass a regression test that reproduces the `verify_findings.py` descriptor checks and the four Base Timing
   descriptor pointers (§9).

## 2. What the bytes show (recon, 2026-12-02)

Read-only checks against the stock image. Rows marked *(survey)* come from a quick pattern scan and are not yet verified
by two decoders.

**Descriptor layout** (big-endian, 4-byte aligned):

| Kind | Size | Layout |
|---|---|---|
| 2D | 12 bytes | `+0` n (byte 0; bytes 1-3 = 0) · `+4` axis pointer · `+8` data pointer |
| 3D | 20 bytes | `+0` ny (byte 0) · `+4` Y-axis pointer · `+8` nx (byte 0) · `+12` X-axis pointer · `+16` data pointer |

Example: `0x65B78` = `16000000 00010592 10000000 000105BE 000102CC`. That is ny = 22 (RPM axis `0x10592`),
nx = 16 (load axis `0x105BE`), data `0x102CC`.

**The descriptor does not encode the cell type.** In `0x60000`-`0x70000`, 3,156 of the candidate headers have low 3 bytes
= 0 *(survey)*. The cell type, the axis type and the stride are fixed by the **lookup routine** that the loading site
calls. Example: `0x1B4088` (Base Timing):

- `@(4,r4)` is the Y axis and `@(12,r4)` is the X axis; both are read with `movu.w`, so the axes are uint16.
- `@(8,r4)` (nx) is the row stride: `mulu.w` of the Y index by nx, added to the data pointer.
- The cells are read with `mov.b`, so they are signed 8-bit. This agrees with the definition (int8).
- Inputs: r5 (Y value, clamped to the axis ends) and r6 (X value). The result is in r0.

**Lookup library.** About 45 distinct lookup routines are called with a descriptor in r4. Most are in
`0x1AF600`-`0x1B5300`, plus a few elsewhere (`0x7340`, `0x7408`, `0x7574`, `0x946A8`). The 10 most used are
`0x1AF974`, `0x1B503C`, `0x1AF6D8`, `0x1AF89C`, `0x1AF664`, `0x1B04BC`, `0x1B1190`, `0x1B4460`, `0x1B0778` and
`0x1B00FC` *(survey)*.

**Descriptor region.** Roughly `0x64F30`-`0x6D3FF` *(survey; the exact bounds are an M1 output)*.

**Loading-site shapes seen:**

- `movi20 #desc,r4` with the call target in a register loaded just before: `mov.l @(disp,PC),r2; jsr/n @r2`
  (`0xD19AE`).
- The call target built with `movi20s #imm,r2; add #k,r2; jsr @r2` (`0xD1272`, `0x16B3B0`).
- The call target held in a callee-saved register that was loaded earlier in the function (`jsr @r13` at
  `0x1684A2`). This needs dataflow inside the function.
- Arguments set in the delay slot (`jsr @r2; mov r14,r5`).
- `mov.l @(disp,PC),r4` (literal pool).

**Coverage of the naive survey.** A survey that matches only "r4 is loaded with a constant near a call" finds 1,463 call
sites. It finds a descriptor for only **39 of the 105** plan items that have a ROM address. The other 66 split as
follows:

- **The descriptor exists but is loaded another way.** Examples: `0x6AFFC` → `0x46026` (D-01), loaded by `movi20` at
  `0x16B3B0` (the call target is built with `movi20s`+`add`); `0x6ADBC` → `0x47238` (D-09), at `0x16849C`
  (`jsr @r13`). M2 closes these.
- **The descriptor exists but has no direct reference.** These descriptors sit in contiguous arrays. Examples:
  `0x66A04` → `0x161E2` (D-28; the next descriptor is `0x66A10` → `0x16202`); `0x6C1C4` → `0x4F878`; `0x6871C` →
  `0x2D2E8`. They are probably indexed (base + k × 12 or base + k × 20). They stay **UNRESOLVED** until the harness
  confirms the index.
- **No 4-byte literal anywhere equals the data address.** Example: `0x3DDCE` (D-36). The D-35…D-51 tables are spaced
  `0x20` apart. The data pointer is probably computed (base + k × 32). These are **UNRESOLVED** and go to the harness.

**Tooling trap.** Capstone 5.0.6, the version that devbox pins, **segfaults** on some undefined SH-2A encodings. For
example: a 32-bit bit-op first word `0x3nn9` followed by a second word whose top nibble is `7`, `8`, `9` or `E`. A full
linear sweep with Capstone over `0x1000`-`0x1F0000` (as `tools/track.py` does) crashes the interpreter, even with that
pattern filtered out. So:

- The resolver uses its **own minimal decoder**, only for the fixed encodings it needs (§5.2).
- Capstone runs only on **bounded windows** around candidate sites and routines (with the SHFPU mode bit, as in
  `cross_decode.py`). The window decode runs in a guarded subprocess, so a crash becomes an error result, not a dead
  run.
- Ghidra SLEIGH (via `emu/ghidra_scripts/LF79Listing.java` + `tools/cross_decode.py`) is the second decoder.

## 3. Descriptor types to support first

These are the routine signatures that the 107-item plan reaches through direct references *(survey, 39 items)*, in
order of use:

| Routine | Kind | Definition storage type of the tables reached | Plan items reached |
|---|---|---|---|
| `0x1B1190` | 3D | uint16 | 10 |
| `0x1B5264` | 3D | uint16 | 8 |
| `0x1AF89C` | 2D | uint16 | 6 |
| `0x1AF974` | 2D | uint16 | 3 |
| `0x1B13B4` | 3D | uint16 | 3 |
| `0x1AF664` | 2D | uint8 | 2 |
| `0x1B3238` | 3D | uint8 | 2 |
| `0x1AF6D8` | 2D | uint8 | 2 |
| `0x1B16E4` | 3D | uint16 | 2 |
| `0x1B4088` | 3D | int8 (Base Timing) | 1 |
| `0x1B0520` | 2D | uint16 | 1 |

Also supported from the start: the routines behind the `verify_findings.py` anchors (Spark Comp Event 3D uint16;
Full-Load IAT Factor, Torque Delay, Throttle Air Spark Comp Limit 2D uint16). M2 adds the routines reached by the
remaining 27 plan items once their sites resolve. **1D scalars and bitwise switches** have no descriptor. They are
resolved by a direct reference plus the access width (§6.3).

Floating-point lookups (any routine that reads cells with `fmov`) are recognized and given their own signature in M2;
none is in the first set.

## 4. Data model

All addresses are ROM offsets (the image is mapped at base 0). The classes are Python dataclasses; CSV is the
interchange format.

- **TableDef** (one row of `LF79103P_table_map.csv`): name, type (1D, 2D, 3D, BitwiseSwitch), storagetype,
  storageaddress, sizex, sizey, axis_x_address, axis_y_address, scaling_expression, defined_in. In the CSV, 2D tables
  put their count in `sizey` and their axis in `axis_y_address`.
- **Descriptor**: addr, kind (2D, 3D), ny, nx (2D: n), y_axis, x_axis (2D: axis), data, header_pad_ok (low 3 bytes of
  each count word = 0), extent (addr, addr + 12 or 20).
- **Reference** (a code site that makes the descriptor address, or a scalar address, available):
  - site, target, reg;
  - how: `movi20`, `movi20s+add`, `literal` (mov.l @(disp,PC)), `relay` (mov Rm,Rn), `array`, `harness`;
  - in_delay_slot;
  - call_site, routine (resolved call target, or none);
  - provenance: `direct` or `harness:<row>`.
- **RoutineSig** (one per lookup routine): addr, kind, the storage type of **each** axis (`x_axis`, and `y_axis` for
  3D; they can differ, e.g. `0x1B4460` has a uint16 Y axis and a uint8 X axis), cell type and signedness, the stride
  rule (row-major, rows indexed by Y, stride = nx × cell width), descriptor field offsets read, input registers (Y, X)
  and result register, reviewed (true only after a human reads the disassembly), decoders (`own`, `own+capstone`,
  `own+capstone+ghidra`), evidence (address ranges).
- **Endpoint** (M3): per call site, the RAM addresses that feed the axis inputs (r5/r6, or the FP registers) and the
  RAM address where the result is stored. Endpoints are direct only; anything else is "unresolved".
- **Verdict** (one per TableDef): verdict; reason codes (§6); descriptor(s); references; routine(s); the cell type
  from the ROM vs the definition; data extent; axis extents; decoders; rom_sha256; resolver version.

**Outputs** (committed, regenerated by the tool, deterministic):

- `data/s0_descriptors.csv`
- `data/s0_references.csv`
- `data/s0_routines.csv` (signatures; the `reviewed` flag is set by hand in `tools/s0_routines.py`, not by the
  scanner)
- `data/s0_verdicts.csv`

Python API for WS1: `s0_resolver.resolve(storageaddress) -> Verdict`, and `s0_resolver.load_verdicts(csv)`.

## 5. Algorithm

### 5.1 Descriptor scan (structural)

Scan each 4-byte-aligned word in the descriptor region. A **3D candidate** at `a` is accepted when all of these hold:

- the count bytes are 2-64, with low 3 bytes = 0, at `a` and `a+8`;
- the axis pointers are even and in the calibration range;
- the data pointer is in the calibration range;
- the axis extents (n × 2 bytes for uint16 axes) do not run past the end of the image.

A **2D candidate** is the same test on 3 words. A word that passes both tests is kept as two candidates, and the
reference and routine evidence picks one later. Candidates are hints only: **no descriptor is used for a verdict until
a resolved reference shows which lookup routine reads it**, because the routine fixes the kind. The region bounds are an
output of the scan, checked against the survey.

### 5.2 Reference scan (own decoder, every 2-byte-aligned offset in the code range)

The decoder needs only these encodings (from the SH-2A manual):

- `MOVI20` (`0000nnnniiii0000` + 16) and `MOVI20S` (`0000nnnniiii0001` + 16), sign-extended (MOVI20S shifts left by 8);
- `ADD #imm,Rn` (`0111nnnniiiiiiii`);
- `MOV.L @(disp,PC),Rn` (`1101nnnndddddddd`) and `MOV.W @(disp,PC),Rn` (`1001…`);
- `MOV Rm,Rn` (`0110nnnnmmmm0011`);
- `JSR @Rn` (`0100nnnn00001011`), `JSR/N @Rn` (`0100nnnn01001011`), `BSR` (`1011dddd…`) and `BSRF`;
- the branch, `RTS` and `RTS/N` encodings, to find block boundaries.

For each site that loads a descriptor candidate (or a table address, for 1D):

- **M1:** a straight-line window forward to the first call. Resolve the call register from loads inside the window.
  An instruction in a delay slot runs before the target.
- **M2:** dataflow inside the function. Start at the function entry (`data/functions.csv` plus `BSR`/`JSR` targets).
  Track constant registers forward. Invalidate every register at each branch target inside the function, unless all
  predecessors agree. This resolves hoisted call targets such as `jsr @r13`. If a value is not a single constant at the
  call, the reference is **UNRESOLVED-computed**.
- **Delay-slot gate:** a PC-relative load in a delay slot is a hard stop (`OPEN_QUESTIONS_PLAN.md` §1.1; the ROM has
  none, see `data/delay_slot_resolution.csv`). If one appears, the run aborts.

**Array/base references (M2):** a reference whose target is a descriptor candidate followed by more candidates of the
same kind, and whose register later gets a non-constant add before the call, is recorded as `how=array`. Such a
reference never resolves a descriptor other than the base by itself.

### 5.3 Routine signatures

For each call target, the scanner reads the routine's prologue and extracts:

- which descriptor fields it loads (`@(0)`, `@(4)`, `@(8)`, `@(12)`, `@(16)` off the r4 copy);
- the axis load opcode (`movu.w` / `mov.w` / `movu.b` / `fmov`);
- the cell load opcode and the stride multiply.

This gives a *proposed* signature. A human reviews each one against the disassembly and sets `reviewed=True` in
`tools/s0_routines.py`, with a short evidence note. Wrapper routines that only forward r4 to another routine inherit the
callee's signature, with the forwarding instruction as evidence. **Unreviewed routines give UNRESOLVED**, never VERIFIED.

### 5.4 Join and checks

For each TableDef:

1. Find every resolved descriptor whose data pointer equals `storageaddress`.
2. For 1D tables and bitwise switches, find the direct references to the address.
3. Run the checks in §6 and give the verdict.

The overlap check runs once over all resolved extents (data and axes) after the join.

### 5.5 RomRaider baseline (sanity only)

These checks run first. Each one only adds to the reasons; none of them can make a table VERIFIED by itself:

- the ID string `LF79103P` is at `0x37C51` and is unique;
- the address is in the image;
- the scaling expression round-trips the value 5 within 0.001 (a restricted, non-`eval` expression parser);
- the stock value fits the storage type.

## 6. Verdict rules

The current reason and note codes are in section 12 (M2); this section gives the rules.

The verdict precedence is **MISMATCH > UNRESOLVED > VERIFIED**: any mismatch reason wins. Every reason code is
written to the CSV.

### 6.1 VERIFIED (2D and 3D)

All of these must hold:

- **Start of object.** Exactly the descriptor(s) whose data pointer equals `storageaddress`. If more than one, they
  agree in kind, dims and axes.
- **Direct reference.** At least one reference with provenance `direct` (or `harness` from M3) whose call resolves to a
  `reviewed` RoutineSig of the same kind.
- **Definition matches.** The definition type matches the routine kind. `sizex`/`sizey` match nx/ny (2D: `sizey` =
  n). The axis addresses match. The definition storage type matches the routine's cell type (width and sign).
- **Extents.** data + nx × ny × cell width, and each axis + n × axis width, stay inside the calibration range.
- **Axes.** Each axis is non-decreasing. The routines scan the axis linearly and assume it is sorted.
- **No partial overlap** with any other resolved data extent, axis extent or descriptor (§6.4).
- **Baseline.** The §5.5 checks pass.

### 6.2 MISMATCH (reason codes)

- `OFFSET_INTO_OBJECT`: the address lies strictly inside a resolved data or axis extent, and no descriptor starts
  there.
- `KIND`: the definition type differs from the routine kind.
- `DIMS`: the dims differ from the descriptor.
- `AXIS_ADDR`: an axis address differs from the descriptor.
- `CELL_TYPE`: the cell width or sign differs from the routine.
- `DESC_CONFLICT`: two resolved descriptors with the same data pointer disagree.
- `EXTENT`: an extent runs outside the calibration range or the image.
- `AXIS_ORDER`: an axis is not non-decreasing.
- `OVERLAP`: a partial overlap with another resolved object (§6.4).
- `BASELINE`: a §5.5 failure.
- `ACCESS_WIDTH`: a 1D access width differs from the storage type.

### 6.3 1D tables and bitwise switches

**VERIFIED** when all of these hold:

- at least one direct reference loads exactly `storageaddress`;
- the access that uses that register (the next `mov.b`/`mov.w`/`mov.l`/bit-op through it, inside the same block) has
  the storage width;
- for bitwise switches, the bit-op's bit number is in the mask.

M1 records the reference only, so 1D gives `UNRESOLVED (WIDTH_PENDING)` until M2 adds the width check.

### 6.4 Overlap rule

Two objects that share an identical extent and agree in kind, dims and type are **aliases**, and that is allowed.
`0x107E8` has three descriptors (`0x65CC0`, `0x65CCC`, `0x6BA50`); that is the anchor case. A partial overlap, or the
same extent with a different shape, is a MISMATCH for both tables.

### 6.5 UNRESOLVED (reason codes)

- `NO_DESCRIPTOR`: no descriptor points at the address, and the address is not inside any resolved object.
- `DESC_UNREFERENCED`: a descriptor exists, but no resolved reference to it.
- `ARRAY_MEMBER`: the descriptor is inside a referenced array, and the index is not proven.
- `COMPUTED`: the call target or the descriptor register is not a single constant.
- `ROUTINE_UNREVIEWED`: the routine signature is not reviewed.
- `WIDTH_PENDING`: the 1D access width is not checked yet.
- `HARNESS_PENDING`: the descriptor is listed for the harness, with no row yet.

**WS1 gate (proposed):** edit only VERIFIED tables, at the same `rom_sha256`. For tables in the Tier 1/2 clusters of
`FLASH_DANGER_RANKING.md`, also require `decoders=own+capstone+ghidra` for every reference and routine used. This adds to
the existing cluster-CONFIRMED gate; it does not replace it.

## 7. Indirect references: input contract for the harness thread

**File:** `Findings/LF79103P/data/indirect_descriptor_refs.csv`. The harness thread (`ws/harness`) writes it. S0 only
reads it, and S0 tracks it as a dependency. It does not exist yet.

| Column | Meaning |
|---|---|
| `site` | Hex address of the call instruction (the `jsr`/`bsr`) that does the lookup |
| `descriptor` | Hex address of the descriptor that is in r4 at the call, as observed. One row per (site, descriptor); an indexed site has one row per index value |
| `routine` | Hex address of the call target, as observed |
| `index` | Index value, or the selecting condition, when the descriptor is chosen from an array; empty when it is constant |
| `data` | The descriptor's data pointer, as observed (a cross-check; S0 re-reads it from the bytes) |
| `method` | `emulator` (LF79Emu spec run) or `pcode-static` (Ghidra constant propagation) |
| `evidence` | Repo-relative path to the spec or log, e.g. `emu/specs/<name>.spec` |
| `commit` | The commit that produced the row |

**S0 rules for rows:**

- A row becomes a reference with provenance `harness`.
- The row is used only if `descriptor` passes the §5.1 structural test, the bytes at `descriptor` give the same data
  pointer as `data`, and `routine` has a reviewed signature. Otherwise the table is MISMATCH (`HARNESS_DISAGREES`).
- S0 never invents rows.

S0 also **publishes the request list** for the harness: `data/s0_harness_requests.csv`, with the columns
`descriptor, reason (ARRAY_MEMBER|COMPUTED|DESC_UNREFERENCED|NO_DESCRIPTOR), array_base_site, plan_items`.

## 8. Two-decoder rule

The own decoder is the first tool and recognizes only fixed encodings. To be counted (§6.5 WS1 gate), each loading site
and each reviewed routine must also decode the same way in:

1. **Capstone** (SH2A | SHFPU | big-endian), on a bounded window, in a guarded subprocess;
2. **Ghidra SLEIGH**, through `LF79Listing.java` output, compared with `tools/cross_decode.py`.

The resolver calls these as they are; it does not edit any `emu/` file. Ghidra runs are batched per address-range list.

## 9. Test plan

- **Script:** `tools/test_s0_resolver.py`, plain Python. It runs in devbox and exits non-zero on any failure.
- **Main suite:** `tools/verify_findings.py` stays as it is and stays at 0 failures. Other workstreams add assertions
  to it (84 PASS checks at the time of M1: the 54 original checks plus validation assertions). S0 milestones may add assertions there for
  reviewed routine signatures (M5).

| # | Test | Milestone |
|---|---|---|
| T0 | ROM SHA-256 = `815a18b5…9d9dab` before and after the run; the image file is opened read-only | M1 |
| T1 | **Base Timing anchor:** the resolver gives descriptors `0x65B78`, `0x65B8C`, `0x65BA0`, `0x65BB4` → data `0x102CC`, `0x1042C`, `0x1000C`, `0x1016C`; 3D, nx = 16, ny = 22, X `0x105BE`, Y `0x10592`; references `movi20` r4 at `0xD19BA`, `0xD19AE`, `0xD19D6`, `0xD19CA`; routine `0x1B4088` (3D, uint16 axes, int8 cells); all four VERIFIED | M1 |
| T2 | **Reproduce the `verify_findings.py` descriptor checks:** the resolver independently derives every `desc3d`/`desc2d` entry (descriptor, dims, axes, data, MOVI20 site) and every `scalars` site. The table set is parsed from `verify_findings.py` itself, so the two cannot drift. `verify_findings.py` runs as a subprocess and must print `0 failure(s)` | M1 (descriptors), M2 (scalar widths) |
| T3 | **Alias:** `0x107E8` has three descriptors and is VERIFIED, not OVERLAP | M1 |
| T4 | **Negative cases**, on an in-memory `bytearray` copy, never on disk: (a) a definition at `0x102CC + 1` → `OFFSET_INTO_OBJECT`; (b) a definition with sizex = 15 → `DIMS`; (c) storagetype uint8 for Base Timing → `CELL_TYPE`; (d) ny byte patched to 23 in the copy → `DIMS`; (e) a made-up definition partly over `0x102CC` → `OVERLAP`; (f) an address with no references → `NO_DESCRIPTOR`; (g) an X axis made non-monotonic in the copy → `AXIS_ORDER` | M1 |
| T5 | **Determinism:** two runs give byte-identical output CSVs | M1 |
| T6 | **Known indirect cases stay UNRESOLVED:** D-28 `0x161E2` (`ARRAY_MEMBER` or `DESC_UNREFERENCED`), D-36 `0x3DDCE` (`NO_DESCRIPTOR`) | M2 |
| T7 | **M2 dataflow cases resolve:** D-01 `0x46026` via `0x16B3B0` (movi20s+add call target); D-09 `0x47238` via `0x16849C` (hoisted `jsr @r13`) | M2 |
| T8 | **Coverage report** (not pass/fail): counts of VERIFIED, MISMATCH and UNRESOLVED by reason over all 1,539 rows and over the plan items. Any MISMATCH on a stock definition is listed for a human to triage (it may be a definition error, which is a finding) | M2 |
| T9 | **Harness CSV ingest:** a fixture CSV with one good row and one disagreeing row → `harness` reference and `HARNESS_DISAGREES` | M4 |
| T10 | **Two-decoder:** every reference and routine used by T1/T2 decodes the same in Capstone and Ghidra | M5 |

## 10. Milestones and estimates

Estimates are for one engineer, AI-assisted. The total is **~3 person-weeks**; the honest range is **2.5-5**. The
uncertainty is mostly the number of distinct routine signatures and the share of indirect loaders.

| Milestone | Content | Exit criteria | Estimate |
|---|---|---|---|
| M0 | This design doc | Committed on `ws/descriptor-resolver` | 0.5 day |
| M1 | Own decoder (§5.2, straight-line window); descriptor scan (§5.1); `movi20`/`literal` references; signatures reviewed for the anchor routines (`0x1B4088` and the routines behind the `verify_findings` anchors); verdict engine for 2D/3D; output CSVs | T0-T5 pass; Base Timing VERIFIED | ~1 week |
| M2 | All direct references: dataflow inside the function, `movi20s+add`, relays, wrapper routines; signatures proposed for all ~45 routines and reviewed for those reached by plan items; 1D/bitwise access widths; array detection; full join over 1,539 rows; overlap and extent checks; `s0_harness_requests.csv` | T6-T8; every plan item has a verdict with a reason | ~1 week |
| M3 | Axis-input and output RAM endpoints for direct sites (the last hop of the S0 chain) | Endpoints for Base Timing match `egr_timing_path.md`; endpoints for every VERIFIED plan-item table | ~0.5 week |
| M4 | Ingest the harness CSV (§7) | T9; UNRESOLVED counts drop by the rows delivered | ~0.25 week + **dependency on `ws/harness`** |
| M5 | Two-decoder pass (§8); WS1 API and gate; CAMPAIGN.md WS2 rows; `verify_findings.py` assertions for the reviewed routine signatures | T10; WS1 can call `resolve()` | ~0.5 week |

**Dependencies:**

- `ws/harness`: the indirect CSV (M4), and Ghidra listings for M5. These are consumed as they are.
- `ws/write-pipeline`: the consumer of the verdicts (M5).

## 11. Files (planned)

| Path | Purpose |
|---|---|
| `tools/s0_resolver.py` | Library + CLI (`scan`, `resolve <addr>`, `report`) |
| `tools/s0_decode.py` | Own fixed-encoding decoder and the guarded Capstone window helper |
| `tools/s0_routines.py` | Reviewed routine signatures with evidence notes |
| `tools/test_s0_resolver.py` | Regression tests (§9) |
| `data/s0_*.csv` | Generated outputs (§4) |

All paths are under `Findings/LF79103P/`. Scratch output goes to the untracked `build/` directory. The tool reads
`ROM` from the environment, or the repo-root default, like the other tools.

## 12. Status

### M1 - done (2026-12-02)

Files: `tools/s0_decode.py`, `tools/s0_resolver.py`, `tools/s0_routines.py`, `tools/test_s0_resolver.py`; outputs
`data/s0_verdicts.csv`, `data/s0_descriptors.csv`, `data/s0_references.csv`. Run time about 5 s for a full report,
about 30 s for the tests.

**Result:** `test_s0_resolver.py` gives 0 failures: T0-T5, 63 checks. Over the 1,539 tables: **174 VERIFIED**
(101 2D, 73 3D), **0 MISMATCH**, 1,365 UNRESOLVED. The UNRESOLVED reasons:

| Reason | 2D | 3D | 1D / switch |
|---|---|---|---|
| `ROUTINE_UNREVIEWED` | 371 | 381 | - |
| `NO_DESCRIPTOR` | 74 | 241 | - |
| `DESC_UNREFERENCED` | 42 | 48 | - |
| `WIDTH_PENDING` | - | - | 103 + 18 |
| `NO_REFERENCE` | - | - | 87 |

**Reviewed routine signatures** (8). The review is a Capstone SH2A+FPU window read by hand; the evidence is in
`s0_routines.py`:

| Routine | Kind | Y axis | X axis | Cell |
|---|---|---|---|---|
| `0x1B4088` | 3D | uint16 | uint16 | int8 |
| `0x1B3758` | 3D | uint16 | uint16 | uint16 |
| `0x1B4460` | 3D | uint16 | uint8 | int16 |
| `0x1AF89C` | 2D | - | uint8 | uint16 |
| `0x1B04BC` | 2D | - | uint16 | uint16 |
| `0x1AFAF4` | 2D | - | int8 | uint16 |
| `0x1AFB78` | 2D | - | int8 | uint16 |
| `0x1AFBFC` | 2D | - | int16 | uint16 |

`0x1AFB78` is a byte-identical copy of `0x1AFAF4`.

**Changes from the plan in sections 5 and 10:**

- **Register dataflow came forward from M2.** Several `verify_findings.py` anchors load the call target before a
  conditional branch (`mov.l …,r2; bt/s …` at `0xD16A0`). So M1 already merges constant registers over the predecessor
  edges of a block, to depth 6, and keeps r8-r15 across earlier calls (the callee-saved SH C ABI; such references are
  flagged `abi_assumed` in `s0_references.csv`). This also resolves the T7 cases: D-01 `0x46026` through `0x16B3B0`,
  and D-09 `0x47238` through `0x16849C` (`jsr @r13`).
- **The sweep runs twice.** Pass 2 forces instruction boundaries at the branch and call targets found in pass 1, as
  well as at the function entries. Without that, padding words (`0x0000` decodes as MOVI20) can swallow the first
  word of a routine.
- **Decoder status:** references come from the own decoder only, so `decoders=own+capstone-review`. The Ghidra
  cross-decode is still M5.

**Next (M2):** review the remaining routines, by plan-item reach first. The ones that cover the most unresolved tables
are `0x1AF974` (114), `0x1AF6D8` (72), `0x1B503C` (52), `0x1AF664` (48), `0x1B3238` (44), `0x1B00FC` (41),
`0x1B3018` (39) and `0x1B13B4` (30). Also in M2: 1D/switch access widths, array detection,
`s0_harness_requests.csv`, and T6-T8.

### M2 - done (2026-12-02)

**Result** (stock definitions; `data/s0_verdicts.csv`):

| | VERIFIED | MISMATCH | UNRESOLVED |
|---|---|---|---|
| All 1,539 tables | 1,117 | 0 | 422 |
| Plan items with a ROM address (105) | 92 | 0 | 13 |

`test_s0_resolver.py` (T0-T8) gives 0 failures; `verify_findings.py` gives 0 failures.

**Lookup classes now supported:**

- **Layout A** descriptors (2D 12 bytes / 3D 20 bytes, section 2).
- **Layout B** descriptors, 12 bytes: `+0` data, `+4` axis, `+8` n (byte 0). They are in `0x6D0xx` and
  `0x1F8xxx`. They hold the sensor scalings (IAT, coolant, oil, A/F, fuel level, battery temperature, P0087 limit).
- **Implicit-axis curves:** r4 is the data pointer itself, and the routine fixes 16 cells and an evenly spaced axis.
  These are `0x75CC` (uint16 cells, input 0..0xF000), `0x7398` (uint8 cells, input 0..240) and `0x74BC` (uint16
  cells, input 0..240). The definitions for these tables have no axis address, which agrees.
- **1D tables and bit switches:** each constant load of a calibration address is followed forward. A read at exactly
  the address with the storage width (byte bit ops for switches) gives VERIFIED.

**Signatures.** `tools/s0_propose.py` (Capstone dataflow, devbox) proposes a signature for every routine called with a
descriptor candidate in r4 and writes `data/s0_routines.csv` (107 routines). `tools/s0_routines.py` holds 22
hand-reviewed signatures, which override the proposals. Only unambiguous proposals with the exact descriptor field set
are used (`review=auto`). T8 checks that no such proposal contradicts a hand review. One proposer error (`0x1B3DE0`,
taint across a delay slot) was caught by the definition cross-check, and mixed sign evidence now gives `?` (hand
review). `NOT_LOOKUP` excludes `0x78D42`, a word checksum that is called with descriptor-like pointers.

**Other changes:**

- Block dataflow depth 24, memoised. Loops stay conservative: the back-edge path runs out of depth and empties the
  state.
- Descriptor candidates accept axes in `0x6000`-`0x66000`: shared ROM axes at `0x6284` (uint8 0x00..0xF0) and
  `0x6304` (uint16 0..0xF000).
- `data/s0_descriptors.csv` now has `layout`, the axis types and `defined`. **1,008 of the 2,103 resolved descriptors
  point at data with no definition** (undocumented tables).
- `data/s0_harness_requests.csv` (section 7) lists every harness-relevant UNRESOLVED table, plus lookup calls whose r4
  is not a ROM descriptor. One descriptor is built in RAM (`0xFFF85A04`, call `0x12AD82`).

**Current reason codes:**

| Verdict | Code | Meaning |
|---|---|---|
| MISMATCH | `OFFSET_INTO_OBJECT` | Address strictly inside a resolved data/axis extent, or a 1D address inside a table |
| MISMATCH | `KIND`, `DIMS`, `AXIS_ADDR`, `CELL_TYPE` | Definition differs from the descriptor / routine. `AXIS_ADDR` is also given when the definition names an axis for an implicit-axis table |
| MISMATCH | `DESC_CONFLICT` | Descriptors, routines or implicit lookups for the same data disagree |
| MISMATCH | `ALIGN` | A 16/32-bit axis or data start is odd (SH-2A address error) |
| MISMATCH | `EXTENT`, `AXIS_ORDER`, `OVERLAP`, `BASELINE:*` | As section 6.2 |
| MISMATCH | `ACCESS_WIDTH` | 1D/switch is read only with other widths |
| UNRESOLVED | `TARGET_UNKNOWN` | r4 = the descriptor at a call whose target is not a constant (spilled or loop-carried) |
| UNRESOLVED | `ARRAY_MEMBER` | Descriptor reached only through a loaded array base (computed index) |
| UNRESOLVED | `DESC_UNREFERENCED` | Descriptor exists; no reference of any kind found |
| UNRESOLVED | `NO_DESCRIPTOR` | No descriptor or implicit lookup reaches the data |
| UNRESOLVED | `ROUTINE_UNREVIEWED` | The routine signature is ambiguous and not hand-reviewed |
| UNRESOLVED | `NO_ACCESS_FOUND` | 1D: loaded as a constant, but no read through it was found on the fall-through path |
| UNRESOLVED | `NO_REFERENCE` | 1D: no constant load or base+displacement read reaches it |

**Notes** (informational; do not change the verdict):

| Note | Meaning |
|---|---|
| `SIGN_BY_CALLER` | Step lookup returns the raw cell; only the width was checked |
| `DEF_AXIS_MISSING:<addr>` | The definition has no axis address; the ROM axis is given |
| `AXIS_IMPLICIT` | Implicit-axis curve |
| `ACCESS:<op><width>`, `BITS:<n>`, `MIXED_WIDTH` | 1D/switch reads seen (`ld` sign-extending, `ldu` zero-extending, `bit` byte bit op) |
| `DATA_LOADED_DIRECTLY:<sites>` | The data address is loaded by code without a descriptor (often an implicit-axis call with an unknown target) |
| `SIBLINGS:<addrs>` | Same-shape resolved tables a whole number of table sizes away (suggests base + k × size) |

The `decoders` column says which tools back each VERIFIED row:

- `own+capstone-hand`: a hand-reviewed routine;
- `own+capstone-auto`: an auto proposal;
- `own`: 1D/switch reads.

The Ghidra cross-decode is still M5.

**Plan items still UNRESOLVED (13).** The harness thread needs these; they are listed first in
`s0_harness_requests.csv`:

- `TARGET_UNKNOWN`: D-11 … D-16 (cam targets), D-31 … D-33 (after-start enrichment 3);
- `ARRAY_MEMBER`: U-02;
- `NO_DESCRIPTOR`: D-37;
- `NO_ACCESS_FOUND`: D-17 (`0x35286`);
- `NO_REFERENCE`: G-01 (`0x2431A`).

**Next:**

- **M3:** axis-input and output RAM endpoints for the direct sites.
- **M4:** ingest the harness CSV.
- **M5:** Ghidra cross-decode of the loading sites and of the hand-reviewed routines, and the WS1 `resolve()` gate.

### M4 - done (2026-12-02; M3 not started)

The harness thread published `data/indirect_descriptor_refs.csv` (22 rows, emulator-observed, commit `c4f0863`), in
the section 7 format. Every row passed the section 7 checks:

- the descriptor is well-formed for the routine's layout;
- the bytes give the row's data pointer;
- the routine has a usable signature.

That makes **12 more tables VERIFIED**, including D-11 … D-16. The others point at undefined data. Rows that fail the
checks give MISMATCH `HARNESS_DISAGREES` with the reason in the notes. Rows with harness provenance carry
`PROVENANCE:harness:<method>`, and their `decoders` value ends in `+emulator`. T9 tests one good fixture row and one
disagreeing fixture row.

**Result:**

| | VERIFIED | MISMATCH | UNRESOLVED |
|---|---|---|---|
| All 1,539 tables | 1,129 | 0 | 410 |
| Plan items with a ROM address (105) | 98 | 0 | 7 |

**Plan items still UNRESOLVED:**

- D-31, D-32, D-33 (`TARGET_UNKNOWN`);
- U-02 (`ARRAY_MEMBER`);
- D-37 (`NO_DESCRIPTOR`, probably an implicit-axis call with an unknown target);
- D-17 (`NO_ACCESS_FOUND`);
- G-01 (`NO_REFERENCE`).

The first five are in `s0_harness_requests.csv` for the harness thread.

### M3 - done (2026-12-02), with D-17, D-37 and G-01 resolved

**Decoder changes** (they apply to the whole resolver; no previously VERIFIED table was lost, and 9 more became
VERIFIED):

- **Recursive-descent decode.** `s0_decode.explore()` replaces the two-pass linear sweep. It decodes from the
  `functions.csv` entries, follows fall-through, branch and BSR targets, and stops after unconditional transfers. Three
  rounds each add the call targets resolved in the previous round. So literal pools are never decoded as code. The
  old pass-2 sweep forced boundaries at branch targets that came from data decoded as code; at `0xD2A26` that split a
  real `movi20`. Fall-through now also requires contiguity.
- **MOVMU.L/MOVML.L pops** are `0x4nF4`/`0x4nF5` (the old code listed `0x40E4`). The push forms `0x4mF0`/`0x4mF1`
  carry the register in bits 8-11.
- **1D reads now:**
  - continue past conditional branches (D-17 `0x35286`: byte read at `0x10A310`);
  - follow `@Rm+` post-increment;
  - follow GBR-relative `@(disp,GBR)` reads when `LDC Rm,GBR` with a constant is in the function's entry block. The
    reads count until the next GBR write or the next function entry, and GBR is assumed preserved across calls; the
    access note says `gbr`. This resolves G-01 `0x2431A`: `mov.w @(4,gbr)` at `0xC9F58` with GBR = `0x24316`.
- **D-37 `0x3DDEE`** is VERIFIED through the implicit-axis call at `0xFCC54`, whose `r10` target recursive descent now
  resolves.

**Endpoints:** `tools/s0_endpoints.py` writes `data/s0_endpoints.csv` (also written by `s0_resolver.py report`). It has
one row per direct lookup call, with `y_input` (3D), `x_input` and `output`. It uses a symbolic block dataflow with
these value classes:

- RAM read;
- ROM read;
- constant;
- derived;
- function parameter;
- incoming stack argument;
- call result.

The stack is tracked relative to the SP on function entry, through pushes, pops, MOVMU/MOVML, `ADD #imm,R15`,
`@(disp,R15)`, `@(R0,R15)` and frame-pointer copies.

Parameters and stack arguments are resolved at every caller, up to two levels. The output is followed forward from the
call through copies, extensions, arithmetic and MACL (marked `(derived)`) to stores through a constant RAM base, GBR,
an indexed base, or a pointer parameter or stack argument (resolved at the callers), and through the function return
into the callers. Anything else is `unknown`, `stack` or `pointer-…`. Nothing is guessed.

**Anchor (T10)** - Base Timing, every hop checked by hand:

- Y (RPM) = RAM `0xFFF8D424` (uint16): `movi20 #0x8D424,r11; mov.w @r11,r5` at `0xD2A8C`, in the caller.
- X (load) = RAM `0xFFF8B3E6`: `mov.w @(6,gbr),r0` with GBR = literal `0xFFF8B3E0`.
- Result = RAM byte `0xFFF8ABEC`: `mov.b` through stack argument +24 (`@(56,r15)` after the 32-byte `movmu.l r8`
  prologue). The caller pushes literal `0xFFF8ABE3` + 9.

**Coverage** (2,241 direct call sites):

| Endpoint | Resolved (RAM / constant / derived from RAM) |
|---|---|
| X input | 1,041 |
| Y input | 403 of 865 (3D calls) |
| Output to RAM | 384 |

The rest stay `unknown`, `stack`, `param` or `pointer-…`. The main reasons:

- a parameter or stack argument whose caller is not resolved;
- results combined over long arithmetic chains, or stored after more branches than the forward tracker follows (40
  instructions, one unconditional join).

The harness's dynamic observations (`data/harness_lookup_observations.csv`) are a natural cross-check and can fill
these gaps (M5 or later).

**Result** (stock definitions):

| | VERIFIED | MISMATCH | UNRESOLVED |
|---|---|---|---|
| All 1,539 tables | 1,183 | 0 | 356 |
| Plan items with a ROM address (105) | 101 | 0 | 4 |

The four plan items left are D-31, D-32 and D-33 (`TARGET_UNKNOWN`) and U-02 (`ARRAY_MEMBER`); all four are in
`s0_harness_requests.csv`. Tests T0-T10 give 0 failures.

### M5 - done (2026-12-02): two-decoder cross-check and WS1 gate

**Cross-check** (section 8, `tools/s0_crosscheck.py`, `data/s0_crosscheck.csv` and
`data/s0_crosscheck_routines.csv`):

- **Own decoder vs Ghidra SLEIGH:** 17,299 instructions, **0 disagreements**. These are the instructions every
  VERIFIED verdict depends on: the call blocks, the r4 and call-target loads, the 1D reads and their base loads.
  Ghidra's decode comes from the harness's `LF79Listing.java`, used unchanged. Per instruction, the comparison checks
  the length and the fact the resolver uses:
  - constant or literal address;
  - JSR vs JSR/N and the register;
  - BSR, BRA and BT/BF vs BT/S/BF/S, with the target;
  - load/store width and base register (GBR included).

  Each fact type was checked with an injected wrong row, and each was detected.
- **Ghidra vs Capstone** on the bodies of all 56 routines that VERIFIED verdicts use (the input of `s0_propose.py`):
  8,359 instructions, **0 mismatches**. This uses the harness's `tools/cross_decode.py`.
- A VERIFIED row gets `+ghidra` in `decoders` only when all its evidence instructions agree and all its routines
  agree. **1,171 of the 1,183** VERIFIED rows have it. The other 12 rest only on harness (emulator) references and
  keep `+emulator`.
- T11 fails if the cross-check is stale or incomplete.
- 7 byte assertions in `verify_findings.py` cover the Base Timing routine signature, the Base Timing endpoint chain and
  the implicit-axis curve `0x75CC`.

**To reproduce** (repo root, devbox):

    python3 Findings/LF79103P/tools/s0_crosscheck.py ranges build/s0_xcheck_ranges.txt
    devbox run -- Findings/LF79103P/emu/run_headless.sh import          # once per checkout
    devbox run -- Findings/LF79103P/emu/run_headless.sh script LF79Listing.java "$PWD/build/s0_xcheck.tsv" \
        $(cat build/s0_xcheck_ranges.txt)
    devbox run -- python3 Findings/LF79103P/tools/s0_crosscheck.py compare build/s0_xcheck.tsv
    python3 Findings/LF79103P/tools/s0_resolver.py report

Ghidra rejects project paths that contain a path element starting with `.`. If the checkout is under such a
directory, set `PROJ_DIR` (an environment variable that `run_headless.sh` supports) to a scratch directory without
one.

**WS1 gate.** WS1 (v1.2, `50d295b`) consumes the S0 outputs directly:
`write_pipeline.resolver.S0CsvResolver` reads `data/s0_verdicts.csv` (hash-checked) and the axis types in
`data/s0_descriptors.csv`. So S0 ships no adapter of its own; an earlier draft `s0_gate.py` was dropped. T12 is a
contract test against WS1's consumer: the CSVs load, Base Timing and WS1's example edit (`0x31DD4`, VERIFIED by a GBR
read at `0x11844E`) are VERIFIED, the axis types resolve, and `pipeline.run` passes under `require-verified`.

**Recommended policy:**

- `require-verified` for every edit;
- for the Tier 1/2 clusters of `FLASH_DANGER_RANKING.md`, also require `ghidra` in the `decoders` column.

This adds to the cluster-CONFIRMED gate there; it does not replace it.

### Status after M5 and integration (2026-12-02)

The harness thread added rows for D-31, D-32 and D-33 and 23 further TARGET_UNKNOWN sites (`eaa5b68`, `20cf89e`). All
45 rows pass the section 7 checks, with 0 disagreements.

| | VERIFIED | MISMATCH | UNRESOLVED |
|---|---|---|---|
| All 1,539 tables | 1,201 | 0 | 338 |
| Plan items with a ROM address (105) | 105 | 0 | 0 |

T6 now runs the static resolver without the harness CSV and checks that D-31 and U-02 stay UNRESOLVED there, and
VERIFIED only through the harness rows. The remaining UNRESOLVED tables and their reasons are in `s0_verdicts.csv`;
the ones the harness can help with are in `s0_harness_requests.csv`.

### Post-M5 round (2026-12-02): harness rows, DTC pairs, read tracking, CI runner

**Harness rows.** `data/indirect_descriptor_refs.csv` has 50 rows: the first 22, plus 28 added by the harness thread.
They cover 46 distinct data addresses, 36 of them defined tables. All 50 pass the section 7 checks, with 0
disagreements. They change 30 tables from UNRESOLVED to VERIFIED: 1,171 VERIFIED without the harness CSV, 1,201 with
it, at the time of the rerun.

**DTC switch pairs (plan item U-06).** The definitions encode each DTC switch as 3D uint8 2x1 with a single-bit mask
and `skipCells` = 92287:

- the enable bit at the address, in the bitmap at `0x4CA70`;
- the fail-safe bit at the address + `0x16880`, in the bitmap at `0x632F0`.

They are not descriptor tables, so they used to fall into `NO_DESCRIPTOR`. A dedicated rule (`_verdict_dtc_pair`)
gives VERIFIED when all of these hold:

- the mask is a single bit, else MISMATCH `MASK`;
- exactly one pair of bitmap bases covers the address and its pair. The bases must be constant-loaded addresses the
  code reads at offset 0, exactly one stride apart, and the extents the code reads through those bases must contain
  both bytes. Several pairs give MISMATCH `DESC_CONFLICT`; none gives UNRESOLVED `OUTSIDE_OBSERVED_EXTENT`;
- both bytes are read by the code.

Both bitmaps read as 103 bytes. **All 228 pairs are VERIFIED**, and 43 of them also have a bit op on the mask bit
(`BIT_TESTED`). Test T13 includes a two-bit-mask case and a wrong-stride case.

**1D / switch reads:**

- **Path walk.** The forward tracker is now a bounded depth-first walk over real control-flow paths: fall-through,
  both successors of conditional branches, and BRA targets, with a budget of 512 instructions per constant load. It
  also reads `@(R0,Rm)` when R0 holds a constant on the path.
- **Exact clobber sets** in the decoder for:
  - the `0x0nm4..7` and `0x0nmC..E` indexed forms (they write only Rn, or no general register);
  - the `0x8` group (`MOV.B/W @(disp,Rm),R0` writes only R0; `BCLR/BSET/BST/BLD #imm,Rn` affect only Rn).

  These over-conservative clobbers used to erase base registers.
- `1D NO_REFERENCE` went from 34 to 0.

**Stack fallback.** Calls whose target or r4 is not a register constant are re-evaluated with the stack-aware
dataflow of `s0_endpoints.Sym`, which recovers spilled function pointers. The same dataflow now also models
`FMOV.S FRm,@-R15` and `FMOV.S @R15+,FRn` (FPSCR.SZ = 0, as `verify_findings.py` asserts).

**Result** (resolver version `s0-m6`):

| | VERIFIED | MISMATCH | UNRESOLVED |
|---|---|---|---|
| All 1,539 tables | 1,500 | 0 | 39 |
| Plan items with a ROM address (105) | 105 | 0 | 0 |

- 1,477 of the VERIFIED rows are Ghidra cross-checked: 18,156 instructions, own decoder vs Ghidra, 0 disagreements.
- Routine bodies, Ghidra vs Capstone: 0 mismatches.
- The other 23 VERIFIED rows rest on emulator rows only.
- No table VERIFIED before this round was lost.

**The 39 still UNRESOLVED:**

| Reason | Count |
|---|---|
| `TARGET_UNKNOWN` | 22 |
| `NO_DESCRIPTOR` | 8 (Idle Base Air tables loaded directly by code with a call target that stays unknown; MAF Sensor Scaling uint32; one int16 3D) |
| `ARRAY_MEMBER` | 5 |
| `DESC_UNREFERENCED` | 2 |
| `NO_ACCESS_FOUND` | 2 (P0088 Rail Pressure High Limit, Rail Pressure Sensor Maximum) |

All of them are in `s0_harness_requests.csv`.

**Plan coverage:**

- 105 of the 107 plan items have a ROM address, and all 105 are VERIFIED.
- U-06 has no single address. It is covered by the DTC pair verdicts.
- U-07 is the LIVE item, outside S0.

**Regression runner.** `tools/s0_ci.sh` (`devbox run -- Findings/LF79103P/tools/s0_ci.sh [--ghidra] [--update]`) runs
these stages:

1. ROM hash before.
2. Capstone available.
3. `verify_findings.py`.
4. The proposer, and the freshness of `s0_routines.csv`.
5. With `--ghidra`, the full cross-check and the freshness of `s0_crosscheck*.csv`.
6. The resolver report, and the freshness of all committed `s0_*` outputs.
7. `test_s0_resolver.py` (T0-T13).
8. No bytecode left in `Findings/`.
9. ROM hash after.

It exits non-zero on any failure. `--update` regenerates stale outputs for review instead of failing. Run it before
every commit that touches the S0 tools or their inputs (the table map, `functions.csv`, the harness CSV).

### Round 3 (2026-12-02): harness requests round 2

The harness answered 38 of 40 requests (`32231fa`, `14c0da8`; `data/harness_request_verdicts.csv`).
`data/indirect_descriptor_refs.csv` now has 85 rows. All 85 pass the section 7 checks once the routines below have
signatures; there are 0 disagreements.

- **Signatures.** New hand reviews for `0x1AF974`, `0x1B0320` and `0x1B0BE4`; they agree with their earlier auto
  proposals. Two new routine types are supported:
  - `0x6A74`: an implicit-axis curve with 64 uint32 cells. The input is clamped to `0x3F00`, and the index is
    `input >> 8`.
  - `0x684C`: a new **layout B 3D** descriptor of 16 bytes: `+0` data, `+4` Y axis, `+8` X axis, `+12` ny, `+13` nx.
    The cells are int16; helper `0x6488` takes them with `exts.w` and interpolates with `divs`.
- **Delay slots.** The read walk executes a call's delay slot before the call clobbers r0-r7. Both rail-pressure
  scalars are read there: `0x62BB8` (P0088 Rail Pressure High Limit) with `mov.w @r4,r4` in the slot of the jsr at
  `0x82E48`, and `0x63126` with `mov.w @r5,r5` at `0x7A964`.
- **Start-up RAM copy.** `ram_copy()` derives the copy from the ROM. It checks the `FUN_0008A4BC` loop bytes at
  `0x8A4C8` (`mov.l @r5+,r0; mov.l r0,@r6+; mov.l @r4,r2; cmp/hs r2,r6; bf`), then follows three literal pointer
  chains: ROM `0x1F09F8` → RAM `0xFFF84000`-`0xFFF88983` (longword copy while dst < `0xFFF88982`).

  A lookup call (or harness row) whose r4 lies in that RAM range is read from the descriptor's ROM source, which is
  its initial value. Such verdicts carry the note `RAM_COPY`. `0xFFF85A04` (call `0x12AD82`) = ROM `0x1F23FC`: n=16,
  axis `0x40E24`, data `0x33DE6`. That data has no definition.

  Caveat: a later write to such a RAM descriptor is not excluded statically.

**Result** (resolver `s0-m7`):

| | VERIFIED | MISMATCH | UNRESOLVED |
|---|---|---|---|
| All 1,539 tables | 1,537 | 0 | 2 |
| Plan items with a ROM address (105) | 105 | 0 | 0 |

- The 2 UNRESOLVED are the two definitions at `0x45E6A` (`DESC_UNREFERENCED`; the harness found no reference
  either).
- 1,480 of the VERIFIED rows are Ghidra cross-checked: 18,330 instructions, own decoder vs Ghidra, 0 disagreements.
  Routine bodies, Ghidra vs Capstone: 0 mismatches.
- The other 57 rest on emulator rows only.
- Test T14 covers this round.

### Round 4 (2026-12-02): emulator-only rows

- T8 and T11 pass on the integration tip.
- Of the 57 VERIFIED tables that rested only on harness rows, **52 now have a static chain and are Ghidra
  cross-checked**. This includes the six Idle Base Air tables `0x2C0FA`-`0x2C23A`, the cam targets, the cranking-fuel
  decays, D-31…D-33 and MAF Sensor Scaling.

**What changed:**

- **Exact general-register effects in the decoder** for FPU instructions (`0xF` group: only `@Rm+`/`@-Rn` touch a
  general register), for 32-bit `FMOV.S @(disp12)`, and for `STS/STC x,Rn`, `MOVT`, `LDS/LDC Rm,x`, `LDS.L/LDC.L @Rm+`
  and `STS.L/STC.L x,@-Rn`. The old conservative fallback treated these as clobbering callee-saved registers. Example:
  `sts fpscr,r2` erased the call target in r6 at `0x79D60`.
- **Per-function fixpoint** (`s0_endpoints.Sym.function_fixpoint`). The stack-aware dataflow is iterated to a fixpoint
  over all blocks of a function, with no depth limit, so loops are handled exactly. A block that can also be entered
  from outside the function starts empty. The resolver uses it for calls whose target or r4 is still unknown; this
  recovers spilled function pointers such as `mov.l @(24,r15),r1` = `0x1AF974`.
- **Function regions.** A listed entry in `functions.csv` that no call targets, and that earlier code branches into, is
  treated as a label inside the earlier function. Example: `0xD8294` and the entries `0xD828C`/`0xD8290` lie inside
  the function at `0xD8054`.
- **`evidence` column** in `data/s0_verdicts.csv`:
  - `static+ghidra`: a static chain, Ghidra cross-checked;
  - `static`: a static chain, not yet cross-checked (T11 requires none);
  - `emulator-only`: VERIFIED only through harness rows.

  WS1 can treat `emulator-only` as not Ghidra-verified. Its `require-verified-ghidra` policy already refuses those
  rows, because their `decoders` field has no `ghidra`.

**Result** (resolver `s0-m8`):

- 1,537 VERIFIED: 1,532 `static+ghidra` and 5 `emulator-only`.
- 0 MISMATCH.
- 2 UNRESOLVED (`0x45E6A`).
- Own decoder vs Ghidra: 18,704 instructions, 0 disagreements. Routine bodies, Ghidra vs Capstone: 85 routines, 8,561
  instructions, 0 mismatches.

The five `emulator-only` tables are the Vehicle Speed Limit array members (`0x62B06`, `0x62B12`, `0x62B1E`,
`0x62B2A` and `0x62B42` = U-02). They are reached through a descriptor array with a computed index: the index comes
from `FFF8AE6B` bit 7 and `FFF8AE8B`, which is runtime state. A static resolver cannot pick the array element without
guessing, so they stay `emulator-only` by design.

### Round 5 (2026-12-02): false `functions.csv` entries, region soundness fix, 0x45E6A

**`data/s0_false_entries.csv`** (written by `tools/s0_false_entries.py`; `s0_ci.sh` checks that it is current) is for
the harness thread, which owns `functions.csv`. It lists 447 listed entries that the S0 analysis treats as inside a
larger function. The columns are entry, containing_function, ref_count, kind, branches_in_from (up to 8) and
first_instruction.

The containing function is always a called function, i.e. a resolved call target, so a branch decoded from data never
merges anything. There are three kinds:

- `branch-into-body` (180): code of the containing function branches strictly inside the listed range, so the entry
  is a label inside the function.
- `inside-body` (266): an uncalled listed entry between the containing function and such a label. Compiled functions
  are contiguous, so these are inside the body: usually data islands or labels. Example: `0xD828C`, `0xD8290` and
  `0xD8294` are three entries in one 16-byte data island inside `0xD8054`, which the code jumps over (`bra` at
  `0xD8288`, `bf` at `0xD8282`).
- `branch-to-entry-only` (1): a branch lands only on the entry itself. This could also be a tail call into a real
  function, so review it before deleting.

**Decode without false seeds.** After the region analysis, the resolver decodes the ROM a second time without seeding
from these entries. Real labels are still reached through control flow, and data islands are no longer decoded as
code. Before, a junk stream decoded from a false seed could claim bytes first and misalign real code (first decode
wins).

**`0x45E6A` is now VERIFIED** (both definitions; Ghidra cross-checked):

- `bt 0x16A8B8` at `0x16A88C` lies on real control flow from the called function `0x16A6B4`.
- At `0x16A8B8` it enters `movi20 #0x6AEE8,r4; jsr/n @r1` (call `0x16A8BC`), the same pattern as `0x16A88E`/`0x16A892`.
  The same holds at `0x16AE9C`.
- Descriptor `0x6AEE8` = 2D, n=16, axis `0x45D04`, data `0x45E6A`.

A linear decode from before the literal pool at `0x16A898` is misaligned at `0x16A8B6`/`0x16A8B8`. That misalignment
explains the harness finding "not reached from the nearby prologues / part of a different instruction stream"
(round 2, `harness_request_verdicts.csv`). The control-flow decode from the branch reaches the instruction, and Ghidra
decodes it identically.

**Region soundness fix** (code from round 4). Two problems:

1. Region extension could jump back over listed entries that had not joined the region.
2. `fix_state_before` then simulated straight-line from the last block of a region, across a function boundary, for
   instructions outside the computed region.

Regions are now assigned once, in address order, by the rule above. `fix_state_before` answers only inside the
region, and only when the instruction's own block has a fixpoint state.

Effect:

- **Retracted: one wrong static reference.** The round 4 output claimed r4 = `0x72F04` at `0xAFF64`, a site where the
  emulator observes four different descriptors. No verdict was wrong, because those tables are VERIFIED through their
  own harness rows. But `0x62B36` (Vehicle Speed Limit, Drive Mode 3) was labelled `static+ghidra`; it is
  `emulator-only`.
- **One correct claim lost, for coverage:** `0xC8B84`. A junk `bra 0xC8B7E` at `0xC7BBE` (data after an `rts/n`)
  gives that block a second predecessor. It is not ignored, because ignoring a branch is unsound if it is real.
- **New regression check (T11).** At every call site where the harness observed two or more descriptors, no static
  reference may claim a constant. At single-descriptor sites a static claim must match the harness. The round 4
  output fails this check.

**Result** (resolver `s0-m9`):

| Evidence | Tables |
|---|---|
| VERIFIED | 1,539 of 1,539 |
| `static+ghidra` | 1,533 |
| `emulator-only` | 6 (the Vehicle Speed Limit array members `0x62B06`, `0x62B12`, `0x62B1E`, `0x62B2A`, `0x62B36`, `0x62B42`; runtime-indexed) |
| MISMATCH | 0 |
| UNRESOLVED | 0 |

Own decoder vs Ghidra: 18,712 instructions, 0 disagreements.

**`tools/delay_slot_screen.py`** (harness thread, `730e59d`; not changed here) is affected. It sweeps each listed
function from its start to the next listed start, so a false entry truncates the extent the per-function gate
screens. Against the 447-entry list:

- all 148 containing functions are truncated, e.g. `screen(0xD8054)` stops at `0xD828C`;
- for 19 of them, the corrected extent turns a PASS into BLOCKED-pattern hits. Examples: `0x7E0F0` (`bra` at
  `0x7E20E`), `0x8367C` (4 hits), `0xB9FAC` (5), `0xFC890` (`bsrf` at `0xFCAC0`), `0x102458`.

All of those addresses are already in `data/delay_slot_resolution.csv`, filed under the false entry's name, and
classified there as literal pools or pointer tables. So the whole-ROM conclusion stands, but per-function gating and
attribution are off. A fixed `functions.csv` corrects both.

**After the harness `functions.csv` fix** (`0438473`: 2,427 literal-pool words removed, 10,529 → 8,102 entries):

- The S0 outputs are regenerated, and `s0_ci.sh --ghidra` passes, both with `--update` and clean.
- **1,539 of 1,539 VERIFIED**: 1,533 `static+ghidra`, 6 `emulator-only`. Own decoder vs Ghidra: 18,711 instructions,
  0 disagreements.
- `data/s0_false_entries.csv` now lists the **191** entries that remain: `inside-body` 145, `branch-into-body` 44,
  `branch-to-entry-only` 2.
- **New:** with the remaining junk seeds gone, a second lookup of Accelerator Pedal Scaling `0x62AA6` is decoded
  (`0xAFD36` loads descriptor `0x72EC8`; call `0xAFD3C`). That descriptor reads the same data through another axis
  copy, `0x62AE6`, whose values equal those of the definition's axis `0x62AC6`, probably the second pedal sensor.
  - The verdict rule now allows several descriptors with the same kind, dims and cell type to differ in their axes,
    when the definition's axis is among them. The others are noted as `ALSO_READ_WITH_AXIS:<addr>`, with
    `(identical values)` when they match.
  - **For tuning:** an edit of the definition's axis does not reach the second copy.
  - `DESC_CONFLICT` remains for kind, dims or cell-type differences, or when no descriptor uses the definition's axis.
  - Test T14 covers it.
- `delay_slot_screen.py` with the new file: 34 containing functions still have a truncated per-function extent. For 2
  of them (`0x9FBEE`: `bra` at `0x9FC86`; `0xA9E44`: `bra` at `0xA9FD2`) the corrected extent turns a PASS into one
  hit. Both addresses are already classified `POOL` in `data/delay_slot_resolution.csv`.

### Undefined descriptors `0x1F81D4` / `0x1F81E0` (2026-12-02)

These two appeared once `3b96d3d` listed `0x1D4CD8`. **They are real tables, not artifacts.** Neither the table map
nor any definition names them.

**Bytes and decode (own decoder, Capstone and Ghidra SLEIGH agree: 22 instructions, 0 mismatches; the upstream Ghidra
dump also cross-references both pointers).**

- `0x1F81D4` = `00030F2D 00006284 10000000` and `0x1F81E0` = `00030F3D 00006284 10000000`. Both are layout B2: data,
  then axis, then n = 16.
- Both use the shared uint8 axis `0x6284` (0, 16, …, 240).
- The data are 16 uint8 cells each:
  - `0x30F2D`: `0A 0A 0A 08 07 05 05 05 05 05 05 05 05 05 05 05`;
  - `0x30F3D`: all zero.
- They sit between the definitions of Knock Event Low Timing DAM Factor (`0x30F18`) and MAF Sensor Scaling
  (`0x30F64`), with no overlap.

**Reader: function `0x1D4CD8`.**

- It is reached only through the code-pointer list at `0x1E9660`… (entry `0x1E967C`); all 15 entries of that list are
  listed functions. There is no direct call.
- If `FFF9DD68` bit 7 is set, it reads input `FFF8D749` (uint8).
- `FFF8CD1A` bit 3 then selects the curve: clear gives `0x1F81D4`, set gives `0x1F81E0`.
- It calls the hand-reviewed B2 routine `0x7340` (uint8 axis, uint8 cells).
- It stores the result byte to `FFF8CD23`.
- A reset path at `0x1D4DBC` writes 127 or another value to `FFF8CD23`.

**S0 status.** The chain is complete statically: descriptor → literal load → reviewed routine → output RAM. They need
no emulation for S0, so I have not added them to `s0_harness_requests.csv`. That file is generated from the verdicts
of defined tables anyway, so a manual row would be overwritten.

What they are for is unknown: the meaning of `FFF8D749`, `FFF8CD1A` bit 3 and `FFF8CD23`. That needs a definition
author, or emulation and live data. It is not an S0 question. With the stock data, the second curve outputs 0
everywhere.

T15 pins the descriptors, the selector bytes and literals, and the absence of a definition.

### Push gate (2026-12-02)

`tools/s0_gated_push.sh <commit>` is the only way S0 commits reach `ecu-findings-lf79103p`. It is fast-forward only
and never force-pushes.

**Preconditions:**

- The commit sits directly on the base it was tested on.
- It touches only S0 outputs, S0 tools and tests, this doc, or `CAMPAIGN.md`.
- `build/s0_ci/stamp` records a **full** (`--ghidra`) pass for the commit's exact tree. `s0_ci.sh` writes that stamp
  only when no tracked file was modified before or during the run.

**Modes:**

- **Tip unchanged:** push as is (`mode=full`).
- **Tip moved, and an S0 input changed:** refuse. Rebase, then run `s0_ci.sh --ghidra` on the exact new tree.
- **Tip moved, and no S0 input changed:** cherry-pick onto the tip, run the fast CI stages on that exact tree, and
  push (`mode=fast`). This repeats at most 3 times if the tip keeps moving.

**S0 inputs** (in the script; checked by `--self-test`, which runs as a CI stage). The list was derived from an
audit-hook trace of every file the S0 CI stages open, plus their subprocesses and the Ghidra stage:

- the ROM image;
- `data/functions.csv`;
- `LF79103P_table_map.csv`;
- `data/indirect_descriptor_refs.csv`;
- `data/s0_*`, `tools/s0_*`, `tools/test_s0_resolver.py`, `tools/cross_decode.py`;
- `emu/run_headless.sh`, `emu/ghidra_scripts/LF79Listing.java` and `LF79Import.java`;
- `devbox.json` and `devbox.lock`.

Three files are read only by fast stages, so a fast run re-validates them:

- `tools/verify_findings.py` (CI stage `verify_findings`, test T2);
- `tools/write_pipeline/**` (test T12);
- `data/open_questions_items.csv`, which is used only for the `plan_items` column of `s0_harness_requests.csv`. The
  fast run checks that file's freshness. The verdicts, and so the Ghidra evidence set, do not depend on it.

The first gated push was refused correctly for this file before it was reclassified (`9c1f88e`, `da33645` change it
with every validation).

**Logging.** Each pushed commit carries an `S0-CI:` trailer giving the mode, the tree the full run was on and, for
fast mode, the tree the fast run was on and the non-S0 files that changed. `build/s0_push_log.txt` keeps a local log.
