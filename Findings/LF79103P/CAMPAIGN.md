# LF79103P — campaign status (living document)

> **Status as of 2026-12-03 (EGR protection-consumer paths CONFIRMED; EGRREQ effective /255 normalization CONFIRMED and remaining physical identities UNDECIDABLE-STATIC; EGRGATE, EGRREQ / U-03 path and EGRVSS / D-17 two-tool + emulator CONFIRMED; FILM / G-02, PEDAL / D-62 and AXISSRC / D-56 CONFIRMED; GKWH / D-66 quantity and CRUISE_MAX role CONFIRMED; ATCVT / G-19 REFUTED; VDC / D-65 UNDECIDABLE-STATIC; DAM / D-61, MONITOR, CAT / D-20, TIPIN / D-35 latent role and DASHPOT / D-57,D-58 CONFIRMED; PEDALLIM / U-01 component contracts proven, full wording UNDECIDABLE-STATIC; SCALE255 per-table split remains UNDECIDABLE-STATIC; GKWH absolute scale remains UNDECIDABLE-STATIC; D-34 warm-up Y axis identified; see §3 for the latest commits).** Earlier status as of 4:30 AM ET: Reflects branch `ecu-findings-lf79103p` through commit `aa3de38`
> (FUEL_ROLE aggregator → injector-pulse link found; fuel-cut sources and the engine-state machine; S0 request rows; before
> that WS3 dependencies, integrity checks, writer hunts, SCALE255/CAM; see §3) plus the commit that adds this note. Draft PR **#1** (open, `ecu-findings-lf79103p` → `main`, on the
> `mago0` fork only; no upstream PR) — *"ECU findings LF79103P: open-questions plan, scope decisions, Ghidra emulator pre-check"*.
> **Static-cluster validation: IN PROGRESS.** **BASETIMING, FAILSAFE, SCALE255, CAM, EGRVSS, EGRREQ and EGRGATE meet the plan's standard for their stated claims**
> (Ghidra SLEIGH + Capstone cross-decode with 0 mismatches, `verify_findings.py` assertions with 0 failures, plus emulator
> evidence specs); FUEL_ROLE is two-tool for the parts traced. See §4 for the evidence and remaining limits of each cluster. Work is split into four workstreams (§7.2). **This file is updated after every significant
> validation result** (see §9); an out-of-date header or table row is a bug.

## 1. Current state

- **P0088 raw routes confirmed:** matched named-P0088 chains prove stock-enabled absolute-high -> `FFF8926A` bit6 and deviation-high -> bit7 (`FAILSAFE_STATE_MACHINE.md` §5.3). The known rail rev-limit input remains bit7, not the code label alone. Units, cadence and physical response remain unproven; all detection/protection cells stay stock.

- **Landed - EGR protection consumers:** P0400 current status directly drives the EGR inhibit independently of Enabled/Fail-Safe masks; P0403 uses an Enabled-filtered contribution to the same group. Both retain separate shared Fail-Safe-mask paths. Reproduced with 18 offline cases / 60 assertions, 1,662 two-tool comparisons and six byte checks; physical delete-case state remains UNDECIDABLE-STATIC.

- **Landed - EGRREQ normalization / input follow-up:** exact shared float constant and stock companion factor establish effective /255 reduction behavior, including rounding. Pedal-delta, temperature conversion, encoded-state and speed-copy computations meet the evidence standard. Unanchored physical units/state labels remain UNDECIDABLE-STATIC with settling read-only logs in §4.1.

- **Landed - EGR protection-doc reconciliation:** `egr_timing_path.md` and the BASETIMING danger row now state the confirmed conditional chain, diagnostic bypass, task freshness and independent pedal-released branch; no risk tier or keep-stock rule relaxed.

- **Landed - EGRGATE (`0x37C0B` bit6):** selects an extra inclusive load condition, 250 fresh / 255 held (`FFF85226`); not a second enable. Two-tool + emulator, 57 assertions; keep stock.

- **Landed - EGRREQ / U-03:** request and multiplier-consumer paths meet the two-tool + emulator standard; 109 consumer/downstream and raw-input assertions plus 20 setter assertions. Stock table remains unchanged; effective /255 normalization is established, while some physical input identities remain open.

- **Landed - EGRVSS / D-17:** minimum/hysteresis now meet the two-tool + emulator standard; six boundary cases, 18 assertions; keep-stock unchanged.

- **Target:** 2017 USDM WRX 6MT, ROM calibration ID **LF79103P**, Renesas **SH72543R** (SH7254R group, SH-2A-FPU,
  big-endian), 2 MiB flash at base 0, 128 KiB RAM `0xFFF80000`–`0xFFF9FFFF`, 3× RCAN-TL1. Stock image SHA-256
  `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab` — **never modified**; all work is read-only
  against the stock bin and against Jengacat's `subaru-dit-defs` (clone @ `2d82d0f`).
- **Goal:** replace the paid Accessport tune with a self-authored, open-source tune, and open the work to the
  tuning community. Free/open-source tools only (Capstone, Ghidra, radare2/rizin).
