# LF79103P — campaign status (living document)

> **Status as of 2026-12-01 ~23:00 ET.** Reflects branch `ecu-findings-lf79103p` through commit `583e677` plus the §7.1
> next-workstreams plan (see §3 for hashes). Draft PR **#1** (open, `ecu-findings-lf79103p` → `main`, on the
> `mago0` fork only; no upstream PR) — *"ECU findings LF79103P: open-questions plan, scope decisions, Ghidra emulator pre-check"*.
> **Static-cluster validation: IN PROGRESS — no result has landed yet** (branch tip had no validation commits when this
> was written). **This file is updated after every significant validation result** (see §9); an out-of-date
> header or table row is a bug.

## 1. Current state

- **Target:** 2017 USDM WRX 6MT, ROM calibration ID **LF79103P**, Renesas **SH72543R** (SH7254R group, SH-2A-FPU,
  big-endian), 2 MiB flash at base 0, 128 KiB RAM `0xFFF80000`–`0xFFF9FFFF`, 3× RCAN-TL1. Stock image SHA-256
  `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab` — **never modified**; all work is read-only
  against the stock bin and against Jengacat's `subaru-dit-defs` (clone @ `2d82d0f`).
- **Goal:** replace the paid Accessport tune with a self-authored, open-source tune, and open the work to the
  tuning community. Free/open-source tools only (Capstone, Ghidra, radare2/rizin).
- **Landed — the RE campaign (initial index, up to `44cd7e4`):** reset/exception vector table (reset PC `0xE8`,
  SP `0xFFFA0000`, `main` at `0xCA0`); memory map; **10,528 functions**; strings (only 3 real ones); the
  **EGR-timing path** (base-timing selector `FUN_000D1924` keyed on `0xFFF8ADD1` bit7; "EGR Enable forces EGR-off
  maps" **UNPROVEN**); CAN/diagnostics (DTC-enable bitmap `0x4CA70`, fail-safe bitmap `0x632F0`, shared flag
  `0xFFF893A0`); Capstone SH-2A disassembly listings; the 1,539-table LF79103P table map; MCU confirmed SH72543R.
- **Landed — provenance and scope:** `PROVENANCE.md` (upstream authors jrcrispy2, Jengacat, dschultz and the gaps
  our findings cover); scope revision (REA toolchain improvements restored; only boot emulation and other SuperH
  variants dropped); owner scope decisions 2026-12-01 (see §6).
- **Landed — the 107-item `OPEN_QUESTIONS_PLAN.md`** (`b282214`, gate `730e59d`, scope `44cd7e4`): 81 inferred
  definition items + 19 guide-only + 7 other unknowns; tiered **STATIC 58 / DYNAMIC 48 / LIVE 1**; hypothesis + falsifier
  for each cluster; status: 103 OPEN, 2 PARTIAL (BASETIMING, FAILSAFE), 2 with groundwork (EGRVSS, EGRREQ).
  Includes the mandatory **Ghidra delay-slot gate** (§1.1; `tools/delay_slot_screen.py`, `data/delay_slot_screen.txt`).
- **Landed — this pass:** `FLASH_DANGER_RANKING.md`, `LIVE_LOGGING_PROTOCOLS.md`, and the first RCAN-TL1 register
  transcription (`rcan_registers.md`: per-channel offsets A/B/C machine-checked against the SH7254R manual; ROM init
  `0x3EB8`, mailbox config `0x3CD0`, default mailbox table `0x426C` = OBD-II `0x7E0`/`0x7DF` RX, `0x7E8` TX; **second
  live vector table at `0x1F0000`**, correcting `vector_table.md`).
- **Scoped, not started:** three next workstreams — write/checksum pipeline, S0 descriptor resolver, failsafe documentation (§7.1; RomRaider closes none of the three gaps by itself).
- **In flight:** static-cluster validation (SCALE255, FUEL_ROLE, BASETIMING, CAM blends, state machines), read-only.
- **Gating for a first flash:** nothing in the plan is CONFIRMED yet. Per `FLASH_DANGER_RANKING.md` §5, Tier 1 and
  Tier 2 tables are not to be edited until their clusters are CONFIRMED; the stock round-trip (L0/L1) comes first.