- **Landed — the RE campaign (initial index, up to `44cd7e4`):** reset/exception vector table (reset PC `0xE8`,
  SP `0xFFFA0000`, `main` at `0xCA0`); memory map; **10,528 functions**; strings (only 3 real ones); the
  **EGR-timing path** (base-timing selector `FUN_000D1924` keyed on `0xFFF8ADD1` bit7; "EGR Enable forces EGR-off
  maps" now **CONFIRMED statically** in §4, medium-high, single tool, with three caveats); CAN/diagnostics (DTC-enable bitmap `0x4CA70`, fail-safe bitmap `0x632F0`, shared flag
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
- **Landed — static validation rounds 1–2 (Capstone-only, 2026-12-01):** SCALE255 **REFUTED** as "all three cranking
  multipliers are /255" (error &lt; 1%; per-table /255-vs-/256 split **UNDECIDABLE-STATIC**); EGRVSS **CONFIRMED**;
  BASETIMING forcing **CONFIRMED** (medium-high, three caveats); FAILSAFE claim that selector `0xD09BC` is driven by
  `FFF893A0` **REFUTED**, and `FFF892DA` bit2 has no setter in the known evaluator; global stock activation of `0x107D4` is unproven; FUEL_ROLE aggregator traced but the
  final hop to injector pulse `FFF8C772` is **UNDECIDABLE-STATIC**. CAM blends confirmed as linear u16/65535 weights;
  1×/2× is a discrete flag (writer still open). Details in §4 / §4.1.
- **Landed — emulator harness (`a280462`):** Ghidra headless P-code harness in `emu/` (hash-guarded import, spec-driven
  function emulation, self-tests incl. reset `0xE8` → `main` `0xCA0`); SLEIGH-vs-Capstone cross-decode tool; BASETIMING
  (34 emulator assertions) and FAILSAFE (24) evidence; ROM-wide delay-slot resolution (no real delay-slot PC-relative load
  exists; the harness halts if it ever executes one). **Tool pair decision:** radare2 cannot decode this image as an
  independent SH-2A decoder, so the two-disassembler standard is met by **Ghidra SLEIGH + Capstone**.
- **Landed — harness round 2 (`f802e80`, `9c60bbe`):** ROM-wide Ghidra decompiler scan (`LF79DecompScan.java`) found the
  CAM 1×/2× flag writer (`FFF8AE6E` bit7, `bst.b` at `0x120C46`, latch `FUN_0012A5EC`) and the FUEL_ROLE final hop
  (`FFF8C772` = low half of `FFF8C770`); SCALE255 and CAM cross-decoded and emulated (§4.1). New: the CAM parent starts at
  `0x16203C`, which was missing from `data/functions.csv` (added 2026-12-02); `FUN_000D8054` runs past its catalogued end `0xD828C` to `0xD8590`;
  Capstone mis-decodes the 32-bit `FMOV @(disp12,Rn)` forms as `fmov.d` because it ignores FPSCR.SZ (firmware runs SZ = 0).
- **Landed — writer hunts (`2d80d82`):** EGRREQ `FFF8B05E` bit5 setter (`0x146C04`); BASETIMING task gates `FFF8938A`
  bit7 (`0x1E25A8`) and `FFF892DB` bit6 (`FUN_0008B9C4` and two siblings); `FFF99846` bit1 setter **not found** (§4.1).
  387 functions missing from `data/functions.csv` were created for the scans (`LF79AddFunctions.java`).
- **Landed — firmware integrity checks (`b0b0699`):** the boot routine `0x000C54` is a marker check only (word `0x6000` ==
  `0x5555`, word `0x1FFFF2` == `0xAAAA`, word `0x006C` == word `0x6010`; `FFF99819` bit1 = fail). FA20Sum16 (u16 sum over
  `0x6000`–`0x1FFFFF` == `0x5AA5`, expected value read from `0x1FFFE0`) is checked by the application background task
  `FUN_000A4C0C` (`FFF99819` bit6 / `FFF8A792` bit0 = fail) and by the diagnostic RoutineControl handler `0x319E`
  (response `0x71` / `0x7F 0x31 0x22`); `0xC52D2` applies the same sum to a downloaded range. In emulation, stock and the
  WS1 pipeline's `no_edit` and `one_cell_test_edit` outputs pass all three; the edit without its correction word fails both
  sums (`emu/specs/checksum_proof.spec`, 38 assertions; images built in memory, no `.bin` written). The rule the pipeline
  implements matches the firmware's own checks. Not covered: the CVN (computed by `FUN_00078C0C`, see `CVN_NOTE.md`; `0x78C04` is a literal-pool word) and
  any check run only by the bootloader during reflash.
- **Landed — WS3 dependencies (`2b502d9`):** the EGR-enable permit `FUN_0010A02C` is fully mapped (§4.1); the only
  reader of `FFF893A0` bit0 leads to the cam flags (`FFF8919E` bit0 forces `FFF8AE69` bit3 off). The "second fault-latched
  cut source" and a distinct plausibility state machine were not found in this pass.
- **Landed — FUEL_ROLE link and fuel-cut sources (`5014121`, `aa3de38`):** aggregator total `FFF8B5D0` reaches the injector
  pulse `FFF8C772` through `B6DE` → `B6E6` → `C720` (running state) → `C750` → `C770`; the final stage zeroes the pulse on
  `FFF8ABFD` bit3 or `FFF8AC04` bit7 (§4.1).
- **Landed — FILM / G-02 (`920f737`):** Transient Fuel Film Target `0x3D0A6` **CONFIRMED**: a rise adds the difference
  to each cylinder's fuel term `FFF8C8A4` → `C720`, which then decays ×0.985 per injection of that cylinder; falls never
  remove fuel in stock. The decay tables `0x3CFBB`, `0x3D00B`, `0x3CFFB` are not in the definitions (§4.1).
- **Landed — D-34 warm-up Y axis (`6e1f2f8`):** `FFF8ABB6` is engine load in % (integer part of the Base Timing load
  `FFF8B3E6`, 100 % = 1.293 g/rev), matching the definitions' "Engine Load"; its air input `FFF8C910` is g/min × 1280 (speed-density model, `1bbb98a`).
- **Landed — PEDAL / D-62 (`9c1f88e`):** Accelerator Pedal Scaling `0x62AA6` **CONFIRMED**: it shapes both pedal sensors,
  and sensor 1's result is the pedal input of all Requested Torque maps (§4.1).
- **Landed — AXISSRC / D-56 (`da33645`):** the TGV-closed decay delay's X input is the sibling's coolant variable `FFF88DD6`
  (coolant latched by `FUN_0008C814`) (§4.1).
- **Landed — GKWH / D-66 (`5ef80fa`):** the gear-advice map is fuel per unit energy, compared between gears at equal
  power (quantity CONFIRMED); its x/32 g/kWh scale is plausible but not fixed by the code (§4.1).
- **Landed — CRUISE_MAX / D-67 … D-72 (`c8d66d6`):** table choice by units / option / alternate flags confirmed; the value is an
  upper bound tested against cruise vehicle speed; what exceeding it does is not yet traced (§4.1).
- **Landed — ATCVT / G-19 (`d3594d8`):** the AT/CVT in-Drive idle target is **not** coded off on this manual ROM; a runtime
  gate plus an undefined calibration bit select it (§4.1).
- **Landed — VDC / D-65 (`990a7f5`):** the correction's input is a torque gap from a CAN-received request byte and the engine
  torque estimate; which CAN frame carries the request is open (needs the RCAN buffer-to-ID map) (§4.1).
- **Landed - DAM / D-61:** the FLKC-cell gain enters the signed state-8 DAM update with physical gain
  `raw * 90 / 16777216` per step count; 40 emulator cases / 160 assertions, two-tool decode and byte assertions (§4.1).
- **Landed - MONITOR / D-63, D-64, G-15..G-18:** the independent model comparisons, persistence/arming gates,
  P0606 diagnostic dispatch and current-fault/fail-safe request are reproduced end-to-end (33 emulator cases / 103 assertions;
  11,819 two-tool comparisons, 0 mismatches). Keep paired tables and the newly identified monitor thresholds stock (§4.1).
- **Landed - CAT / D-20:** readiness-time lookup, old-count threshold, flag `FFF8AE18` bit5 and its mode/delay/spark/fuel
  event consumers are confirmed (30 emulator cases / 100 assertions, 3,035 recursively reachable two-tool instructions,
  0 mismatches). Role and raw counts are proven; no claim of an immediate physical heat output (§4.1).
- **Landed - TIPIN / D-35:** positive opening/model-flow change predicates and latent RPM scaling are confirmed;
  the identified stock arm path cannot newly arm from reset (`0x3D156` = `0xFF` makes its unsigned compare impossible).
  288 emulator cases / 897 assertions, 1,877 reachable two-tool instructions, 0 mismatches; scope and reset proof in §4.1.
- **Landed - DASHPOT / D-57,D-58:** falling feedback-enable edge captures prior bounded feedback plus residual,
  then calibrated release and signed /255 bounds act relative to that captured reference. Not a pure-integral claim.
  30 cases / 104 assertions, 4,900 reachable two-tool instructions, 0 mismatches; source/sink and freeze limits in §4.1.
- **Landed - PEDALLIM / U-01:** two bit-7 component effects are proven: timer/request inhibition into a numeric
  request cap, and selection of a neutral auxiliary boost factor (already neutral after the stock producer).
  The full three-limit wording is **UNDECIDABLE-STATIC** because its unnamed limits are not identified by the source.
  623 cases / 1,887 assertions, 6,107 reachable two-tool instructions, 0 mismatches; switch remains keep-stock.
- **Landed - SCALE255 final split check:** composite constants and exact stock blend are established, but assigning
  /255 to a particular table remains **UNDECIDABLE-STATIC** in the inspected consumers. An aggregate pulse measurement
  alone cannot resolve a factor-label exchange; it needs independent per-factor unity provenance.
  18 stock-only cases / 54 assertions, 1,519 reachable two-tool instructions, 0 mismatches; §4.1 records the bounded attempt.
- **Landed - GKWH final absolute-scale check:** no independent anchor fixes the map's x/32 = g/kWh interpretation
  within the inspected descriptor/helper/consumer boundary. Quantity/gear-advice role retained; absolute scale stays
  **UNDECIDABLE-STATIC**. Fresh 21 assertions; 993 reachable decoded records, 0 unclassified mismatches and five explicit
  floating-mode differences (not raw agreement); §4.1 records the boundary and settling evidence.
- **Next higher-ranked protection gap resolved in software:** fail-safe rail targets `0x49DB4` / `0x49DB2` now have
  scalar-read, flag-selection and output proofs: 70 stock-only cases / 152 assertions, 3,007 compared records,
  zero mismatches and six byte checks. The equal stock words are distinguished by native read paths. Both targets
  and the inactive post-selector override controls stay stock; physical pressure response is not claimed.
- **Next Tier 2 static gap resolved at the software-component boundary:** the stock limp-throttle curves
  `0x1078C` / `0x107AC` now have main/model selector and numeric-limit proofs: 188 stock-only cases / 526 assertions,
  4,462 compared records, zero mismatches, eight byte checks. Injector-aggregate retention and pressure-aggregate
  recomputation are distinguished. The curves and shared conversion words remain keep-stock; no actuator guarantee.
- **Requested writer-hunt follow-through completed:** the four already identified writers are freshly revalidated:
  CAM `FFF8AE6E` bit7, EGRREQ `FFF8B05E` bit5, `FFF8938A` bit7 and `FFF892DB` bit6. Three stock-only specs give
  39 cases / 119 assertions; 987 two-tool records agree in the stated writer/helper slices. This closes writer identity
  and local code contracts, not unknown physical input meanings or whole-task scheduling. `FFF99846` bit1 remains parked.
- **Requested harness queue completed:** DAM, MONITOR, CAT, TIPIN, DASHPOT, PEDALLIM, SCALE255 split and GKWH absolute
  scale now have recorded results or explicit static limits. This does not close other unstarted S1/S2 items or the
  separate `FFF8ABFD` bit3 latch question. This slice leaves `FFF99846` bit1 parked live-only, without forcing or chasing it.
- **First-flash gates are unchanged:** this is not a car-readiness declaration. Tier 1 / Tier 2 edits still require
  exact-cluster confirmation and all keep-stock protections; unresolved unit/limit claims do not qualify. The L0/L1
  stock round-trip and hardware authorization remain separate requirements. Software evidence cannot replace them.

## 2. Documents

| Document | Covers | Added/updated |
|---|---|---|
| `CAMPAIGN.md` | **This file:** the single living status doc | rewritten 2026-12-01 |
| `FINDINGS.md` | EGR DTCs, 1,539-table map, 21 BASE-inherited tables, how base timing is chosen, what is still unknown | initial |
| `OPEN_QUESTIONS_PLAN.md` | The 107-item plan: hypothesis / method / falsifier per cluster; phases S0–S3, D0–D2, L0–L2; §1.1 delay-slot gate. **Generated** by `tools/gen_open_questions.py` via `tools/regen_open_questions.sh` (pinned subaru-dit-defs `2d82d0f`); item statuses come from `data/open_questions_status.csv` | `b282214`, `730e59d`, `44cd7e4`; status overlay 2026-12-02 |
| `FLASH_DANGER_RANKING.md` | Open unknowns ranked by danger if a modified ROM is flashed now; STATIC vs DYNAMIC | new |
| `tools/write_pipeline/ECU_BENCH_WIRING.md` | 2017 FA20DIT spare ECU: source-checked connector orientation, power/ground/CAN pinout and proposed no-actuator bench harness; not hardware-tested | new |
| `LIVE_LOGGING_PROTOCOLS.md` | Read-only SSM protocols for START / TGV / OCV: warm-up gate, A-B-A, abort criteria, session overlap | new |
| `PROVENANCE.md` | Upstream authors and which of their stated gaps our work covers | `5bf22d4` |
| `vector_table.md` | Reset/exception vector table; **addendum: live table at `0x1F0000`** | updated |
| `memory_map.md` | Flash code bands, calibration block, RAM map, peripheral regions (empirical; the calibration block's true scope is `0x10000`–`0x66000`, see §6) | initial |
| `functions.md` | 10,528 functions (`data/functions.csv`) | initial |
| `strings.md` | The only 3 real strings | initial |
| `egr_timing_path.md` | EGR-Enable → EGR-active flag → base-timing-map path; PROVEN/UNPROVEN verdict | initial |
| `can_diag.md` | CAN band, A-DMAC alias region, DTC/fail-safe bitmaps, shared flag `0xFFF893A0` | updated (pointer to `rcan_registers.md`) |
| `FAILSAFE_STATE_MACHINE.md` | WS3: fail-safe rev limit, `FFF893A0` producers and consumers, DTC-to-flag map, "keep these protections intact" table (`data/failsafe_protected_cells.csv`), open dependencies | new (WS3 skeleton) |
| `CVN_NOTE.md` | WS1: CVN and flash CRC-16 computed at start-up (`FUN_00078C0C`), mode 09 InfoType 06 path, stock values, why the write pipeline only reports them | new (WS1) |
| `S0_DESCRIPTOR_RESOLVER.md` | WS2: S0 descriptor resolver design (data model, verdict rules, harness CSV contract, tests, milestones) and status | new (WS2, M1 done) |
| `rcan_registers.md` | **RCAN-TL1 per-channel register offsets (first pass)**, ROM use of channel A, interrupt vectors | new |
| `LF79103P_table_map.md` / `.csv` | The 1,539-table map merged from the RomRaider defs | initial |
| `data/undocumented_calibration.csv` | Calibration words the code reads that no definition names (role, evidence); not in the table map, so not editable by the write pipeline | new 2026-12-02 |
| `disassembly/` | Capstone SH-2A listings for every cited region (+ `rcan_*.asm`) | updated |
| `data/` | `functions.csv`, `strings.csv`, `open_questions_items.csv`, `open_questions_appendix.csv`, `delay_slot_screen.txt`, `rcan_register_map.csv`, `rcan_accesses.csv`, `rcan_literal_refs.csv`, `s0_verdicts.csv` / `s0_descriptors.csv` / `s0_references.csv` / `s0_routines.csv` / `s0_harness_requests.csv` / `s0_endpoints.csv` / `s0_crosscheck.csv` / `s0_crosscheck_routines.csv` / `s0_false_entries.csv` (WS2, generated by `s0_resolver.py` / `s0_propose.py` / `s0_crosscheck.py`), `danger_tiers.csv`, `keep_stock_cells.csv` (WS1, derived from `FLASH_DANGER_RANKING.md`) | updated |
| `tools/` | `shdis.py`, `memmap.py`, `xref.py`, `near.py`, `track.py`, `verify_findings.py`, `gen_open_questions.py`, `delay_slot_screen.py`, `rcan_scan.py`, `rcan_trace.py`, `write_pipeline/` (WS1 edit pipeline, own README), `s0_resolver.py` / `s0_decode.py` / `s0_routines.py` / `s0_propose.py` / `s0_endpoints.py` / `s0_crosscheck.py` / `s0_false_entries.py` / `s0_ci.sh` / `test_s0_resolver.py` (WS2) | updated |
| `rea-headerless/` | REA 7.0.0 fork (`mago0/rea@sh2a-headerless`) that ingests this headerless SH-2A ROM via Ghidra 12.2; `VALIDATION_STATUS.md` pruned to tuning scope | `e46d509` (fork) |

## 3. Change log (newest first — append here)

| Date | Commit | What |
|---|---|---|
| 2026-12-03 | (this commit) | Align fail-safe/limiter/EGR residual claims with §7.3: stable anchors for the 25 existing gates, exact claim links, bounded live interpretations and source/scale-anchor exceptions. Docs only; evidence requirements, verdicts and policies unchanged |
| 2026-12-03 | (this commit) | Cross-reference integrated DFC_AC/CRUISE_SEL raw S2 contracts in limiter overview, handling matrix and unranked danger overview; retain undecidable physical/seconds boundaries. Docs only; no rank, status or protection-policy change |
| 2026-12-03 | (this commit) | Consistency audit of fail-safe matrix, limiter overview and EGR note: retain bounded P0088/REVCUT/limp/EGR contracts; correct evaluator diagram entry label and replace obsolete keep-stock proposal with the existing danger-overview cross-reference. Docs only; no policy or status change |
| 2026-12-03 | (this commit) | EGR-delete documentation gap fill: distinguish unproven P0400/P0403 monitor detection from integrated status-consumer proof; link stock EGR/DTC cell ledger, keep-stock rules and handling matrix. Docs only; no calibration or protection-policy change |
| 2026-12-03 | (this commit) | Docs-only REVCUT cross-reference: limiter overview/handling matrix link `dfd9fbb`, qualify reset as non-activation RPM<=reset AND MAP<ceiling with activation priority, and distinguish P0088 bit6/bit7 fail-safe routes; physical fuel return/cut duration remain UNDECIDABLE-STATIC |
| 2026-12-03 | This START consumer commit | Bound the static prerequisite to primary raw-consumer selection: distinct AC9A/AC9B inputs, cranking defaults, ASE capture/retention and initial-idle Y binding. 31 cases / 114 assertions, 1,661 two-tool records, eight byte checks. Producer and physical scenario names remain unproven; D2 and all 12 item statuses unchanged. |
| 2026-12-03 | This REVCUT commit | Prove stock absolute reset/activation/MAP predicate, equal-word source identity, numeric candidate replacement and native caller sequences: 69 cases / 274 assertions, 2,610 two-tool records, eight byte checks. Raw hold-band direction is bounded; injector return, cadence and physical cut-per-bounce remain unproven. No tuning authorization. |
| 2026-12-03 | This P0088 commit | Close raw high/deviation threshold, qualification, hysteresis/count and named diagnostic binding: 45 cases / 211 assertions, 3,562 two-tool records, nine byte checks. Same P0088 code has distinct absolute/deviation protection routes; units/cadence/physical response unproven. Keep stock. |
| 2026-12-03 | (this commit) | Docs-only rail-target cross-references against integrated `f1b86fe` / original `ec92d1a`: A/B predicates, raw replacement/output and physical/B-liveness limits linked in the EGR handling matrix, DTC map and timing notes; old bit2 lifetime wording bounded to the known evaluator |
| 2026-12-03 | `278efa3` | Docs-only P0088 audit: qualify rev-limit table, handling/DTC map, diagrams and danger overview by the proven bit7 predicate; mark absolute-high/deviation-high routing pending integrated threshold proof; no protection changes |
| 2026-12-03 | This rail-target commit (`LF79103P: validate stock fail-safe rail targets`) | Resolve the next Tier 2 defs-only pair ahead of REVCUT: actual 892DA bit1/bit2 predicates, A/B native reads, unsigned minimum/tie selection, healthy-path controls and evaluator lifetime. 70 cases / 152 assertions, 3,007 two-tool records, 0 mismatches, 6 byte checks. Stock post-selector override mode/bounds protected; no physical pressure guarantee. |
| 2026-12-03 | (this commit) | Docs-only cross-reference review against `feb6fb2`: EGR handling matrix and timing notes link the stock limp-cap contracts; DTC-map evidence separates proven selectors/ceilings from DEFS-only DTC attribution; resolved cap consumers removed from the open-dependency wording; no protection or code changes |
| 2026-12-03 | This limp-cap commit (`LF79103P: validate stock fail-safe throttle caps`) | Resolve the next Tier 2 defs-only protection gap: real main/model fault selectors, 16-point interpolation, converted-baseline ceilings and evaluator lifetime controls. 188 stock-only cases / 526 assertions, 4,462 two-tool records, 0 mismatches, 8 byte checks. All protective cells remain stock; physical actuator response is not claimed. |
| 2026-12-03 | This writer-audit commit (`LF79103P: revalidate four pointer-relative writers`) | Reproduce CAM/EGR writer proofs, add dirty-request clears and durable raw task-gate boundary/retention controls; 39 stock-only cases / 119 assertions, 987 compared records, 0 mismatches. Remove stale living writer assignments; auth state remains parked, no ROM/catalog changes. |
| 2026-12-03 | This GKWH result commit (`LF79103P: validation - GKWH absolute scale remains UNDECIDABLE-STATIC`) | Finite descriptor/helper/consumer attempt finds raw cell encoding and proportional margins, not a mass/energy unit anchor. Fresh 21 stock assertions; 993 reachable decoded records, 0 unclassified mismatches plus 5 explicit mode differences; 5 scoped checks. Matching metadata, unit-bearing software or independently calibrated fuel-rate/power data needed. |
| 2026-12-03 | This normalization result commit (`LF79103P: validation - SCALE255 split remains UNDECIDABLE-STATIC`) | Finite caller/producer/reference/branch check finds no independent per-factor unity anchor; exact saturating blend endpoint and composite float constants verified; 54 stock-only assertions, 1,519 comparisons, 4 byte checks. Aggregate injector output alone cannot assign commuting normalization labels. |
| 2026-12-02 | This PEDALLIM result commit (`LF79103P: validation - PEDALLIM components proven, wording UNDECIDABLE-STATIC`) | Actual mask-80 and mask-08 readers separated; bit-7 request gate, mode-19 numeric cap and factory-neutral boost chain proven; full unnamed-three-limit wording remains underidentified; 1,887 assertions, 6,107 comparisons, 8 checks; switch and undefined scalars keep-stock |
| 2026-12-03 | `5f99188` | EGR-delete protection-handling matrix and per-question UNDECIDABLE-STATIC settling logs; corrected P0400/P0403 Enabled versus Fail-Safe interactions; EGR-enable/gate cells and keep-stock rules remain distinct and unchanged |
| 2026-12-03 | `6b360a2` | EGR protection-consumer evidence: P0400 direct inhibit, P0403 Enabled-filtered contribution and independent shared mask; `egr_delete_protections.spec` 18 cases / 60 assertions, 1,662 cross-decodes with 0 mismatches, 6 byte checks; stock file untouched |
| 2026-12-02 | This DASHPOT result commit (`LF79103P: validation - DASHPOT / D-57,D-58 CONFIRMED`) | Falling-edge capture of bounded feedback plus residual, calibrated signed release, /255 limits against a held reference, source/sink ordering and air-request continuity controls; 104 assertions, 4,900 two-tool instructions, 8 byte checks; undefined absolute capture bounds keep-stock |
| 2026-12-02 | This TIPIN result commit (`LF79103P: validation - TIPIN / D-35 latent role CONFIRMED`) | Opening/model-flow change predicates, x/128 RPM gain and output hold proven; identified stock new-arm path blocked by unsigned compare against FFFFFFFF; real-reset proof and all 256 context bytes tested; 897 assertions, 1,877 two-tool instructions, 8 byte checks; undefined calibration keep-stock |
| 2026-12-02 | `b229829` | EGRREQ normalization and bounded input identities: exact K, fixed 255 companion, /255-vs-/256 discriminating case; 29 added stock-only emulator cases / 59 assertions, 2,300 cross-decodes with 0 mismatches, 8 byte checks; unresolved physical labels/units marked UNDECIDABLE-STATIC with settling logs |
| 2026-12-02 | This CAT result commit (`LF79103P: validation - CAT / D-20 CONFIRMED`) | Readiness timer -> bit5 -> mode/delay/spark/fuel event consumers; 100 emulator assertions, two recursive walks agree on 3,035 instructions, 0 decode mismatches, 6 byte checks; literal-pool exclusion recorded; CAT ranked Tier 3 |
| 2026-12-02 | This MONITOR result commit (`LF79103P: validation - MONITOR CONFIRMED`) | Six monitor copies and four main/model comparison channels; mismatch to P0606 current status and shared fail-safe request; 103 emulator assertions, 11,819 two-tool comparisons, 8 byte checks; monitor thresholds added to undocumented keep-stock calibration |
| 2026-12-02 | `405659d` | Reconciled EGR timing/protection docs and BASETIMING risk row with conditional proof; fresh 4,363-instruction Ghidra/Capstone comparison, 0 mismatches; nine emulator specs green; keep-stock unchanged |
| 2026-12-02 | `ed512c5` | EGRGATE `0x37C0B` bit6 CONFIRMED: load-gate boundaries and hysteresis, enable-off and diagnostic bypass (`egr_gate_selector.spec`, 57 assertions); 1,135 two-tool comparisons, 0 mismatches; 5 byte checks; keep-stock unchanged |
| 2026-12-02 | `337a0ac` | EGRREQ / U-03 request + consumer path CONFIRMED: 1,751 instructions, 0 mismatches; 50 new consumer/downstream + 20 existing setter assertions; 7 consumer byte checks; keep-stock table range recorded |
| 2026-12-02 | `8e74893` | EGRVSS / D-17 meets evidence standard: speed 0/1/2 with fresh/held latch, `egrvss_d17.spec` (18 assertions); Ghidra + Capstone 1,135 instructions, 0 mismatches; 5 byte checks; keep-stock unchanged |
| 2026-12-02 | This DAM result commit (`LF79103P: validation - DAM / D-61 CONFIRMED`) | Cell-indexed signed DAM step gain and unit confirmed; 40 emulator cases / 160 assertions, 1,329 two-tool comparisons with 0 mismatches, 8 byte assertions; plan overlay; Tier 1 risk retained |
| 2026-12-02 | `990a7f5` | §4 / §4.1: VDC / D-65 **UNDECIDABLE-STATIC**: input is a torque gap (CAN-received byte request − torque estimate `FFF8BA9C`), but the frame's CAN ID is not mapped; plan's expected `FFF8B470` path is not on the chain; `emu/specs/vdc_d65.spec` (12), 4 `verify_findings.py` assertions; plan overlay |
| 2026-12-02 | `d3594d8` | §4 / §4.1: ATCVT / G-19 **REFUTED** as coded off on manual cars (runtime gate; undefined cal `0x2ADE5` bit1 enables it on this ROM), frequency **UNDECIDABLE-STATIC**; `emu/specs/atcvt_g19.spec` (18), 3 `verify_findings.py` assertions; `0x2ADE5` undocumented; plan overlay |
| 2026-12-02 | `c8d66d6` | §4 / §4.1: CRUISE_MAX / D-67..D-72 selection, units and upper-bound role **CONFIRMED**, effect when exceeded **UNDECIDABLE-STATIC**; `emu/specs/cruise_max_d67_d72.spec` (23), 5 `verify_findings.py` assertions; plan status overlay |
| 2026-12-02 | `72b794f` | `tools/regen_open_questions.sh`: reproducible plan regeneration (read-only clone of subaru-dit-defs into gitignored `build/`, pinned `2d82d0f`, `--check` mode); README and §9 rule 1 |
| 2026-12-02 | `7469fd2` | §4 CAM row status set to CONFIRMED to match §1 and its §4.1 evidence (`f802e80`, `9c60bbe`); `0x333D0` (`FUN_0012C190`, K = 327.5 where R = 287) added to `data/undocumented_calibration.csv`, `warmup_axes.spec` +1 case; plan overlay regenerated |
| 2026-12-02 | `5ef80fa` | §4 / §4.1: GKWH / D-66 quantity **CONFIRMED**, scale **UNDECIDABLE-STATIC**: gear advice compares the map at equal power between gears (fuel per unit energy); undefined margins `0x3F906` / `0x3F908`; `emu/specs/gkwh_d66.spec` (21), 4 `verify_findings.py` assertions; plan status overlay |
| 2026-12-02 | `da33645` | §4 / §4.1: AXISSRC / D-56 **CONFIRMED** (High): same X input as the sibling, coolant latched in `FFF88DD6`; `emu/specs/axissrc_d56.spec` (14), 5 `verify_findings.py` assertions; plan status overlay |
| 2026-12-02 | `9c1f88e` | §4 / §4.1: PEDAL / D-62 **CONFIRMED** (High): `0x62AA6` shapes both pedal sensors; sensor 1's result is the Requested Torque pedal input `FFF88DEE`; `emu/specs/pedal_d62.spec` (37), 5 `verify_findings.py` assertions; plan status overlay, `FLASH_DANGER_RANKING.md` PEDAL row |
| 2026-12-02 | `1bbb98a` | D-34 load question closed: `FFF8C910` = air g/min × 1280 (speed-density `FUN_0012C10C`, R from undefined byte `0x333CC`); `warmup_axes.spec` 23 assertions; `0x333CC` added to `data/undocumented_calibration.csv` |
| 2026-12-02 | `1f7a445` | `OPEN_QUESTIONS_PLAN.md` regenerated with a status overlay (`data/open_questions_status.csv`, 107 items from §4 / §5); generator carries the delay-slot result paragraph and writes LF CSVs (a plain re-run reproduces the previous files byte for byte); §9 rule 1 |
| 2026-12-02 | `e74e5a4` | `data/undocumented_calibration.csv`: 9 calibration words the code reads that no definition names (film retention `0x3CFBB` + axes, `0x3D00B`, `0x3CFFB`, film gain `0x3D040`, upper limit `0x3D050`, scale `0x3D090`, displacement `0x22BE2`); note in `LF79103P_table_map.md`; FILM record names `0x22BDE` as Injector Scaling (defined) |
| 2026-12-02 | `6e1f2f8` | §4 / §4.1: FUEL_ROLE / D-34 warm-up Y axis identified: `FFF8ABB6` = engine load (`FFF8B3E6` >> 8, the Base Timing load; % of 1.293 g/rev); `warmup_axes.spec` +12 assertions, 4 `verify_findings.py` assertions; `FLASH_DANGER_RANKING.md` FUEL_ROLE row |
| 2026-12-02 | `920f737` | §4 / §4.1: FILM / G-02 **CONFIRMED** (High): target rise → difference added per cylinder, decays ×0.985 per injection; decay tables `0x3CFBB`/`0x3D00B`/`0x3CFFB` undefined in the definitions; `emu/specs/film_g02.spec` (52), 11 `verify_findings.py` assertions; `FLASH_DANGER_RANKING.md` FILM row |
| 2026-12-02 | `3b96d3d` | `functions.csv` 7,511 → 7,774: +339 (54 uncatalogued OS task-table entries at `0x1F5B80` incl. `0x1E0D16`, `0x1E0DC4`, `0x1E0F3C`; 285 callees incl. `0x78C0C`), −76 (`0x1E0FAA` delay slot, `0x9EAF4`, and all 74 literal-pool flags, settled in both decoders; 0 left ambiguous). Fresh import, all specs and `verify_findings.py` unchanged. Delay-slot screen unchanged (132 pairs). WS2 hand-off per §9 rule 5 |
| 2026-12-02 | `a231aef` | `functions.csv` 7,492 → 7,511: 21 added (pointer-table starts `0xCEFB0`, `0x10C7FC`, `0x115BCC` holding the Pedal Limits Disable reads, `0x1E15F4`; callees incl. `0x1E7748`), 2 removed (`0x000DB7` odd address, `0x09EAF8` literal word); `0x1E0F3C` not added (runs through false entry `0x1E0FAA`). Fresh import, all specs and `verify_findings.py` unchanged. Delay-slot screen unchanged (132 pairs). WS2 hand-off per §9 rule 5 |
| 2026-12-02 | `391b362` | `functions.csv`: 291 missing function starts added (7,201 → 7,492; `data/functions_added.csv`): call / thunk targets and prologues after padding, bodies identical in Ghidra and Capstone (`tools/find_missing_functions.py`, `LF79Flow.java`). No removals. Fresh import, all specs and `verify_findings.py` unchanged. Delay-slot screen: 132 pairs, conclusion holds. WS2 hand-off per §9 rule 5 |
| 2026-12-02 | `1f4e564` | Fresh Ghidra import on the cleaned seed list: all specs and `verify_findings.py` unchanged. `functions.csv`: 92 more removed (7,293 → 7,201; `data/functions_removed_round4.csv`): 79 chain cases settled by the re-import, 13 apparent-reference entries whose loading instruction is reached by flow in both decoders; 25 kept ambiguous. Delay-slot screen: same 134 pairs, conclusion holds. WS2 hand-off per §9 rule 5 |
| 2026-12-02 | `f5f9d3a` | `functions.csv`: literal-pool rule re-run to a fixpoint (six passes) on the cleaned list, 621 more removed (7,914 → 7,293; `data/functions_removed_round3.csv`); 150 flagged entries kept as ambiguous. Delay-slot screen regenerated: same 134 pairs, same verdicts, conclusion holds. WS2 hand-off per §9 rule 5 |
| 2026-12-02 | `8467284`, `1e2b850`, `815794b` | `functions.csv`: 188 more false entries removed (7,914); `0x8A0F4` is the tail of `FUN_00089DB8`; `0x45E6A` verdict superseded by WS2. Delay-slot screen regenerated, conclusion unchanged. §9 rule 5 (functions.csv → WS2 regenerate). Harness FPU now models the ECU's round-to-zero / DN mode for `fadd`/`fsub`/`fmul`/`fdiv`/`float`; FPSCR exception bits and `ftrc` saturation remain a known limitation |
| 2026-12-02 | (this commit) | WS2 S0 round 5: `data/s0_false_entries.csv` (false `functions.csv` entries with containing function, for the harness: 447 before `0438473`, 191 after); decode without false seeds; `0x45E6A` VERIFIED statically (branch target `0x16A8B8`; contradicts the round 2 harness note, which used a misaligned linear decode); region soundness fix (one wrong static reference at `0xAFF64` retracted; T11 now checks static claims against the emulator); 1,539 of 1,539 VERIFIED on the fixed `functions.csv`; Accelerator Pedal Scaling read through two axis copies; `delay_slot_screen.py` per-function extents affected (see S0 doc) |
| 2026-12-02 | `0438473` | `functions.csv`: 2,427 literal-pool words removed (10,529 → 8,102; list `data/functions_removed_literal_pool.csv`), incl. WS2's `0xD828C`/`0xD8290`/`0xD8294`. Earlier harness citations of pool words corrected (`0x8FF5C`, `0x8A5A4`, `0x9D7D4`, `0x78C04`); two spec entries moved to real starts (`0xAFD74` → `0xAFB10`, `0xDDE18` → `0xDDE20`) |
| 2026-12-02 | `5cd4be3` | Vector table `0x1F0000` parsed: 489 entries (indexes 0–488); from `0x1F07A4` the bytes are handler trampolines, not entries. 44 non-default vectors → 44 handlers, each run after boot: none writes `FFF99846` (earlier run had included 23 non-entries) |
| 2026-12-02 | `eea4c01` | Self-check behind task `0x1E26E0`: `0xB8B94` is a periodic CPU self-test (register file + FPU), not a fault dump. The 'reset' was a Ghidra SuperH spec bug: `mov.l r15,@-r15` stores the decremented value in SLEIGH (hardware stores the original); `LF79Emu.java` now corrects `mov.x Rn,@-Rn`. Its FPU check (code `0x66`) needs round-to-zero / DN arithmetic that SLEIGH does not model, so it reports a fail only in emulation; the result feeds a debounced fault monitor (`FUN_00189D8C`), not a reset. Flash-safety: independent of calibration (`cpu_selftest.spec`, 3 `verify_findings.py` assertions) |
| 2026-12-02 | (this commit) | WS2 S0 round 4: 52 of 57 emulator-only tables now static + Ghidra cross-checked (exact FPU/system-register effects in the decoder, per-function fixpoint dataflow, function regions over false `functions.csv` entries); `evidence` column (`static+ghidra` / `emulator-only`) in `data/s0_verdicts.csv`; 1,532 static+ghidra, 5 emulator-only (U-02 array members) |
| 2026-12-02 | `a0d1c4b`, `b2c1c34` | All OS tasks found (10 wrapper bodies at `0xB8A54`–`0xB8B74` + table `0x1E926C`) and run after boot; whole-chain fuel to `C750` under stimulus (`stimulus_whole_chain.spec`); final pulse held at 0 by the immobilizer-like cut `FFF8ABFD` bit3 (out of scope); `FFF99846` bit1 not set by any OS task or interrupt handler (`fff99846_isr_search.spec`); `functions.csv` entry `0x08A0F0` → `0x08A0F4` (WS2: S0 outputs regenerate from it) |
| 2026-12-02 | (this commit) | WS2 S0 round 3: harness round 2 ingested (85 rows, 0 disagreements); signatures for 0x1AF974/0x1B0320/0x1B0BE4 (hand), 0x6A74 (implicit uint32 curve), 0x684C (layout B 3D); delay-slot reads (P0088 Rail Pressure High Limit 0x62BB8 and 0x63126 VERIFIED); start-up RAM copy ROM 0x1F09F8 -> RAM 0xFFF84000 derived from FUN_0008A4BC (FFF85A04 = ROM 0x1F23FC); 1,537 of 1,539 VERIFIED, 0 MISMATCH |
| 2026-12-02 | `d872643`, `49f6de4`, `7eb6bed`, `efd7581` | `functions.csv` +`0x16203C` (`0x100FCC` was already catalogued; earlier note corrected). Harness: full boot to the OS idle loop; periodic task loop (the r15 fault came from entering `0x8A0F0`, which starts in a literal pool; real entry `0x8A0F4` is an OS task entry needing the pushed r13/r14/PR frame); `pin` stimulus drives `FFF893FB` 4 → 1 → 2 → 3 (ignition `FFF8A83C`, starter `FFF8A837`, speed `FFF8D432`); fuel still 0 (`C71C` inputs); `FFF99846` not written in any of these runs |
| 2026-12-02 | `75a243e`, `32231fa`, `14c0da8` | Doc fixes (P0400/P0403 Fail-Safe addresses `0x63302`/`0x63348`; can_diag fail-safe compare is offsets 0–102). S0 harness requests round 2: 38 of 40 answered (`data/harness_request_verdicts.csv`, `s0_requests_round2.spec` 47 assertions), 35 rows in `indirect_descriptor_refs.csv`; P0088 limit and rail-pressure sensor max are read in delay slots; RAM `0xFFF84000`–`0xFFF88982` is initialised from ROM `0x1F09F8` by `FUN_0008A4BC`; `0x45E6A` still unreferenced |
| 2026-12-02 | `71b6285` | FUEL_ROLE warm-up axes (`warmup_axes.spec`, 5); `BA58` = ×1.0 in stock; `C71C` writer; `FFF8ABFD` bit3 cut = key-authentication (immobilizer-like) state machine `FUN_0009D418`, recorded as keep-stock |
| 2026-12-02 | (this commit) | WS2 S0 post-M5: 50 harness rows ingested (0 disagreements); DTC enable/fail-safe pairs verified against the code (all 228; plan item U-06); path-sensitive 1D reads, exact clobbers, stack fallback for spilled call targets; 1,500 tables VERIFIED, 0 MISMATCH; `tools/s0_ci.sh` regression runner |
| 2026-12-02 | `5014121`, `aa3de38` + this commit | FUEL_ROLE aggregator → pulse link found (`fuel_role_link.spec`, 20); fuel-cut sources in `FUN_000E3B48` and the engine-state machine `FFF893FB` (`fuel_cut_sources.spec`, 10); §4 FUEL_ROLE row; also fills the WS2 placeholder with `5a3508c` |
| 2026-12-02 | `5a3508c` | WS2 S0 resolver M3 + M5: recursive-descent decode; D-17, D-37, G-01 VERIFIED (1D reads past branches, GBR-relative); axis/output RAM endpoints (`data/s0_endpoints.csv`); Ghidra cross-check (`data/s0_crosscheck*.csv`, 0 disagreements); 7 S0 assertions in `verify_findings.py`; with the harness rows all 105 plan items VERIFIED, 1,201 tables VERIFIED, 0 MISMATCH |
| 2026-12-02 | `360a99f` + this commit | S0 plan-item requests: 5 rows appended to `data/indirect_descriptor_refs.csv` — D-31/D-32/D-33 (`0x1AF974`, descriptors `0x669D4`/`0x669E0`/`0x669EC`; `0x1AF974` still needs an S0 signature), U-02 (`0x72F10` → layout-B `0x7408` at `0xAFF64`; index `FFF8AE6B` bit7 × `FFF8AE8B` == 3 over `0x72EEC`/`0x72EF8`/`0x72F04`/`0x72F10`), D-37 (implicit-axis `0x75CC` with data `0x3DDEE` at `0xFCC54`); `LF79SiteObserver.java` |
| 2026-12-02 | `2b502d9` + this commit | WS3 dependencies: full EGR-enable permit (`egr_permit.spec`, 48 assertions; `0x37C0B` bit6 corrected from "second enable" to gate selector); `FFF893A0` bit0 consumer path to the cam flags (`failsafe_bit0_path.spec`, 8); §7.2 harness row branch is `ecu-findings-lf79103p` |
| 2026-12-02 | `adfa76d` | WS2 S0 resolver M2 + M4: layout B and implicit-axis lookups, 1D/switch widths, 22 hand-reviewed + 89 auto-proposed (unambiguous) routine signatures, harness CSV ingest; 1,129 tables VERIFIED, 0 MISMATCH; 1,008 resolved descriptors point at undefined data (`data/s0_descriptors.csv`, `defined`=0); requests to the harness in `data/s0_harness_requests.csv` |
| 2026-12-02 | `f6359b2` + this commit | `LF79LookupObserver.java`: dynamic lookup observation over all functions; 281 observed (site, descriptor) pairs equal S0's direct references; `data/indirect_descriptor_refs.csv` (S0 §7 contract): 22 new indexed/computed references, 13 of them to tables S0 marks UNRESOLVED (intake/exhaust cam targets and coolant offsets, exhaust temperature model retard multiplier) |
| 2026-12-02 | `b0b0699` + this commit | Firmware integrity checks located (boot marker check `0xC54`, background FA20Sum16 `FUN_000A4C0C`, RoutineControl `0x319E`); `emu/specs/checksum_proof.spec` 38 assertions: WS1 pipeline outputs pass all three in emulation; 7 `verify_findings.py` assertions |
| 2026-12-02 | `b7da21f` | §4 / §4.1: EGRREQ setter FOUND (two-tool + emulator); BASETIMING caveat 3 gate writers FOUND; `FFF99846` bit1 setter NOT FOUND (routes ruled out listed) |
| 2026-12-02 | `2d80d82` | Writer hunts: `LF79AddFunctions.java` (387 uncatalogued functions), `LF79WriteHunt.java`, `script-rw`, `expectmask`; `egrreq_u03` (20 assertions); 970 more instructions cross-decoded, 0 mismatches; 5 `verify_findings.py` assertions |
| 2026-12-02 | `d8c1eaf`, `3cd60af` | WS2 S0 resolver M1: design doc + direct-reference resolver; 8 reviewed lookup-routine signatures; stock table map 174 VERIFIED / 0 MISMATCH / 1,365 UNRESOLVED (`data/s0_verdicts.csv`); Base Timing anchor and `verify_findings.py` descriptor checks reproduced (`test_s0_resolver.py`, 0 failures) |
| 2026-12-02 | `cbe1a83` | §4 / §4.1: SCALE255 and CAM to two-tool + emulator; CAM flag writer found; FUEL_ROLE final hop found (link to the aggregator still open); `FLASH_DANGER_RANKING.md` SCALE255 note |
| 2026-12-02 | `f802e80`, `9c60bbe` | `LF79DecompScan.java` / `LF79Decompile.java` / `LF79FuncBounds.java`; `call` / `poke` directives; `cam_1x2x_flag` (27), `fuel_role_d34` (17), `scale255_d23_d24` (14), `cam_blends_d09_d16` (20) assertions; cross-decode 8,211 more instructions, 0 mismatches (29 KNOWN-SZ); 13 `verify_findings.py` assertions |
| 2026-12-02 | `4ed871b` | §4 BASETIMING / FAILSAFE rows updated to two-tool + emulator; tool-pair and delay-slot results recorded (§1, `OPEN_QUESTIONS_PLAN.md` §1.1); §7.2 workstreams and branches |
| 2026-12-02 | `25ed6ed`–`a280462` | Ghidra headless harness (`emu/`), `LF79Emu.java` driver + self-tests, BASETIMING (34) and FAILSAFE (24) emulator assertions, `cross_decode.py` (8,031 instructions, 0 mismatches), `verify_findings.py` assertions, `data/delay_slot_resolution.csv` |
| 2026-12-01 | `748368e` | §4 / §4.1: static-validation rounds 1–2 (Capstone-only). BASETIMING forcing CONFIRMED (medium-high, 3 caveats); FAILSAFE `0xD09BC` not driven by `FFF893A0` REFUTED and `FFF892DA.2` dead; FUEL_ROLE final hop UNDECIDABLE-STATIC; SCALE255 REFUTED as all-/255 (split undecidable); EGRVSS CONFIRMED. New undefined items in §7. |
| 2026-12-01 | `ff43af1` | §7.1 added: scoped plan for WS1 write/checksum pipeline, WS2 descriptor resolver (S0), WS3 failsafe docs; RomRaider gap analysis A/B/C; independent checksum spot-check |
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
DASHPOT) — were dispatched 2026-12-01. **Rounds 1–2 (Capstone only) have landed** in the table below and in §4.1;
rows are labeled **single tool (Capstone), Ghidra cross-check pending** unless noted. **Exception (2026-12-02):** BASETIMING and
FAILSAFE now carry a Ghidra SLEIGH + Capstone cross-decode (0 mismatches), `verify_findings.py` assertions (0 failures) and
emulator evidence specs, so they meet the standard. The second disassembler is Ghidra SLEIGH (radare2 rejected, see §1). PEDALLIM,
TIPIN now has two-tool + emulator evidence for its latent role and stock arm barrier. DAM, MONITOR and CAT meet the two-tool + emulator standard (§4.1).

| Cluster | Items | IDs | Phase | Status | Confidence | Evidence / notes |
|---|---|---|---|---|---|---|
| `CAM` | 8 | D-09 … D-16 | S2 | **CONFIRMED** (blends, 1×/2× flag and its writer); latch inputs open | High | §4.1 entry "CAM / D-09 … D-16" (commits `f802e80`, `9c60bbe`); `emu/specs/cam_blends_d09_d16.spec`, `emu/specs/cam_1x2x_flag.spec`. History: A/B and TGV blends are linear u16/65535 weights (`FUN_00164518` / `FUN_00168370`, TGV weight `FFF8BA80`). 1×/2× is a **discrete** flag `FFF8AE6E` bit7 (tested at `0x1623AC`), not a blend. Writer and raw latch threshold are established below; remaining physical input interpretation is separate. Slew-limit consts `0x4431E`–`0x44338` are cam-rate limits. **Two-tool + emulator (2026-12-02):** parent really starts at `0x16203C` (missing upstream; added to `functions.csv`); cross-decode `161fc8-163378`, `164518-164dec`, `168370-1688ac` (3,623 instructions, 0 mismatches, 20 KNOWN-SZ); `emu/specs/cam_blends_d09_d16.spec` 20 assertions: bit7 is a `movrt` boolean that switches intake and exhaust outputs; A/B weight linear u16/65535 (exact endpoints and quarter points); `FFF8BA80` is the intake `param_9` weight, which decodes as a **/65536** blend (complement forced to `0xFFFF` at w = 0), not /65535. **Flag writer FOUND:** `FUN_00120034` `bst.b #7,@(7,r10)` at `0x120C46` from latch `FUN_0012A5EC` (`emu/specs/cam_1x2x_flag.spec`, 27 assertions; §4.1). 6 `verify_findings.py` CAM assertions. Meets the standard for blends, flag and writer; physical identity of the latch inputs open. |
| `EGRVSS` | 1 | D-17 | S1 | **CONFIRMED** | High (compare) / Medium (speed mapping) | Compare is in `FUN_0010A02C` @`0x10A30A`–`0x10A336` (not `FUN_0010922C` as the plan guessed): vehicle-speed byte `FFF99835` (SSM slot 0x10) `cmp/ge` vs `0x035286` (2 km/h stock); hysteresis byte `0x035287` (value 1, undefined) lowers the threshold when `FFF8522C` is set. **Two-tool + emulator:** Ghidra/Capstone 1,135 instructions, 0 mismatches (`10a02c-10a4d4`, `108b98-10918c`); `egrvss_d17.spec` 18 assertions cover speed 0/1/2 with fresh/held latch; 5 `verify_findings.py` checks. Stock thresholds are 2 km/h fresh, 1 km/h held; bypass and other permit gates still apply. Keep stock. |
| `EGRGATE` | 1 | `0x37C0B` bit6 (undefined in defs) | S1 | **CONFIRMED** (gate selector) | High | Caller passes bit6 as p3 into `FUN_0010A02C`; test at `0x10A388`. Set requires `FFF8ABB6` <= 250 fresh / 255 held (`FFF85226`, calibrations `0x3511C` = 250 and `0x34930` = 5); clear ignores only this condition. EGR Enable and all other permit inhibits remain required unless diagnostic bypass is set. Two-tool 1,135 instructions, 0 mismatches; `egr_gate_selector.spec` 57 assertions; 5 new byte checks. Keep stock; not a second enable. |
| `EGRPROTECT` | 2 | P0400 / P0403 | S3 | **CONFIRMED** (status consumers); **UNDECIDABLE-STATIC** (actual delete-case state) | High (code paths) | P0400 status `FFF81372` bit4 directly sets `FFF891B8` bit7, independent of its Enabled/Fail-Safe masks. P0403 status `FFF813B8` bit2 joins that inhibit group through Enabled AND status; stock Enabled = 0. Both independently feed shared `FFF893A0` bit0 through their Fail-Safe memberships. New 18-case / 60-assertion spec, 1,662 two-tool comparisons with 0 mismatches, 6 byte checks. Actual calibration, monitor/readiness state and physical cam effects require read-only live evidence; keep stock. |
| `CAT` | 1 | D-20 | S3 | **CONFIRMED** (readiness-time role and resolved flag consumers) | High | §4.1 CAT; `emu/specs/cat_d20.spec` (100 assertions), `data/cat_flow_agreement.csv` and `data/cat_crosscheck.tsv` (3,035 reachable instructions, 0 disagreements), 6 byte checks; raw counts, not a wall-clock claim |
| `SCALE255` | 2 | D-23, D-24 | S1 | **REFUTED** (three independent /255 stages) / **UNDECIDABLE-STATIC** (per-table allocation) | High (composite arithmetic); no independent factor anchor | §4.1 final SCALE255 attempt; 54 stock-only assertions, 1,519 reachable two-tool comparisons, 4 byte checks. Closed blend weight saturates at w=0; equal 255 cells blend to 254. Aggregate consumers cannot uniquely allocate the /255 label. |
| `FUEL_ROLE` | 1 | D-34 | S1 | **CONFIRMED** (path); warm-up Y axis identified (engine load) | Medium (aggregator) | `FUN_000D40B4` is an **additive** max-then-sum aggregator (not a multiplier); r7 = warm-up enrichment `FFF8B69C` (call `0xD605C`). Chain: `DFCFC` / `E2398` → `E01EC` / `E1B74` / `E1504` / `E1618` → per-cylinder `D63A4` / `D6F6C` (`FFF8C760`–`FFF8C76C`). **Final hop FOUND (2026-12-02):** `FUN_000D6F6C` → `FUN_000E24FC` → `FFF8C720` → `FUN_000E2DEC` (×1.25, split share) → `FFF8C750` → `FUN_000D63A4`/`FUN_000E3B48` → `FFF8C770` (u32, store in the slot of `bra` `0xE3C3A`) = clamp(`C750` − 1, `0x232`, `0xFFFF`); logger `FFF8C772` is its low half. Aggregator total is u16 `FFF8B5D0` (store `0xD43B2`) and moves by exactly the warm-up delta. **Link FOUND (2026-12-02, `5014121`):** `B5D0` → `FUN_000E2398` (× float `C71C` / 256 × 1.25) → `B6DE` → `FUN_000E2408` (× `BA58` >> 8) → `B6E6` → `FUN_000E24FC` → `C720` when the engine state `FFF893FB` == 3 and mode `FFF8AE1B` == 1 (`emu/specs/fuel_role_link.spec`, 20 assertions; 1,162 instructions, 0 mismatches). Warm-up Y axis (2026-12-02): runtime byte `FFF8ABB6` (defs axis `0x12B72` "Engine Load", 0-140), X = `FFF88DD4` (defs "Coolant Temp"), TGV weight `FFF8BA80` blends the TGV Closed/Open tables (`emu/specs/warmup_axes.spec`). `BA58` is always `0x100` in stock (×1.0; `FUN_00118B2C`); `C71C` is a float from `FUN_000E245C` over `FFF8B3EC`, `FFF8B956`, `FFF8ACCD`, `FFF8AC3C`, `FFF814A6`, `FFF8AC0A`. **Y axis identified (2026-12-02, `6e1f2f8`):** `FFF8ABB6` = engine load `FFF8B3E6` >> 8, the Base Timing load input; load % = 100 × air per rev / (2.0 L / 2 × 1.293 g/L) from the air-mass model output `FFF8C910` and rpm (`FUN_000C76B8` / `FUN_000C7760`; `warmup_axes.spec` 17 assertions, 4 `verify_findings.py` assertions); matches the definitions' "Engine Load" (x %, or x × 0.012929 g/rev). **Unit of `FFF8C910` established (2026-12-02, `1bbb98a`):** air mass in g/min × 1280 from the speed-density model `FUN_0012C10C` (VE × rpm × 2.0 L / 2 × P / (R T), R = `0x333CC` + 50 = 287, `warmup_axes.spec` 23 assertions); so `FFF8ABB6` = g/rev ÷ 1.293 × 100. Physical unit of `C71C` still open. Two-tool cross-decode of the traced functions (0 mismatches, 9 KNOWN-SZ); `emu/specs/fuel_role_d34.spec` 17 assertions. |
| `TIPIN` | 1 | D-35 | S3 | **CONFIRMED** (latent positive-change trigger and RPM scaling); identified stock new-arm path disabled | High | §4.1 TIPIN; `emu/specs/tipin_d35.spec` (897 assertions), 1,877 reachable two-tool instructions, 8 byte checks; not a claim that a stock pulse is active |
| `AXISSRC` | 1 | D-56 | S1 | **CONFIRMED** | High | D-56 (`0x2E4C4`, desc `0x689A0`) and its sibling `0x2D824` (desc `0x68964`) are read at `0x1017B8` / `0x1017C6` with identical inputs: X = `FFF88DD6`, a coolant value latched by `FUN_0008C814` in the live-coolant unit (x/409.6 − 40 °C; 70 °C on sensor fault), Y = start type `FFF8AC9B`. Two-tool cross-decode (0 mismatches), 5 `verify_findings.py` assertions, `emu/specs/axissrc_d56.spec` (14). §4.1, commit `da33645` |
| `DASHPOT` | 2 | D-57, D-58 | S3 | **CONFIRMED** (bounded feedback carry-over and signed /255 fractional limits) | High | §4.1 DASHPOT; `emu/specs/dashpot_d57_d58.spec` (104 assertions), 4,900 reachable two-tool instructions, 8 byte checks; not a pure-integral or universal-continuity claim |
| `BASETIMING` | 1 | D-60 | S2 | **CONFIRMED** (conditional forcing) | Medium-High | Enable clear (`0x37C0A` bit5) forces permit zero only with bypass `FFF99846` bit1 clear. After task `FUN_00108B98` updates `FFF8ADCF` bit0 and detector `FUN_0010A4D4` updates `FFF8ADD1` bit7, the normal branch of selector `FUN_000D1924` chooses EGR-off maps. Diagnostic bypass can force permit 1; skipped producer execution leaves stale outputs; the pedal-released branch independently chooses its maps. Task-gate writers are revalidated at `0x1E25A8` and `0x8BA20` / `0x8BA70`; local raw hysteresis/state transitions now have durable controls in `writer_gate_paths.spec` (§4.1 writer audit). This does not establish physical state meanings, consumer polarity or live scheduling. `0x37C0B` bit6 selects a load gate, not a second enable. Fresh two-tool comparison: 4,363 instructions, 0 mismatches; `basetiming_d60.spec` 34 assertions and `selftest_egr_active.spec` 15; 11 existing BASETIMING byte checks. See `egr_timing_path.md`; no live validation or calibration/flash authorization. |
| `DAM` | 1 | D-61 | S3 | **CONFIRMED** (cell-indexed step gain, signed update and unit) | High | §4.1 DAM result; `emu/specs/dam_d61.spec` (160 assertions), `data/dam_crosscheck.tsv` (1,329 comparisons, 0 mismatches), 8 byte assertions; commit recorded in §3 |
| `PEDAL` | 1 | D-62 | S1 | **CONFIRMED** | High | Both pedal sensors go through `0x62AA6` (sensor 1 via axis `0x62AC6`, sensor 2 via the identical copy `0x62AE6`); sensor 1's result × `FE6`/255, min `C1CE`, is `FFF88DEE`, the pedal (X) input of the 8 Requested Torque maps (Monitor maps: `FFF89372`, same formula). Sensor 2 is used only when sensor 1 is faulted (capped at 15 %). Two-tool cross-decode (0 mismatches), 5 `verify_findings.py` assertions, `emu/specs/pedal_d62.spec` (37). §4.1, commit `9c1f88e` |
| `MONITOR` | 6 | D-63, D-64, G-15..G-18 | S3 | **CONFIRMED** (independent models, mismatch/P0606 and fail-safe request) | High | §4.1 MONITOR; `emu/specs/monitor.spec` (103 assertions), `data/monitor_crosscheck.tsv` (11,819 comparisons, 0 mismatches), 8 byte assertions; Tier 2 retained |
| `VDC` | 1 | D-65 | S2 | **UNDECIDABLE-STATIC** (which CAN frame) | Medium (structure) | Input is a torque gap: request − estimate (`FFF8BA9C`, torque model `FUN_0011E444`) + 10000, floor −200 N·m. On the lookup path the request is rebuilt from a received-frame byte (`FFF8917D` × 16, or `FFF89186` × 20), not from word `FFF88C46` and not `FFF8B470` as the plan expected. The frame buffers' CAN ID is not mapped (`rcan_registers.md` open item). Two-tool cross-decode (0 mismatches), 4 `verify_findings.py` assertions, `emu/specs/vdc_d65.spec` (12). §4.1, commit `990a7f5` |
| `GKWH` | 1 | D-66 | S1 | **CONFIRMED** (accepted quantity/gear-advice role) / **UNDECIDABLE-STATIC** (absolute unit) | Prior quantity confidence retained; absolute unit unanchored | §4.1 final GKWH attempt; 2 stock cases / 21 assertions, 993 reachable records with 5 explicit KNOWN-SZ differences (0 unclassified mismatches), 5 scoped byte checks. No independent absolute C-unit anchor in the inspected descriptor/helper/consumer boundary; exported downstream consumers not exhausted. |
| `CRUISE_MAX` | 6 | D-67, D-68, D-69, D-70, D-71, D-72 | S1 | **CONFIRMED** (selection, units, upper bound on cruise speed) / **UNDECIDABLE-STATIC** (effect when exceeded) | High / Low | `FUN_00173170` picks one of the six by units bit `FFF8AE71` bit0 (km/h when 0), option `FFF81274` bit4 and alternate `FFF8B119` bit2, indexed by meter code `FFF8AE56` → `FFF8C0B2`; three cruise monitors test cruise vehicle speed `FFF8C0B6` > `C0B2`. All tables are km/h; the mph-meter table holds whole-mph limits. Two-tool cross-decode (0 mismatches), 5 `verify_findings.py` assertions, `emu/specs/cruise_max_d67_d72.spec` (23). §4.1, commit `c8d66d6` |
| `CRUISE_SEL` | 6 | D-73, D-74, D-75, D-76, D-77, D-78 | S2 | **CONFIRMED** (raw mode2/mode3/default and option-bit selection); physical names **UNDECIDABLE-STATIC** | High (raw selector); physical labels unanchored | §4.1 CRUISE_SEL; 152 cases / 1,180 assertions, 399 two-tool records, six byte bindings; coupled curves/axes/cap controls keep-stock |
| `REVCUT` | 1 | G-01 | S3 | **UNDECIDABLE-STATIC** (fuel-return/cut-per-bounce wording); raw reset/MAP predicate and held-RPM-band direction proven | High (raw software) | `FUN_000C9EC4` and real caller `FUN_000CD818`: 69 cases / 274 assertions, 2,610 two-tool records and eight byte checks. Activation priority and MAP gate qualify the absolute reset threshold. Native output is the numeric intermediate `FFF8B492`, not a proven injector-return event; see newest §4.1 REVCUT. All controls remain stock. |
| `FILM` | 1 | G-02 | S1 | **CONFIRMED** | High | Rise → difference added to every cylinder's fuel, then decays ×k per injection of that cylinder; k = `0xFC40` (0.985) from undefined tables `0x3CFBB`/`0x3D00B`/`0x3CFFB`; a fall is floored at 0 (lower limit `0x3D070`). Ghidra + Capstone cross-decode (0 mismatches), 11 `verify_findings.py` assertions, `emu/specs/film_g02.spec` (52). §4.1, commit `920f737` |
| `DFC_AC` | 12 | G-03 … G-14 | S2 | **CONFIRMED** (raw selection/capture/staging); **UNDECIDABLE-STATIC** (seconds and physical A/C/cylinder action) | High (raw software); physical claims unanchored | §4.1 DFC_AC; 220 stock-only cases / 3,338 assertions, 1,036 two-tool records, seven byte bindings; keep all controls stock |
| `ATCVT` | 1 | G-19 | S1 | **REFUTED** (no transmission-coding gate) / **UNDECIDABLE-STATIC** (how often it applies on the car) | Medium | The only reader `FUN_00102430` uses `0x2D33B` when `FFF8ADA4` bit4 (previous cycle) is set; bit4 = idle-state bit0 OR (NOT latch bit2 AND undefined cal `0x2ADE5` bit1), and that cal bit is set on this 6MT ROM, so the path is reachable on the manual calibration. Two-tool cross-decode (0 mismatches), 3 `verify_findings.py` assertions, `emu/specs/atcvt_g19.spec` (18). §4.1, commit `d3594d8` |
| `PEDALLIM` | 1 | U-01 | S3 | **UNDECIDABLE-STATIC** (full three-limit wording); identified component effects proven | High (component contracts); full narrative underidentified | §4.1 PEDALLIM; `emu/specs/pedallim_u01.spec` (1,887 assertions), 6,107 two-tool instructions, 8 byte checks; keep bit 7 stock |
| `EGRREQ` | 1 | U-03 | S3 | **CONFIRMED** (request, multiplier path, effective /255); **UNDECIDABLE-STATIC** (remaining physical anchors) | High (code path); physical inputs partly open | Descriptor `0x68F00`, 16x16 bytes at `0x35156`, axes `0x35276` (X, `FFF8ABB6`) / `0x35256` (Y, `FFF8D56C`). Caller mode 0 requires both `FFF8B05E` bits 6/5 and `FFF8B924` >= 500 to select max(lookup, max(previous - 64, 0)); otherwise holds previous, or resets to 255 below 500. Output `FFF8ADDB` multiplies downstream target factors. Stock table has 244 cells at 255 and 12 lower cells (114-203). Setter at `0x146C04`, six-condition AND in `FUN_00146F50`; existing knockout spec passes. Two-tool: 1,751 instructions, 0 mismatches; `egrreq_multiplier_u03.spec` 109 assertions + `egrreq_u03.spec` 20; 7 new consumer checks. Shared K is `0x32CE68CC`; stock companion `FFF8ADD5` = 255 establishes idealized output `FFF8ADD6 * FFF8ADDB / 255`, subject to float rounding, state and caps. Additional producer/anchor cross-decode: 2,300 instructions, 0 mismatches, 8 byte checks. Some physical units/state labels remain UNDECIDABLE-STATIC with settling logs in §4.1; keep stock. |
| `FAILSAFE` | 1 | U-06 | S3 | **REFUTED** (`0xD09BC` not driven by `FFF893A0`; no known evaluator setter for `FFF892DA.2`; global activation unproven) | High (decode) | Rev-limit selector `0xD09BC` is **not** driven by `FFF893A0` bit0 or bit1. Inputs (call `0xD322C`) are sibling DTC flags from the same evaluator `0x8F5C0`–`0x8FAD0`: `FFF8926A` bit7 (stock-enabled P0087/P0088 deviation terms; P0088 high/deviation split confirmed in §5.3) → `0x107D0`; `FFF892DA` bit1 (P062D/P2146 via `0x4CAD4` b2 / `0x4CAD6` b6 + `FFF8A107`/`A292`) → `0x107D2`; the known evaluator does not set `FFF892DA` bit2, although the rev-limit and B rail-target consumers read it; global stock activation is unproven (see `FAILSAFE_STATE_MACHINE.md` §5.2). Stock limits all 31232 = 6100 rpm; hysteresis `0x107CC` = 100 rpm; floor = idle target + `0x107CE` (200 rpm); no fault = `0xFFFF`. `FFF893A0` bit1 consumers (`0xD45B6` → `FUN_000D8B70`, sibling `0xD8BA0`, `0xD4D76` → `FUN_000DF2EC`) only swap in default constants (`0x1B0E8`/`0x1B0EA`/`0x1B0F4`/`0x1B0F6`, all 0) for zero-valued lookups (`0x1E57C`/`0x1E59C`) — **no stock effect**. Role of outputs `FFF8B5F6`/`FFF8B5F8` unknown. A generic plausibility machine was not found as a distinct unit. **Two-tool + emulator (2026-12-02):** cross-decode of `8e7ea-8fafc`, `d09bc-d0d68`, `d2c40-d3678` (3,668 instructions, 0 mismatches); `emu/specs/failsafe_u06.spec` 24 assertions pass (`FFF893A0` changes no write of the base-timing caller; evaluator `FUN_0008E7EA` sets `FFF892DA` bits 0, 1, 3 only); 6 `verify_findings.py` assertions. Meets the standard. Limp-cap component follow-through: `0x1078C` / `0x107AC` selectors and numeric effects at `FFF8B5CE` / `FFF8C230` are confirmed by 188 cases / 526 assertions, 4,462 two-tool records and 8 checks; see newest §4.1. Both curves and coupled conversion words stay stock. Rail-target follow-through: `0x49DB4` / `0x49DB2` raw flag selectors, minimum and `FFF8C062` output are confirmed by 70 cases / 152 assertions, 3,007 two-tool records and 6 checks. The pair and post-selector controls remain stock; broader physical behavior stays bounded. |

### 4.1 Result log (append one entry per resolved item/cluster, newest first)

#### Fail-safe / limiter / EGR alignment with §7.3 evidence gates - docs only - 2026-12-03
- Verified [0201d2d](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/0201d2deaa6c059c90f72140d6aa7d6e4b98c756) is integrated. Added stable row anchors to the existing 25 §7.3 gates without changing any label, evidence requirement or ordering. The fail-safe matrix/overview, EGR note and danger overview link their residual claims to the corresponding rows; none of the 25 becomes a new data-collection task.
- Preserved CONFIRMED/REFUTED/PARTIAL/DEFS distinctions. Physical/unit claims remain UNDECIDABLE-STATIC where not established; source/reader/register/metadata gaps are not recast as car-only tests. SCALE255 needs an independent stage/unity anchor; unnamed PEDALLIM/zero-output roles have no unique live test before a semantic/consumer anchor. Replaced the blanket instruction to send every undecidable item to a dynamic step.
- Corrected the bypass-writer note: runtime observation can establish regime, not identify an unknown writer from absence. Removed healthy-car guarantees inferred from emulation, including shared-cam flags whose other conditions can remain active. The observation list requires verified mappings and separate read-only authorization, not forced faults or a new experiment plan.
- Qualified EGR speed labels as definitions-nominal until the EGRVSS physical mapping gate is met; retained the raw comparator proof. Resolved the stale PEDAL inferred-software-role phrase against its existing confirmed caller/consumer evidence, without claiming physical validation. Clarified that the danger ranking and a completed stock round-trip do not authorize EGR-disable or any keep-stock edit.
- Validation: 25 unique row anchors, all 25 referenced across the audited documents, all cross-file targets resolved, and every handling-matrix row linked. Removing anchor tags reproduces §7.3 byte-for-byte, including all requirements and ordering. Pipeline 48/48, 309 byte checks, S0 freshness and generated-file checks passed.
- No ROM, code, calibration/status CSV, rank, result verdict or protection-policy change. The owner-defined canonical flash-validation sequence is byte-for-byte unchanged; read, stock round-trip, write and recovery actions retain separate owner approval gates.


#### RCAN profile caller - factory predicate resolved; activation remains blocked-on-car - 2026-12-03

`FUN_001D2F8C` selects the byte passed to `FUN_001D328C`, which installs
profile-dependent RAM records, calls `FUN_001EDE2C`, then reaches the
previously proven pointer setter through thunk `001D2454`. The selector
comes from **ROM byte `3EFAB`**, via literal `1D3004`, not from a live ABI
argument at this entry. Native bit tests have this priority:

| ROM byte predicate, first matching row | Profile argument |
|---|---|
| bit3 set | 0 |
| bit3 clear, bit4 set | 1 |
| bits3/4 clear, bit2 set | 2 |
| bits3/4/2 clear | 3 |

The fallback reads bit7 but does not branch on it. No physical names are
assigned to these bits. Stock byte `53` hex has bit3 clear and bit4 set,
so **entry to this factory path selects profile1**, whose mailbox table
is `1F7818`. The byte is unmapped in the definition table and is now
registered keep-stock, with no unit conversion or ROM modification.

`1D328C` selects ROM record sources `1F7A18/1F7F18/1F7C18/1F7D18` for
arguments0/1/2/3. It copies byte0 and longword4 of 32 eight-byte records to
`FFF9BFE8`, not every padding byte. `1EDE2C` is **not a harmless barrier**;
its guarded path writes CAN mailbox MMIO test patterns. Neither function
was executed. No CAN initialization or self-test was run, no `FFF82009`
or key/auth state was supplied, and no register or table was patched.

**Evidence:** the combined `rcan_mailbox_profiles.spec` now has 271 cases /
813 assertions. Its original 270 pure selector/thunk/retention cases are
unchanged. One new case enters only the read-only predicate prefix and
stops at `1D2F9A`, before the first initialization instruction. All four
branch-block boundaries are STOPAT guards. The factory path executes five
ROM-read/test/branch instructions, with **zero writes, zero RAM inputs,
zero I/O reads and zero stubs**. Alternative ROM-byte patterns are decoded
**STATIC ONLY**, not tested by forbidden ROM overrides.

Five independent recursive graphs cover 597 instructions; with the
three-instruction thunk, full semantic comparison covers 600 records,
zero mismatches / KNOWN-SZ exceptions. All six catalog and six exact-fragment
screens pass. Existing RCAN comparison artifacts are expanded; the four
mailbox-profile CSV inventories remain unchanged. Three new verifier checks
bind the ROM source, caller predicates and unexecuted initializer/self-test
bodies in addition to the earlier six profile bindings.

**Remaining boundary:** this is a conditional factory choice, not proof
that the car entered this path or currently uses the RAM-pointer branch.
Actual `FFF82009`, `FFF9BFD4`, installed mailbox state and the association
with `FFF8917D` / `FFF89186` remain **blocked-on-car**. The bounded caller
pass stops here; it does not run boot/init or force those states. Required
observations and the other remaining physical/unit gates are collected in
§7.3. No question-status overlay or `functions.csv` entry changes.

#### DFC_AC / CRUISE_SEL protection-boundary cross-references - docs only - 2026-12-03
- Verified both prerequisites are ancestors of integration before editing. The [integrated S2 result](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/2a2a7a55f657e2ce4bdaf3f9858f7c861474c33d) is now linked from `FAILSAFE_STATE_MACHINE.md` §3.4 and its §6.2 handling matrix; `FLASH_DANGER_RANKING.md` §4 links the same boundary without changing its unranked classification.
- DFC_AC remains selected/captured raw thresholds and numeric staging, with capture retention and qualification-history effects. Sharing `FUN_000CD818` with REVCUT is not a whole-caller/combined-event proof. Seconds, physical A/C meaning, actual cylinder action, fuel return and harshness remain UNDECIDABLE-STATIC; no physical response is inferred from a stage or invocation count.
- CRUISE_SEL remains exact raw mode/option selection and a component minimum against companion/rolling ceilings, with a local enable guard. Actual cruise, Sport/Intelligent/meter/pedal names, percent scaling and actuator behavior remain UNDECIDABLE-STATIC. No global fault reset, protection-priority or CRUISE_MAX verdict is inferred.
- Replayed the existing isolated DFC_AC fixture (220 cases / 3,338 assertions) and CRUISE_SEL fixture (152 / 1,180), all passing. Pipeline 48/48, 300 byte checks, S0 freshness, generated-file and cross-file-anchor checks passed. Own changes are three Markdown files; protection, status and calibration CSVs remain unchanged.
- No new decoding, ROM/calibration edit, risk/status change or protection-policy change. All tables, axes, controls and units metadata stay stock; no live cut, A/C stimulus or actuator operation is proposed.

#### RCAN mailbox-pointer profiles - bounded static provenance - 2026-12-03

The §7 RAM mailbox-table question has a permitted static continuation.
`FUN_001D27A4`, reached through the pure tail thunk `001D2454`, writes
`FFF9BFD4` from a byte selector. This identifies **a writer**, not every
possible writer or the active car profile. The four selected configurations
are ROM-resident; this does not exclude other possible pointer values.

| Selector byte | ROM table | Active entries out of 32 | Target vehicle-network IDs |
|---|---|---|---|
| 0 | `1F7318` | 29 | None of D0/D2/D4/370/280 |
| 1 | `1F7818` | 32 | MB4=280, MB6=D2, MB8=D4, MB12=370, MB17=D0 |
| 2 | `1F7518` | 22 | None of D0/D2/D4/370/280 |
| 3 | `1F7618` | 31 | Same five mailbox/ID pairs as selector1 |
| Other byte | Prior pointer retained | Not newly selected | Not established by this call |

IDs in this table are hex configuration integers, not observed bus frames.
The five listed entries in profiles1/3 have standard-ID selector0, type1
and DLC8. Entry geometry is the existing 32x8-byte layout of `FUN_00003CD0`.
That reader uses `0000426C` when `FFF82009` is nonzero, otherwise the RAM
pointer. Its control flow is decoded only; initialization and that opaque
global selector were **not** executed or forced. Which profile runs on the
car, bus/channel wiring, and the VDC `FFF8917D` / `FFF89186` buffer-to-frame
association remain unproven. VDC/CAN370/CAN280 question statuses do not change.

**Initial profile evidence:** `emu/specs/rcan_mailbox_profiles.spec` had 270 cases / 810
assertions, all returned. All 256 byte inputs exercise only the pure setter;
six matched cases exercise its thunk, and eight additional invalid-input
cases retain each of the four previously selected profile pointers. Valid selectors store their exact
pointer, other values retain a known prior ROM-table pointer, and the byte
return is checked. No CAN initialization, MMIO, traffic, key/auth field,
`FFF82009` input, ROM edit, stub or RAM fill is supplied. Two independent
reachable graphs cover 283 instructions; with the three-instruction thunk,
full comparison covers 286 records with zero mismatches / KNOWN-SZ issues.
Three catalog and three exact-fragment screens pass. The 128 configuration
records are preserved in `data/rcan_mailbox_profiles.csv`; comparison artifacts
use `data/rcan_mailbox_profiles_{crosscheck.tsv,crosscheck_ranges.txt,
flow_agreement.csv}`. Six byte checks bind native code, pointer pools and
all four stock configuration tables. These protocol tables remain stock
and outside the calibration editor's whitelist.

The exported thunk takes a byte. The later caller pass above establishes
the factory ROM-derived choice, not its actual execution. A separately authorized read-only record of
`FFF82009`, `FFF9BFD4` and the active mailbox configuration, synchronized
with passive CAN and the two VDC receive buffers, is needed to connect
this static inventory to the car. Register-read side effects must be
checked before any MMIO capture. No live measurement is authorized here.

#### CRUISE_SEL / D-73-D-78 - raw S2 selectors CONFIRMED; physical names unproven - 2026-12-03

`FUN_0016FF9C` selects six native uint16 16x16 maps through
`FUN_001B5264`. The native caller `FUN_0016D14C` supplies enable from
`FFF89259.6`, row input from `FFF8C0A4`, column input from `FFF8D424`,
mode byte from `FFF8AE8B`, option from `FFF81274.4`, companion-curve input
from `FFF8C0B6`, and rolling-cap control from `FFF8AE6B.6`. Outputs are
`FFF8C06E` (final numeric request), `FFF8C072` (pre-map ceiling), and
`FFF8C070` (rolling ceiling). Only the isolated component is emulated.

| Mode byte | Option bit | Descriptor | Data | Definition label (not physical proof) |
|---|---|---|---|---|
| 2 | 0 | `6B358` | `4AD1A` | Drive Mode 2 / Sport |
| 2 | 1 | `6B344` | `4AB1A` | Drive Mode 2 / Sport, meter option |
| 3 | 0 | `6B308` | `4A51A` | Drive Mode 3 / Intelligent |
| 3 | 1 | `6B2F4` | `4A31A` | Drive Mode 3 / Intelligent, meter option |
| Neither 2 nor 3 | 0 | `6B330` | `4A91A` | Other drive modes |
| Neither 2 nor 3 | 1 | `6B31C` | `4A71A` | Other drive modes, meter option |

Equality to 2/3, not ranges or a bitmask, chooses the mode branches.
Matched controls include modes 0/1/4/19/127/128/255 and both real option
values 0/1. Default/plain and mode2/plain matrix bytes are identical;
positive native return-PC/descriptor assertions distinguish their identities
rather than claim equal outputs identify a table.

The same predicates choose six companion 8-node uint16 curves, descriptors
`6B36C/378/384/390/39C/3A8`. Their data at `4AF1A..4AF79` are all FFFF;
axes at `4A2BA..4A319` are raw 0..35840 in steps of 5120. Both identities
are asserted per enabled case; interior, node and clamped curve inputs
retain FFFF without ROM edits. These curves and axes are previously
unmapped and now registered keep-stock, without guessed physical units.

The final output is `min(selected map, companion curve, rolling ceiling)`.
The rolling ceiling is independently stored at `FFF86C86`, **not** the
previous map-limited output. On a continued enabled invocation, control0
adds raw step 26 with uint16 saturation; control1 selects raw 32768.
These are words `4A138` / `4A136`, now registered keep-stock. The first
invocation after the local enable guard was clear forces FFFF instead,
even with control1 or stale cap state. Disable gives outputs 0/FFFF/FFFF
and clears the local enable guard; no global key-off/reset claim follows.
Three actual native calls demonstrate control1 cap 32768 followed by
control0 cap 32794, even when the map keeps the final request lower.

**Evidence:** `emu/specs/cruise_sel_s2.spec`: 152 cases / 1,180 assertions,
all returned. Exact ROM-node and corner-clamp expectations cover all six
maps, literal-mode negative controls, both descriptor families, disabled
paths that must not reach either lookup helper, cap step/saturation,
first-enable guards and actual multi-invocation cap histories. No whole
caller, key/auth state, ROM override, call stub or RAM fill is supplied.
Three independent recursive graphs (`16FF9C`, `1B5264`, `1AF974`) agree on
399 reachable instruction records, zero full-instruction mismatches or
KNOWN-SZ exceptions; three catalog and three exact-fragment screens pass.
Permanent artifacts: `data/cruise_sel_s2_{crosscheck.tsv,
crosscheck_ranges.txt,flow_agreement.csv}`; six verifier bindings pin the
native body/caller, map and companion identities, and raw cap controls.

**Verdict:** the six raw mode/option selection claims are **CONFIRMED**.
Actual cruise operation, Sport/Intelligent HMI naming, meter hardware
meaning, pedal equivalence, percent scaling and actuator response are not
independently established here and remain **UNDECIDABLE-STATIC** within
this boundary. No vehicle operation or new physical validation occurred.
Keep all maps, companion curves, axes, cap controls and units metadata
stock. This does not reopen the separate CRUISE_MAX result.

#### DFC_AC / G-03-G-14 - raw S2 contract confirmed; physical claims bounded - 2026-12-03

`FUN_000C8948` reads all four columns from both gear-selected descriptor
sets through `FUN_001B1190`, then chooses the quartet using argument 13.
Native `FUN_000CD818` supplies that argument from `FFF8AF75` bit7, gear
argument 10 from `FFF8935E`, and band input 9 from `FFF8D56C`. This binds
raw software inputs, **not** physical compressor engagement or an RPM unit.
The isolated component is exercised; the whole caller is not run.

- Gear byte 0 clamps to 1; 7-255 clamp to 6. Bands are discrete, not
  interpolated: inputs below `2400`, `3800`, `4C00`, `6000`, `7400` (hex)
  select bands 1-5; equality advances to the next band, otherwise band 6.
- For raw selector 0 the data base is `27258 + 0x30*(gear-1)`; for nonzero
  it is `27108 + 0x30*(gear-1)`. Each 6x4 uint16 table uses ordinal axes
  `270FE` (1-6) and `27104` (1-4). The tested selector inputs are 0/1, as
  supplied by the caller. Both sets are prefetched even when not selected.
- Argument 7 overrides all four candidates with curve `64F9C` / data
  `273AC` (both stock cells 10). This is the definition's neutral-labelled
  curve; it does not establish physical meaning of the caller's bit.
- First invocation captures the selected quartet into `FFF84090/8A/8E/8C`.
  Later calls retain it unless argument 12 falls below its prior byte at
  `FFF8409B`. Actual two-call tests change selector, gear and band: reported
  gear/band change while thresholds can remain from the first capture.
  Selector 0->1 alone is not recapture; argument12 1->0 is.
- The native active counter is uint16 with saturation at 65535, and its
  rising edge can start at `min(previous qualification count, first
  captured threshold)+1`, rather than necessarily 1. Qualification resets,
  signed argument5 <320, argument2 state0/state4, request cancellation,
  and the qualification-count transition 1799->1800 have matched controls.
  These are local software predicates, not live deceleration eligibility.
- Output stage is checked in priority order: counter >= fourth threshold
  gives 4; otherwise >= third gives 3, >= second gives 2, >= first gives 1,
  else 0. Equal thresholds can skip a stage. `ABC5` is the caller's stage
  destination, `B418` its numeric counter, `B410/412/414/416` its quartet.
  The companion boolean means stage !=0. This does not prove actual
  per-cylinder injector suppression or physical fuel return.

**Factory controls remain stock.** `270F2..270FD` contains the five band
thresholds and an FFFF alternate-set gate. The native unsigned comparison
against the sign-extended FFFF cannot select the seventh gear-set branch;
maximum-byte gear and maximum-word argument11 controls keep the manual
sets. `273B0/B2` are raw 1800/320 qualification controls. `28DCE=FFFF`
prevents a bounded uint16 counter from exceeding the separate all-stage
comparison; that is not a global claim about other cut requests. These
three ranges are registered undocumented keep-stock calibration, without
inventing units or changing the definitions' existing metadata.

**Evidence:** `emu/specs/dfc_ac_s2.spec`: 220 cases / 3,338 assertions, all
returned. Covers all 72 requested gear/band/selector nodes, both descriptor
identities (including equal-valued gear5/6 on tables), gear clamps and bin
edges, threshold -1/equality/+1 and ties, qualification/reset/saturation,
actual capture-hold/recapture, and 1/20/120/190 isolated native invocations.
No ROM override, call stub, key/auth input or blanket RAM fill is supplied.
Three independent reachable graphs (`C8948`, `1B1190`, `1AF974`) and full
instruction comparisons agree on 1,036 records, zero mismatches / KNOWN-SZ
exceptions. Three catalog and six exact-fragment screens are clean.
Permanent artifacts: `data/dfc_ac_s2_{crosscheck.tsv,crosscheck_ranges.txt,
flow_agreement.csv}`; seven verifier bindings pin body, caller setup,
descriptors, axes, controls and stock table ordering.

**Verdict:** raw selection, capture and numeric staging are **CONFIRMED**.
The full G-03-G-14 narrative remains **UNDECIDABLE-STATIC** for seconds
(the definition's x0.01 is not independently clock-anchored here), physical
A/C state, actual number of cylinders cut and harshness. A lower threshold
weakly advances the numeric comparison on the same captured-counter trace;
that is not a physical-response guarantee. Keep tables, axes, controls and
units metadata stock. No live cut, A/C stimulus or injector action occurred.

#### Fail-safe / limiter / EGR documentation consistency audit - 2026-12-03
- Audited `FAILSAFE_STATE_MACHINE.md` §§3/5/6/7, `FLASH_DANGER_RANKING.md` §2.1/REVCUT and `egr_timing_path.md` §5 against their integrated evidence. P0088 absolute-high bit6 versus deviation-high bit7, REVCUT non-activation RPM<=reset AND MAP<ceiling, and activation priority remain distinct. Fuel return, elapsed cut duration and combined physical arbitration remain unproven.
- Limp-cap raw ceilings and their main/model selectors remain distinct from EGR inhibit/shared-cam flags. EGR current-status handling remains distinct from unproven monitor detection/readiness. Definition-level physical labels are not promoted to confirmed actuator behavior; stock cell and protection policies are unchanged.
- Corrected the evaluator diagram's stale range label to its documented entry `0x8E7EA`, matching `FUN_0008E7EA` and the existing fixtures. Replaced the obsolete proposal to add keep-stock cells to the danger overview: those cells are already listed in its §2.1, now linked directly. No new decoding or calibration claim.
- After [c9edc7d](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/c9edc7d39f5273ce7a7cc10145c930c529a9b7b8) became an ancestor of integration, added `FAILSAFE_STATE_MACHINE.md` §8.1 and the START danger-overview cross-reference. `FFF8AC9A` / `FFF8AC9B` remain separate primary/auxiliary selectors; creation predicates remain STATIC ONLY and status PARTIAL. Restricted copy/retention tests do not prove nonzero lifecycle creation, physical scenarios or combined fail-safe release/priority. All 12 D2 statuses and keep-stock rules remain unchanged.
- Replayed the restricted START producer fixture (12 cases / 72 assertions) and existing consumers (31 / 114), all passing. Pipeline 48/48, 287 byte checks, S0 freshness, generated-file and cross-file-anchor checks passed. Own changes are three Markdown files; code, protection/calibration CSVs, status overlays and stock ROM remain unchanged.

#### START producer static trace - PARTIAL; creation branches not emulated - 2026-12-03

The pointer-relative writers are `FUN_000E20FC` (primary selector `FFF8AC9A`)
and `FUN_000E2020` (auxiliary/delay selector `FFF8AC9B`). Native caller
`FUN_000D49D0` supplies the output pointer as argument 6: the callee-saved
`r11 = FFF8ABC2` plus `0xD8` / `0xD9`. Calls are at `D508C` / `D5058`;
byte stores through that pointer are at `E21BA` / `E20E6`. These are
pointer-relative writes, not direct global assignments.

**Static predicates, not physical scenarios.** In both calls, define the five
boolean ABI inputs as A=`FFF893E3.4`, B=`FFF893E3.3`, C=`FFF88DB7.0`,
D=`FFF81227.3`, E=`FFF81227.2`. The decoded primary rule is:

| Predicate (first matching row) | Primary output |
|---|---|
| A or B | 3 |
| C and not D and not E | 0 |
| C and not D and E | 2 |
| C and D and E | 1 |
| Otherwise | Prior saved byte at `FFF845F0` |

With stock byte `0x16496 = 0`, the auxiliary rule differs when A is true
and B is false: it emits 4 rather than 3; otherwise it follows those
predicates, retaining `FFF845ED` rather
than `FFF845F0`. A retained byte is not range-checked here. These rules do
not assign key-off, stall, first-start or special physical meanings to the
input flags. The native counter/latch paths read byte `0x16496` (stock 0).
Only the primary comparison branches reconverge on selector 3. In the
auxiliary comparison path, unsigned old counter >= byte reaches selector 3
(`E20B8` taken through `E20BE` / `E20C2`); otherwise it reaches selector 4
(`E20BA`, delay slot `E20BC`). At stock 0 the comparison always passes;
this does not remove the separate A-and-not-B override to 4. The byte is
registered keep-stock; no nonstock value or physical time scale was tested.

Static history context: `FUN_000D6C54` updates `FFF81227.3` via
`FUN_000E52C8` and `.2` via `FUN_000E52F4`, with inputs including
`FFF88DB8.1`, `FFF88DB7.0`, and `FFF8ABFE.6`. This identifies software
bindings, **not** the contact/history meanings, task order, private-state
reset lifetime, car reachability or physical scenario assignment.

**Restricted emulator evidence:** `start_type_producer_static.spec` has
12 cases / 72 assertions, all returned. Every current ABI input is zero;
only ordinary saved selector bytes (0/1/2/3/4/255) and a scratch output
sentinel are supplied. The cases prove pointer-output copy/retention and
zero-input bookkeeping. Seeded saved selectors are **not nonzero creation
proof**. Positive contact/history/request combinations, the whole caller,
and authentication/key state were not exercised or supplied. Creation
branches above remain **STATIC ONLY**, not emulator-confirmed lifecycle
transitions.

Five independent recursive graphs (`E20FC`, `E2020`, `E52C8`, `E52F4`,
`D6C54`) agree on 403 reachable instruction records, with zero address,
length or full-instruction mismatches and no KNOWN-SZ exceptions. All five
catalog screens and five exact-fragment screens are clean. Permanent
artifacts are `data/start_type_producer_static_{crosscheck.tsv,
crosscheck_ranges.txt,flow_agreement.csv}`; six verifier bindings pin the
native callers, stores, predicates, history helpers and comparison byte.

**Status remains PARTIAL.** This locates the writer and decodes its raw
creation predicates, but does not establish unforced nonzero lifecycle
creation or the physical scenarios. All 12 START D2 statuses and generated
plan files remain unchanged, **NOT STARTED**. No live protocol, ROM edit,
key-state forcing or blanket RAM initialization was performed.

#### EGR-delete detection/handling documentation - bounded gap fill - 2026-12-03
- Existing documentation already covers stock P0400/P0403 cells and asymmetric status handling (`FAILSAFE_STATE_MACHINE.md` §§6.1/6.2), permit/base-timing conditions (`egr_timing_path.md` §5), the protected-cell ledger and the original EGR-delete result below. Extended the existing note rather than creating a second copy.
- [Integrated consumer proof](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/6b360a26ae147155c08a644ac6c92fc6d542dd61): with the evaluator active, synthetic P0400 status sets the EGR-permit-inhibit flag independently of its Enabled/Fail-Safe masks; P0403's inhibit contribution is Enabled-filtered; both separately feed shared bit0 through their Fail-Safe memberships. Bypass/task conditions still apply to the resulting permit. These are not sensor-to-fault monitor proofs.
- New §6.2.1 explicitly marks monitor inputs/thresholds/qualification/debounce and actual status/readiness generation UNDECIDABLE-STATIC within the cited evidence. It distinguishes EGR-active software state from fault detection, links the six stock EGR/control/DTC bytes and the handling/keep-stock boundaries, and proposes no ROM edits or suppression settings. Stock P0403 Enabled = 0 is preserved, not reinterpreted as an instruction to enable it.
- Replayed existing protection consumers (18 cases / 60 assertions), permit (24 / 48), base timing (15 / 34) and gate selector (19 / 57), all passing. Pipeline 48/48, 281 byte checks, S0 freshness, generated-file and link checks passed; the six stock bytes were rechecked against the unchanged image.
- No new decoding or status verdict, code, calibration, CSV or protection-policy change. Existing settling evidence remains read-only and naturally occurring; no diagnostic clear, forced fault, actuator test or flash operation.


#### REVCUT / fail-safe reset cross-reference review - docs only - 2026-12-03
- Reviewed integrated [dfd9fbb](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/dfd9fbb5bd553a2ef83487b2d0bf77953a856045). `FAILSAFE_STATE_MACHINE.md` §3.3 and its §6.2 handling matrix now link the proven local reset contract and distinguish it from the fail-safe rev-limit selector. The danger overview links the same boundary; no new decoding, source change or calibration hypothesis is added.
- Reset is raw RPM <=reset AND MAP <reset ceiling only when activation does not take priority. Stock entry=reset=34304 means equality activates; effective clearing requires RPM <=34303 and MAP <39603. MAP equality holds the latch. Native caller/output and competing-request bounds are retained.
- Existing P0088 proof distinguishes absolute-high -> `FFF8926A` bit6 from deviation-high -> bit7; among those two routes, bit7 supplies the known `0x107D0` selector predicate. The cross-reference does not infer a uniform code-level action, global combined priority, or the absence of later/indirect protections for bit6.
- Validation reran REVCUT reset (69 cases / 274 assertions), P0088 (45 / 211) and the existing fail-safe flag-to-selector controls (10 / 24), all passing. Pipeline 48/48, 273 byte checks, S0 freshness and generated-file/link checks passed; only three Markdown files change.
- Local numeric reset does not establish actual fuel return or elapsed cut duration. Those claims remain UNDECIDABLE-STATIC within the inspected boundary, including cadence, real trajectories and downstream injector actuation. Keep-stock cells, code, ROM and all protection policies remain unchanged; no live fault, hardware or flash action is authorized.
#### START consumers - static prerequisite PARTIAL; lifecycle names not proven - 2026-12-03
This is the static prerequisite of the next ranked open START cluster, **not** execution of its D2 protocol.
The 12 dynamic item statuses remain NOT STARTED. No first-start, key-off restart, stall or cold-soak capture occurred.

**Different raw inputs.** Native caller `FUN_000D49D0` supplies `FFF8AC9A` to the primary cranking component
`FUN_000D8054`; `FUN_000D6778` supplies it to primary after-start component `FUN_000DE2D8`.
The idle caller `FUN_000FE91C` separately supplies `FFF8AC9A` and `FFF8AC9B` to `FUN_0010152C`.
Initial idle-air D-55 (`0x2D680`, descriptor `0x68928`) uses the former. Its delay calculation (D-56 and sibling,
previous AXISSRC evidence) uses the latter. The earlier delay-axis proof is not a producer or physical-label
proof for the fuel/initial-idle selector. Do not conflate these two globals.

**Primary cranking consumer.** With the tested ordinary component entry conditions, raw selector1 chooses
`0x65EE0` ->`0x151BA`, raw2 chooses `0x65EEC` ->`0x151CA`, and raw3 chooses `0x65EF8` ->`0x167C8`.
These carry the definitions' key-off/stall/special labels; those names are **not independently verified scenarios**.
Raw0,4,255 take the neutral byte255 path in this component. Three matched unvisited-call-site controls
verify that raw0 does not call any of those three selected-curve sites. This is primary-path evidence only,
not a new independent validation of the secondary cranking path or the commuting SCALE255 unit allocation.

**Captured ASE selectors.** Primary `FUN_000DE2D8` captures incoming selector/coolant into local state on
its own entry conditions; the three curve groups consume retained selector bytes `FFF844F4` / `FFF844F5`.
Raw0/1/2 choose the first/key-off/stall-labelled targets, while other tested raw values3,4,255 choose the
special-labelled fourth target. The names in this table are definition labels, not proven lifecycle events:

| Group | raw0 descriptor/data | raw1 | raw2 | other tested values |
|---|---|---|---|---|
| ASE1 | `669A4/16122` | `669B0/16142` | `669BC/16162` | `669C8/16768` |
| ASE2 | `66A04/161E2` | `66A10/16202` | `66A1C/16222` | `66A28/167A8` |
| ASE3 | `669D4/16182` | `669E0/161A2` | `669EC/161C2` | `669F8/16788` |

Matched sequences change the incoming ABI selector1->2 or2->1 without the component's recapture edge;
both retained selector bytes and the selected descriptors remain those of the first call. Thus changing
an upstream raw byte alone is not a demonstrated immediate switch of every running enrichment component.
No elapsed enrichment time, scaling unit or complete phase-state machine is established here.

**Initial idle-air binding.** D-55's descriptor has raw Y axis0,1,2,3 at `0x2D780` and data at `0x2D680`.
Whole-component cases vary raw initial-idle selector0,1,2,3,4,255 independently of auxiliary/delay input0/2.
Positive snapshots at native call `0x101936` observe descriptor `68928` and the former selector in R5.
The native 84-byte frame contains a copied coolant local at SP+`0x28`; its value is supplied in the call's
safe stack-relative delay slot. The matched snapshots distinguish live-coolant argument6000hex from the
latched-coolant argument8000hex. They are raw input identities, not newly measured temperatures.

**Evidence and limits.** `emu/specs/start_type_consumers.spec`: **31 cases / 114 assertions**, 29 RETURNED,
two intentional pre-call argument STOPAT snapshots, zero hard gates. Native logged descriptor-call identity
supports all three components; negative and retention controls do not patch calibration or stub calls.
Three selected independent graphs (D8054=545, DE2D8=605, 10152C=511) and complete instruction comparison:
**1,661 records, zero address/length disagreements, instruction mismatches or known-mode exceptions**.
Three catalog screens and all nine reached fragments pass the unchanged detector. Artifacts:
`data/start_type_consumers_{crosscheck.tsv,crosscheck_ranges.txt,flow_agreement.csv}`; eight byte checks.
The selected graphs are not a complete new comparison of every called helper or native outer caller.

This packet proves **primary consumer argument/descriptor bindings**, not the nonzero lifecycle producer
of `FFF8AC9A`, an exhaustive writer inventory, whole-car eligibility, the physical first/key-off/stall/special
assignment, fuel or air response, sensor/unit anchors, scheduler cadence or physical durations.
Those remain unproven in this inspected consumer boundary; the static prerequisite and START cluster remain
partial/open. Isolated ABI values represent raw indices and capture conditions, not emulated key-contact or
authentication events. No authentication/key-state globals are supplied, no all-RAM-FF write hunt is run,
and `FFF99846.1` stays parked. No calibration/unit metadata, ROM, catalog, guard policy or harness changes;
no hardware, live starts/stalls/logging, fault provocation, modified image or flash authorization.


#### REVCUT / G-01 - raw reset predicate proven; full cut-per-bounce wording bounded - 2026-12-03
The guide's `A09.md:131` example says 7000, or 6850 for a longer cut per bounce (inferred).
The scoped native result is an absolute reset predicate, not a measured duration or a global fuel-return guarantee.

**Reader and stock identity.** `FUN_000C9EC4` installs GBR `0x24316`. The four mapped words at `0x24316`,
`0x24318`, `0x2431A` and `0x2431C` all equal 34304 (nominal 6700 RPM from the definitions).
Stock speed-mode bytes `0x243DA=255`, `0x243DB=0` select the full pair for every representable unsigned-byte
argument, with either tested prior mode. Stage-pair branches still exist; they are not activated by edited calibration.
Entry uses `0x2431C` via native read `0xC9F46`; reset uses `0x2431A` via `0xC9F58`.
Two positive native-read stops observe GBR and sign-extended R0=`FFFF8600`; matched alternative-read-site
controls RETURN without visiting `0xC9F48` / `0xC9F5A`. Equal numeric values alone do not identify the source.

**Local latch.** For the stock full-pair selection, with unsigned-word inputs `r` and `m`:
- If `r >= entry`, set latch `FFF840C5=1`. Activation has priority over reset.
- Otherwise, if `r <= reset` **and** `m < MAP_reset`, clear the latch; otherwise preserve its prior Boolean state.
- The mapped MAP reset word `0x243E2` is 39603. Equality holds an existing latch; high MAP alone does not
  activate an inactive one. At stock entry=reset=34304, the effective clear edge is therefore `r<=34303`,
  not equality at 34304, and only with MAP input below 39603.
- With activation fixed, the clear-RPM bound is `min(entry-1, reset)` for this positive activation value.
  Lowering reset cannot clear this latch earlier along an otherwise identical MAP-compliant falling-RPM trace;
  raising it cannot widen the held-RPM band. Raising reset at/above activation is clipped by activation priority.
  This direction is decoded from the inequalities, **not** established by emulating non-stock scalar values.
  Coupled guide edits to activation/reset are not independently validated by this result.

**Numeric output, not a universal cap.** Let `P=u16 prior` and `H=max(0,32000-u16 offset)`.
The two candidates are `A=H if latch else P` and `B=H if the other request else P`; output is their unsigned minimum.
Both requests active replace both candidates: prior1000/offset10000 returns22000, not1000. Releasing this latch
also does not remove the other request. No output percentage, torque unit, injector mask or physical fuel flow is inferred.

**Native caller.** `FUN_000CD818` supplies R4 from `FFF8D424`, prior from `FFF8B54E`, offset from `FFF8B576`,
MAP argument from `FFF89384`, the byte argument from `FFF99835`, and the other request from `FFF8ABDB.6`.
The actual output slot is `FFF8B492`. Whole-caller cases verify that slot without pre-seeding the result or
forcing the competing-request producer. Falling-RPM prefix sequences 34305 ->34304 ->34303 retain/retain/clear
with MAP39602, but retain through the final sample with MAP39603. These are invocation sequences, not time samples.
`FFF99835` is not supplied in caller fixtures; neither `FFF99846` nor `FFF8ABFD` is supplied or forced anywhere.
The slot's later consumption does not by itself prove actual injector return or complete car reachability.

**Evidence and verdict.** `emu/specs/revcut_reset.spec`: **69 cases / 274 assertions**, 67 RETURNED and two
intentional native-read STOPAT cases, no hard gates. Two independent reachable graphs (component109, caller2501)
and full instruction comparison: **2,610 records, zero address/length disagreements, instruction mismatches or
known-mode exceptions**. Both catalog screens and all 13 reached fragments pass the unchanged detector.
Artifacts: `data/revcut_reset_{crosscheck.tsv,crosscheck_ranges.txt,flow_agreement.csv}`. These selected graphs
are not a complete fresh comparison of every callee executed by the whole caller. Eight byte-verifier checks.

Raw predicate, source identity, replacement semantics, caller slot and conditional held-RPM-band direction
are confirmed. G-01's full fuel-return/cut-per-bounce claim is **UNDECIDABLE-STATIC within this inspected
numeric-limiter boundary**: independent physical unit/sensor anchors, scheduler cadence, downstream injector
actuation, real RPM/MAP trajectory and elapsed cut/feel are not established. Keep all four RPM words,
speed threshold/hysteresis, MAP ceiling and other protection controls stock. No ROM/catalog/harness-policy
changes, call stubs, auth/key stimuli, hardware, live fault provocation, calibration patch or flash authorization.


#### FAILSAFE P0088 high/deviation detector - raw contract confirmed - 2026-12-03
The next Tier 2 defs-only pair after the rail targets is traced through `FUN_00082B9E`, the shared
hysteresis/counter helpers and the P0088 descriptor/dictionary. Contract and bounds: `FAILSAFE_STATE_MACHINE.md` §5.3.
- Armed high condition is strictly >24590+4098; recovery <=24590. Deviation is strictly measured-target >9836
  in raw mode3 with both healthy comparator bits. Ineligible calls reset counters/arm hysteresis without
  clearing latched faults. Counter checks precede increments; no wall-clock period is inferred.
- Matched detector -> real dispatcher/consumer -> evaluator cases produce current P0088 from both terms,
  but absolute high sets `FFF8926A.6` and deviation high sets `.7`. The known rev-limit input is `.7`;
  P0088 alone is not sufficient to claim one uniform protective action. Healthy controls stay clear.
- `emu/specs/failsafe_p0088.spec`: **45 cases / 211 assertions**, all RETURNED, no hard gates or bypasses.
  Ten selected independent graphs / **3,562 two-tool records**, zero disagreements/mismatches/known-mode
  exceptions. Linear catalog hit `82FEE` is the lower half of pointer `82FEC=FFF8A18A`, absent from both
  agreeing graphs; real non-delayed `bf82F16` targets `82FF0`. Nine other catalog screens and all 23 reached
  fragments are clean, with no detector change or bypass. Nine byte checks and two coupled
  keep-stock ranges added, excluding already mapped cells. No catalog, ROM, authentication or hardware change.
- Sensor units/transformation, mode3 physical meaning, real scheduling/cadence, nominal 2/10 seconds,
  whole-car eligibility and physical response remain outside this proof. Keep protection switches,
  thresholds, margins and timers stock. `FFF99846.1` stays parked; no calibration or flash authorization.

#### EGR / FAILSAFE rail-target cross-reference review - docs only - 2026-12-03
- Reviewed original rail proof `ec92d1a` as integrated by [f1b86fe](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/f1b86fe103b76d25234fad2d3f4cfe86cceccd2a). The stock A/B predicates, unsigned minimum and `FFF8C062` output are confirmed in the harness's scoped boundary; this review adds links, not new decoding or a calibration hypothesis.
- `FAILSAFE_STATE_MACHINE.md` §§2/6/6.2 and `egr_timing_path.md` §5 now reference the [§5.2 rail-target contracts](FAILSAFE_STATE_MACHINE.md#52-stock-fail-safe-rail-target-selector). The handling matrix distinguishes `FFF892DA` bits1/2 (rail A/B) from bit3 (injector limp cap), the EGR inhibit and shared cam flag. The DTC map now includes B without inventing an upstream diagnostic source.
- Living bit2 statements are bounded to the known evaluator, consistent with its active preservation/inactive clearing controls. Its real B-target consumer is not proof of a global stock activation path; the older blanket no-writer/dead-stock interpretation is not promoted by these links. A is selected by bit1, B by bit2, both use their unsigned minimum, and with neither predicate set the normal selector runs. The selected fault target replaces normal selection; it is not a demonstrated cap against every possible normal target.
- Identical stock A/B words are 574 raw. Their nominal 50.8 psi label remains DEFS-based, not a measured unit/pressure-response anchor. Native-read identity, local retention, inactive post-selector controls and unknown global B activation keep the original proof bounds. All target/control words and protection switches remain stock; no physical fault or flash authorization follows.
- Validation reran rail targets (70 cases / 152 assertions), limp caps (188 / 526), EGR protections (18 / 60) and the existing flag-to-rev-limit controls (10 / 24), all passing. Pipeline 48/48, 256 byte checks, S0 freshness and generated-file/link checks passed. No new threshold-branch claim follows from those existing controls.
- The P0088 threshold-routing item remains separately pending its integrated proof. No rail-target or EGR cross-reference establishes an unconditional P0088 rev-limit route.


#### P0088 threshold-to-rev-limit routing - PENDING integrated harness proof - 2026-12-03
- Audited living P0088 statements in `FAILSAFE_STATE_MACHINE.md` §§2/3/6/7, its diagrams, `FLASH_DANGER_RANKING.md` and this file's current FAILSAFE row. The retained proof is `FFF8926A` bit7 -> `0x107D0`; a P0088 label alone is not an unconditional rev-limit selector. Existing flag-to-selector evidence is not weakened or presented as new threshold evidence.
- The threshold split under harness validation is absolute-high `0x62BB8` -> bit6 versus deviation-high `0x62BCA` -> bit7. This audit does not mark that split CONFIRMED; its branch-specific proof has not integrated at the inspected [f1b86fe](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/f1b86fe103b76d25234fad2d3f4cfe86cceccd2a) snapshot. Living matrix/overview wording is qualified pending that proof rather than inferring identical fail-safe routing from a shared diagnostic code.
- No conclusion that either branch lacks other protections follows. Threshold values, diagnostic cells, rev-limit tables and keep-stock enforcement remain unchanged. This is documentation only, not a calibration edit, physical fault test or flash authorization.


#### FAILSAFE protective cells - stock rail-target selection confirmed - 2026-12-03
This is the next Tier 2 defs-only protection gap after the limp caps, ahead of the unstarted Tier 3 REVCUT item.
No new ROM, catalog, authentication, physical fault or hardware change is made.

- Consumer `FUN_0016CD74` installs GBR `0x49C40` and reads target A at GBR+`0x174` = `0x49DB4`, and B at
  GBR+`0x172` = `0x49DB2`. Both words equal **574** stock. The real caller `FUN_0016C518` passes
  `FFF892DA` bit1 as A's predicate and bit2 as B's, and supplies output pointer `FFF8C062`.
- Neither predicate: the normal-state selector runs; the fail-safe scalar selection sites are not visited.
  Independent component controls return raw 24590 in state 2, or 16393 with the tested normal override input.
  A only selects A, B only selects B, and both select their unsigned minimum. Native comparison `0x16CF14`
  chooses the B final-read path on equality. This is a **target replacement**, not a demonstrated cap against
  every possible normal target. The tests do not claim the component's other mode combinations occur on the car.
- The values are identical, so numeric equality is insufficient to identify which scalar was selected.
  Positive controls stop after the distinct native reads, check R0 and GBR, and observe both operands before the
  unsigned comparison; negative controls return without visiting the disallowed final-selection site. No ROM
  patch or call stub supplies a distinguishing value. The general minimum rule is decoded from the instructions;
  unequal edited scalar values are not emulated.
- The raw selected value passes through a post-selector override block at `0x4A0CE..0x4A0D3` before being stored.
  Stock mode byte `0x4A0CE` = 0 leaves its conditional floor/ceiling paths inactive; the bound words are 0 and
  65535 at `0x4A0D0` / `0x4A0D2`. This code exists even though constant-folded decompilation omits the disabled
  branches. Both decoded instructions and stock postconditions are checked. Non-stock modes are not activated
  or tested. The consumed mode byte and bound words are now explicitly keep-stock in `data/undocumented_calibration.csv`.
- Full real-caller cases with A, B or both flags set return with `FFF8C062` = 574; no-flag controls skip both
  final scalar-selection sites. The existing injector-driver aggregate's six known source inputs
  (`FFF8A292` bits6/7 and `FFF8A107` bits0..3) are run through evaluator `FUN_0008E7EA` and then the real caller.
  Each sets bit1 and selects A. Bit1 retains after those source inputs clear during a subsequent active evaluator
  call; the inactive evaluator gate clears it. This is not a global key-off-only lifetime claim.
- B is a real consumer of the existing unused-bit finding, `FFF892DA` bit2. The known evaluator does not set it
  from the tested injector-group source inputs; it preserves a deliberately seeded bit2 while active and clears
  it when inactive. A synthetic seeded bit2 selects B in the real caller. This establishes the software contract,
  not a newly proven global stock activation path or an exhaustive inventory of unknown-pointer writers.
- The label **50.8 psi** is the existing definition's nominal conversion, `574 * 0.0884730`. Raw selection and
  output are proven. Absolute pressure units and physical regulation/actuator response remain
  **UNDECIDABLE-STATIC within this inspected selector/evaluator boundary**. A separately unit-bearing conversion
  or calibration metadata would be needed to anchor the pressure unit. Full upstream status/DTC provenance is not reproven. `FFF99846` is not supplied or
  forced, including the separate bit3 argument visible in the real caller; bit1 remains parked.
- Evidence: `emu/specs/failsafe_rail_targets.spec`, **70 cases / 152 assertions**, 66 RETURNED cases and four
  intentional native-read STOPAT cases, zero hard-gate stops. Six selected reachable graphs (consumer, real caller,
  three byte-lookup helpers and evaluator) agree between Ghidra/Capstone in boundaries and full instruction
  comparison: **3,007 records, 0 mismatches, 0 known-mode exceptions**. This is not every callee executed by the
  real caller. Six standard delay-slot screens and all 16 reached fragments pass the unchanged detector.
  Artifacts: `data/failsafe_rail_targets_crosscheck.tsv`, `data/failsafe_rail_targets_crosscheck_ranges.txt`,
  `data/failsafe_rail_targets_flow_agreement.csv`; six `verify_findings.py` FAILSAFE RAIL_TARGETS checks.
- Verdict: **A/B raw predicate, replacement/minimum, source-read and stock output contracts are confirmed**.
  Keep both targets, post-selector controls and protection switches stock. The broader FAILSAFE physical question
  remains open; this result grants no pressure-target edit, modified-image, recovery or flash authorization.

#### EGR / FAILSAFE limp-cap cross-reference review - docs only - 2026-12-03
- Reviewed the harness evidence in [feb6fb2](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/feb6fb20d481fc16b6938b749be856ded997c72e): 188 registered stock-only cases / 526 assertions and the selected-graph artifacts supporting the main/model cap contracts. This review adds no new decoding or calibration hypothesis.
- `FAILSAFE_STATE_MACHINE.md` §6.2 now links §5.1 and distinguishes EGR inhibit `FFF891B8` bit7 / shared cam flag `FFF893A0` bit0 from the limp-cap selectors `FFF891BC` bits2/4 and `FFF892DA` bit3. §6's two cap rows link the proven selector/raw-ceiling contracts without promoting their DEFS-only named-DTC attribution. §8 no longer lists the resolved cap consumers as untraced; complete upstream DTC mapping and rail-target consumers remain unresolved.
- `egr_timing_path.md` §5 links both the cap contracts and handling matrix. The links retain the software-ceiling, local retention/recomputation and shared-calibration bounds: no forced minimum opening, physical actuator guarantee, global only-clear-at-key-off rule, independent edit validation or exhaustive absence of indirect interaction is inferred.
- Validation reran the limp-cap 188 cases / 526 assertions and EGR-protection 18 cases / 60 assertions, all passing; pipeline 48/48, 250 byte checks and S0 freshness passed. Added local link anchors resolve. Only three Markdown files change against `feb6fb2`.
- Keep-stock rules, cells, ROM bytes and the previously recorded UNDECIDABLE-STATIC physical-delete questions are unchanged. The cross-reference change is documentation only; it does not authorize a flash or a change to the EGR or limp-cap protections.


#### FAILSAFE protective cells - stock main/model limp-cap contracts confirmed - 2026-12-03
Selected next because Tier 2 FAILSAFE remains partial and `FLASH_DANGER_RANKING.md` §2.1 listed these two curves
as defs-only. The earlier high-ranked cluster findings are retained; this does not reopen their bounded unit/physical
questions or promote the entire FAILSAFE mechanism to a fully understood vehicle response.

- Tables: pressure-labeled `0x1078C` and injector-labeled `0x107AC`, both 16 u16 cells on axis `0x2B894`.
  Main component `FUN_000D3920` uses descriptors `0x65D3C` / `0x65D48` through `FUN_001B04BC`;
  model component `FUN_0018BF70` uses `0x6BA74` / `0x6BA68` through `FUN_001B0520`. The two helper bodies
  implement the same endpoint-clamped, integer-weighted interpolation. Their endpoint return may be sign-extended;
  both components explicitly recover the unsigned low word before comparing it.
- Real caller `FUN_000D29F0` binds `FFF892DA` bit3 to the injector predicate, and `FFF891BC` bits2/4 to the ORed
  pressure predicates. Its component writes `FFF8B5CE` at `0xD3C5A`. Real model caller `FUN_0018BB80` binds the same
  predicates and writes `FFF8C230` at `0x18C2B2`. Six positive real-caller cases log the actual descriptor calls;
  four negative real-caller cases return without hitting the corresponding lookup site. These outputs are already
  the third main/model comparison pair in MONITOR (§4.1); they are not two independently proven physical actuators.
- Let `H(x) = min(46019, 10 + floor((x & 65535) * 58891 / 32768))`, where x is the component's first raw argument.
  Each selected fault branch replaces the prior selected intermediate with `min(H(x), curve(raw RPM))`.
  The fault result is therefore a **ceiling**, not a forced minimum opening. At raw RPM 8192, request 32000 gives
  11907; request 1000 gives 1807, below the curve value. All 16 stock nodes, low/high clamps and exact weighted
  interpolation controls pass in both implementations, including the small 8032-to-8065 rise between raw RPM
  18432 and 20480; the curve is not asserted globally monotone.
- This is **not** simply `min(previous selected value, curve)`. In the alternate input-mode component control, a
  prior zero becomes 11907 when the injector predicate is selected. A prior additive intermediate of 63437 becomes
  1807 for request 1000. These prove local replacement/priority semantics, not reachability of those mode combinations
  on the car. Earlier/later fault override branches exist and a final raw-mode predicate can force zero; no new physical
  meaning or whole-controller protective guarantee is assigned to those other inputs.
- The pressure and injector curves are identical stock, as are the two neighboring fault-override curves. Numeric
  equality alone cannot identify which branch ran, so the spec asserts real lookup return addresses and descriptor
  arguments without patching any cell. Both the control and monitor use the same calibration cells: a matched monitor
  output is **not an independent validation of a calibration edit** to these limits.
- The native shared words `0x2B88E` / `0x2B890` / `0x2B892` are 10 / 46009 / 58891. The definition's nominal
  percent encoding `(raw - 10) / 460.09` matches the native offset/span. This is a software representation anchor,
  not a measured throttle-angle or actuator-position calibration. The three words are now explicitly keep-stock in
  `data/undocumented_calibration.csv`; no ROM cell, definition scaling or protection switch is changed.
- Producer controls run the existing evaluator `FUN_0008E7EA`, then each real caller, with the ROM untouched.
  `FFF891BC` bit2 derives from `FFF8B248` bits0/1, and bit4 from those plus `FFF8B247` bits0..6. These are
  recomputed during an active evaluator call and clear when their source inputs clear.
  `FFF892DA` bit3 is set from the union of the existing injector-group inputs (`FFF8A271` bits1..4,
  `FFF8A292` bits6/7, `FFF8A107` bits0..3). It **retains** an already-set value on a later active call with those
  inputs clear; the evaluator's inactive gate clears it. Chained controls prove all listed positive sources, active
  retention, inactive clearing and pressure recomputation. They do not establish a global only-clear-at-key-off rule,
  an exhaustive list of other writers, or the complete upstream DTC/status-generation and actuator chains.
- Evidence: `emu/specs/failsafe_limp_caps.spec`, **188 cases / 526 assertions**, all RETURNED; no ROM overrides,
  call stubs or authentication/key-state stimuli. The evaluator uses its existing raw enable precondition; its physical
  operating-state meaning is not inferred. Seven selected reachable graphs (two real callers, two components, two
  lookup helpers and the evaluator) agree between independent Ghidra/Capstone walks and instruction decoders:
  **4,462 records, 0 mismatches, 0 known-mode exceptions**. This is those selected graphs, not every callee executed
  by the real callers. All seven standard delay-slot screens and all 22 reached code-fragment screens pass,
  using the unchanged detector; no emulator case hits a hard gate.
  Artifacts: `data/failsafe_limp_caps_crosscheck.tsv`, `data/failsafe_limp_caps_crosscheck_ranges.txt`,
  `data/failsafe_limp_caps_flow_agreement.csv`; eight `verify_findings.py` FAILSAFE LIMP_CAPS checks.
- Verdict: **the named curves' raw main/model selector and ceiling contracts are confirmed** at this software boundary.
  Direct mapping of every pressure-status bit to a named DTC, complete upstream status provenance, physical actuator
  response and vehicle timing are not proven here. Keep both curves, shared conversion words and protection switches
  stock. The broader FAILSAFE cam-flag physical question remains open; no flash/hardware authorization is inferred.


#### Four pointer-relative writer hunts - existing identities revalidated; local contracts confirmed - 2026-12-03
This follow-through validates prior findings, not four new discoveries. Historical result entries below are unchanged.
The stale "writer still open" wording in the living CAM/workstream status is corrected.

| Target | Identified operational write | Fresh proof and boundary |
|---|---|---|
| CAM `FFF8AE6E` bit7 | `FUN_00120034`, `0x120C46`, `bst.b #7,@(7,r10)`, r10 = `FFF8AE67`; output of `FUN_0012A5EC` | Existing `cam_1x2x_flag.spec`: 12 cases / 27 assertions, including full-parent set, dirty-bit clear and hold. Raw latch threshold `0xD999`, two-low-call release and trigger controls retained. This does not newly identify all physical latch inputs. |
| EGRREQ `FFF8B05E` bit5 | `FUN_001469C0`, `0x146C04`, `bst.b #5,@(0,r12)` from `FUN_00146F50`; init clear `0x14688C` in `FUN_00146880` | Existing `egrreq_u03.spec`: 10 cases / 20 assertions with six-condition knockouts. Two new dirty-request controls prove active setter-to-zero and initialization clear. Request generation/readiness/physical-module identity are not inferred from synthetic status values. |
| `FFF8938A` bit7 | `0x1E25A8` assigns bit0 returned by `FUN_00006E04`; real pointer/helper/input sequence at `0x1E2580..0x1E25AC` | Fragment reads `FFF8D424`, threshold `0x632EC` = `0xFFFF`, hysteresis `0x632EE` = `0x0400`, and previous bit7. False-to-true requires raw `0xFFFF`; once true it holds at `0xFBFF` and clears below that. Six boundary controls preserve other byte bits. |
| `FFF892DB` bit6 | `FUN_0008B9C4`, set `0x8BA20`, clear `0x8BA70`; the shared-tail code is also present under `FUN_0008AEAC` | With bit7 set, local state 7 with counter >24 and command = current = 0 selects state 4 and sets bit6; state 4 holds below counter 27, then moves to state 5. From state 5, counter >31 and raw command > current value selects state 6 and clears bit6. Inactive bit7 selects state 0 but **retains bit6**, not an unconditional clear. Boundary, hold, two-call and counter-saturation controls pass. Upstream physical meaning/stock reachability of the state inputs is not established here. |

- New `emu/specs/writer_gate_paths.spec`: **17 cases / 72 assertions**. Together with the two existing specs above:
  **39 cases / 119 assertions**, stock-only, no call stubs, ROM overrides or auth/key-state stimuli. The local state-machine
  bit7 is a component precondition, not a key-authentication model or proof of a whole-vehicle operating state.
- The `938A` case starts after unrelated task calls, uses the genuine prologue register mask `0xFFE7FFFF` and actual
  helper/store sequence, then stops just after the bit write. Its entry is an explicit fragment, not a new catalogued
  function or evidence of complete scheduler execution. No task-context, authentication or code patch is invented.
- Fresh two-tool evidence: **eight reachable logic/helper graphs plus two explicit caller/store sequences**:
  `0x120C0C..0x120C4A` and `0x1E2580..0x1E25AC`. **987 decoded records, 0 mismatches, 0 known-mode exceptions**
  (`data/writer_hunts_crosscheck.tsv`, ranges in `data/writer_hunts_crosscheck_ranges.txt`, graph summary
  `data/writer_hunts_flow_agreement.csv`). This is the stated writer slice, not raw agreement over all CAM calculations.
- Standard delay-slot screens pass nine relevant catalog regions/helpers; the uncatalogued task fragment is also
  screened at its exact boundaries using the unchanged screening logic. No run hits a hard gate. Existing writer-byte
  checks and two new pointer/helper/calibration binding checks pass. The undefined `0x632EC..0x632EF` pair is added
  keep-stock in `data/undocumented_calibration.csv`; no calibration is edited.
- Verdict: the four requested **writer identities and stated local contracts are confirmed**. This is not an exhaustive
  inventory of every indirect/shared-byte writer, does not reopen the broader physical questions, and does not grant
  calibration/flash authorization. `FFF99846` bit1 remains the already parked live-only item; it was not statically
  re-hunted, forced or modeled. Stock ROM and `functions.csv` are unchanged, so no new catalog handoff is required.


#### GKWH / D-66 - final absolute-scale attempt: UNDECIDABLE-STATIC (inspected boundary) - 2026-12-03
- The accepted quantity/gear-advice result is retained. This finite attempt inspected the three S0 descriptor records,
  their resolved references/indirect-reference inventory, complete consumer `FUN_00125288` and lookup `FUN_001B5264`.
  Descriptors `0x6996C`, `0x69998`, `0x699AC` are identical 20-byte records, all pointing at the **same** 20x20 u16 map
  `0x3FE0A`, not three independent unit references. Resolved lookup calls are `0x125652`, `0x1257EE`, `0x125886`.
- The lookup clamps raw inputs and interpolates raw u16 cells using axis-span weights; no mass, time, energy or /32
  physical conversion enters it. Consumer values are stored at `FFF85844`, `FFF8584E`, `FFF8584C`. Margins from signed
  calibrations `0x3F908` = 3 and `0x3F906` = -30 divide the current value by dimensionless 200 before comparison.
  These margins retain C's own unknown encoding; the literal 200 is not an absolute mass/energy reference.
- `9549.3` is the torque/rpm-to-power conversion, not a consumption conversion. The nearby `32.767498` constant encodes
  **power** into `FFF85846`; it does not divide C by 32. C is mirrored into `FFF85828`, `FFF85830`, `FFF85832` and exported
  raw through output pointers. Power is exported separately; no independently measured fuel-mass term is formed here.
- Let `C_phys = alpha * C_raw`. Relabeling the unknown physical unit applies the same alpha to each C value, its margins
  and encoding bounds, without changing raw data, execution, float order or advice. Integer truncation/saturation can
  matter if ROM numbers are numerically rescaled; that is **not** the unit-relabeling argument. Neither picks alpha here.
  Stock words 7703..26289 divided by 32 give 240.71875..821.53125; plausible shape/range is not physical-unit proof.
- Fresh unmodified `emu/specs/gkwh_d66.spec`: **2 cases / 21 assertions**, no call stubs, ROM overrides or auth/key writes.
  Both inspected functions pass mandatory delay-slot screens. Independent recursive walks agree on addresses/lengths:
  **993 reachable records** across the consumer and helper (`data/gkwh_scale_flow_agreement.csv`, `data/gkwh_scale_crosscheck.tsv`,
  `data/gkwh_scale_crosscheck_ranges.txt`). Comparison has **0 unclassified mismatches and 5 explicit KNOWN-SZ differences**,
  at `0x1256E8`, `0x125760`, `0x125784`, `0x125804`, `0x125822`. These differ in floating-register/transfer-size operands and
  effective displacement under the Floating-point Status/Control Register (FPSCR) SZ context; this is **not raw decoder
  agreement**. Details are preserved in `data/gkwh_scale_mode_differences.txt`; no mode-tool fix or live-caller proof is claimed.
- Five byte checks pass. Descriptor dimensions/copies, power math and dimensionless margins are pinned; the candidate
  /32-range check is explicitly plausibility only. The near-32 power-encoding check is not a C-unit anchor. Stock image,
  unit metadata and `functions.csv` are unchanged.
- Boundary: no absolute anchor was found in this descriptor/helper/consumer slice. S0's three resolved references are
  not an exhaustive indirect-access proof. Downstream exported-value consumers and the live caller were not exhausted;
  a noanalysis-project reference query was invalid negative evidence and is not used to claim their absence.
- Verdict: **UNDECIDABLE-STATIC for x/32 = g/kWh within that boundary**, not a claim that no anchor could exist elsewhere.
  Settling evidence must connect this exact encoding to units: authoritative matching calibration metadata; a consumer
  with all factors traced to an independently unit-bearing mass/energy quantity; or trustworthy paired fuel mass rate
  (g/h), shaft power (kW), operating point and interpolated C_raw, giving `alpha = fuel_mass_rate / (power * C_raw)`.
  Multiple points are needed to separate a constant scale from model mismatch. Ordinary injector/fuel estimates are
  not independent anchors unless their own mass calibration is established. These are evidence requirements, not a car
  test protocol. No switch edit, fault provocation, flash or additional unbounded search is proposed.


#### SCALE255 / D-23,D-24 - final per-table normalization attempt: UNDECIDABLE-STATIC (inspected consumers) - 2026-12-03
- The existing structural refutation of three independent /255 stages is retained. Primary `FUN_000D8054` and
  secondary `FUN_000D7ABC` use composite binary32 constants `0x2E808080` / `0x2B808080`, respectively near
  `1/(255*2^26)` / `1/(255*2^32)` (both relative factors are `0.9999999403953552`, not exact rational equalities).
  These are aggregate conversions, not labels attached to a particular gain table.
- The finite attempt checked both consumers, caller `FUN_000D49D0`, pedal-byte producer `FUN_000DDDD8`, barometric-byte
  producer `FUN_000DF91C`, lookup helpers and known references. Primary mode 2 multiplies the pedal byte `FFF8AC25`,
  barometric byte `FFF8AC3A`, constant 256, RPM blend `FFF8CBF9`, a u16 lookup term and the start-type coolant byte.
  Its alternate branch only decays the stored composite through another lookup; it does not normalize one gain in
  isolation. A catalog scan decompiled 7,772 / 7,774 functions and found the two raw argument bytes only in the caller
  and their producer task `FUN_000DD31C`. Failed functions and indirect/indexed consumers are not claimed exhausted.
- The allocation is underidentified here: `(R/255)*(C/256)` and `(R/256)*(C/255)` are the same composite for every R,C
  when the rest of the conversion is fixed. Relabeling factors does not change this program, its float-operation order,
  raw bytes or observed output. The additional pedal/barometric arguments also prevent forcing the lone aggregate /255
  onto one of the three originally discussed gains without a separate anchor.
- Exact RPM blend: `wc = min(65536-w,65535)`, then `(wc*closed >>16) + (w*open >>16)` with separate truncations.
  The w=0 endpoint saturates to 65535; an unconditional `65536-w` formula misses that case. For equal raw 255 inputs,
  independent integer enumeration of all 65,536 weights gives 254. `emu/specs/scale255_split.spec` verifies 16 boundary/
  interior weights and two cranking-mode controls: **18 cases / 54 assertions**, no call stubs or emulated ROM overrides.
  The older patched-cell probes are not needed or rerun for this final stock-only attempt.
- Two-tool evidence: independent reachable graphs agree for ten functions; **1,519 instructions, 0 mismatches**
  (`data/scale255_flow_agreement.csv`, `data/scale255_crosscheck.tsv`, ranges in `data/scale255_crosscheck_ranges.txt`).
  Four `SCALE255` byte checks pass, including the saturated complement. Delay-slot screens pass the emulated function/
  continuation/helper coverage; no new run hits a hard gate. Stock image and `functions.csv` are unchanged.
- Verdict: **UNDECIDABLE-STATIC for the per-table /255-vs-/256 labels within this inspected boundary**. Do not normalize
  all three maps to a common convention. Settling evidence must fix the relevant per-factor unity/units, such as
  matching calibration documentation or a separately normalized consumer that distinguishes the surviving allocations. An aggregate injector-pulse measurement
  alone, even with known raw inputs, cannot distinguish a denominator-label exchange; this replaces the measurement
  suggestion in older entries. No car experiment, flash, calibration edit or further unbounded search is proposed.


#### PEDALLIM / U-01 - `0x625C3` bit 7: component contracts proven; full wording UNDECIDABLE-STATIC - 2026-12-02
- Scope: bounded static/emulator analysis only. The mapped switch is bit 7; factory byte `0x625C3` is 0 and remains
  keep-stock. Of the four supplied read sites, `0xCEFC6` and `0x115D14` test mask `0x80`; `0x10CE70` and `0x10CEF4`
  test **`0x08`**, not bit 7. The latter flags must not be counted as effects of this switch. This is not an exhaustive
  claim about every possible indexed/indirect byte reader.
- First bit-7 path: `FUN_000CEFB0` passes the extracted disable Boolean as parameter 5 of `FUN_000CF9E8`. Nonzero
  inhibits eligibility, resets four time counters and clears the request latch; sample history and separate qualifier
  state can still update. Stock counter thresholds are 375, 875, 3750, 3750. No physical time unit is assigned.
  The word-input bands, raw coolant-input gate `0xA000`, speed-byte conditions/anomaly history and other inhibits are
  explicit inputs, not authentication/key-state substitutions. Threshold -1/equality, saturation and inhibit controls pass.
- The request output is published in `FFF8ABE1` bit0. In the tested running-state control, `FUN_000CD16C` selects mode
  `0x19` from it; `FUN_000C9240` then caps the selected numeric request at `max(32000 - reduction, 0)` before independent
  final overrides, writing `FFF8B45C` in the actual parent. Example: selected 30000 and reduction 10000 produce 22000 in
  mode `0x19`, versus 30000 in the matched ordinary-mode control. Other modes still select their own limits; this is not
  a proof that setting the switch removes all caps, preserves a final actuator command, or instantly clears every state.
- Second bit-7 path: `FUN_00115BCC` calls selector `FUN_00116980` with that Boolean, `FFF8AE09` and output `FFF8AE0A`.
  Zero passes the input; nonzero selects `0x80`. Producer `FUN_00116914` first computes `FFF8AE09` from inputs
  `FFF8ABC2` / `FFF99835` and private byte `FFF854F4`. Factory scalars `0x31452..0x31454` = `00 80 80` make **both**
  recurrence branches produce `0x80` for every possible prior byte. All 256 prior states in each branch are asserted;
  no auth/key memory or real ECU state is forced. This is an identified producer/selector chain, not a guarantee for
  externally modified RAM or an unproved scheduler.
- `FFF8AE0A` feeds `FUN_00116A9C` alongside the mapped Target Boost IAT and Baro Compensation. It computes
  `B = min(2 * IAT_byte * baro_byte, 65535)` then `min(floor(aux_byte * B / 128), 65535)`; `0x80` is exactly neutral.
  All 16 stock IAT nodes and five baro-byte controls pass, including saturation. The combined factor `FFF8BA3E` feeds
  `FUN_001169B0`, whose descriptor `0x6938C` resolves to mapped Target Boost data `0x31868`. This establishes a boost
  compensation use, not a direct pedal/throttle actuator clamp or complete final-actuator coverage.
- Evidence: `emu/specs/pedallim_u01.spec`, **623 cases / 1,887 assertions**, no function-call stubs, emulated ROM
  overrides, or auth/key-state memory writes. Direct component disable arguments test the helper contract without
  changing byte `0x625C3`. Ghidra and Capstone recursive walks agree for 14 reader/binding/consumer/helper functions:
  **6,107 reachable instructions, 0 decode mismatches** (`data/pedallim_flow_agreement.csv`, `data/pedallim_crosscheck.tsv`,
  ranges in `data/pedallim_crosscheck_ranges.txt`). Eight byte checks pass. All seven emulated functions/helpers pass
  mandatory delay-slot screens; no run hits a hard gate. `functions.csv` and the stock image are unchanged.
- Verdict: **High confidence in those component contracts**, but **UNDECIDABLE-STATIC for the full U-01 wording**:
  "the pedal speed limiter ... with its speed-signal-fault fallback and two other pedal limits" does not identify
  the unnamed limits by address/output. The proved gate/cap and stock-neutral boost selector do not establish every
  physical-purpose clause or the "never cut back by them" guarantee. Definition provenance or factory signal/symbol
  documentation identifying the named limits/fallback would let that exact claim be checked; do not toggle a car's
  protection switch to infer it. This is a claim-identification gap, not a reason to force a missing live state.
- Tier 1 and keep-stock remain. Undefined request-gate calibration block `0x244DC..0x24505` and auxiliary recurrence
  scalars `0x31452..0x31454` are recorded keep-stock in `data/undocumented_calibration.csv`. No switch edit, car fault,
  modified flash, EGR deletion or additional limiter-decoding scope is authorized by this result.
#### EGR-delete protection handling - CONFIRMED status consumers; live state UNDECIDABLE-STATIC - 2026-12-03

- Scope is stock-code analysis, not a flash-ready delete configuration. DTC names/cell masks follow the definitions; all code bytes come from the unchanged stock image. No keep-stock rule is relaxed.
- `FUN_0008E7EA` reads current-status base `FFF81360`. P0400 status `FFF81372` bit4 directly reaches test `0x8EAAE` and `FFF891B8` bit7 set/clear sites `0x8EABC` / `0x8EAB4`, independently of P0400 Enabled or Fail-Safe membership. This group reaches EGR-model p22 (stack n17 at `FFF9EF64` in the task-entry test) and inhibits permit when diagnostic bypass is clear.
- P0403 status `FFF813B8` bit2 contributes to that same inhibit group through Enabled AND current status at `0x8EA42`. Stock Enabled `0x4CAC8` bit2 is clear, so the synthetic P0403 status does not set this inhibit in stock. An Enabled-overlay control sets it; removing Fail-Safe membership in the same control does not remove the inhibit.
- The shared path is distinct. Fail-Safe membership `0x63302` bit4 / `0x63348` bit2 AND current status feeds `FFF893A0` bit0. Both synthetic statuses contribute under stock masks, including P0403 with its Enabled bit clear. Removing P0400 membership leaves its direct inhibit set; another masked status can keep the shared flag set. Clearing EGR Enable in emulator memory does not erase an existing P0400 status's flag effects.
- The evaluator is active with `FFF99809` bit3 or `FFF8B251 == 0xA5`; the inactive-path control clears these group flags. Chained evaluator -> `FUN_00120E44` -> `FUN_00120034` cases show the shared flag reaches `FFF8919E` bit0 and forces `FFF8AE69` bit3 off. This proves flag behavior, not physical cam response. Existing permit, gate-selector and conditional BASETIMING evidence remains applicable.
- Two-tool check: Ghidra SLEIGH + Capstone over `8e7ea-8f62c`, 1,662 instructions, 0 mismatches. `emu/specs/egr_delete_protections.spec` has 18 cases / 60 assertions, no stubs; it covers synthetic statuses, neighbor/other-status controls, evaluator gating, task p22 wiring, cam chaining and isolated emulator-memory overlays. Six new `verify_findings.py` checks pin the bitmap bases, asymmetric status tests, shared-mask operations and task extraction. Overlays are semantic controls, not proposed calibration settings.
- **UNDECIDABLE-STATIC for this vehicle:** the active third-party calibration, actual monitor generation/retention/readiness, runtime bypass/task state and physical cam effects are not established by stock status injection. A verified read-only calibration comparison plus existing DTC/readiness observations, raw status/permit/selector flags and independently identified cam targets/actual angles would settle the corresponding live questions. Observe naturally occurring states only; do not clear diagnostics, provoke faults or perform actuator/flash operations. Raw stock addresses are observation targets, not verified logger commands for a different calibration.

##### Physical-delete questions that remain UNDECIDABLE-STATIC

| Question | Why the static/emulator evidence cannot settle this vehicle's state | Read-only evidence that would settle it |
|---|---|---|
| Which calibration/cell values are active? | The analyzed image is stock; an existing third-party tune is not identified by physical EGR absence or a cleared MIL | A validated read-only calibration comparison with identity/provenance and actual Enabled, Fail-Safe, `0x37C0A` bit5 and `0x37C0B` bit6 values. A RAM log alone cannot prove flash contents |
| Are P0400/P0403 generated, retained or ready in ordinary operation? | The fixtures inject current-status bits into a consumer; they do not reproduce real sensor inputs, monitor execution/history or inspection readiness | Existing read-only DTC current/pending/permanent and readiness observations, synchronized with `FFF81372` / `FFF813B8`, evaluator gates, coolant, load and speed over ordinary observed conditions. No diagnostic clear or forced-fault experiment |
| What permit/timing state is actually selected? | Bypass, evaluator/task gates and stored outputs vary at runtime; a missing EGR valve does not fix software flags | After verifying addresses against the actual image, timestamp `FFF99846` bit1, `FFF99809` bit3, `FFF8B251`, `FFF8938A` bit7, `FFF892DB` bit6, `FFF891B8`, `FFF893A0`, `FFF8ADCF` bit0, `FFF8ADD1` bit7 and selection states `FFF8428A` / `FFF8428C`, with independently identified pedal/TGV context |
| What is the physical cam/ignition effect and safety margin? | `FFF8919E` / `FFF8AE69` flag transitions are not measured cam angles, combustion response or tune validation | Synchronized shared/cam flags (`FFF893A0`, `FFF8919E`, `FFF8AE69`, `FFF8AE6C`), independently identified requested/actual intake/exhaust cam angles, RPM/load and existing ignition/knock references. Use naturally available states or suitable reference data; do not provoke a fault to obtain a contrast |

The observation method, actual-image address mapping and sampling cadence must be validated before collection. Use the existing read-only logging protocol and abort limits. A missing status transition or unavailable reference leaves the corresponding question UNDECIDABLE-STATIC; it is not a reason to clear diagnostics, activate missing hardware or relax unrelated protections. `FAILSAFE_STATE_MACHINE.md` §6.2 carries the handling matrix; no delete-cell values are approved or marked flash-ready.


#### DASHPOT / D-57,D-58 - idle-feedback carry-over limits `0x2C962` / `0x2C958`: CONFIRMED (High) - 2026-12-02
- `FUN_000FB584`, called by idle parent `FUN_000FE91C` at `0x100238`, captures on a falling `FFF8ADA0` bit4 while
  engine state is 3. The parent passes prior-cycle bounded feedback `FFF8B7F8`, RPM change `FFF8D576` and throttle
  above idle `FFF88DCC`. Capture adds that feedback to the old residual, saturates signed overflow and clamps through
  direct scalar words `0x2C90C` / `0x2C90E` (-2375 / 4751). Private current/reference are `FFF84E80` / `FFF84E82`;
  carry output is `FFF8B7EC`. No falling edge means no new capture; a repeated capture adds the surviving residual.
- The captured term is **bounded combined feedback**, not a proven pure integral: `FUN_000FB954` composes feedback
  terms and `FUN_000FB744` bounds the result. With its calculation enabled, `FUN_000FB744` zeros `FFF8B7F8` when
  the same bit4 enable clears. If the separate calculation-enable input is false, it instead preserves its prior
  correction; the frozen-update test covers this boundary rather than promising unconditional clearing.
- On following calls, release tables `0x2C910` / `0x2C928` (descriptors `0x68558` / `0x68564`) move positive/negative
  carry toward zero using RPM change. At zero RPM change, positive 1000 becomes 993 then 986; negative -1000 becomes
  -981 then -962. A zero calibrated release can hold the carry; sufficiently large release reaches zero without changing sign.
- Positive D-58 / negative D-57 descriptors `0x68570` / `0x6857C` use throttle-above-idle axis `0x2C96C` and data
  `0x2C958` / `0x2C962`. Each signed bound is **captured reference * u8 gain /255**, truncating toward zero (explicit
  `divs` by `0xFF` at `0xFB5EC` / `0xFB616`), not /256 and not a repeatedly compounded fraction of the residual.
  Stock gains at raw axis 0/5242/10485/15728 are positive 255/127/76/25 and negative 255/127/0/0. Reference +/-1000
  at 5242 bounds carry at +/-498; a second release is +491/-479 while the reference stays +/-1000. Zero negative
  bound can clear the negative carry on a release call. Thus gradual release is demonstrated, not guaranteed in every cell.
- `FUN_00100D50` adds signed carry to `2*base + current bounded feedback`, before the existing gain, floor and cap.
  The parent calls carry capture before refreshing the bounded feedback, then supplies both to this sink. In the
  unit-gain, uncapped bench control: base term 2000 + feedback 1000 + carry 0 gives 3000; after modeled idle exit,
  feedback 0 + captured carry 1000 still gives 3000; the first release carry 993 gives 2993. These are conditional
  component controls, not a guarantee of continuity across all controller modes or a measured car response.
- Evidence: `emu/specs/dashpot_d57_d58.spec`, **30 cases / 104 assertions**, no function-call stubs or emulated ROM
  overrides. Capture signs/no-edge controls, repeated capture, absolute bounds, engine-state clearing, release sign/
  zero/fast cases, exact fractional limits, held-reference behavior, source update/freeze and sink floor/addition are covered.
  Independent Ghidra and Capstone recursive graphs agree for eight functions; **4,900 reachable instructions, 0 decode
  mismatches** (`data/dashpot_flow_agreement.csv`, `data/dashpot_crosscheck.tsv`, ranges in `data/dashpot_crosscheck_ranges.txt`).
  Eight `verify_findings.py` checks pass; mandatory delay-slot screens pass all eight functions with no run hitting a hard gate.
- Verdict: **CONFIRMED (High)** for feedback carry-over on enable exit, calibrated release, signed fractional bounds and
  addition to the air request. "Dashpot-like" is supported without claiming a pure integral, fixed physical cadence or
  universal continuity. The undefined absolute capture bounds are now keep-stock in `data/undocumented_calibration.csv`.
  Both tables are Tier 3 idle/driveability risk; this is not permission for a car edit or a modified flash.


#### TIPIN / D-35 - extra-pulse RPM multiplier `0x3CEB6`: latent role CONFIRMED (High), identified stock new-arm path disabled - 2026-12-02
- `FUN_00105450` reads descriptor `0x68BFC` at `0x1054A2` with engine-speed byte `FFF8D42C`. The u8 gain multiplies
  the raw candidate and shifts right 7: **x/128**, as defined. With identical positive-change inputs, stock gains
  64, 20, 12 produce raw candidates 182, 56, 34. The parent `FUN_001060E0` writes the result at `FFF8B8E0`.
- Opening-change predicate: `FUN_00077EDC` computes `D447 = min(255, u16(FFF8D444) >> 2)` and
  `FFF8D452 = clamp_u8(128 + current D447 - two-producer-calls-old D447)`. `FFF8D444` also supplies the verified
  Throttle Area from Throttle Position map. Initialization `0x7824A` sets the change byte to 128. Thus >128 means
  positive opening change; neither sample cadence nor degrees/second is asserted.
- Model-flow predicate: `FUN_000C8248` uses throttle-area / flow-curve descriptors `0x64F6C` / `0x64F78` and RPM to
  build proxy `FFF8B3F8`. Its resolved tail helper `0xC818C` subtracts the four-producer-calls-old sample, saturates
  and adds `0x8000`, then filters through `0x6EA4` using `u8(0x3D472) << 8` (stock `0xFF00`) into `FFF8B3F6` / `FFF8CC14`.
  A model-flow change is not itself proof of a trigger: RPM alone can change this proxy at fixed opening.
- Actual arm gate `FUN_00106D40` requires opening change > byte `0x3CEE6` (128), model-flow change > word
  `0x3CEE8` (`0x87D0`, i.e. +2000 above the offset), and an additional context compare against byte `0x3D156`.
  At `0x106DD0`, stock `0xFF` is loaded by signed `mov.b` as `0xFFFFFFFF`; `cmp/hi r2,r7` at `0x106DD6` requires
  unsigned r7 > `0xFFFFFFFF`, impossible. The delay-slot assignment of 1 is overwritten by the old latch on the
  untaken path. Therefore this gate can preserve or clear `FFF8514B`, but **cannot change 0 to 1 on this stock image**.
- Reset is not assumed: the startup copy `FUN_0008A4BC` takes ROM `0x1F09F8` to RAM `0xFFF84000` using end descriptor `0xFFF88982`;
  private latch `FFF8514B` comes from ROM byte `0x1F1B43` = 0. A real reset from `0xE8` with that private latch initially
  1 reaches OS idle `0x1E1950` with it clear (write at `0x8A4CA`). Module initializer `FUN_001057A8` clears `FFF8ABFA`
  bit7, held model-change `FFF8B8DE` and output `FFF8B8E0`. All 256 context-byte inputs, with maximum positive opening /
  model-change inputs and the other tested gate conditions eligible, leave a zero latch zero. A deliberately primed
  latch can persist, so this is an identified-path/reset invariant, not a guarantee about arbitrary RAM writes.
- Trigger scan coverage: 7,772 of 7,774 catalogued functions decompiled; only `FUN_00106D40` mentioned the private arm
  latch in the successful output. The two failed functions and unknown-pointer writers are not claimed exhausted.
  The scoped finding is the blocked new-arm branch above, not a universal assertion that no RAM writer can prime it.
- `FUN_001053D4` captures `FFF8B3F6` into `FFF8B8DE` only on a rising `FFF8ABFA` bit7, otherwise holding it.
  The latent pulse computation additionally requires engine state 3, mode 4 and RPM word below `0xFF00`; negative or
  zero held model change gives a zero candidate. Coolant /64, the secondary opening-change gain /128 and event gain /128
  also apply. For the same event token `FFF88C1E`, the output holds max(candidate, previous); zero RPM gain alone does
  not clear an already held pulse. A token change or loss of eligibility permits clearing. Positive leaf tests do
  **not** establish that the ordinary stock arm path runs.
- Evidence: `emu/specs/tipin_d35.spec`, **288 cases / 897 assertions**, no function-call stubs or emulated ROM overrides;
  the reset case uses the existing minimal peripheral model. Tests cover opening-change sign/clamps/init, model-flow
  direction, sample hold, RPM gain /128, cold/eligibility knockouts, token hold/release, real-reset clearing, exhaustive
  context-byte arm barrier and explicitly primed-latch persistence. Ghidra and Capstone recursive walks agree for
  30 compared functions; **1,877 reachable instructions, 0 decode mismatches** (`data/tipin_flow_agreement.csv`,
  `data/tipin_crosscheck.tsv`, ranges in `data/tipin_crosscheck_ranges.txt`). Eight `verify_findings.py` checks pass;
  mandatory delay-slot screens pass the new emulated functions/helpers, and no run reaches the hard gate.
- Verdict: **CONFIRMED (High)** for the latent positive-change predicates, RPM-gain role and identified stock arm barrier.
  This supports the "tip-in" inference at the code level without claiming an active stock pulse or an injector event
  on a car. Six undefined gain/axis/filter/threshold ranges are recorded keep-stock in `data/undocumented_calibration.csv`.
  TIPIN is Tier 3 latent driveability risk; do not treat this as permission to enable the blocked arm path.
#### EGRREQ / U-03 - normalization CONFIRMED; remaining physical anchors UNDECIDABLE-STATIC - 2026-12-02

**Result.** The stock call path establishes effective /255 reduction, not /256. Several inputs now have exact computational identities. Absolute physical interpretations not anchored by code or independently validated definitions remain UNDECIDABLE-STATIC; they are not promoted from address names or plausible thresholds.

##### Normalization
- `FUN_00109600` writes `FFF8ADD5` = 255 at the beginning of the EGR task. `FUN_00109298` multiplies that companion byte, target byte `FFF8ADD6` and reduction byte `FFF8ADDB` using binary32 constant K = `0x32CE68CC` at `0x1093C0` (2.4029212397636002e-8), then applies its float clamp, output scale 640 and integer conversion. K x 640 x 255^2 = 0.9999997031400198. Before downstream caps, the idealized stock expression is therefore target x reduction / 255, with the recorded float/integer rounding, not an exact rational division.
- With companion 255, target 191 and reduction 254, emulation returns 190; replacing the effective reduction normalization with /256 would give 189. With reduction 255 it also returns 190, not 191, because the constant and arithmetic round below ideal unity. Thus defs' 255 = 1.0 is a normalization convention, not a bit-exact no-op promise. Reduced values 128/114/0 return 95/85/0 in the same vector. No ROM calibration was changed.
- CONFIRMED applies to this stock call path and its exact arithmetic. It does not assign independent physical dimensions to every commutative factor or establish actual EGR flow. A live scalar log cannot distinguish algebraically equivalent factorizations; independent physical flow/intake measurements would anchor absolute EGR fraction. Positive-flow validation is unavailable on the physically deleted vehicle and would need a suitable reference vehicle or bench, not fault-provoking changes to this car.

##### Input identities and remaining limits

| Input | Static/emulator result | Verdict and missing anchor | Read-only log that would settle the physical question |
|---|---|---|---|
| `FFF8ABB6`, `FFF88DD4` | Established load and coolant channels from D-34; the setter tests coolant > `0x7FFF` and a load band | Existing CONFIRMED evidence retained; no new physical claim | No new log needed for the existing D-34 claims |
| `FFF88FE8` | `FUN_000B0544` computes signed-saturated `FFF88DEE - FFF88FF2` unless state `FFF8A862` is 7. `FUN_000AFB10` shifts pedal history (`FFF88FF2 <- FFF88FF0 <- FFF88DEE`). Current pedal identity comes from PEDAL / D-62 | CONFIRMED pedal-history delta in raw pedal units, not a derivative per second. UNDECIDABLE-STATIC time interval without the relative task schedule | Timestamp `FFF88DEE`, `FFF88FF0`, `FFF88FF2`, `FFF88FE8`, `FFF8A862` and the existing pedal logger through gentle pedal changes. Resolve task/sample cadence before converting the delta to %/s |
| `FFF88DD8` | `FUN_0008C72A` computes saturated `(FFF889F2 * 2048 - 20480) / 5`; byte 50/70/90 yields 16384/24576/32768. Existing S0 endpoints identify the input of IAT-labelled tables | CONFIRMED numeric conversion; IAT role is DEFS-supported. Absolute sensor/fault-substitute interpretation is UNDECIDABLE-STATIC in this bounded trace | Compare `FFF889F2`, `FFF88DD8` and the independently identified IAT logger during ordinary cold/warm operation. The candidate scale `raw/409.6 - 40` °C must track the reference, including any substituted values |
| `FFF8D56C` | `FUN_0008CB6A` copies `FFF8CD0E` outside reset state; `FUN_001D4784` derives the source from period counters (`0x5B8D8000 / FFF8D660` or `48000000 / FFF8D62C`) | CONFIRMED source copy; inverse-period calculation observed statically. Engine-speed role and raw x 50/256 RPM are DEFS-supported, not independently calibrated here. UNDECIDABLE-STATIC physical scale without the timer/pulse anchor | Log `FFF8D56C`, `FFF8CD0E`, `FFF8D660`, `FFF8D62C` with independently identified engine RPM at several ordinary stable operating points. Confirm scale and reset/saturation behavior, not just correlation at one point |
| `FFF88DCC` | `FUN_0008DDB0` yields the gated positive difference `FFF88DCA - FFF8B5CC`, else zero | CONFIRMED computation; UNDECIDABLE-STATIC physical quantity/unit. The sensor/model transfer and physical reference are not anchored by this arithmetic | Log both operands, result and gate `FFF88DCE` with independently identified manifold/barometric pressure. A labelled pressure reference or calibrated measurement is required; correlation alone does not establish the unit |
| `FFF8AE59` | `FUN_0011EB20` encodes three booleans from `FFF88F18` bits 4/5/6 as 0, 2 or 4, with first-input priority. It is not a numeric measurement merely because the request compares it with 3 | CONFIRMED encoding; UNDECIDABLE-STATIC meaning of source bits without a verified switch/CAN mapping | Timestamp `FFF88F18`, `FFF8AE59` and independently identified driver/state indications while only ordinary permitted states change. A verified source-field definition is needed to name the states |
| `FFF8ABC1`, `FFF88E6A` bit7 | Setter uses encoded-state range `2 < FFF8ABC1 < 6` under the bit7 alternative. `FUN_000C8364` passes the state output to `FUN_000C885C`; its physical labels are not established | UNDECIDABLE-STATIC physical state labels and alternative-path meaning; numeric range alone does not identify gear, mode or subsystem | Log both raw states with pedal, RPM, speed and independently identified clutch/gear/drive-state indications during ordinary operation. Require a source mapping and repeatable transitions before assigning a label |
| `FFF8B924` | Request and consumer compare it with 500. Reset is explicit; pointer aliases in `FUN_0010C7FC` refer to it, but this trace does not establish a calibrated producer/unit | UNDECIDABLE-STATIC physical dimension. A threshold and reset value cannot identify flow, pressure or another quantity | Log this raw channel, request bits and available independently identified EGR-flow/intake channels. A known logger mapping or calibrated reference is required. Positive-EGR-flow interpretation cannot be settled on the EGR-deleted vehicle alone |
| `FFF8B05E` bits 5/6 and request ownership | Bit5's verified local six-condition setter and the separate bit6 writer are in `FUN_001469C0`; both gate the multiplier consumer | Request logic is CONFIRMED. UNDECIDABLE-STATIC external module/state attribution; no physical module name follows from a RAM flag | Capture both bits, all six setter inputs and verified source/CAN-state references with common timestamps. This can map triggering states; RAM correlation alone cannot identify a software or hardware owner |

These are proposed logs, not live results. The raw addresses are observation targets, not verified logger commands; establish read-only access and sampling cadence first. Use the existing read-only logging protocol, repeatability requirements and abort limits. Do not provoke faults, write ECU state, add actuators or assume EGR flow can be exercised on this vehicle. No CAN ID or logger address is invented here.

##### Evidence and bounds
- Ghidra SLEIGH + Capstone, `8c72a-8c74c`, `8ddb0-8de0c`, `b0544-b0592`, `11eb20-11eb44`, `109600-109608`, `109298-1093d0`, `8cb6a-8cc60`: 361 instructions, 0 mismatches. Additional period/history/caller anchors `1d4784-1d4ae6`, `afb10-afb80`, `120034-120e44`: 1,939 instructions, 0 mismatches (2,300 total). The earlier caller/consumer/request cross-decodes remain applicable.
- `egrreq_multiplier_u03.spec` now has 43 cases / 109 assertions. The 29 added cases / 59 assertions cover the fixed companion, normalization contrast, pedal delta/saturation and history shift, positive difference, temperature conversion, every encoder input combination and non-reset speed copy. All execute stock code without stubs. Eight new `verify_findings.py` checks pin literals, producers and stores.
- Two `LF79DecompScan.java` passes examined 7,774 catalogued functions each; 7,772 decompiled in each pass. `FUN_000BF982` hit a decompiler backward-normalization error and `FUN_001D24EE` timed out. These scans find producer candidates, not an exhaustive proof of writer absence; pointer aliasing and unanchored hardware/CAN semantics remain explicit limits. No new functions or code were added to the ROM.
- Keep-stock guards and risk tiers are unchanged. No image output or flashing is authorized by these results.


#### CAT / D-20 - readiness time `0x31D1A` and flag consumers: CONFIRMED (High) - 2026-12-02
- `FUN_00118E1C` looks up the 8x8 u16 time map through descriptor `0x69628` at `0x118F08`.
  Y (`r5`) is signed speed change `FFF8D576`; X (`r6`) is signed/clamped current RPM `FFF8D56C` minus idle target
  `FFF8B8B2`. At (change,difference) = (0,0), (102,205), (-256,-154), the thresholds are 150, 80, 500 raw calls.
- The lookup is compared with the **old** count `FFF85578`; the count is then incremented with saturation or reset.
  Counting requires current mode `FFF8AE1F` = 4, condition `FFF88FF4` bit5 set, `FFF8ABE4` = 0, `FFF8ABDE` bit0 clear,
  and speed change above the invalid sentinel -32768. The final readiness flag has additional engine/sensor/start gates;
  a counting timer alone is not sufficient. The caller fixes parameter 11 to 1, so the raw pedal parameter is not an
  independent final gate on this path; its upstream idle condition is a separate input.
- Parent `FUN_001176EC` publishes readiness at `FFF8AE18` bit5. The resolved direct bit5 consumers are:
  1. `FUN_001180D0`: capture a mode-transition delay on its rising edge; `FUN_00118164`: count readiness at `FFF85554`
     and, when the captured delay is met, permit mode 4 -> 1. The other mode/state gates still apply.
  2. `FUN_000D20CC`: capture the spark-side delay; `FUN_000D1510`: after that delay, start the spark-compensation event,
     capturing its Start Value / Initial Hold / Decay Step maps (`0x65AB0`, `0x65AD8`, `0x65B00` and alternate descriptors).
  3. `FUN_000E0574`: capture the fuel-side delay; `FUN_000E05F8`: after that delay, start the fuel-compensation event,
     capturing its start/hold/step parameters. These are consumer events, not a claim that an extra injector pulse or
     a particular rail-pressure command follows immediately.
  The parent, ignition task `FUN_000D29F0`, and fueling task `FUN_000D49D0` supply the same bit5 to those consumers.
- Emulation: `emu/specs/cat_d20.spec`, **30 cases / 100 assertions**, no stubs or emulated ROM overrides.
  Tests cover all three map thresholds just below/at the boundary, timer increment/reset conditions, final-gate
  knockouts, mode 4 -> 1 before/at its delay, spark/fuel event flags with readiness low/high, and all three delay
  latches (low, rising, held). Zero-RPM delay-latch probes isolate edge capture versus hold; they do not validate
  the normal-RPM delay conversion. The tested ready signal is a prerequisite, not an unconditional heating command.
- Independent recursive walks on Ghidra SLEIGH and Capstone agree on all instruction addresses and lengths for
  the 12 compared functions (`data/cat_flow_agreement.csv`); **3,035 reachable instructions, 0 decode mismatches**
  (`data/cat_crosscheck.tsv`, ranges in `data/cat_crosscheck_ranges.txt`). The parent has inline literal pools:
  the initial linear sweep disagreed at `0x1179D6`, which is the low half of RAM literal `FFF8AD2E`, not a branch.
  The unconditional branch at `0x1179CE` skips `0x1179D2`..`0x1179EF`; neither recursive decoder reaches any of its
  15 halfwords (`data/cat_pool_exclusion.csv`). Actual code boundaries, including the call at `0x117956`, are compared.
  Six `verify_findings.py` checks pin the map, boundary cells, input arithmetic, timer order, flag binding and pool.
  The mandatory delay-slot screens pass all emulated functions and lookup helpers; no run hits the hard gate.
- Verdict: **CONFIRMED (High)** for readiness-time role and the resolved flag consumers. This establishes the
  previously inferred "after that" behavior as mode progression and delayed spark/fuel events. Numeric mode 1
  is not independently identified here as a specific combustion strategy, and 0.01 s per count remains the
  definitions' unit rather than a re-derived task cadence. Neither affects the demonstrated raw-count dependencies.
  CAT is ranked Tier 3 (startup/driveability); this result does not authorize a calibration edit or a flash.


#### MONITOR / D-63, D-64, G-15..G-18 - independent models and P0606 path: CONFIRMED (High) - 2026-12-02
- All six stock monitor cell arrays equal their main-path counterparts: D-63 `0x4FCC2` / `0x23FB6`, D-64 `0x53DF0` /
  `0x2B4D4`, G-15 `0x4F878` / `0x23B6C`, G-16 `0x4F414` / `0x23708`, G-17 `0x52E8A` / `0x2858E`, G-18 `0x532AA` /
  `0x289AE`. S0 records one direct lookup site per monitor descriptor; these sites are in the independent model path.
- `FUN_0018F974` reads D-63 (descriptor `0x6C1EC`) to normalize requested torque, then reads the four G-15..G-18
  descriptors `0x6C1C4`, `0x6C14C`, `0x6C1D8`, `0x6C160` alongside the cruise counterparts. It blends them by TGV
  and EGR weights and writes modeled throttle; caller `FUN_0018F0F8` converts it through the monitor model to
  `FFF8C2A0`. `FUN_0018B4BC`, called by `FUN_0018BB10`, uses D-64 (`0x6B9B0`) to model brake torque at `FFF8C20C`.
- Comparator `FUN_00189FD8`, called by `FUN_0018A2C8`, checks four pairs:
  `FFF8B578` / `FFF8C20C`, `FFF8B4E8` / `FFF8C2A0`, `FFF8B5CE` / `FFF8C230`, `FFF8B576` / `FFF8C20A`.
  On a changed token `FFF8B28A`, absolute difference >= 4 sets that channel's mismatch flag. Each flagged channel
  increments a saturating count on every call; a count already >= 20 emits status 1..4 (first failing channel wins).
  Thus with a zero initial counter the failure is reported on call 21, not call 20. Three raw counts are tolerated.
  An unchanged token for an old count >= 20 gives status 5; auxiliary condition `FFF8B294` bit0 gives status 6;
  healthy status is `0x80`. These are raw call counts, not an established wall-clock duration.
- Arming is **active-low** `FFF88F08` bit0 (`FUN_0018A414`); readiness `FFF9DD61` must be in 77..255.
  The wrapper maps non-healthy status to `FFF8B280` bit0 and, when armed, `FFF8B27F` bit0.
  `FUN_0018AC20` / `FUN_0018ACE4` OR that with the other monitor groups into `FFF8B288` bit0.
  `FUN_0018AD90` separately retains the diagnostic aggregate in `FFF87514` / `FFF8B287` bit7 across later clear inputs.
- Named diagnostic proof: `FUN_000B13F8` makes `FFF8B288` bit0 sufficient to set `FFF8A6F0` bit3 and ready `FFF8A701`.
  Dispatcher `FUN_000A175C` indexes 24-byte descriptors at `0x6D724`; index 702 (`0x2BE`) selects `0x718F4`:
  source `FFF8A6F0`, mask 8, previous source `FFF8A623`, ready `FFF8A701`, previous ready `FFF8A69B`.
  Enable bitmap byte = `0x4CA70 + 702/8` = `0x4CAC7`, mask `0x40`; dictionary word `0x74480 + 2*702` = `0x0606`.
  The real periodic task passes 702 at `0x1E2890` (argument set at `0x1E288C`, target literal `0x1E29B4`).
- End-to-end emulation: change only the main/model torque pair by +4 with old mismatch count 20, token advanced,
  monitor armed and ready. Run the real wrapper, aggregate, diagnostic mirror, dispatcher and event consumer
  `FUN_000A1FF0`, including `FUN_0017F08C`, then the protection evaluator `FUN_0008E7EA`.
  This sets current P0606 (`FFF813B7` bit6), `FFF8935C` bit7 and shared fail-safe request `FFF893A0` bit0.
  The matched-input control sets none of those bits. No current fault bit is pre-seeded, and no call is stubbed.
  The synthetic dispatcher call supplies the argument separately checked at the real scheduler site.
- Protective boundary: the demonstrated action is the shared fail-safe request, whose cam-flag consumer is already
  proven in `emu/specs/failsafe_bit0_path.spec`. This is not evidence of an immediate universal throttle close or fuel cut.
  The calibration is still Tier 2, and the persistent diagnostic aggregate is not claimed to clear only on key-off.
- Evidence: `emu/specs/monitor.spec`, **33 cases / 103 assertions** (six descriptor identities, both stock model endpoints,
  four-channel tolerance/persistence, arming/readiness knockouts, persistent aggregate, actual scheduler argument and
  mismatch-versus-match DTC chain); `data/monitor_crosscheck.tsv`, **11,819 comparisons / 0 mismatches**;
  eight `verify_findings.py` assertions. Reproduce the decoder comparison with `tools/cross_decode.py
  data/monitor_crosscheck.tsv $(cat data/monitor_crosscheck_ranges.txt)` from this findings directory (under devbox,
  with `ROM` set to the stock image). Mandatory delay-slot screens pass the model/comparator/diagnostic functions;
  the short scheduler slice has a register move, not a PC-relative load, in its call delay slot. No run hits the hard gate.
- Direct monitor calibration is not in the definitions: `0x4DFA0` = 20 (persistence), `0x4DFA2`..`0x4DFA9` = four u16
  thresholds of 4, and `0x4DFB2`..`0x4DFB3` = 77/255 (readiness). They are recorded in `data/undocumented_calibration.csv`
  and remain keep-stock. **Verdict: CONFIRMED (High)** for the monitor/mismatch/diagnostic/fail-safe-request chain;
  matching the copies remains necessary, not proof that an arbitrary paired edit is safe.
#### BASETIMING / D-60 - protection-document reconciliation - 2026-12-02
- Earlier `egr_timing_path.md` and danger-ranking text still called the forcing chain UNPROVEN. They now reflect the existing conditional proof, without treating physical EGR absence as proof of firmware state.
- Enable clear forces permit zero only with `FFF99846` bit1 clear. Once the producer task and detector update, EGR-active is zero and the normal EGR-sensitive selector branch uses EGR-off maps. The independent pedal-released branch remains applicable. Task-gate writers were found, but their operating conditions were not established here.
- Fresh two-disassembler check: Ghidra SLEIGH + Capstone, `108b98-109adc`, `10a02c-10a52a`, `d1924-d2c40`, 4,363 instructions, 0 mismatches. Fresh emulator runs: `basetiming_d60.spec` 34 assertions, `selftest_egr_active.spec` 15, `egr_permit.spec` 48; all pass. The EGRVSS, EGRREQ, EGRGATE, reset and bit0 protection-path regressions also pass.
- P0400/P0403 cell states, shared bit0 cam-path evidence and unrelated protections remain unchanged. The keep-stock tables now include the documented EGR multiplier, speed and selected-load thresholds. Risk rank 2 is retained. Existing `write_pipeline.danger_tiers --write` regeneration carries the new keep-stock cells into 259 danger-tier rows and 36 protected spans; guards only become stricter. The write-pipeline suite passes 48/48; S0 fast CI passes with all 1,539 tables VERIFIED and no bytecode left behind. CONFIRMED code behavior is not live tune validation or permission to edit/flash.


#### EGRGATE / `0x37C0B` bit6 - CONFIRMED (gate selector) - 2026-12-02
- Hypothesis: bit6 selects whether the EGR permit requires an extra load condition; it is not a second EGR enable.
- Evidence: caller `0x108D7A` reads bit6 into p3; `FUN_0010A02C` saves it at stack offset 3 and tests it at `0x10A388`. Set requires the load comparator, clear skips that condition. The comparator takes unsigned caller `FFF8ABB6`; fresh upper bound is `0x3511C` = 250 (inclusive). State `FFF85226` raises it by `0x34930` = 5 while held, to 255. The comparator state is updated even when selector is clear. EGR Enable `0x37C0A` bit5 is a separate requirement; `FFF99846` bit1 still bypasses all permit gates.
- Two-disassembler check: Ghidra SLEIGH + Capstone, `10a02c-10a4d4` and `108b98-10918c`, 1,135 instructions, 0 mismatches (same stock ranges as EGRVSS). Five new `verify_findings.py` checks pin caller, selector branch, calibrations, comparator and state store.
- Emulator: `emu/specs/egr_gate_selector.spec`, 19 cases / 57 assertions: selector 0/1 x fresh/held x load 249/250/251/255; two enable-off cases; diagnostic bypass with selector set, enable clear and failing load. Output and `FFF85226` are checked separately.
- Confidence: High for the selector and stock load thresholds. Clearing the selector can only remove this load requirement; it does not disable EGR. The established load interpretation comes from D-34; no new live measurement here. Keep bit6 and both threshold bytes stock. No ROM changes or flashing.


#### EGRREQ / U-03 - CONFIRMED (request and multiplier path) - 2026-12-02
- Hypothesis: request conditions select the reduction map at `0x35156`, whose result enters the EGR target calculation.
- Evidence: descriptor `0x68F00` is 16x16 uint8, X `0x35276` (caller `FFF8ABB6`, established load), Y `0x35256` (`FFF8D56C`, physical unit not established here). `FUN_00109ADC` looks it up at `0x109AF4`; 244 stock cells are 255; 12 cells in zero-based rows 2-4 / columns 3-6 are lower (114-203). Stock caller mode is 0: when both `FFF8B05E` bits 6 and 5 are true and `FFF8B924` >= `0x35154` (500), output is max(table, max(previous - `0x352B2` (64), 0)). Below 500 it resets to 255; with either request input clear above threshold it holds previous. State/output `FFF85212`, previous `FFF85214`; caller passes selected byte to `FFF8ADDB`.
- Downstream: `FUN_00109298` multiplies that byte with two other bytes before clipping; `FUN_001097DC` also consumes it. With the other two factors fixed at 100, byte 255/128/0 yields output 39/19/0 in the former. This proves reduction behavior, not which factor owns each normalization divisor.
- Request setter: `FUN_001469C0` stores `FFF8B05E` bit5 at `0x146C04` from the six-condition AND in `FUN_00146F50`; existing `egrreq_u03.spec` (20 assertions) covers passing inputs and each knockout. Bit6 is an additional caller condition, not proven equivalent to bit5.
- Two-disassembler check: Ghidra SLEIGH + Capstone: `109adc-109c24`, `108b98-109298`, `109298-1093d0`, `1097dc-109944`, `1469c0-146c4c`, `146f50-147198`; 1,751 instructions, 0 mismatches. Seven new `verify_findings.py` checks cover descriptor, stock cells, lookup, threshold/slew, state, caller requests and downstream multiply (three prior setter checks retained).
- Emulator: `egrreq_multiplier_u03.spec` 14 cases / 50 assertions: three real stock-table axis points, request knockout/hold/reset behavior, five real stock-cell cases to test slew/floor without editing ROM, three downstream reduction values. All lookup cases execute the real stock table; no stubs or modified calibration.
- Confidence: High for the request and caller-mode multiplier path. Remaining limits: physical identity of several setter inputs and `FFF8D56C`, absolute per-factor normalization, and alternate caller mode are not resolved by these tests. Keep table `0x35156-0x35255` stock; no modified image or flash.


#### EGRVSS / D-17 - CONFIRMED (two-tool + emulator) - 2026-12-02
- Hypothesis: `0x35286` is the inclusive vehicle-speed minimum; `0x35287` lowers it while the speed comparator was true.
- Evidence: caller `0x108E30` loads unsigned `FFF99835`, pushed at `0x108E38`; model `FUN_0010A02C` reads `FFF8522C` at `0x10A302` and calibration `0x35286` at `0x10A30A`. Fresh threshold is 2; held threshold is max(2 - 1, 0). Comparison `cmp/ge` at `0x10A336` produces the speed result, stored to `FFF8522C` at `0x10A4CA`, even if another permit gate fails.
- Two-disassembler check: Ghidra SLEIGH + Capstone, `10a02c-10a4d4` and `108b98-10918c`: 1,135 instructions, 0 mismatches. Five `verify_findings.py` assertions check stock bytes and the caller/comparator/latch chain.
- Emulator: `emu/specs/egrvss_d17.spec`, six cases / 18 assertions, speed 0/1/2 for fresh and held latch. New permit turns on at 2 km/h, remains at 1, turns off at 0 when all other gates pass and bypass is clear.
- Confidence: High for stock comparison and hysteresis; physical speed scaling follows the existing SSM mapping, not an independent live measurement.
- Limits: this is one permit condition, not unconditional EGR operation; diagnostic bypass `FFF99846` bit1 and task gating still apply. Keep both calibration bytes stock; no ROM edit or flash.


#### DAM / D-61 - DAM Step Gain (FLKC Cell) `0x22B36`: CONFIRMED (High) - 2026-12-02
- Claim: the table enters the DAM update arithmetic, indexed by the fine-learning cell. It does: descriptor `0x68498`
  has 35 u16 cells and u8 axis `0x22B12` = 0..34. `FUN_000F3044` computes `FFF8AD4B` as 5 times the RPM band plus
  the load band, using speed `FFF8D56C`, load `FFF8B3E6` and hysteresis latches.
- Updater `FUN_000F8458`, lookup at `0xF847A`: in state `FFF8AD6A` = 8, compute signed16 of
  `(u16(gain[cell]) * s8(FFF8AD55) * 90) >> 16`, publish it at `FFF8B790` and retain it at `FFF84CF0`.
  Add it to `FFF84CF2`, clamped to 0..`0x100`, and mirror the committed DAM at `FFF8B794`.
  The shift truncates negative products downward (e.g. gain 812, step -14 gives -16, not -15).
- `FUN_000F3CFC` supplies the signed step from the fine-learning state `FFF8AD4A`: states 5/6 give +6/+3;
  states 8/9/10 give -23/-24/-14 on stock calibration (`0x22758`..`0x2275C`). `FUN_000F2E50` selects those states
  using learned correction `FFF8B782`, the DAM-dependent correction limits and learning-condition flags.
  The multiplier is this signed step count, not the numeric contents of a learned timing cell.
- `FUN_000F85E4` selects update state 8 when its fine-learning eligibility path is open. State 3/4 instead adds
  `FFF8123D * 16`; state 6/7 subtracts it. Those paths do not use this gain. A zero gain holds state-8 DAM;
  it does not disable other DAM-learning paths.
- Commit gates: r4 nonzero holds the old DAM (caller passes `FFF88DBD` bit0). With r4 zero, startup state
  `FFF8AD5B` in 1..3 substitutes `0x2277A << 4` (stock 176); `FFF8AD58` = 10 substitutes `0x2F0E0 << 4` (stock 0).
  On the first call (`FFF84CF4` = 0), the saved byte `FFF8123E << 4` overrides the candidate, then the initialized
  flag is set. `FUN_000F85BC` publishes the coarse byte `FFF8123E` = DAM >> 4 (0x100 -> 0x10).
  `FUN_000F3320` (r5 = 0) multiplies timing advance `FFF8AD64` by this coarse byte and divides by 16;
  emulator inputs 0/8/16 give 0/half/full advance. This establishes internal DAM units of 1/256 and table gain
  `raw * 90 / (65536 * 256)` = `raw * 90 / 16777216` DAM per step count, matching the definition.
- Evidence: `emu/specs/dam_d61.spec`, 40 cases / 160 assertions, no stubs or emulated ROM overrides. Gain 812
  and +6/-14 move raw DAM 128 to 134/112; gain 1966 and +6/-14 move it to 144/90. Tests also cover zero gain,
  zero step, both clamps, hold, first-call restore, startup/reset overrides, both non-gain update directions,
  signed step generation, RPM/load cell selection and coarse-byte publication.
- Ghidra SLEIGH + Capstone: **1,329 comparisons, 0 mismatches**, reproducible from `data/dam_crosscheck.tsv`:
  `F2E50-F3044 F3044-F32E0 F3320-F33C8 F3CFC-F3D9C F4E98-F5194 F8458-F85BC F85BC-F85E4 F85E4-F86F8 1AF89C-1AF908`
  (hex ranges, end exclusive; run `tools/cross_decode.py` under devbox). The mandatory delay-slot screen passes
  all seven emulated functions, including the real lookup `0x1AF89C`; no run reaches the delay-slot hard gate.
  Eight `verify_findings.py` assertions pin the descriptor, index store, signed arithmetic, clamp, guards and mirrors.
- Verdict: **CONFIRMED (High)** for the gain's role, sign and unit. Tier 1 risk is retained: a larger gain accelerates
  both advance and retard learning; the proof does not authorize a gain edit, a DAM floor, or a flash.


#### VDC / D-65 — VDC Torque Request Correction `0x3E58C`: torque-gap input confirmed, CAN source UNDECIDABLE-STATIC — 2026-12-02, commit `990a7f5`
- Claim (VDC meaning inferred): correction by the gap between the stability-control (VDC) torque request and actual engine
  torque. Plan method: trace the input to CAN 0x0D2 (dictionary: bytes 0–1 → `0x116264` → `FFF8B470`).
- Reader `FUN_00125E70` (called at `0x1202B6`): lookup (descriptor `0x69AC0`, axis `0x3E56C`) at `0x1260CE` with
  input = clamp(request − `p8` + 10000), floored at 8000 (−200 N·m), in the axis unit (x − 10000)/10 N·m. `p8` = `FFF8BA9C`, a
  torque estimate written by the torque model `FUN_0011E444` (`0x11E9D2`), same unit.
- The request on the lookup path is rebuilt from a byte: `p2` × 16 + 10000 (`p2` = `FFF8917D`) or `p10` × 20 + 10000 when `p9`
  is set (`p10` = `FFF89186`). The word argument `p1` = `FFF88C46` is used only when the hold flags are set, and then the
  lookup is skipped (output 10000). `FFF8917D` is byte +0x2A of a received-frame buffer copied by `FUN_000979E6`; `FFF89186`
  and `FFF88C46` are unpacked by `FUN_00094862` from buffer bytes (`FFF8D293`; `FFF8D2B6`:`D2B5` with a missing-frame default
  `0x3700` = +408 N·m). All are gated by missing-frame flags `FFF89166`–`89168`, i.e. CAN-received data. The CAN ID that fills
  these buffers is not mapped in this repo (open in `rcan_registers.md`), and `0x116264` / `FFF8B470` (the plan's expected path)
  are not on this chain: `0x116264` is in `FUN_001161DC`, a flag combiner, and `FFF8B470` is written by `FUN_000CA978`.
- Emulation (`emu/specs/vdc_d65.spec`, 4 cases, 12 assertions): `p1` = 11000 is ignored when `p2` = 0 (gap 9500 → 9820); `p2` = 0x40
  → request 11024, gap 11024 → 12594 (interpolated between cells 11 and 12); `p9` set → request 11280 but the lookup is held on
  that call (10000); estimate above request → gap floored at 8000.
- Cross-decode, 0 mismatches: `FUN_00125E70`, `FUN_001161DC`, caller region `0x1201F0`–`0x1202C0`, `FUN_00094862`, `FUN_000979E6`,
  `FUN_0011E444`. 4 `verify_findings.py` assertions.
- Verdict: the input is a torque gap between a CAN-received request and an engine-torque estimate (structure supported);
  that the request is the VDC unit's is **UNDECIDABLE-STATIC** until the receive buffers are mapped to CAN IDs.

#### ATCVT / G-19 — Idle Speed Target (In Drive, AT/CVT) `0x2D33B`: "never used on a manual car" REFUTED as a coding gate — 2026-12-02, commit `d3594d8`
- Claim (guide, inferred): never used on a manual car. Plan falsifier: a reachable path on the MT coding.
- Only reader: `FUN_00102430` (descriptor `0x68B38`), called by the idle task `FUN_000FE91C` at `0xFF99C`: if r4 = `FFF8ADA4` bit4 is
  set, output = G-19(coolant `FFF88DD4`) << 6 (rpm raw); otherwise output = r6 (another target, GBR+0x110). Output `FFF8B8BE`.
  r4 is read before this cycle's bit4 is written (`0x10001E`), so it is the previous cycle's value.
- Gate (`FUN_001051F4`): bit4 = bit0 OR (NOT bit2 AND bit1 of ROM byte `0x2ADE5`). `0x2ADE5` = `0x07` on LF79103P (bit1 set) and is
  not in the definitions (`data/undocumented_calibration.csv`). bit0 is an idle-state condition (`FUN_00103998`: thresholds on
  a speed-like word, a byte between 2..4 and 2..15, three flags, a time from `0x2CA62`); bit2 is a latch (`FUN_00103AF0`) set when
  GBR words +0x2C and +0x2E are equal, cleared while bit0 is set, 0 at power-up. No transmission-type input is involved.
- Emulation (`emu/specs/atcvt_g19.spec`, 8 cases, 18 assertions): gate truth table; reader closed (passthrough `0xB80`) and open
  (coolant `0x6000` → cell 80 → `0x1400` = 1000 rpm); the full idle task with bit4 left set by the previous cycle looks up G-19
  and writes `0x1400`; from zeroed RAM the task ends the cycle with `ADA4` = `0x44` (bit4 clear).
- Cross-decode, 0 mismatches: `FUN_000FE91C` (3,745 instructions), `FUN_00102430`, `FUN_001051F4`, `FUN_00103AF0`, `FUN_00103998`.
- Verdict: the hypothesis that the table is coded off on manual cars is **REFUTED**: on this 6MT calibration the AT/CVT target
  is selected whenever the idle-state bit or the cleared latch opens the gate. How often that happens on the car, and how
  `FFF8B8BE` feeds the final idle target, are **UNDECIDABLE-STATIC** here (consumer of `B8BE` not traced). Treat G-19 as
  live on this ROM until a log shows otherwise.

#### CRUISE_MAX / D-67 … D-72 — Cruise Maximum Speed: selection and role CONFIRMED; effect when exceeded UNDECIDABLE-STATIC — 2026-12-02, commit `c8d66d6`
- Claims: "maximum cruise speed" (from the values); one of six tables picked by meter units (km/h or mph) and a meter
  cruise-option flag.
- Table bytes (the plan's first check): all six are stored in km/h (x/128), so "mph × 1.609 = km/h" does not apply literally.
  The pair that differs, D-67 / D-70, holds whole km/h (114, 145) vs whole mph expressed in km/h (`0x391F` = 71.0 mph,
  `0x4868` = 90.0 mph): the same limit rounded to the meter's unit. The option tables are equal in both units (114, 145,
  200 km/h). 250 km/h (no practical limit) appears for most codes in D-67 / D-70.
- Selector `FUN_00173170` (r4 option, r5 alternate, r6 meter code, r7 units): r7 == 0 → km/h table; r4 and r5 → option-alternate
  pair (D-69 / D-72), r4 only → option pair (D-68 / D-71), neither → D-67 / D-70. Each is a 2D lookup by code (axis `0x4BA5C`).
  The cruise task `FUN_0016D648` calls it at `0x16DAA4` with `FFF81274` bit4, `FFF8B119` bit2, code `FFF8AE56` and `FFF8AE71`
  bit0, and the result lands in `FFF8C0B2`.
- Use: `C0B2` is passed with the cruise vehicle speed `FFF8C0B6` to three monitors, `FUN_00173F6C` (→ `FFF891A1` bit4),
  `FUN_001767C4` and `FUN_00176998` (→ `FFF8B117` bits 4 / 3). Each tests `C0B6` > `C0B2` (e.g. `cmp/gt` at `0x173FD4`).
  `C0B6` is "Cruise Vehicle Speed from CAN Speed" (`0x4B08C`, by meter code) filtered by `FUN_00173288` (same unit).
- Not established: what the monitor flags do. `FFF891A1` bit4 is read in `FUN_000CD818` (`0xCEA60`) and twice in uncatalogued
  cruise code (`0x16EBA4`, `0x16EDDC`); a clear/set diff of `FUN_000CD818` from zeroed and filled RAM showed no difference, so
  the effect depends on cruise state. The units bit `FFF8AE71` bit0 is set by `FUN_00120034` from `FUN_00128904`'s result; its
  link to a meter CAN frame is not traced.
- Emulation (`emu/specs/cruise_max_d67_d72.spec`, 11 cases, 23 assertions): all six selector branches return the expected cell;
  the cruise task writes `C0B2` = 114 km/h (flags clear) and 90 mph (units bit set, code 2).
- Cross-decode, 0 mismatches: `FUN_00173170`, `FUN_0016D648` (893 instructions), `FUN_00173F6C`, `FUN_001767C4`, `FUN_00176998`,
  `FUN_00173288`. 5 `verify_findings.py` assertions.
- Verdict: names, unit selection and role as an upper bound on cruise speed **CONFIRMED**; whether exceeding it cancels cruise
  or refuses a set speed is **UNDECIDABLE-STATIC** here.

#### GKWH / D-66 — Gear Advice Consumption Map `0x3FE0A`: quantity CONFIRMED, scale UNDECIDABLE-STATIC — 2026-12-02, commit `5ef80fa`
- Claim: scaling units "g/kWh (inferred)" (x/32).
- Consumer `FUN_00125288` (cross-decoded, 896 instructions, 0 mismatches; 5 KNOWN-SZ FMOV forms):
  - `C_cur` = Map(torque, rpm) via descriptor `0x6996C`, torque = raw × 0.0125 − 200 N·m, rpm = raw × 0.1953125 (the map's axes
    use the same scalings: 40–420 N·m, 800–6400 rpm).
  - P = torque × rpm / 9549.3 (kW; also stored × 32.7675 in `FFF85846`).
  - For the gear above and below: torque = P × 9549.3 / rpm in that gear (clamped by torque tables `0x69980` / `0x6998C`),
    `C_up` / `C_down` = Map at that point (descriptors `0x69998` / `0x699AC`).
  - Advice = smallest of `C_cur`, `C_down` − 2 × `C_cur` × 3 / 200, `C_up` − 2 × `C_cur` × (−30) / 200; the 3 and −30 are
    undefined calibration words `0x3F908` / `0x3F906` (`data/undocumented_calibration.csv`).
- Dimensional reading: fuel rate = C × P, and P is the same in all three gears, so comparing C compares fuel rates. C is
  therefore fuel per unit energy, the kind of quantity g/kWh measures. The plan's method expected an explicit C × P; the
  code instead holds P fixed, which is equivalent. The falsifier (used as a torque or a time) did not fire.
- Scale: every comparison is proportional to C, so the code does not fix the x/32 = g/kWh scale. Stock values / 32 are
  240.7–821.5, lowest (about 245) near 160 N·m / 1600–2400 rpm and rising at high load and rpm: the shape and level of a
  turbo engine's BSFC map in g/kWh. Recorded as plausible, not proven.
- Emulation (`emu/specs/gkwh_d66.spec`, 2 cases, 21 assertions): 160 N·m / 2000 rpm → 243.7, P = 33.51 kW, gear above at 1500 rpm
  → 213.3 N·m → 268.4, gear below at 2667 rpm → 120 N·m → 253.9: stay. 40 N·m / 6000 rpm → 619.3; gear above at 3000 rpm → 80 N·m
  → 292.9: upshift advised (`FFF85855` = 1, advised gear 4).
- Verdict: quantity **CONFIRMED** (consumption per unit energy compared at equal power); absolute scale **UNDECIDABLE-STATIC**.

#### AXISSRC / D-56 — Post-Start Idle Air Decay Delay (TGV Closed) `0x2E4C4`: coolant input CONFIRMED (High) — 2026-12-02, commit `da33645`
- Claim (inferred): "Its coolant input is inferred from the sibling table" (sibling: Post-Start Idle Air Decay Delay `0x2D824`).
- `FUN_0010152C` (called from `FUN_000FE91C` at `0xFFB34`) reads both tables with the same registers: r6 = X = stack argument
  n4 (`@(0x66,r15)`), r5 = start type (n6); the TGV-forced-closed flag (n3, `FFF8AE44` bit4) only selects the descriptor
  (`0x689A0` for D-56 at `0x1017B8`, `0x68964` for the sibling at `0x1017C6`). Both descriptors use X axis `0x2C990` and Y axis
  `0x2DAA4`. The caller pushes word `FFF88DD6` as n4 (`0xFFB08`–`0xFFB10`) and byte `FFF8AC9B` as n6.
- `FFF88DD6` is coolant latched at an event: `FUN_0008C814` copies `FFF891B0` into it on a rising edge of `FFF88E6A` bit3
  (previous state in `FFF891C0` bit3), or `0xB000` (70 °C) when `FFF891B8` bit1 is set. The meaning of `FFF88E6A` bit3 is not
  established here; the definitions call the axis "coolant at start". `FFF891B0` = (`E70` − 0xA00) × 256 / 160 and the live
  coolant `FFF88DD4` = (`E78` × 8 − 0x5000) / 5 are the same conversion (1.6 × E − 4096) of the Coolant Temp Sensor Scaling
  (`0x625D2`) output (x/256 − 50 °C), in `FUN_00078D8E`; so `FFF88DD6` is in the definitions' coolant axis unit (x/409.6 − 40 °C).
- Emulation (`emu/specs/axissrc_d56.spec`, 5 cases, 14 assertions): latch on the edge (`0x6000`), sensor-fault default `0xB000`,
  no edge → unchanged; stopping at each lookup call shows r4 = the descriptor, r6 = the n4 value, r5 (slot) = start type, for
  both TGV states.
- Cross-decode, 0 mismatches: `FUN_0010152C` and the caller region (599 instructions), `FUN_0008C814`, `FUN_0008C74C`, `FUN_00078D8E`.
- Verdict: **CONFIRMED**: D-56's X input is the same variable as its sibling's, a coolant temperature (latched). Note: the
  two non-delay Post-Start Idle Air Decay tables (`0x2D784`, `0x2D8C4`) use the other coolant axis `0x40E04`; their input is
  not traced here.

#### PEDAL / D-62 — Accelerator Pedal Scaling `0x62AA6`: CONFIRMED (High) — 2026-12-02, commit `9c1f88e`
- Claim (inferred): "Shapes the accelerator pedal position before it goes into the Requested Torque maps." Plus the
  definitions' note that editing it also changes the second pedal channel.
- Pedal task `FUN_000AFB10` (writers found by a harness watch over the whole-chain task run):
  - Sensor 1: `FFF88FE4` = max(0, raw `FFF88FDE` − learned zero `FFF88FD0`) × 0xFFFF / 0x635F (`FUN_000B01AE`; zero learned by
    `FUN_000B00AC`, starting at `0x684`). Sensor 2: `FFF88FE2` = max(0, raw `FFF88FE0` − 0xA65) × 0xFFFF / 0x635F (`FUN_000B01F0`).
  - `FFF88FD6` = Pedal Scaling(`FE4`) via descriptor `0x72EBC` (data `0x62AA6`, axis `0x62AC6`); `FFF88FDC` = Pedal Scaling(`FE2`)
    via descriptor `0x72EC8` (the same data with the axis copy `0x62AE6`, identical values). So **one table shapes both
    channels**, as the definitions warn.
  - No fault: `FFF89276` = `FE6` × `FD6` / 255 (`FE6` is a multiplier byte from rpm / drive-mode tables `0x72ED4`… and
    `0x72F1C`, 0xFF = 1.0); `FFF88DEE` = min(`89276`, `FFF8C1CE`). Sensor 1 faulted (`FFF8A810` bit5, with `FFF81096` bit7):
    `FD6` = 0x2666 and the result is min(0x2666, `FDC`), i.e. sensor 2 through the table, capped at 15 %. Both faulted: 0xF1A.
  - Monitor: `FUN_000B17F8` writes `FFF89372` by the same formula.
- Consumer: `FUN_000CD818` loads `FFF88DEE` (literal `0xCE1A0`) and passes it to `FUN_000CA6A4` and its siblings, which pass it as
  r6 (X = "Accelerator Pedal") to the 3D lookup of each Requested Torque map (e.g. descriptor `0x652D0`, data `0x24BEC`, Drive
  Mode 1). S0 records the same input for all 8 maps, and `FFF89372` for the 8 Monitor maps.
- Stock table: identity from 655 (1 %) upward; inputs 59–590 give 164 (0.25 %), a small floor.
- Emulation (`emu/specs/pedal_d62.spec`, 7 cases, 37 assertions): 50 % → 50 % to `FFF88DEE` and `FFF89372`; input 298 → 164 (the
  floor); `FE6` 0x80 → ×128/255; `C1CE` cap; sensor-1 fault → sensor 2 via the copy (298 → 164), capped at 9,830; the Requested
  Torque caller hands `FFF88DEE` to the lookup as r6 with descriptor `0x652D0`.
- Cross-decode, 0 mismatches: `FUN_000AFB10`, `FUN_000B01AE`, `FUN_000B01F0`, `FUN_000B17F8` (883 instructions), the
  `FUN_000CD818` call region and `FUN_000CA6A4`. 5 `verify_findings.py` assertions (PEDAL block).
- Verdict: **CONFIRMED.** Editing `0x62AA6` reshapes the pedal input of every Requested Torque map, and also the sensor-2
  limp path; the axis copy `0x62AE6` must stay equal to `0x62AC6` (WS1 already refuses axis edits on such tables, v1.8).

#### FUEL_ROLE / D-34 — unit of `FFF8C910` established: air mass g/min × 1280 (load question closed) — 2026-12-02, commit `1bbb98a`
- `FFF8C910` = float `FFF8C914` × 1280 (`FUN_0012C0B0`, `bsr` at `0x12BB1A` in the air-mass task `FUN_0012B96C`).
- `FUN_0012C10C` writes `C914` = VE (`C91C`) × [rpm raw × `0x22BE2` × 2.4414062e-8 / 2] × P (`C8F8`) / (R × T) × 1000, with
  R = byte `0x333CC` + 50 = 287 J/(kg·K) and T = IAT byte + 223 K (the decompiler folds both calibration reads into
  constants; the disassembly shows `movi20 #0x333CC` at `0x12C11E` and `movi20 #0x22BE2` at `0x12C13E`). rpm raw × 16000 ×
  2.4414062e-8 = rpm × 0.002 m³, halved per four-stroke cycle: m³/min of swept volume; × P / (R T) with P in Pa (the model
  uses 101325 Pa and writes MAP raw × 1000/256 when not running) gives kg/min; × 1000 gives **g/min**.
- Emulation (`warmup_axes.spec`): 101,325 Pa, 298 K, VE 1.0, 2000 rpm → 2,369.45 g/min (= 2000 × 0.002 / 2 × 101325 / (287 × 298)
  × 1000, i.e. 1.1847 g/rev); through `FUN_0012C0B0` and `FUN_000C76B8` → `C910` = `0x2E4746`, `B3E6` = `0x5BA0` (91.625 %), warm-up
  Y byte 91.
- So the D-34 Y axis is load % = 100 × (air g/rev) / 1.293 g/rev, with the displacement word `0x22BE2` cancelling between
  the air mass and the load normalisation. `0x333CC` (R − 50) is undefined in the definitions
  (`data/undocumented_calibration.csv`). Cross-decode of `FUN_0012C10C`: 0 mismatches; 2 more `verify_findings.py` assertions.
- Not traced: the VE source `C91C` and the manifold-pressure model inputs (MAF `FFF88BB0`, also in g/min × 1280 by the
  same ideal-gas reading of `FUN_0012BD50`).

#### FUEL_ROLE / D-34 — warm-up enrichment Y axis `FFF8ABB6` identified: engine load — 2026-12-02, commit `6e1f2f8`
- Writer (harness watch over the whole-chain task run): the only store is `0xC775C` in `FUN_000C7754`, `ABB6` = `B3E6` >> 8,
  called once from `FUN_000C76B8` (`bsr` at `0xC7702`). The same function first calls `FUN_000C7760` (`0xC76C6`), which writes
  `FFF8B3E6`, the X (load) input of Base Timing (S0, `S0_DESCRIPTOR_RESOLVER.md`).
- `FUN_000C7760`: `B3E6` = clamp((`FFF8C910` / 1280) / (cal `0x22BE2` × 0.161625) × 200000 / (`FFF8D424` × 0.1953125),
  0, 255.996) × 256; 0 when rpm is 0. Stock `0x22BE2` = 16000, and 16000 × 0.161625 = 2586 = 2000 × 1.293. So the value is
  load % = 100 × air mass per revolution / (2.0 L / 2 × 1.293 g/L, air at 0 °C). The definitions label both axes "Engine
  Load" with scalings x % and x × 0.012929 g/rev (100 % = 1.2929 g/rev): the same quantity. Base Timing's load axis
  `0x105BE` is `B3E6` / 256 (10-240 %); the warm-up axis `0x12B72` is its integer part (0-140 %).
- `FFF8C910` = float `FFF8C914` × 1280 (`FUN_0012C0B0`), the last step of the air-mass model task `FUN_0012B96C`
  (inputs rpm `FFF8D424` and model states `C8F8`/`C91C`). Its unit (air per minute) is inferred from the constants above,
  not measured; the air-mass model itself is not traced here.
- Emulation (`emu/specs/warmup_axes.spec`, 4 new cases): `C910` = 1293 × 1280 at 2000 rpm → `B3E6` = `0x3200` (50.00 %),
  `ABB6` = 50; the same air at 4000 rpm → 25 %; rpm 0 → 0; saturation → `0xFFFF` / `0xFF`.
- Cross-decode, 0 mismatches: `FUN_000C76B8`, `FUN_000C7754`, `FUN_000C7760`, `FUN_0012C0B0`, `FUN_0012B96C` (19 KNOWN-SZ FMOV
  forms). 4 `verify_findings.py` assertions (D-34 block).
- Verdict: the D-34 Y axis is engine load in % of a theoretical full charge (the definitions' "Engine Load" is correct).
  Open: the physical unit of `FFF8C910` and of `C71C`.

#### FILM / G-02 — Transient Fuel Film Target `0x3D0A6`: CONFIRMED (High) — 2026-12-02, commit `920f737`
- Claim (Jengacat, inferred): "when it rises, the difference is added to the following injections and then decays".
- Chain (task body `FUN_001060E0`):
  - `FUN_001068F0` (`bsr` at `0x10627E`): target = 3D lookup `0x3D0A6` (descriptor `0x68D14`, rows by load `FFF8B3F0` >> 8,
    flat across RPM `FFF8D42C`) → `FFF8B8E2`. Increment = (target − previous target `FFF8513E`) × Injector Scaling (`0x22BDE`, 2918) / 1279 ×
    1024 (`0x3D090`, undefined) / 6554 × coolant gain (`0x3D146`/`0x3D126`/`0x3D136`, x/64), biased `0x8000` → `FFF8513C`; the previous
    target is then replaced, so the increment is a one-call pulse. Only engine state 3 adds it. Some RAM-byte conditions
    at `0x106AB2`–`0x106B06` force the increment to 0; they are not enumerated here.
  - `FUN_00105A0C`: each cylinder's film P[i] (`FFF85114`–`511A`) gains the increment; for cylinders in the injected mask
    `FFF8ADC2` (Transient Fuel Injected-Cylinder Mask tables `0x3CEEA`–`0x3CEF6`, `FUN_00105984`) P[i] ← P[i] × k / 65536.
    k = `FFF8B8DA` = coolant table (`0x3D00B`; `0x3CFFB` while the film is negative) × (768 + 3D table `0x3CFBB`)
    (`FUN_001052B4`). Stock: 64 × (768 + 241) = `0xFC40`, 0.9853 per injection. **These three decay tables are not in
    the definitions** (absent from `LF79103P_table_map.csv`).
  - `FUN_00105ED0`: × RPM gain (`0x3D02B`, or `0x3D01B` while negative, x/128; `FFF889FA` = `0x80`, set only by
    `FUN_000C6F84`), floored at the Film Term Lower Limit `0x3D070` (stock `0x8000` everywhere) and capped by the undefined upper limit
    `0x3D050` (stock `0xFFFF`); while the film is negative the 0x80 factor is replaced by undefined `0x3D040` (224) → `FFF8C8AC`.
    All undefined items: `data/undocumented_calibration.csv`.
  - `FUN_00105D28`: + the other transient term `FFF8C8B4` → `FFF8C8A4` (per cylinder) → pointer argument of
    `FUN_000E24FC` (`0xD7406`): in the running state `C720` = base + 4 × (`C8A4` − `0x8000`), floor 0 (`0xE266A`) → `C750`
    → pulse `C770`.
- Emulation (`emu/specs/film_g02.spec`, 9 cases, 52 assertions):
  - Load 30 → 80 (target 101 → 869 raw) adds +273 once, to all four cylinders. On the next call the increment is 0.
  - A cylinder that injects keeps 0.9853 of its film each time: 273 → 269 → 265 → … → 189 after 22 injections.
    Cylinders that do not inject keep 273. `FFF8C8A4` follows exactly.
  - A fall subtracts the difference; the stored film goes below zero and decays back, but the applied term stays at
    0 (floor), so stock never removes fuel.
  - `C720` moves by exactly 4 × (`C8A4` − `0x8000`) (+`0x111` → +`0x444`, −`0x100` → −`0x400`) and the pulse follows.
  - Harness inputs: the engine starts in crank for two calls (the task resets every film state to `0x8000` outside
    run); the injected mask is set at its read (`poke 0x10634E`) because the task recomputes it from `FFF8ADBA`/`ADBB`.
- Cross-decode (Ghidra SLEIGH vs Capstone), 0 mismatches: `FUN_001060E0` (literal pool `0x106364`–`0x106393` excluded; one
  pool word differs as data vs `bra`), `FUN_001068F0`, `FUN_00105ED0`, `FUN_00105A0C`, `FUN_00105D28`, `FUN_00105984`,
  `FUN_001052B4`, `FUN_000E24FC`, `FUN_000D6F6C`, `FUN_000C6F84`. 11 `verify_findings.py` assertions (FILM block).
- Verdict: **CONFIRMED.** Refinements to the claim: the difference is added per cylinder and decays per injection of that
  cylinder, not per time; falls are clamped to no fuel removal by the stock lower limit.

#### WS3 cut candidate — `FFF8ABFD` bit3 is an immobilizer-like authentication cut — 2026-12-02, commit `71b6285`
- `FUN_0009D418` increments attempt counters `FFF80BEC`/`FFF80BED` while state `FFF80BEA` == 0 and `FFF8D42C` > 7; after 5
  failures the wait timer `FFF8A00C` goes from `0x6A4` to 5000. `FFF80BEA` is set to 1/2 by `FUN_0009F800`/`FUN_0009F9C6`
  and zeroed elsewhere (`0x9D7D4`, named in an earlier version of this entry, is a literal-pool word, not a function)… The cut flag `FFF8ABFD` bit3 (`FUN_000E4EA8`) uses copies of these (`FFF806C2`-`C4`) and
  CAN-alias bits. Read as an immobilizer / key-authentication cut, not a DTC fail-safe. It is security logic: documented
  only as protection-carrying, keep stock; no further analysis of it is planned. Whether the counters persist across key
  cycles is not established. Cross-decode of `9d418-9da88` and the cut functions: 0 mismatches.

#### FUEL_ROLE / D-34 — aggregator → injector pulse link FOUND; fuel-cut sources — 2026-12-02, commits `5014121`, `aa3de38`
- Link: `FFF8B5D0` (aggregator total) → `FUN_000E2398` writes `B6DE` = clamp(`B5D0` × float `C71C` / 256 × 1.25) → `FUN_000E2408`
  writes `B6E6` = `B6DE` × `BA58` >> 8 → `FUN_000E24FC` (in `FUN_000D6F6C`) writes `C720`: in the running state (`FFF893FB` == 3)
  mode `FFF8AE1B` selects `B6E4` (0), `B6E6` (1), `B6E8` (2) or another input (3); in the crank state (2) `C720` = `param_7` × 10;
  in any other state 0 → `FUN_000E2DEC` (split share) → `C750` → `FUN_000E3B48` → `C770`, logger `FFF8C772`. Each stage emulated
  (`emu/specs/fuel_role_link.spec`, 20 assertions); the one-call run gives 0 because `C71C` is 0 in synthetic RAM.
- Engine state `FFF893FB` (`FUN_000774AE`): 1 key-on, 2 crank, 3 run, 4 off; 1 → 2 on `FFF88B7B`/`FFF8A830` or `FFF8D553`,
  2 → 3 on `FFF8D554` bit7, 3 → 2 on `FFF893F6` bit0 + `FFF88E6A` bit3 + `FFF8D554` bit6, → 4 when `FFF8A830` bit1 clears.
- Fuel-cut sources in `FUN_000E3B48` (pulse forced to 0): `FFF8ABFD` bit3; `FFF8AC04` bit7; crank state with `C720` == 0.
  `FFF8AC04` bit7 = `FFF893E3` bit1 only when `FFF81276` == `0xA5` (bit1 set in mode `FFF8AE8F` == 10): a test/diagnostic
  cut, not a fault latch. `FFF8ABFD` bit3 comes from `FUN_000E4EA8` (CAN-alias bits `FFF88F73`/`F74`, `FFF8AC02` bits 4/5,
  counters `FFF806C2`/`C3` ≥ 5 and state `FFF806C4` == 2, copied from `FFF80BEC`/`BED`/`BEA`): the best candidate for the
  guide's "second fault-latched cut source"; whether those source bytes persist (data flash) is not established.
  `emu/specs/fuel_cut_sources.spec` (10 assertions); cross-decode 397 instructions, 0 mismatches.

#### WS3 dependencies — EGR-enable permit mapped; `FFF893A0` bit0 path traced — 2026-12-02, commit `2b502d9`
- EGR-enable permit (`FUN_0010A02C`, called from task `FUN_00108B98`): permitted = `FFF99846` bit1 (bypass), or all of:
  `FFF8D435` ≤ `0xFA` (`0xFF` once true); if `0x37C0B` bit6 is set, `FFF8ABB6` ≤ `0xFA` (`0xFF` once true); `FFF9DD61` >
  `0x7F` (cal `0x34931`); `FFF889F2` ≥ `0x34` (`0x32` once true); `FFF99844` == 3; EGR Enable `0x37C0A` bit5; a latch fed by
  `FFF8D44C` − `FFF8D447` clear; `FFF88A3B` bit5 clear; fault flags `FFF891B8` bits 1/2/6/7, `FFF8926A` bits 0/3, `FFF891B9`
  bit5, `FFF891BA` bit1 and two locals all clear; `FFF8AE1F` > 3; a window test on `FFF889F6` against `FFF8ADDC`; vehicle
  speed `FFF99835` ≥ 2 km/h (1 once true; cal `0x35286`/`0x35287`); `FFF8ADD1` bit6 clear; lookup(desc `0x68F5C`, `FFF895B8`)
  ≤ `FFF818FC`. Source: Ghidra decompile (ROM bits folded to constants) and `emu/specs/egr_permit.spec` (24 cases,
  48 assertions; one knockout per gate except the `FFF889F6` window and the lookup gate). **Correction:** `0x37C0B` bit6 is not
  a second EGR enable; it only adds the `FFF8ABB6` gate.
- `FFF893A0`: writers are the evaluator `FUN_0008E7EA` (bits 0, 1) only (the earlier 'second bit1 writer `FUN_0008FF5C`' was a literal-pool word decoded as code;
  `0x8FF5C` was removed from `functions.csv` on 2026-12-02). Bit1 readers: `FUN_000D4510` (`D8B70`, `D9018`, `D94C0` and three more) and
  `FUN_000D49D0` (three calls). Bit0 has one reader: `FUN_00120E44` → `FUN_00128DE4` (arg 3), output to `FFF8919E` bit0
  (`bst.b` at `0x12133A`), which is 1 whenever bit0 is set and otherwise 0 only if `FFF88E0E` > `0x6666` and three other
  conditions hold. `FFF8919E` bit0 forces cam flag `FFF8AE69` bit3 to 0 (`FUN_00129AE0`), feeds `FFF8AE6C` bits 7/6
  (`FUN_001285EC`, `FUN_0012A4D4`), sets `FFF8AEF3` (`FUN_0012CAC0`; no decompiled reader) and `FFF8D36D` bit3. Physical
  meaning (likely a cam / AVCS fault mode) is inferred, not proven. `emu/specs/failsafe_bit0_path.spec` (8 assertions);
  cross-decode 2,290 instructions, 0 mismatches.
- Not found in this pass: the guide's "second fault-latched cut source"; a plausibility state machine as a distinct unit.

#### EGRREQ / U-03 — setter FOUND — 2026-12-02, commit `2d80d82`
- Hypothesis: something sets the EGR request flag `FFF8B05E` bit5 (only the clear at `0x14688C` was known).
- Evidence: the ROM-wide decompiler scan shows `FUN_001469C0` storing bit5 from the output of `FUN_00146F50`; emulation places the store at `0x146C04` (`bst.b #5,@(0,r12)`). `FUN_00146F50` returns 1 only when all of: (1) lookup(desc `0x6A7C4`, `FFF88DD8`) ≤ `FFF88DCC` < `0xCCCE` (stock lookup `0xA3D` everywhere; once true the window is lookup − `0xA3D` .. `0xD70B`); (2) |`FFF88FE8`| + 1 < `0xC5`; (3) `FFF8D56C` < `0x2801` (`0x2A01` once true); (4) `FFF8ABB6` within [lookup `0x6A7DC`, lookup `0x6A7D0`] on `FFF8D56C` (stock 40..217, ±8 once true); (5) `FFF88DD4` > `0x7FFF` and (`FFF8AE59` > 3, or `FFF88E6A` bit7 with 2 < `FFF8ABC1` < 6); (6) `FFF8B924` > 499. The same function also stores bits 2, 3, 6, 7 of the byte. My first scan report missed this writer because I truncated the scan output; the scan file itself listed it.
- Two-disassembler check: Ghidra/Capstone 970 instructions over the setter, condition function, clear and the BASETIMING gate writers, 0 mismatches; `verify_findings.py`: `EGRREQ:` assertions (3).
- Emulator: `emu/specs/egrreq_u03.spec` (20): pass vector sets bit5; each of the six conditions knocked out alone leaves it clear.
- Confidence: High on the setter and its logic; Low on what the six inputs are physically.
- What is missing: input identities (logger definitions), and the link from bit5 to `FUN_00109ADC` / `FFF85212`.

#### BASETIMING caveats 2 and 3 — gate writers FOUND; `FFF99846` bit1 setter NOT FOUND — 2026-12-02, commit `2d80d82`
- Caveat 3 (task gates): `FFF8938A` bit7 is set by `bst.b #7,@(0,r14)` at `0x1E25A8` (`FUN_001E2564`, emulated); `FFF892DB` bit6 is set/cleared in `FUN_0008B9C4` (`bset.b #6` `0x8BA20`, `bclr.b #6` `0x8BA70`) (`0x8A5A4`, also named here earlier, is a literal-pool word, removed from `functions.csv`; `FUN_0008AEAC` decompiled but not emulated). Conditions not yet analysed.
- Caveat 2 (`FFF99846` bit1, the EGR-Enable bypass): no setter found. Ruled out: (a) every store the decompiler folds to that address in 10,845 functions, including 387 created from uncatalogued prologues: only clears (`FUN_000BE27C` whole byte, `FUN_000C0016` bit0, `FUN_001D0E32` bit1, `FUN_001D0E60` bit3, `FUN_001D1308` bit7); (b) the address, or a block base covering it, passed as a value: only the boot RAM test `FUN_000004C0` → `FUN_00000500(0xFFF99800, 0xFFF9DD70)`, which leaves it 0; (c) `LF79WriteHunt.java` over all 10,847 functions with RAM 0 and 0xFF: no store sets the bit (the CAM writer at `0x120C46` is found by the same run as a positive control); (d) reset → `main` + 5,000,000 instructions: never set. `FUN_001D0E32` consumes bit1 as a one-shot request (writes `FFF892E0` = `0x8106` or `0x10`, gated by `FFF88DBD` bit0 in the A-DMAC alias region), which suggests a request-driven writer (e.g. a diagnostic write by address or an interrupt path the harness does not run).
- Confidence: High that no constant-address or catalogued-code setter exists; the bit may be set only by request data or never in stock.
- What is missing: interrupt/dispatch emulation and the diagnostic write handlers; a live log of `FFF99846`.

#### CAM / D-09 … D-16 — blends CONFIRMED; 1×/2× flag CONFIRMED discrete; flag writer FOUND — 2026-12-02, commits `f802e80`, `9c60bbe`
- Hypothesis: A/B and TGV blends are linear u16/65535 weights; 1×/2× is the discrete flag `FFF8AE6E` bit7; find its writer.
- Evidence: the cam-target parent starts at `0x16203C` (`movmu.l r8,@-r15`, GBR `0xFFF890EC`); that start was missing from `data/functions.csv` (added 2026-12-02), so no decompiled caller of `FUN_00164518`/`FUN_00168370` existed. `0x1623AC`–`0x1623B2` loads `0xFFF8AE6E`, tests `#0x80` and passes `movrt r1` as a boolean. With RAM at 0x10, setting bit7 changes intake outputs `FFF8BFFE`/`C000`/`C002` (`0xF0E7` → `0xF347`) and exhaust `FFF8BFB2`–`B6` (`0x0007` → `0x0036`). Intake A/B weight (`param_15`): output pairs split one total exactly (−3,865 = −2,899 + −966 at w = 0x4000; −1,932 + −1,933 at 0x8000; 0/full at the endpoints). `FFF8BA80` arrives as intake `param_9`, whose blend decodes as `w/65536` and `(0x10000 − w)/65536` with the complement forced to `0xFFFF` at w = 0. Writer: the ROM-wide decompiler scan shows `FUN_00120034` storing bit7 with `bst.b #7,@(7,r10)` at `0x120C46` (`r10` = `0xFFF8AE67`) from latch `FUN_0012A5EC`: set when lookup(desc `0x69BD4`, `FFF88DC6`) ≤ `FFF8BAA8` (stock lookup is 1 everywhere) or `FFF8AE6F` bit2 or bit4; held while `FFF88DEE` ≥ `0xD999` (85.0% of u16 full scale); cleared after `FFF88DEE` is below that on two consecutive calls (counter `FFF859D0`, latch `FFF859D2`). Bit6 has a twin (`FUN_0012A564`, desc `0x69BC8`, store `0x120C02`).
- Two-disassembler check: Ghidra/Capstone 0 mismatches over the parent, blends, writer and latch (20 + 9 KNOWN-SZ: 32-bit `FMOV @(disp12,Rn)`, SZ = 0); `verify_findings.py`: `CAM:` assertions (6).
- Emulator: `emu/specs/cam_blends_d09_d16.spec` (20), `emu/specs/cam_1x2x_flag.spec` (27).
- Confidence: High (blends, flag, writer address and latch logic); Low on the physical identity of `FFF88DEE`, `FFF88DC6`, `FFF8BAA8` (no logger definitions in this repo); the "~90% pedal" threshold is `0xD999` on `FFF88DEE` if that word is pedal.
- What is missing: identity of the three latch inputs; undefined 4-point table `0x69BD4` (axis `0x3EFEA`, data `0x3F00A`).

#### SCALE255 / D-23, D-24 — REFUTED ("all three are /255") CONFIRMED two-tool; UNDECIDABLE-STATIC (which byte) — 2026-12-02, commit `9c60bbe`
- Hypothesis: raw 255 = ×1.0 in all three cranking multipliers.
- Evidence: Ghidra decompile of `FUN_000D8054` (logical extent `0xD8054`–`0xD8590`; `functions.csv` splits it at `0xD828C`): the product branch (`param_2` == 2) multiplies six factors (two u8 arguments, a clamped u16 ≥ 0x100, blend byte `FFF8CBF9`, a lookup, one more u8) and scales by `0x2E808080` = 1/(255·2^26); `FUN_000D7ABC` multiplies seven (incl. constant 256) by `0x2B808080` = 1/(255·2^32). One 255 in each denominator: at most one byte factor can be a true /255. The RPM-mult blend is `((65536 − w)·T_closed >> 16) + (w·T_open >> 16)` with `T_closed` = `0x12A52` (desc `0x65F1C`) and `T_open` = `0x12AE2` (desc `0x65F30`); with both cells 255 it gives 254 at every w (emulated).
- Two-disassembler check: Ghidra/Capstone 1,151 instructions, 0 mismatches; `verify_findings.py`: `SCALE255:` assertions (3).
- Emulator: `emu/specs/scale255_d23_d24.spec` (14): 254 at w = 0, 0x8000, 0xFFFF; patched cell 200 gives 227 at w = 0x8000 and 199 at w = 0 (`0x12A52` carries 65536 − w).
- Confidence: High on the structural refutation and on the blend; Low on per-table /255 vs /256 attribution (commutative product).
- What is missing: a live injector-pulse measurement at known neutral inputs to attribute the single /255.

#### FUEL_ROLE / D-34 — final hop FOUND; aggregator → pulse link still UNDECIDABLE without an engine-running state — 2026-12-02, commit `f802e80`
- Evidence: see the §4 row. Decompiler scan: `FUN_000D63A4` passes `0xFFF8C770`/`C774`/`C778`/`C77C` as output pointers and `FUN_000D6F6C` passes `0xFFF8C750`–`C76C`; emulation: `FFF8C770` = clamp(`FFF8C750` − 1, 562, 65535), so the logged u16 `FFF8C772` is the whole value; aggregator total `FFF8B5D0` += exactly the injected warm-up delta. With zero or uniformly filled RAM every fuel output is 0, so the `B5D0` → `C720` step was not exercised.
- Two-disassembler check: 0 mismatches (9 KNOWN-SZ in `FUN_000E2DEC`); `verify_findings.py`: `FUEL_ROLE:` assertions (3). Emulator: `emu/specs/fuel_role_d34.spec` (17).
- What is missing: an engine-running RAM snapshot (or a live log) to drive `B5D0` → `C720`, and the warm-up Y axis.

#### BASETIMING / D-60 — CONFIRMED (forcing) — 2026-12-01, commit `748368e`
- Hypothesis: clearing EGR Enable (`0x037C0A` bit 5) forces the EGR-off variants of the base-timing maps.
- Evidence: the cal bit is the 4th stack argument into the EGR model `FUN_0010A02C` (pushes decoded at `0x108E3C`–`0x108E54`). At `0x10A3BE` a zero forces a branch to `0x10A49A` and the "EGR permitted" output is 0; if every gate passes, the output is 1 (set at `0x10A33C`). Permit is stored at `FFF8ADCF` bit 0 (`0x108F0A`–`0x108F10`). That bit is the enable of the EGR-active detector `FUN_0010A4D4` (call `0x10913A`). The detector output is `bst.b #7` into `FFF8ADD1` bit 7 at `0x109150` — the "EGR active" flag. The base-timing caller `0xD29F0` reads `FFF8ADD1` bit 7 at `0xD2A36` and passes it to selector `0xD1924` (call `0xD2A84`). "Active" = permit AND a hysteretic test that the target EGR rate (`FFF8ADD9`) is ≥ `0x350C1`/2; once active the limit drops to (`0x350C1` − `0x350C0`)/2, state in `FFF85230`. This matches the defs' "EGR Active Threshold" / hysteresis entries. The selector itself (round 1) is a single discrete lookup among six maps, not an EGR-rate blend; stock transition-limiter consts `0x1058C`/`0x1058E`/`0x10590` = 16320/16320/0 never limit.
- Caveats: (1) `0x37C0B` bit 6 is a second, undefined EGR enable, tested at `0x10A388`; stock `0x37C0B` = `0x45` so the bit is set. (2) Argument 23 of the model is `FFF99846` bit 1; if set, the model jumps to permitted = 1 at `0x10A33E` and skips every other gate, including EGR Enable — probably a diagnostic/test flag; writer unknown. Clearing `0x37C0A` bit 5 only forces EGR-off while that flag is 0. (3) Task `FUN_00108B98` runs only when `FFF8938A` bit 7 and `FFF892DB` bit 6 are set; no static writers found. If the task does not run, the flags hold their initial values.
- Two-disassembler check: Capstone ok (linear decode + argument tracer `argtrace2.py`); **Ghidra ok (2026-12-02, `95f99dc`: 4,363 instructions, 0 mismatches)**; `verify_findings.py`: 11 BASETIMING assertions, 0 failures; emulator: `emu/specs/basetiming_d60.spec`, 34 assertions pass.
- Confidence: Medium-High (single tool). The chain is long (~100 stack pushes) and should be re-verified in Ghidra.
- What is missing for a plan-standard CONFIRMED: Ghidra cross-check, a `verify_findings.py` assertion, writers of `FFF99846` bit 1 / `FFF8938A` bit 7 / `FFF892DB` bit 6, and a live log of `FFF99846` to settle caveat 2.

#### FAILSAFE / U-06 — REFUTED (`0xD09BC` not driven by `FFF893A0`; `FFF892DA` bit2 dead) — 2026-12-01, commit `748368e`
- Hypothesis: the fail-safe rev-limit selector at `0xD09BC` is driven by shared flag `FFF893A0` bit 0 or bit 1; `FFF893A0` bit 1 at `0xD45B6` applies a rev limit.
- Evidence: selector called from `0xD322C`. Its five flag inputs are `FFF8926A` bit 7 → limit `0x107D0`, `FFF892DA` bit 1 → `0x107D2`, `FFF892DA` bit 2 → `0x107D4`, `FFF891BC` bit 2, and a local argument — sibling flags from the same DTC-to-flag evaluator (`0x8F5C0`–`0x8FAD0`) that also sets `FFF893A0`, not that byte. The evaluator reads the DTC status bitmap at `FFF81360` and the per-DTC enable bits in the ROM block at `0x4CA70` (Jengacat's "DTC Enabled \| Triggers Fail-Safe" cells). Mapping: `FFF8926A` bit 7 = P0087 (`0x4CAD4` bit 0) or P0088 (bit 1) combined with live flags at `FFF8A17E` bits 0–3 (rail-pressure limit `0x107D0`); `FFF892DA` bit 1 = P062D (`0x4CAD4` bit 2) or P2146 (`0x4CAD6` bit 6) combined with `FFF8A107` / `FFF8A292` (injector-driver limit `0x107D2`); `FFF892DA` bit 2 is never set anywhere in the evaluator, so `0x107D4` is dead in stock (independent confirmation of the defs' "Fail-Safe Rev Limit (Unused Fault Flag)"). Stock values: `0x107D0`/`D2`/`D4` = 31232 (6100 rpm), hysteresis `0x107CC` = 512 (100 rpm), minimum above idle target `0x107CE` = 1024 (200 rpm); applied limit = min of the active ones, floored at idle target + `0x107CE`; no fault = `0xFFFF`. `FFF893A0` bit 1 at `0xD45B6` is passed to `FUN_000D8B70`, which writes `FFF8B5F6` from either default constant `0x1B0E8` or lookup desc `0x661D0` (data `0x1E57C`, axis `0x1B13C` = 3600–5100); sibling `0xD8BA0` writes `FFF8B5F8` from `0x1B0EA` / table `0x1E59C` on axis `0x1B15C`. All of those defaults and both tables are zero, so there is no stock effect. Another reader at `0xD4D76` feeds `FUN_000DF2EC` (outputs `FFF8B67E`–`FFF8B684`) with the same default-or-lookup pattern (`0x1B0F4`/`0x1B0F6`, descs `0x66D60`/`0x66D54`, …).
- Two-disassembler check: Capstone ok; **Ghidra ok (2026-12-02, `a280462`: 3,668 instructions, 0 mismatches)**; `verify_findings.py`: 6 FAILSAFE assertions, 0 failures; emulator: `emu/specs/failsafe_u06.spec`, 24 assertions pass.
- Confidence: High on the decode (single tool); Medium on the physical role of `FFF8B5F6`/`FFF8B5F8` (no defs, no table-map entry).
- What remains open: a generic plausibility state machine was not found as a distinct unit; the EGR-enable machine is the permit AND inside `FUN_0010A02C` (its ~12 flag arguments were not all traced to a source). `FFF892DA` bit 0 (P1261–P1264) is set but its readers were not fully traced.

#### FUEL_ROLE / D-34 — UNDECIDABLE-STATIC (final hop) — 2026-12-01, commit `748368e`
- Hypothesis: the coolant-axis warm-up enrichment feeds the final injector pulse; identify its path and Y axis.
- Evidence: warm-up function `0xDFFB0`–`0xE017C` (call `0xD6AF8`) uses descriptors `0x66EB0`, `0x66E9C`, `0x66EC4`, `0x66E90`; output `FFF8B69C`. That word is r7 into aggregator `FUN_000D40B4` (only call site `0xD6046` / `jsr` at `0xD605C`). The aggregator takes the max of several terms, then sums them, and writes a u16 total through the argument at stack offset @148 and a clamped byte (sum >> 1) at `0xFFF8ABC2+53` (`FFF8ABF7`). The u16 total feeds `FUN_000DFCFC` (call `0xD6100`) and `FUN_000E2398` (call `0xD6116`), then `0xE01EC`, `0xE1B74`, `0xE1504`, `0xE1618` (calls `0xD618C`–`0xD62EE`). Per-cylinder stages `FUN_000D63A4` / `FUN_000D6F6C` write `FFF8C760`–`FFF8C76C`. Logger L24 (Injector Pulse Width) is `FFF8C772` (×0.8 µs); no static access to that address was found. SSM slot 0x20 (`FFF8AF40`) is only zero-initialised.
- Two-disassembler check: Capstone ok on the aggregator and call chain, Ghidra pending; `verify_findings.py` assertion: none yet.
- Confidence: Medium on the aggregator structure; Low on the untraced final hop.
- What is missing: the link from the aggregator / per-cylinder stages to `FFF8C772`, and the identity of the warm-up Y axis. Both need the Ghidra decompiler (pointer-passed outputs). Handed to the harness worker.

#### EGRVSS / D-17 — CONFIRMED — 2026-12-01 (round 1), commit `748368e`
- Hypothesis: EGR is only enabled above a vehicle-speed minimum at data `0x035286` (plan guessed the compare lived in `FUN_0010922C`).
- Evidence: the compare is in `FUN_0010A02C` at `0x10A30A`–`0x10A336`. Vehicle speed (byte at `FFF99835`, source of SSM slot 0x10) is compared with `cmp/ge` against the byte at `0x035286` (stock value 2 km/h). The undefined byte at `0x035287` (stock 1) is hysteresis: when `FFF8522C` is 0 the test is speed ≥ `0x35286`; when nonzero, speed ≥ (`0x35286` − `0x35287`), floored at 0.
- Two-disassembler check: Capstone ok, Ghidra pending; `verify_findings.py` assertion: none yet.
- Confidence: High on the comparison sense; Medium on the speed-slot mapping (24th stack argument of the call at `0x108EF8`) and on which branch means "already enabled".
- What is missing for a plan-standard CONFIRMED: Ghidra cross-check and a `verify_findings.py` assertion.

#### SCALE255 / D-23, D-24 — REFUTED ("all three are /255"); UNDECIDABLE-STATIC (which table) — 2026-12-01 (round 1), commit `748368e`
- Hypothesis: raw 255 = ×1.0 in all three cranking multipliers (RPM, start-type coolant, barometric).
- Evidence: primary `FUN_000D8054` (call from `0xD5D72` inside `0xD49D0`) divides RPM multiplier × start-type coolant multiplier by 255·256; constant `0x2E808080` at `0xD84DC` is 1/(255·2^26). Secondary `FUN_000D7ABC` does the same with `0x2B808080` at `0xD7F6C` = 1/(255·2^32). So at most one multiplier byte is a true /255; the other is /256, or baro is /255 and both others are /256. Neutral 255/255 ≈ 0.996; all-three-neutral ≈ 0.992 (&lt;1%, negligible for safety). The open/closed RPM-mult blend is `(open·w>>16)+(closed·(65536−w)>>16)` and tops out at 254. RPM-mult descriptors: `0x65F1C` (closed) / `0x65F30` (open) in the primary, `0x65DC8` / `0x65DDC` in the secondary. Pedal fn `0xDDDD8` (out `FFF8AC25`); baro fn `0xDF91C` (out `FFF8AC3A`).
- Two-disassembler check: Capstone ok, Ghidra pending; `verify_findings.py` assertion: none yet.
- Confidence: High on the structural refutation; Low on per-table attribution (commutative multiplication).
- What is missing: a live injector-pulse measurement at known neutral inputs, to settle which factor carries /255 vs /256.

#### CAM / D-09 … D-16 — mixed (blends CONFIRMED; 1×/2× REFUTED as a blend; flag writer UNDECIDABLE-STATIC) — 2026-12-01 (round 1), commit `748368e`
- Hypothesis: cam A/B and TGV maps are blended by continuous weights; 1×/2× is also a blend, with a ~90% pedal threshold.
- Evidence: intake `FUN_00164518`, exhaust `FUN_00168370`, parent `0x161FC8`–`0x163378`. A/B and TGV blends are linear weights of a u16 / 65535; TGV weight is `FFF8BA80`. The 1×/2× choice is a discrete flag, `FFF8AE6E` bit 7, tested at `0x1623AC`. Slew-limit constants `0x4431E`–`0x44338` are cam-angle rate limits, not pedal thresholds; gate byte at `0x441D6`. Direct-address and disp12 / GBR scans found only readers of bit 7 (`0xF07F4`, `0x117B24`, `0x16D69C`, `0x16FAA4`). `FUN_00120034` (GBR base `0xFFF8AE67`) sets bits 0–5 of the same byte (`0x120442`–`0x120598`); `FUN_00123AD0` (GBR `0xFFF8AE53`) clears every bit, including bit 7 at `0x123B32` (`and.b` after `mov #27,r0`). No `bst` / `bset` / `or.b #128` setter for bit 7 exists with a static address.
- Two-disassembler check: Capstone ok on the blends and the bit-7 test, Ghidra pending for the writer; `verify_findings.py` assertion: none yet.
- Confidence: High on the blends and on "1×/2× is not a blend"; writer / pedal threshold still open.
- What is missing: the setter of `FFF8AE6E` bit 7 (pointer-relative or a whole-byte write) and the pedal threshold. Handed to the harness worker. A live log of the flag against pedal % would also settle it.

Entry template:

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
| `START` | 12 | D-21 … D-55 | DYNAMIC | D2 | **NOT STARTED (D2)**; static pre-step **PARTIAL** | Primary consumer bindings proven: fuel/initial-idle selector `FFF8AC9A` versus separate `FFF8AC9B` delay/auxiliary input; 31 cases / 114 assertions, 1,661 two-tool records and eight byte checks (§4.1 START consumers). Pointer-relative writers are now located statically; creation-branch execution, input/lifecycle meanings and physical response remain unproven (§4.1 START producer static trace). No live protocol executed. |
| `AC` | 16 | D-36 … D-51 | DYNAMIC | D2 | **NOT STARTED** |  |
| `ALT` | 4 | D-52, D-53, D-54, D-81 | DYNAMIC | D2 | **NOT STARTED** |  |
| `IDLELEARN` | 1 | D-59 | DYNAMIC | D2 | **NOT STARTED** |  |
| `CRUISE_TAP` | 2 | D-79, D-80 | DYNAMIC | D2 | **NOT STARTED** |  |
| `VDCFLAG` | 1 | U-02 | DYNAMIC | D2 | **NOT STARTED** |  |
| `CAN370` | 1 | U-04 | DYNAMIC | D2 | **NOT STARTED** |  |
| `CAN280` | 1 | U-05 | DYNAMIC | D2 | **NOT STARTED** |  |
| `HW` | 1 | U-07 | LIVE | L0–L2 | **NOT STARTED** | LIVE; brick risk lives here (see `FLASH_DANGER_RANKING.md` §0). |

## 6. Scope and decisions
- **Mandatory stock round-trip gate before any modified flash** *(Owner decision 2026-12-02)*:
  unmarry the Cobb Accessport to restore stock, read the ECU image, and verify its hash, size, markers and checksum
  locally before any modified tune write. Steps 1-3 must pass first; never brick the ECU.
  See **FLASH-VALIDATION SEQUENCE (canonical, defined by Matt 2026-12-02)** in
  [FLASH_DANGER_RANKING.md §5](FLASH_DANGER_RANKING.md#5-how-to-read-this-against-the-99-flash-safety-bar),
  mirrored at the L0 stock round-trip step in [LIVE_LOGGING_PROTOCOLS.md](LIVE_LOGGING_PROTOCOLS.md#l0-stock-round-trip-prerequisite).

- **S1 calibration region widened to `0x10000`–`0x66000`** (from `0x30000`): all four Base Timing maps
  (`0x1000C`–`0x1042C`), the open-loop fueling maps and most knock tables (647 tuning-relevant tables) sit below
  `0x30000`. Every itemised table in the plan falls inside S1. *(Owner decision 2026-12-01, `44cd7e4`.)*
- **REA T6 (function-discovery seeding) and T7 (RAM/register map into REA) stay in scope.**
- **Dropped from scope:** boot emulation and other SuperH variants.
- **Constraints in force:** free/open-source tools only; stock bin never modified; searches of the
  `subaru-dit-defs` clone are read-only; **no upstream PR** to jrcrispy2 or morluto — fork only (branch
  `ecu-findings-lf79103p`); no force-push.
- **Evidence standard** (plan §1): STATIC proof needs a byte-exact chain, two disassemblers, and a
  `verify_findings.py` assertion; DYNAMIC proof needs the delay-slot gate (§1.1) and an emulator validated on ≥ 3
  already-proven behaviours; LIVE proof needs a pre-registered A/B/A with ≥ 3 repeats and fixed abort limits.

## 7. Still open / next

Current bounded-round status and remaining measurement requirements are in §7.3.
The dated setup plans below are retained history, not a declaration that S0/D0 are still unbuilt.

**Calibration unknowns** — the 107-item plan (§4–§5 above); highest priority per `FLASH_DANGER_RANKING.md`:
SCALE255, BASETIMING, FUEL_ROLE, DAM (Tier 1); FAILSAFE, MONITOR, PEDALLIM (Tier 2).

**Setup blockers:** S0 descriptor resolver (data address → descriptor → loading sites → lookup → axis/output RAM;
validate by reproducing the 54 `verify_findings.py` checks and the four Base Timing descriptor pointers); D0 Ghidra
P-code emulator harness (Jengacat's own emulator is not public; delay-slot gate must pass first).

**RCAN / diagnostics** (`rcan_registers.md` §6): BCR1/BCR0 (bit rate) never found; which channel is on which bus (only
A is used by the application code found). The writer and four ROM profiles behind `FFF9BFD4` are now identified
(§4.1 RCAN mailbox-pointer profiles; `rcan_registers.md` §4.2.1). The runtime `FFF82009` selection, active profile,
VDC receive-buffer/frame association, LAFM semantics, ISR bodies and A-DMAC channel assignment remain open.

**New undefined items found in static rounds 1–2** (no defs yet):
- `0x37C0B` bits 5 and 6 — a second EGR-enable pair (stock byte `0x45`, so bit 6 is set). Bit 6 is tested as an enable
  in `FUN_0010A02C` at `0x10A388`.
- Fail-safe / limp tables and axes with no table-map entry: data `0x1E57C`, `0x1E59C`, `0x1E81C`, `0x1E82C`,
  `0x1E84C`, `0x1E86C`; axes `0x1B13C`, `0x1B15C`, `0x1B1FC`, `0x1B20C`; default constants `0x1B0E8`–`0x1B0FC`
  (stock 0 or 32767). Outputs `FFF8B5F6` / `FFF8B5F8` have no defs.
- Also still undefined from earlier in these passes: `0x035287` (EGRVSS hysteresis byte); `0x12114` / `0x12116` /
  `0x1805E` / `0x18060` (value 256); `0x1058C`–`0x10590` (base-timing transition limiter, effectively disabled);
  `0x4431E`–`0x44338` and `0x441D6` (cam slew / gate); 8×8 tables at `0x54596`… and `0x54B0C`….

**Carried over from the initial index:**
- Physical meaning of each limp-home consumer of `0xFFF893A0` — bit 1's consumers (`0xD45B6`, `0xD8BA0`, `0xD4D76`)
  are now known to have **no stock effect** (zero defaults / zero tables); the role of `FFF8B5F6`/`FFF8B5F8` is still
  unknown, and the other readers are not fully mapped.
- "Does clearing EGR Enable (`0x037C0A` bit5) force the EGR-off base-timing maps?" — **CONFIRMED statically**
  (medium-high, single tool; §4 BASETIMING), with three caveats: a second undefined enable at `0x37C0B` bit6; a
  possible diag bypass at `FFF99846` bit1 (writer unknown — a live log would settle it); and the owning task is gated
  by `FFF8938A` bit7 + `FFF892DB` bit6 (writers and local contracts verified; physical task context not established).
  The current two-tool BASETIMING evidence is recorded in §4.
- Peripheral module names beyond the CAN / A-DMAC / port blocks are inferred, not register-verified.
- Four pointer-relative writer identities and local contracts are verified: `FFF8AE6E` bit7, `FFF8B05E` bit5,
  `FFF8938A` bit7 and `FFF892DB` bit6 (writer-audit entry, §4.1). `FFF99846` bit1 remains live-only/parked; no further
  static hunt or forced auth state is queued.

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
  RomRaider lacks). (3) Checksum recompute + marker re-assertion (`0x5555`, `0xAAAA`, `0x006C`=`0x6010`, size 2,097,160) with a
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
- **Status (2026-12-02): v1 core BUILT** on `ws/write-pipeline` — `tools/write_pipeline/` (CLI + library, stdlib only, README):
  edit list by table name → in-memory copy → byte whitelist → FA20Sum16 correction word → hard marker re-assertion
  (`0x5555`, `0xAAAA`, `0x006C`=`0x6010`, size, ID string, plus the expected-sum words `0x1FFFE0`/`0x1FFFE2` = `0x5AA5`) → output
  under `build/` or outside the repo, always labelled *NOT VALIDATED FOR FLASHING*, with JSON + Markdown diff report. 22/22 tests pass
  (no-edit output byte-identical; one-cell edit = cell + `0x1FFFFF` only, sum `0x5AA5`; whitelist, marker and protected-range aborts;
  scale round-trip on 1,293 tables; stock hash unchanged); `verify_findings.py` 0 failures. **Open:** items (5) boot-check
  re-derivation and in-emulation proof (harness; interface in the README), (6) CVN, S0 resolver plug-in (hook `resolver.py`, v2),
  axis edits. Upstream doc addresses for other images (`0x31CC`, `0x095A3A`, `0x27FFF2`) flagged in the README,
  not changed.
- **v1.1 (2026-12-02): bit-level edits** — BitwiseSwitch tables (e.g. EGR Enable `0x37C0A` bit 5, which shares its byte with
  "From Input Port" bit 6) and the 228 masked DTC enable/fail-safe pairs (cell 1 at `addr + 1 + skipCells`, i.e. fail-safe bitmap
  `0x632F0` = `0x4CA70` + `0x16880`; layout from upstream defs `swapxy="true"` + RomRaider `Table3D`, asserted for every pair). The
  whitelist is now bit-level. 28/28 tests; all 1,539 map tables pass the scale round-trip. Tier 1/2 edits (EGR Enable included) are
  exercised in memory only; nothing is cleared for flashing.
- **v1.2 (2026-12-02): CVN note, S0 plug-in, guarded axis edits.** (6) **CVN established, STATIC two-tool** (`CVN_NOTE.md`):
  `FUN_00078C0C` (called once via the pointer at `0x1E0920`) computes CVN = rotate-left-and-add over `0x10000`-`0x64F30` and
  `0x64F30`-`0x1FFFE0` (stock `0xAD4918CF`, served by mode 09 InfoType 06 at `0xBDB1C`) and a CRC-16/0x1021 over
  `0x6014`-`0x1FFFF1` minus `0x6080`-`0x60A1` (stock `0x978E`); nothing stored, no compare found, so the pipeline only reports
  them. Ghidra/Capstone cross-decode 219 instructions, 0 mismatches; 6 `verify_findings.py` assertions. The §1 pointer
  "`FUN_00078C04` ... seed `0xE6F8456C`" does not match this reading (`0x78C04` is pool data; no seed) - for the harness thread
  to reconcile. Live check (L0): stock mode 09 CVN should read `AD4918CF`. The WS2 verdicts (`data/s0_verdicts.csv`, s0-m4) are
  the CLI default resolver; `--policy require-verified` gates edits to VERIFIED tables. Axis edits: raw only, S0 VERIFIED parent,
  S0-typed axis (all 1,462 axes of VERIFIED tables), strictly monotonic like stock, shared-axis users reported. 34/34 tests.
- **v1.3 (2026-12-02): S0 gate on by default.** WS2 M5 (s0-m5: 1,201 VERIFIED, 0 MISMATCH, 338 UNRESOLVED) uses WS1's
  `S0CsvResolver` as the interface (WS2 test T12). CLI default policy is now `require-verified`; new `require-verified-ghidra`
  also needs `ghidra` in the S0 decoders column (WS2's advice for Tier 1/2 tables); `warn` stays for inspection only. Library
  default (`pipeline.run`) unchanged, so the harness proof generator is unaffected (spec regenerates identically). 35/35 tests;
  WS2 tests 0 failures. The cluster-CONFIRMED rule of `FLASH_DANGER_RANKING.md` §5 still applies on top.
- **v1.4 (2026-12-02): Tier 1/2 tables get the Ghidra policy automatically.** `data/danger_tiers.csv` (256 tables: 8 Tier 1,
  248 Tier 2 incl. all 228 DTC switch tables and the §2.1 protected cells) is derived from `FLASH_DANGER_RANKING.md` by
  `tools/write_pipeline/danger_tiers.py`; the ranking doc stays the source of truth and a test fails when the CSV drifts. The CLI
  applies `require-verified-ghidra` to those tables under any `--policy`; 255 of them are S0 VERIFIED with Ghidra, 1 UNRESOLVED
  (`0x62BB8`). The §5 cluster-CONFIRMED rule stays separate; `pipeline.run` default unchanged. 39/39 tests.
- **v1.5 (2026-12-02): keep-stock cells refused by default.** `data/keep_stock_cells.csv` (31 bit-level spans, derived from
  `FLASH_DANGER_RANKING.md` §2.1 + `data/failsafe_protected_cells.csv`, drift-tested) - the CLI refuses any edit that changes one
  of those bits under every policy. Override only per byte: `--allow-keep-stock 0xADDR` (repeatable; ranges/wildcards refused;
  unused overrides abort), the table must pass `require-verified-ghidra`, and every override is recorded in the report. So EGR
  Enable `0x37C0A` bit 5 and the P0400/P0403 cells need explicit overrides. Open: `0x37C0B` bit 6 has no table and stays
  unaddressable. 42/42 tests.
- **v1.6 (2026-12-02): emulator-only evidence noted.** A VERIFIED table without `ghidra` in its S0 decoders (e.g. emulator-only,
  57 rows in s0 round 3) passes `require-verified` with an `evidence_note` in the report and is refused by
  `require-verified-ghidra`. UNRESOLVED-path tests now use a forced-UNRESOLVED copy of the S0 outputs under `build/`, so they
  keep working as WS2 approaches 0 UNRESOLVED. 43/43 tests.
- **v1.7 (2026-12-02): WS2 evidence column honored; S0 freshness stage.** With s0-m8 (`2d1b693`: 1532 `static+ghidra`, 5
  `emulator-only`), only `evidence = static+ghidra` satisfies `require-verified-ghidra`; emulator-only rows pass
  `require-verified` with a report note. `run_tests.sh` now runs WS2's `s0_ci.sh` (fast mode, ~5 min) and fails if
  `s0_verdicts.csv` or `s0_descriptors.csv` is stale (skips with a message outside devbox or with `WP_SKIP_S0_CI=1`); current
  as of this commit. Code-only keep-stock items (`FFF8ABFD` key-auth cut) are documented, not enforced. 44/44 tests.
- **v1.8 (2026-12-02): shared axis copies.** Axis edits are refused for tables with the S0 note `ALSO_READ_WITH_AXIS`
  (today Accelerator Pedal Scaling `0x62AA6`, second copy `0x62AE6`): the second copy would not change. Data edits of
  those tables proceed with a report note. Integrated on s0-m10 (all 1,539 VERIFIED; S0 freshness PASS). 45/45 tests.
- **v1.9 (2026-12-02): undocumented calibration.** Edits overlapping an entry of the harness's
  `data/undocumented_calibration.csv` (12 entries) are refused with no override; the message names the entry and its
  evidence. When an edited table's reader function also reads an undocumented entry, the report notes it (12 defined
  tables today, transient-film family and Injector Scaling). 48/48 tests.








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

### 7.2 Workstreams and branches (2026-12-02)

Work is split into four parallel workstreams. Each has its own branch off `ecu-findings-lf79103p` and merges back by
fast-forward/rebase only (no force-push). All of them inherit the hard rules: stock ROM read-only (hash-checked), no flashing,
FOSS tools only, no upstream PRs, no personal or machine-specific identifiers in committed files.

| Workstream | Branch | Owns |
|---|---|---|
| Harness + decompiler-blocked writers | `ecu-findings-lf79103p` | Requested eight-cluster slice and four-writer follow-through completed at the recorded proof boundaries (§4.1). CAM/EGR request writers and both task-gate writers are identified and tested. `FFF99846` bit1 stays live-only/parked; no key-auth forcing or renewed static hunt. Other S1/S2 items and cut-latch internals are outside this completed slice. |
| WS1 write pipeline | `ws/write-pipeline` | Edit a table in a **copy** of the stock image, recompute the FA20Sum16 correction word, validate, emit an output image and diff report. Never flashes; tests prove the stock image round-trips. **Status: v1.9 (48/48 + S0 freshness via WS2 `s0_ci.sh`; undocumented calibration refused; shared-axis tables refuse axis edits): §2.1 keep-stock cells refused unless overridden per byte; S0 gate on by default (`require-verified`; `require-verified-ghidra` applied automatically to the Tier 1/2 tables in `data/danger_tiers.csv`), bit switches, DTC pairs, guarded axis edits, CVN reported; firmware sum checks proven in emulation by the harness (`b0b0699`)** |
| WS2 descriptor resolver (S0) | `ws/descriptor-resolver` | §7.1 WS2; design, milestones and status in `S0_DESCRIPTOR_RESOLVER.md`. **Round 5 done** (on the fixed `functions.csv`): all 1,539 tables VERIFIED, 0 MISMATCH (`data/s0_verdicts.csv`, resolver `s0-m10`); `evidence`: 1,533 `static+ghidra`, 6 `emulator-only` (Vehicle Speed Limit array members, runtime-indexed); `0x45E6A` resolved statically; Accelerator Pedal Scaling `0x62AA6` is also read through a second axis copy `0x62AE6` (note `ALSO_READ_WITH_AXIS`); 191 remaining false `functions.csv` entries in `data/s0_false_entries.csv`. WS1 consumes the verdicts via `S0CsvResolver`. Regression runner: `devbox run -- Findings/LF79103P/tools/s0_ci.sh [--ghidra]` |
| WS3 failsafe state machine docs | `ws/failsafe-docs` | §7.1 WS3; state machine with addresses, conditions, DTC links and a diagram; dependencies on the harness: `FFF893A0` bit0 consumers (both bits' producer is the evaluator, `can_diag.md` §3), plausibility and EGR-enable machines, second fault-latched cut source. **Skeleton landed 2026-12-02** (`FAILSAFE_STATE_MACHINE.md`); scope reduced to protection documentation, no new decoding of cut/limiter internals. Updated with the harness results of `2b502d9` (`0x37C0B` bit6 correction, bit0 cam-flag path, EGR permit inhibits); protection cells mapped into `FLASH_DANGER_RANKING.md` §2.1 |

A parked earlier draft of a pyghidra-based harness is on branch `harness/d0-pyghidra-wip` (superseded by `emu/`; not to be
merged without the owner's decision).

### 7.3 Bounded-round closeout and remaining evidence gates - 2026-12-03

The queued calibration STATIC clusters in §4 now have bounded verdicts;
none remains NOT STARTED. The caller pass resolves the factory mailbox
choice, but actual activation bottoms out at runtime state. S0 covers all
1,539 tables in the current function inventory; the offline pipeline passes
48/48 tests. This is **not** exhaustive firmware/peripheral coverage or
clearance to edit/flash. Existing ISR, register and metadata gaps remain
listed in §7 / `rcan_registers.md` §6, not relabelled as car-only questions.

The following are the remaining car/physical or UNDECIDABLE-STATIC gates,
not a new work queue or permission to collect data. Use existing recordings
or a separately authorized read-only plan, verified logger mappings and a
common timestamp. No induced knock, fault, limiter bounce, stall, traction
event, diagnostic clear, key/auth manipulation, calibration edit or flash
is authorized. Register-read side effects need review. Unknown logger
addresses or insufficient timing resolution are blockers, not assumptions.

| Item still bounded or blocked | Exact additional evidence needed |
|---|---|
| <a id="gate-basetiming-cam"></a>Parked `FFF99846.1`; BASETIMING / CAM physical regime | Read-only, time-aligned status bit, `FFF8938A.7` / `FFF892DB.6` task gates, EGR permit / `FFF8ADD1.7` active flag, `FFF8AE6E.7` cam latch, and independently identified target/actual cam angles. This can establish current regime, not identify an unknown writer from absence. No forcing bit1 or key state. |
| <a id="gate-start"></a>START D-21/D-22/D-25-D-33/D-55 | Existing or separately approved normal-start records of `FFF8AC9A` and separate `FFF8AC9B`, source flags `FFF893E3.4/.3`, `FFF88DB7.0`, `FFF81227.3/.2`, saved selectors `FFF845F0/ED`, RPM and temperatures, with independently known key/starter/engine-event times. Incidental-stall history only, never a provoked stall. |
| <a id="gate-scale255"></a>SCALE255 D-23/D-24, per-table /255-vs-/256 allocation | **No aggregate car measurement uniquely settles this.** Require an independent unity/absolute-scale anchor for one factor, or an independently interpretable per-stage signal. Logging the same composite conversion cannot separate commuting gain labels; existing arithmetic/blend proof stands. |
| <a id="gate-gkwh"></a>GKWH D-66 absolute x/32 = g/kWh | Pair raw C mirrors `FFF85828/30/32` and power channel `FFF85846` with independently calibrated fuel-mass rate and delivered power at matched operating points. ECU-model torque or injector pulse width alone is not an independent mass/energy anchor; authoritative matching metadata is an alternative. |
| <a id="gate-vdc-rcan"></a>VDC D-65 / RCAN runtime configuration | Read `FFF82009`, `FFF9BFD4` and active mailbox configuration without changing them; synchronize passive full CAN frames with `FFF8917D`, `FFF89186` and raw request/estimate. Establish actual frame/buffer identity, not merely candidate IDs present in profiles1/3. Bus wiring/bit rate need independently verified bus/register evidence. |
| <a id="gate-failsafe"></a>FAILSAFE U-06, P0088 and protection physical response | Existing naturally occurring or approved bench records must align DTC/current status, `FFF893A0`, `FFF8926A.6/.7`, `FFF892DA.1/.2`, `FFF8919E.0` / `FFF8AE69.3`, numeric limp outputs `FFF8B5CE/C230`, rail target `FFF8C062`, measured rail pressure and cam/engine response. A natural `.2` transition needs source provenance; no transition is not dead-state proof. No fault injection. |
| <a id="gate-egrprotect"></a>EGRPROTECT actual delete-case state | Read actual calibration identity/masks, readiness/current P0400/P0403 status, `FFF81372.4`, `FFF813B8.2`, inhibit `FFF891B8.7` and shared `FFF893A0.0`, with cam target/actual angles. Do not clear codes or provoke monitors; physical EGR absence alone is not firmware-state evidence. |
| <a id="gate-egrreq"></a>EGRREQ U-03 remaining anchors | Use the exact §4.1 input-anchor matrix for pedal-history cadence, IAT conversion, period-derived RPM, positive pressure-like difference, state encodings `FFF8AE59/ABC1`, `FFF8B924` and `FFF8B05E.5/.6` ownership. Each needs its stated independent sensor/switch/CAN reference, not correlation alone. Absolute positive EGR flow needs an intact-EGR reference vehicle or bench, not this deleted system. |
| <a id="gate-pedallim"></a>PEDALLIM U-01, zero `FFF8B5F6/F8` roles and unnamed metadata | **No unique live test is defined by the present names.** First obtain an independent semantic/consumer anchor for each unnamed limit or quantity. Existing request `FFF8ABE1.0`, cap `FFF8B45C` and boost-factor contracts remain proven; observing stock-zero outputs cannot name their unit. Do not toggle bit7 or edit zero tables to manufacture an anchor. Undefined §7 ranges remain keep-stock. |
| <a id="gate-cruise-max"></a>CRUISE_MAX D-67-D-72 post-limit action | Existing controlled-bench evidence must show `FFF8C0B6` versus selected `FFF8C0B2`, controller state and final request before/at the boundary. Do not exceed a speed limit on the road or infer action from the threshold comparison alone. |
| <a id="gate-cruise-sel"></a>CRUISE_SEL D-73-D-78 physical names/percent | Align `FFF8AE8B`, `FFF81274.4`, enable `FFF89259.6`, `FFF8C0A4/D424`, outputs `FFF8C06E/C072/C070`, verified drive-mode/meter hardware identity and an independent pedal/actuator reference. Raw branch identity does not establish Sport/Intelligent labels or percent calibration. |
| <a id="gate-revcut"></a>REVCUT G-01 fuel return / cut duration | Existing sanctioned event traces need `FFF840C5`, numeric `FFF8B492`, raw RPM/MAP and time-resolved per-cylinder injection events. No commanded limiter bounce. Numeric latch release alone cannot prove injector return or seconds. |
| <a id="gate-dfc-ac"></a>DFC_AC G-03-G-14 seconds / A-C / cylinders | Synchronize gear `FFF8935E`, raw selector `FFF8AF75.7`, stage `FFF8ABC5`, counters `FFF8B418/B40E`, captured quartet `FFF8B410/412/414/416`, independent compressor state and per-cylinder injection events. Counter deltas need elapsed-time calibration across reset/hold states; no induced cut is authorized. |
| <a id="gate-atcvt"></a>ATCVT G-19 actual applicability | Observe `FFF8ADA4.4`, its idle/latch inputs, independently known gear/clutch state and selected request in ordinary 6MT operation. A reachable manual-ROM branch does not say how often it executes. |
| <a id="gate-egrvss"></a>EGRVSS D-17 speed mapping | Match the raw speed operand and permit transition documented in §4 EGRVSS to an independent vehicle-speed reference on both sides of its threshold/hysteresis, retaining the existing raw comparison proof. |
| <a id="gate-ocv"></a>OCV D-01-D-08 | Synchronize raw expected/adaptation/integral current quantities, SSM current byte, PWM command and a calibrated actual coil-current measurement for intake/exhaust cams. Use `LIVE_LOGGING_PROTOCOLS.md` §4; do not assume either inferred full-scale formula is already validated. |
| <a id="gate-tgv"></a>TGV D-18/D-19 | Match raw closing/opening duty lookup, position feedback, measured motor drive duty/polarity and independently known valve motion. Only ordinary motion or separately approved bench evidence; use the §3 protocol, not forced stops. |
| <a id="gate-ac"></a>AC D-36-D-51 | Align independently observed compressor/load and neutral states, calibrated speed across the definition's 14 km/h split, selected initial-kick/steady contribution and idle-air request. Both load labels and all eight selector contexts need source-verified observations. |
| <a id="gate-alt"></a>ALT D-52-D-54/D-81 | Pair raw alternator command/lookup and idle-air/low-voltage request with measured control duty, battery voltage/current, target voltage and known electrical loads. Raw value correlation does not establish PWM percent or charging direction. |
| <a id="gate-idlelearn"></a>IDLELEARN D-59 | Pair raw bias and lookup input with independently identified startup/ambient/intake/coolant temperatures and elapsed off-time in existing or separately authorized ordinary cold/warm starts. A heat-soak label needs repeatable separation from other temperature effects. |
| <a id="gate-cruise-tap"></a>CRUISE_TAP D-79/D-80 | Align independently identified raise/coast switch timing with controller states `23` / `B0` hex, target/actual speed, acceleration, speed error and gain output. Short-tap versus held-switch meaning needs observed switch duration, not a state number alone. |
| <a id="gate-vdcflag"></a>VDCFLAG U-02 | First verify a read-only mapping for the undecoded source flag; then align it with independently identified VDC state and the pedal-speed-limit selector. No traction-loss/ABS/VDC provocation is authorized. |
| <a id="gate-can370"></a>CAN370 U-04 | Capture timestamped complete `0x370` payloads, received load value, idle-air contribution and independently measured electrical/accessory load. Do not choose a payload byte or call it electrical load without source mapping. |
| <a id="gate-can280"></a>CAN280 U-05 | Capture timestamped complete `0x280` payloads, received stage, idle-air contribution and independent fan-state/duty feedback. Fan-stage interpretation remains a hypothesis; do not command the fan to force a match. |
| <a id="gate-hw"></a>HW U-07 / L0-L2, exact OBDX Pro qualification | Record exact adapter/firmware/driver/FastECU build, ECU identity/CVN/checksum and two independently completed 2 MiB reads with matching hashes under a separately approved stock-read plan. READ protocol access is not automatically passive. Stock restoration, round-trip write/recovery and any logging patch remain separate owner-authorized gates, not results of this static round. |

These requirements preserve the existing CONFIRMED, REFUTED, PARTIAL and
UNDECIDABLE-STATIC distinctions. A source/scale anchor may replace a live
measurement where stated; absence of such an anchor is not license to
invent a sensor, unit, logger command or actuator experiment. No car work
was performed for this closeout.


## 8. How to read the confidence labels

Confirmed = byte-for-byte reproduced; High/Medium/Low as defined in `FINDINGS.md`; Unknown = not established.
The RCAN pass additionally marks each row *machine-checked* (against the manual) or *hand-verified* (disassembly read).

## 9. How to update this file (rules for whoever appends)

1. After **every** significant static-cluster result: (a) set that cluster's row in §4 (Status + Confidence +
   Evidence/notes), (b) add an entry to §4.1 using the template, (c) add a line to §3, (d) update the header date
   and the "Landed"/"In flight" bullets in §1, (e) commit with a message naming the cluster, e.g.
   `LF79103P: validation - SCALE255 CONFIRMED (High)`.
   Also set the cluster's items in `data/open_questions_status.csv` and run
   `devbox run -- Findings/LF79103P/tools/regen_open_questions.sh`; never edit `OPEN_QUESTIONS_PLAN.md` by hand.
2. Never mark CONFIRMED without the two-disassembler check and a `verify_findings.py` assertion; use
   UNDECIDABLE-STATIC and say exactly what is missing.
3. If a result changes the danger ranking, edit `FLASH_DANGER_RANKING.md` in the same commit.
4. Keep the table of documents (§2) in step with files added to `Findings/LF79103P/`.
5. Any change to `data/functions.csv` hands off to WS2 to regenerate the S0 outputs (say so in the commit message).
   Integration stays red until WS2 has regenerated them from the changed list.