## 2. Documents

| Document | Covers | Added/updated |
|---|---|---|
| `CAMPAIGN.md` | **This file:** the single living status doc | rewritten 2026-12-01 |
| `FINDINGS.md` | EGR DTCs, 1,539-table map, 21 BASE-inherited tables, how base timing is chosen, what is still unknown | initial |
| `OPEN_QUESTIONS_PLAN.md` | The 107-item plan: hypothesis / method / falsifier per cluster; phases S0–S3, D0–D2, L0–L2; §1.1 delay-slot gate | `b282214`, `730e59d`, `44cd7e4` |
| `FLASH_DANGER_RANKING.md` | Open unknowns ranked by danger if a modified ROM is flashed now; STATIC vs DYNAMIC | new |
| `LIVE_LOGGING_PROTOCOLS.md` | Read-only SSM protocols for START / TGV / OCV: warm-up gate, A-B-A, abort criteria, session overlap | new |
| `PROVENANCE.md` | Upstream authors and which of their stated gaps our work covers | `5bf22d4` |
| `vector_table.md` | Reset/exception vector table; **addendum: live table at `0x1F0000`** | updated |
| `memory_map.md` | Flash code bands, calibration block, RAM map, peripheral regions (empirical; the calibration block's true scope is `0x10000`–`0x66000`, see §6) | initial |
| `functions.md` | 10,528 functions (`data/functions.csv`) | initial |
| `strings.md` | The only 3 real strings | initial |
| `egr_timing_path.md` | EGR-Enable → EGR-active flag → base-timing-map path; PROVEN/UNPROVEN verdict | initial |
| `can_diag.md` | CAN band, A-DMAC alias region, DTC/fail-safe bitmaps, shared flag `0xFFF893A0` | updated (pointer to `rcan_registers.md`) |
| `rcan_registers.md` | **RCAN-TL1 per-channel register offsets (first pass)**, ROM use of channel A, interrupt vectors | new |
| `LF79103P_table_map.md` / `.csv` | The 1,539-table map merged from the RomRaider defs | initial |
| `disassembly/` | Capstone SH-2A listings for every cited region (+ `rcan_*.asm`) | updated |
| `data/` | `functions.csv`, `strings.csv`, `open_questions_items.csv`, `open_questions_appendix.csv`, `delay_slot_screen.txt`, `rcan_register_map.csv`, `rcan_accesses.csv`, `rcan_literal_refs.csv` | updated |
| `tools/` | `shdis.py`, `memmap.py`, `xref.py`, `near.py`, `track.py`, `verify_findings.py`, `gen_open_questions.py`, `delay_slot_screen.py`, `rcan_scan.py`, `rcan_trace.py` | updated |
| `rea-headerless/` | REA 7.0.0 fork (`mago0/rea@sh2a-headerless`) that ingests this headerless SH-2A ROM via Ghidra 12.2; `VALIDATION_STATUS.md` pruned to tuning scope | `e46d509` (fork) |

## 3. Change log (newest first — append here)

| Date | Commit | What |
|---|---|---|
| 2026-12-01 | `(this commit)` | §7.1 added: scoped plan for WS1 write/checksum pipeline, WS2 descriptor resolver (S0), WS3 failsafe docs; RomRaider gap analysis A/B/C; independent checksum spot-check |
| 2026-12-01 | `49c6bcf` | CAMPAIGN.md rewritten as living status doc; README index |
| 2026-12-01 | `62452dd` | RCAN-TL1 disassembly listings (`disassembly/rcan_*.asm`) |
| 2026-12-01 | `f2ce562` | RCAN-TL1 register transcription (first pass): `rcan_registers.md`, `rcan_scan.py`, `rcan_trace.py`, CSVs, vector-table addendum |
| 2026-12-01 | `3139421` | `LIVE_LOGGING_PROTOCOLS.md` |
| 2026-12-01 | `54c6dcd` | `FLASH_DANGER_RANKING.md` |
| 2026-12-01 | `44cd7e4` | Owner scope decisions: S1 calibration region `0x10000`–`0x66000`; REA T6/T7 kept |
| 2026-12-01 | `730e59d` | Ghidra delay-slot gate + `delay_slot_screen.py` + ROM-wide results |
| 2026-12-01 | `b282214` | 107-item `OPEN_QUESTIONS_PLAN.md` (against `subaru-dit-defs @ 2d82d0f`) |
| 2026-12-01 | `5bf22d4` | `PROVENANCE.md` |
| 2026-12-01 | `5015fad` | Scope revision (REA toolchain improvements restored) |
| earlier | — | Initial campaign: vector table, memory map, functions, strings, EGR-timing path, CAN-diag, disassembly, table map |

## 4. Validation progress — static clusters

Status values: **CONFIRMED** (evidence chain meets the plan's STATIC standard: byte-exact chain, reproduced in
Capstone and Ghidra, encoded in `tools/verify_findings.py` with 0 failures) · **REFUTED** (the falsifier fired) ·
**UNDECIDABLE-STATIC** (chain breaks at an indirect call / computed pointer; hand off to DYNAMIC) · **IN PROGRESS** ·
**NOT STARTED**. "PARTIAL" is the *plan's* term for a partial pre-existing trace and is recorded in Notes, not as a status.
A CONFIRMED/REFUTED row must carry a confidence level and a pointer to its evidence (file + commit).

23 static clusters, 58 items. The five clusters named by the owner for this validation round — **SCALE255, FUEL_ROLE,
BASETIMING, CAM (cam blends), and the S3 state-machine group** (FAILSAFE, MONITOR, EGRREQ, PEDALLIM, DAM, TIPIN, CAT,
DASHPOT) — are marked IN PROGRESS (dispatched 2026-12-01; no results landed at the time of writing).

| Cluster | Items | IDs | Phase | Status | Confidence | Evidence / notes |
|---|---|---|---|---|---|---|
| `CAM` | 8 | D-09 … D-16 | S2 | **IN PROGRESS** | — |  |
| `EGRVSS` | 1 | D-17 | S1 | **NOT STARTED** | — | Groundwork: EGR-permitted function `FUN_0010922C` located. |
| `CAT` | 1 | D-20 | S3 | **IN PROGRESS** | — |  |
| `SCALE255` | 2 | D-23, D-24 | S1 | **IN PROGRESS** | — |  |
| `FUEL_ROLE` | 1 | D-34 | S1 | **IN PROGRESS** | — |  |
| `TIPIN` | 1 | D-35 | S3 | **IN PROGRESS** | — |  |
| `AXISSRC` | 1 | D-56 | S1 | **NOT STARTED** | — |  |
| `DASHPOT` | 2 | D-57, D-58 | S3 | **IN PROGRESS** | — |  |
| `BASETIMING` | 1 | D-60 | S2 | **IN PROGRESS** | — | Selector + descriptors byte-verified earlier (`egr_timing_path.md`); plan status PARTIAL. Open: reachability of the `0xFFF8ADD1` bit7 writer only from the EGR task. |
| `DAM` | 1 | D-61 | S3 | **IN PROGRESS** | — |  |
| `PEDAL` | 1 | D-62 | S1 | **NOT STARTED** | — |  |
| `MONITOR` | 6 | D-63, D-64, G-15, G-16, G-17, G-18 | S3 | **IN PROGRESS** | — |  |
| `VDC` | 1 | D-65 | S2 | **NOT STARTED** | — |  |
| `GKWH` | 1 | D-66 | S1 | **NOT STARTED** | — |  |
| `CRUISE_MAX` | 6 | D-67, D-68, D-69, D-70, D-71, D-72 | S1 | **NOT STARTED** | — |  |
| `CRUISE_SEL` | 6 | D-73, D-74, D-75, D-76, D-77, D-78 | S2 | **NOT STARTED** | — |  |
| `REVCUT` | 1 | G-01 | S1 | **NOT STARTED** | — |  |
| `FILM` | 1 | G-02 | S1 | **NOT STARTED** | — |  |
| `DFC_AC` | 12 | G-03 … G-14 | S2 | **NOT STARTED** | — |  |
| `ATCVT` | 1 | G-19 | S1 | **NOT STARTED** | — |  |
| `PEDALLIM` | 1 | U-01 | S3 | **IN PROGRESS** | — |  |
| `EGRREQ` | 1 | U-03 | S3 | **IN PROGRESS** | — | Groundwork: EGR-rate model `FUN_0010A02C` located. |
| `FAILSAFE` | 1 | U-06 | S3 | **IN PROGRESS** | — | Plan status PARTIAL: bit layout, setters, readers confirmed (`can_diag.md` §3); what the request limits is open. |

### 4.1 Result log (append one entry per resolved item/cluster, newest first)

*None yet.* Entry template:

```
#### <CLUSTER> / <ID> — <CONFIRMED|REFUTED|UNDECIDABLE-STATIC> — <date>, commit <hash>
- Hypothesis: …
- Evidence: <descriptor → loading sites → lookup → axis/output RAM; addresses; instruction bytes>
- Two-disassembler check: Capstone <ok/ko>, Ghidra <ok/ko>; verify_findings.py assertion: <name>
- Confidence: <High|Medium|Low>
- What is missing (if UNDECIDABLE-STATIC): <exactly what>
```

## 5. Validation progress — DYNAMIC and LIVE clusters

Not part of the current static round. Protocols for START / OCV / TGV are written; none has been run.

| Cluster | Items | IDs | Class | Phase | Status | Notes |
|---|---|---|---|---|---|---|
| `OCV` | 8 | D-01 … D-08 | DYNAMIC | D2 | **NOT STARTED** | Protocol written (§4). |
| `TGV` | 2 | D-18, D-19 | DYNAMIC | D2 | **NOT STARTED** | Protocol written (§3). |
| `START` | 12 | D-21 … D-55 | DYNAMIC | D2 | **NOT STARTED** | Protocol written (`LIVE_LOGGING_PROTOCOLS.md` §2); needs static start-type pre-step. |
| `AC` | 16 | D-36 … D-51 | DYNAMIC | D2 | **NOT STARTED** |  |
| `ALT` | 4 | D-52, D-53, D-54, D-81 | DYNAMIC | D2 | **NOT STARTED** |  |
| `IDLELEARN` | 1 | D-59 | DYNAMIC | D2 | **NOT STARTED** |  |
| `CRUISE_TAP` | 2 | D-79, D-80 | DYNAMIC | D2 | **NOT STARTED** |  |
| `VDCFLAG` | 1 | U-02 | DYNAMIC | D2 | **NOT STARTED** |  |
| `CAN370` | 1 | U-04 | DYNAMIC | D2 | **NOT STARTED** |  |
| `CAN280` | 1 | U-05 | DYNAMIC | D2 | **NOT STARTED** |  |
| `HW` | 1 | U-07 | LIVE | L0–L2 | **NOT STARTED** | LIVE; brick risk lives here (see `FLASH_DANGER_RANKING.md` §0). |

## 6. Scope and decisions

- **S1 calibration region widened to `0x10000`–`0x66000`** (from `0x30000`): all four Base Timing maps
  (`0x1000C`–`0x1042C`), the open-loop fueling maps and most knock tables (647 tuning-relevant tables) sit below
  `0x30000`. Every itemised table in the plan falls inside S1. *(Owner decision 2026-12-01, `44cd7e4`.)*
- **REA T6 (function-discovery seeding) and T7 (RAM/register map into REA) stay in scope.**
- **Dropped from scope:** boot emulation and other SuperH variants.
- **Constraints in force:** free/open-source tools only; stock bin never modified; searches of BigOne and the
  `subaru-dit-defs` clone are read-only; **no upstream PR** to jrcrispy2 or morluto — fork only (branch
  `ecu-findings-lf79103p`); no force-push.
- **Evidence standard** (plan §1): STATIC proof needs a byte-exact chain, two disassemblers, and a
  `verify_findings.py` assertion; DYNAMIC proof needs the delay-slot gate (§1.1) and an emulator validated on ≥ 3
  already-proven behaviours; LIVE proof needs a pre-registered A/B/A with ≥ 3 repeats and fixed abort limits.

## 7. Still open / next

**Calibration unknowns** — the 107-item plan (§4–§5 above); highest priority per `FLASH_DANGER_RANKING.md`:
SCALE255, BASETIMING, FUEL_ROLE, DAM (Tier 1); FAILSAFE, MONITOR, PEDALLIM (Tier 2).

**Setup blockers:** S0 descriptor resolver (data address → descriptor → loading sites → lookup → axis/output RAM;
validate by reproducing the 54 `verify_findings.py` checks and the four Base Timing descriptor pointers); D0 Ghidra
P-code emulator harness (Jengacat's own emulator is not public; delay-slot gate must pass first).

**RCAN / diagnostics** (`rcan_registers.md` §6): BCR1/BCR0 (bit rate) never found; which channel is on which bus (only
A is used by the application code found); the RAM mailbox table at `*(0xFFF9BFD4)` and the meaning of `0xFFF82009`
(selects ROM vs RAM table — would reveal the vehicle-network mailboxes for the VDC `0x0D0/0x0D2/0x0D4`, `0x370`, `0x280`
signals); LAFM semantics; ISR bodies; A-DMAC channel assignment.

**Carried over from the initial index:**
- Physical meaning of each limp-home consumer of `0xFFF893A0`.
- "Does clearing EGR Enable (`0x037C0A` bit5) force the EGR-off base-timing maps?" — **UNPROVEN** (the flag feeds a
  model + hysteresis, not a hard gate; `egr_timing_path.md`). Closes with BASETIMING + EGRVSS + EGRREQ.
- Peripheral module names beyond the CAN / A-DMAC / port blocks are inferred, not register-verified.

**Needs Matt's hands/decision:** LIVE items (L0 Accessport back to stock → full read + checksum verify → stock
round-trip flash → logging patch); sign-off on the proposed abort thresholds in `LIVE_LOGGING_PROTOCOLS.md`; the
physical logging sessions (cold-soak mornings, steady-cruise road session, stall-restart).

**Housekeeping:** the `memory_map.md` scope line and the PR #1 description were refreshed in `583e677`; PR #1 should be
refreshed again once validation results and the harness land.

### 7.1 Next workstreams — scoped plan (2026-12-01)

Three workstreams scoped against the RomRaider / `subaru-dit-defs` check (read-only; RomRaider fork and defs @ `ad2af8d`).
Effort figures are **our own estimates** (person-weeks, one engineer, AI-assisted), not vendor numbers; they carry wide error
bars where marked. Nothing here has been built yet. Nothing flashes; the stock bin is never modified.

**What RomRaider/Jengacat actually give us (ground truth, links to source):**

| Gap | RomRaider / Jengacat does | Does **not** do | Closes? |
|---|---|---|---|
| **A** write + checksum → flashable | Edits cells and saves a modified `.bin`, calling `updateChecksum()` on save ([`Rom.java`](https://github.com/Jengacat/RomRaider/blob/master/src/main/java/com/romraider/maps/Rom.java)). DIT checksum is the plug-in [`FA20Sum16`](https://github.com/Jengacat/subaru-dit-defs/blob/main/definitions/romraider/checksum/FA20Sum16.java): sums big-endian 16-bit words `0x6000`–`0x200000` and rewrites the correction word at `0x1FFFFE` so the total is `0x5AA5`; the LF79103P def carries the checksum tag. The plug-in only loads thanks to Jengacat's upstream RomRaider [PR #248](https://github.com/RomRaider/RomRaider/pull/248) (merged Nov 24). | **Never flashes** (defs point to FastECU / EcuFlash). Plug-in does the `0x5AA5` sum **only**: ignores the validity markers (`0x5555`@`0x6000`, `0xAAAA`@`0x1FFFF2`, word `0x006C` = word `0x6010`) and the CVN. `tools/checksum.py verify` *reports* the markers but never edits them. No diff/whitelist guard. `FA20Sum16` is Jengacat's own code, not independently verified. | **Partially** |
| **B** descriptor resolver (plan **S0**) | Selects the def by matching the ROM's internal ID string (`LF79103P` @ `0x37C51`) to `<romid>`; out-of-range address → "address out of bounds" popup and the table is dropped; scale expression must round-trip the value 5 within 0.001; cells clamp to the storage-type range; checksum validated on open. | Does **not** verify an address holds the right table, check overlaps, table-vs-ROM structure, or file size. The ID-string match is the only wrong-ROM guard (the defs warn a mismatched def "corrupts the calibration"). | **Partially** — S0 stays open |
| **C** limp-home / failsafe docs | The defs/guide (not RomRaider code) document per-DTC *Enabled* + *Fail-Safe* cells, the Fail-Safe Rev Limit tables (6,100 rpm for rail-pressure and injector-driver faults, with hysteresis), limp throttle caps (fuel-pressure and injector-circuit faults) and a P0088 fuel-system fail-safe flag. | **No state-machine or flag-level description.** The guide itself calls the DTC-to-limit bit mapping "inferred" and a second fault-latched cut source "probably limp mode, not in the definition". | **Shallowly** |

*Independent spot-check done while scoping (read-only, stock bin `815a18b5…d9dab`):* the big-endian 16-bit word sum over
`0x6000`–`0x1FFFFF` (correction word `0xDE0B` @ `0x1FFFFE` included) is `0x5AA5`; word `0x6000` = `0x5555`; word
`0x1FFFF2` = `0xAAAA`; word `0x006C` = word `0x6010` = `0x0504`; the ID string `LF79103P` is at `0x37C51`. So the stock image
satisfies every marker the tools check — that confirms the *arithmetic* of `FA20Sum16`/`checksum.py` on this image, **not** that the
ECU's own boot check (`0x000C54`) matches them. Minor doc inconsistency noticed: the `FA20Sum16` header and one line of
`checksum.py` quote `0x27FFF2` / `0x31CC` / `0x095A3A` for other (FA24 / earlier FA20) images; the LF79103P value is `0x1FFFF2`.

#### WS1 — Write/edit pipeline (modify a map → recompute checksum → flashable `.bin`) — *the linchpin*

- **Reuse:** `tools/checksum.py` (verify; reports sum + markers); `FA20Sum16` algorithm (re-implement/cross-check, don't trust);
  Jengacat's defs for table addresses/scales (`LF79103P_table_map.csv`); RomRaider as an *optional* GUI editor; FastECU / EcuFlash
  for the flash itself (out of scope for us to write).
- **Build:** (1) a small, scriptable CLI/library: load stock bin → apply an explicit **edit list** (table name/address + new
  values, engineering units ↔ raw via the def scale) → write output. (2) **Byte whitelist + diff report**: the output may differ from
  stock *only* inside the declared table byte ranges plus the correction word `0x1FFFFE`; anything else aborts (this is the guard
  RomRaider lacks). (3) Checksum recompute + marker re-assertion (`0x5555`, `0xAAAA`, `0x006C`=`0x6010`, size 2,097,152) with a
  hard fail, never an auto-edit of markers. (4) Round-trip test: no-edit pipeline output must be **byte-identical** to stock;
  one-bit edit changes exactly the cal byte + correction word. (5) **Independent checksum check:** re-derive the rule from the ROM's
  own boot check (`0x000C54`, and the FFF99819 bit-1 consumers) in Capstone + Ghidra, so the checksum is verified against the
  *firmware*, not just against Jengacat's plug-in. (6) A CVN note: establish whether/where the ROM validates a CVN (currently
  unexamined; neither tool handles it).
- **Effort:** core pipeline + whitelist + round-trip tests **~1 person-week**; independent static re-derivation of the boot check
  **~0.5–1 week**; confirming it *in emulation* on the harness (run `0x000C54` on edited vs stock image) **+~1 week** (only after the
  harness steps the boot-check function). Hardware proof is L1 (Matt's hands) — not engineering effort.
- **Dependencies:** none on static clusters for the pipeline itself; WS2 **S0** for *address validation of edits* (v1 can use the
  def addresses with a whitelist + stock-readback check, v2 plugs in the resolver); emulator harness (NOO-15) for the in-emulation
  checksum proof; L0/L1 stock read + round-trip flash for on-vehicle validation (nothing proves the checksum on a car yet).
  **Gate:** per `FLASH_DANGER_RANKING.md` §5, no Tier 1/2 table is *edited for flashing* until its cluster is CONFIRMED —
  the pipeline may be built and tested on harmless/stock-identical edits first.

#### WS2 — Descriptor resolver (plan **S0**)

- **Reuse:** the 1,539-table map (`LF79103P_table_map.csv`, merged from the defs); RomRaider's checks as *baseline sanity only*
  (ID-string match, address in range, scale round-trip, storage clamp); `tools/xref.py`, `tools/track.py`, `tools/near.py`,
  `tools/shdis.py` and `verify_findings.py` (54 checks) as the harness and the regression suite; the REA fork (`rea-headerless/`)
  for Ghidra-side symbol/descriptor import.
- **Build:** the actual S0 chain — *data address → descriptor (type, dims, axis pointers, scale) → loading sites (code that
  references the descriptor) → lookup routine → axis/output RAM* — as a tool that, for any table: (1) confirms the address is the
  start of a descriptor-referenced object, not an arbitrary offset; (2) checks axis length/stride/type against the def and the
  bytes (table-vs-ROM structure), table overlaps, and total size; (3) emits a per-table verdict (`VERIFIED / MISMATCH /
  UNRESOLVED`) consumed by WS1 before any edit; (4) a regression test reproducing the 54 `verify_findings.py` checks and the four
  Base Timing descriptor pointers (`0x1000C`–`0x1042C` maps). Pointer-relative / computed descriptor references will need the
  Ghidra harness; treat those as `UNRESOLVED`, not guessed.
- **Effort:** **~2–3 person-weeks** to first useful version covering the descriptor types the 107-item plan touches (high
  uncertainty; honest range 2–5 weeks, because many loaders are indirect); incremental coverage afterwards. It is a *prerequisite*
  for most STATIC clusters (nearly every plan item says "Depends on: S0"), so this effort also pays down the validation backlog.
- **Dependencies:** static results (SCALE255, EGRVSS, CAM, BASETIMING already give worked examples to validate against);
  emulator harness (NOO-15) for pointer-relative writers/loads the Capstone pass cannot resolve; no live logging needed. Feeds WS1
  (edit validation) and the remaining STATIC clusters.

#### WS3 — Limp-home / failsafe behavior documentation

- **Reuse:** Jengacat's defs/guide for the *parameter-level* behavior (DTC enable/fail-safe cells, Fail-Safe Rev Limit tables with
  6,100 rpm for rail-pressure / injector-driver faults and hysteresis, limp throttle caps, P0088 flag); our `can_diag.md` (DTC-enable
  bitmap `0x4CA70`, fail-safe bitmap `0x632F0`, shared flag `0xFFF893A0` — bit layout, setters and readers confirmed); the
  NOO-11 rev-limit fault selector decode (min of active fault limits, no-fault = `0xFFFF`).
- **Build:** the **mechanism-level** document RomRaider/the guide lack: (1) DTC → fail-safe-bit → consumer map (which fault sets
  which bit, which consumers read `0xFFF893A0`, what each does: rev limit, throttle cap, boost/torque limit, fuel cut); (2) the
  plausibility state machine and the EGR-enable state machine (clusters FAILSAFE/MONITOR/EGRREQ); (3) the *second fault-latched cut
  source* the guide mentions but does not define; (4) entry/exit conditions and hysteresis per limp mode; (5) a "what a bad
  edit trips" table tying each calibration table to the limp mode it can provoke — feeds `FLASH_DANGER_RANKING.md`. Every claim
  tagged STATIC / EMULATOR-observed / LIVE-needed and marked *inferred* until proven; no copying "inferred" mappings as fact.
- **Effort:** **~3–5 person-weeks, open-ended** (the state machines are the hard part; some limp behavior can only be
  *observed* by provoking faults, which we will not do on a car without a separate, signed-off protocol). The documentation
  skeleton and the parameter-level merge are ~0.5 week and can start now.
- **Dependencies:** **static + emulator, hard-gated:** finish FAILSAFE/MONITOR/EGRREQ static clusters (partial now); the Ghidra
  harness (NOO-15) to execute the fail-safe flag writers with forced inputs and watch `0xFFF893A0` transitions; WS2 S0 to map
  limit tables to their consumers; LIVE only for confirming real limp entry thresholds (and only read-only logging).

#### Sequencing & critical path

1. **WS1 core now** (checksum + whitelist + round-trip) — no dependencies, immediate safety value, unblocks everything that
   ever produces a flashable file. Run the independent `0x000C54` static re-derivation in parallel.
2. **WS2 / S0 next** — longest pole and the prerequisite for most STATIC clusters and for WS1's address validation; use the harness
   for indirect descriptors. Start with the Base Timing descriptors (already byte-verified) as the first regression anchor.
3. **WS3 docs** — skeleton + parameter-level merge immediately; mechanism-level content **gated on** static FAILSAFE/MONITOR/EGRREQ
   and the harness (NOO-15) being able to step the fail-safe code.
4. **Joins:** WS1-in-emulation (harness) → L0/L1 hardware proof (stock read + round-trip flash, Matt's hands) → only then any
   edited-calibration flash. **Critical path: harness → S0 (indirect descriptors) → FAILSAFE mechanism → first Tier 2 edit; WS1
   core is off the critical path but is the gate to any flash.** Rough total to an *edit-ready, validated* toolchain: ~4–6 weeks
   elapsed with WS1 and WS2 overlapped; WS3 continues beyond that.

## 8. How to read the confidence labels

Confirmed = byte-for-byte reproduced; High/Medium/Low as defined in `FINDINGS.md`; Unknown = not established.
The RCAN pass additionally marks each row *machine-checked* (against the manual) or *hand-verified* (disassembly read).

## 9. How to update this file (rules for whoever appends)

1. After **every** significant static-cluster result: (a) set that cluster's row in §4 (Status + Confidence +
   Evidence/notes), (b) add an entry to §4.1 using the template, (c) add a line to §3, (d) update the header date
   and the "Landed"/"In flight" bullets in §1, (e) commit with a message naming the cluster, e.g.
   `LF79103P: validation - SCALE255 CONFIRMED (High)`.
2. Never mark CONFIRMED without the two-disassembler check and a `verify_findings.py` assertion; use
   UNDECIDABLE-STATIC and say exactly what is missing.
3. If a result changes the danger ranking, edit `FLASH_DANGER_RANKING.md` in the same commit.
4. Keep the table of documents (§2) in step with files added to `Findings/LF79103P/`.
