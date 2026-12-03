# LF79103P function-level emulation harness (Ghidra)

Read-only harness that loads the stock LF79103P image into Ghidra (SuperH:BE:32:SH-2A, base 0) and
steps individual functions with stubbed peripherals. Tooling is pinned in the repository `devbox.json`
(Ghidra 12.1.2, JDK 21, radare2 6.2.0, Python 3.12 + Capstone 5.0.6).

## Safety

- `run_headless.sh` hashes the ROM before and after every run and fails unless it is the stock value
  `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`.
- `LF79Import.java` re-hashes the 2 MiB image after import and aborts on mismatch.
- Ghidra works on its own project copy under `build/ghidra/` (not tracked). Script runs use `-readOnly`.
- Nothing here writes a `.bin`.

## Usage

```sh
devbox run -- Findings/LF79103P/emu/run_headless.sh import
devbox run -- Findings/LF79103P/emu/run_headless.sh script LF79DelaySlots.java \
    "$PWD/Findings/LF79103P/data/delay_slot_screen.txt" "$PWD/Findings/LF79103P/data/delay_slot_resolution.csv"
```

Emulate functions from a spec file (format in the header of `ghidra_scripts/LF79Emu.java`):

```sh
devbox run -- Findings/LF79103P/emu/run_headless.sh script LF79Emu.java \
    "$PWD/Findings/LF79103P/emu/specs/selftest_egr_active.spec" "$PWD/build/report.txt"
```

Self-tests (run both after any change to the harness; the wrapper exits non-zero on a failed `expect`):

| Spec | Checks |
|---|---|
| `specs/selftest_egr_active.spec` | `FUN_0010A4D4` against its static trace: on at rate >= 19, stays on down to 16, permit gates the output only (15 assertions) |
| `specs/selftest_reset.spec` | Reset `0xE8` reaches `main` `0xCA0` with zeroed RAM/IO and no stubs (117,119 instructions) |
| `specs/selftest_boot_full.spec` | Full boot to the OS idle loop `0x1E1950` with a minimal peripheral model (`iostub`, `iocounter`): initialised-data copy done, engine state `FFF893FB` = 1 (537,079 instructions) |
| `specs/selftest_task_loop.spec` | Boot, then 30 passes of `FUN_0008AB2C` and `FUN_00089DB8` (whose tail is `0x8A0F4`) without a stack fault; no ignition input, so the engine state goes to 4 |
| `specs/stimulus_crank.spec` | Engine-state stimulus: ignition (`FFF8A83C` bit0) and a starter pulse (`FFF8A837` bit0) pinned before each task entry drive `FFF893FB` 4 -> 1 -> 2 (crank) through the real state machine |
| `specs/stimulus_run.spec` | Adds an engine-speed byte (`FFF8D432`): the crank counter `FFF8D552` runs up, `FFF8D554` bit7 sets, `FFF893FB` reaches 3 (run). Fuel pulse still 0 (float `C71C` inputs not stimulated); `FFF99846` never written in the run |
| `specs/stimulus_whole_chain.spec` | All 16 OS task bodies after boot with ignition/starter/speed and `C71C`-input stimulus: state 3, per-cylinder fuel `C720` non-zero, split output `C750` follows it; pulse `C770` held at 0 by the immobilizer-like cut `FFF8ABFD` bit3 (out of scope); `FFF99846` not written |
| `specs/cpu_selftest.spec` | CPU self-test `0xB8B94` (every pass, from task `0x1E26E0`): returns cleanly with the `mov.l Rn,@-Rn` fix-up; FPU checks `0x66` and `0x77` pass with the round-to-zero fix-up; it reports `0x88` because FPSCR exception bits / `ftrc` saturation are not modelled |
| `specs/fff99846_isr_search.spec` | Vector table `0x1F0000` parsed: 489 entries (0..488), 44 non-default vectors / 44 handlers, each run once after boot (43 return through rte, 1 runs on inside the OS); no handler writes `FFF99846` |

Evidence specs (each case carries its own assertions):

| Spec | Item | Result |
|---|---|---|
| `specs/basetiming_d60.spec` | BASETIMING / D-60 | 34 assertions pass: cal `0x37C0A` bit5 -> model arg n3 only; n3 = 0 forces permit 0 when every other gate passes; `FFF99846` bit1 bypass gives permit 1 with EGR Enable cleared (task and model level); permit -> detector enable r4; `FFF8ADD1` bit7 -> selector r6 and selected set `FFF8428A`/`FFF8428C` |
| `specs/failsafe_rail_targets.spec` | FAILSAFE rail-target scalars | 152 assertions / 70 stock-only cases: A/B flag selection, native read identity and equal-value tie path, real-caller output and evaluator lifetime. No unequal calibration patches, non-stock post-selector modes or physical pressure claim. |
| `specs/failsafe_p0088.spec` | P0088 detector / named diagnostic routes | 211 assertions / 45 stock-only cases: high hysteresis, deviation mode, qualification, counter edges/saturation/recovery and matched named P0088 chains. Absolute-high and deviation-high set different protection flags; no units/cadence/physical-response guarantee. |
| `specs/revcut_reset.spec` | REVCUT raw reset latch / numeric slot | 274 assertions / 69 stock-only cases: activation/reset/MAP priority, equal-word read identity, numeric replacement/min controls and native caller falling-RPM sequences. Two intentional read STOPAT cases; no edited calibration, fuel-return, cadence or physical-duration claim. |
| `specs/start_type_consumers.spec` | START static prerequisite, primary consumers only | 114 assertions / 31 cases: cranking descriptor selection/defaults, captured ASE selectors and retention, separate initial-idle versus delay inputs. Two intentional argument snapshots; no lifecycle-producer, key-state or physical scenario claim. |
| `specs/start_type_producer_static.spec` | START restricted writer evidence; still PARTIAL | 72 assertions / 12 cases: all current inputs zero, saved selector copy/retention only. Native creation predicates and history bindings static-only; no nonzero opaque-input, key-state or lifecycle execution. |
| `specs/dfc_ac_s2.spec` | DFC_AC raw selector, cached staging thresholds and counters | 3,338 assertions / 220 cases: all 72 gear/band/selector nodes; native descriptor identity, bin/clamp edges, hold/recapture, threshold/tie/reset/saturation and actual isolated invocation sequences. No physical A/C, seconds or injector-count claim. |
| `specs/cruise_sel_s2.spec` | CRUISE_SEL raw mode/option selection and rolling ceiling | 1,180 assertions / 152 cases: six maps and companion identities, literal-mode controls, nodes/clamps, disabled no-lookup paths, cap step/saturation and native cap histories. Physical cruise/HMI/pedal/unit meaning remains unproven. |
| `specs/rcan_mailbox_profiles.spec` | Pure RCAN pointer writer/thunk plus read-only factory-predicate snapshot | 813 assertions / 271 cases: original 270 pure cases plus five-instruction STOPAT before all initialization writes. No initializer/self-test/MMIO, opaque global or key/auth forcing; alternative ROM-byte predicates static-only. |
| `specs/failsafe_limp_caps.spec` | FAILSAFE protective limp-cap curves | 526 assertions / 188 stock-only cases: both real caller/descriptor paths, all nodes and interpolation, raw ceilings, replacement semantics, evaluator-to-caller links, injector retention/inactive clear and pressure recomputation. No actuator or global key-off lifetime claim. |
| `specs/failsafe_u06.spec` | FAILSAFE / U-06 | 24 assertions pass: `FFF893A0` (bit0, bit1, all) changes no write of the base-timing caller (330 bytes); `FFF8926A` bit7, `FFF892DA` bit1 and bit2 each set the applied limit to 0x7A00; evaluator `FUN_0008E7EA` sets `FFF892DA` bits 0, 1, 3 only, never bit2, with all inputs 0xFF |
| `specs/writer_gate_paths.spec` | Four-writer follow-through (new gate/clear controls) | 72 assertions / 17 stock-only cases: actual 938A helper/store fragment, 92DB local state-machine set/clear/retention, EGR dirty-request clears; with existing CAM/EGR writer specs, 119 assertions. No full scheduler or physical-input meaning claim. |
| `specs/cam_1x2x_flag.spec` | CAM / D-09..D-16 (flag writer) | 27 assertions pass: `FUN_00120034` writes `FFF8AE6E` bit7 at `0x120C46` from latch `FUN_0012A5EC`; set by `FFF8BAA8` >= lookup `0x69BD4` (stock 1 everywhere) or `FFF8AE6F` bit2/bit4; held while `FFF88DEE` >= `0xD999`; cleared after 2 consecutive calls below |
| `specs/pedallim_u01.spec` | PEDALLIM / U-01 component contracts (full wording unresolved) | 1,887 assertions pass: bit-7 request/cap path, thresholds/hysteresis/inhibits, all prior boost-state bytes in both factory branches, selector and neutral boost math; 623 cases, no call stubs, ROM overrides or auth/key memory writes |
| `specs/dashpot_d57_d58.spec` | DASHPOT / D-57,D-58 | 104 assertions pass: falling-edge feedback carry-over, signed /255 held-reference bounds, positive/negative release, absolute limits, source update/freeze and conditional request continuity; 30 cases, no call stubs or ROM overrides |
| `specs/tipin_d35.spec` | TIPIN / D-35 (latent extra pulse) | 897 assertions pass: opening/model-flow changes, sample hold, RPM gain /128, token hold/clearing, actual-reset latch initialization and all 256 context bytes unable to newly arm the identified stock trigger; 288 cases, no call stubs or ROM overrides |
| `specs/cat_d20.spec` | CAT / D-20 (readiness time) | 100 assertions pass: three stock timing-map boundaries, timer reset/increment, final-gate knockouts, mode 4 -> 1 delay, spark/fuel event flags and all three edge-captured delay latches; 30 cases, no stubs |
| `specs/monitor.spec` | MONITOR / D-63, D-64, G-15..G-18 | 103 assertions pass: stock model lookups, four main/model comparisons, persistence, active-low arming/readiness, latch, actual P0606 dispatch argument and mismatch-to-current-fault/fail-safe request (matched control stays clear); 33 cases, no stubs |
| `specs/dam_d61.spec` | DAM / D-61 (FLKC-cell step gain) | 160 assertions pass: cell-indexed signed gain, positive/negative steps, zero gain, both clamps, hold/initialization/startup overrides, other update states and coarse-byte mirror; 40 stock-ROM cases without stubs |
| `specs/fuel_role_d34.spec` | FUEL_ROLE / D-34 | 17 assertions pass: aggregator total `FFF8B5D0` moves by exactly the warm-up delta; `FFF8C770` = clamp(`FFF8C750` - 1, 0x232, 0xFFFF), logger `FFF8C772` is its low half |
| `specs/fuel_role_link.spec` | FUEL_ROLE / D-34 (aggregator link) | 20 assertions pass: `B5D0` -> `B6DE` (`FUN_000E2398`, x float `C71C` / 256 x 1.25) -> `B6E6` (`FUN_000E2408`, x `BA58` >> 8); in the running state (`FFF893FB` = 3, `FFF8AE1B` = 1) `C720` = `B6E6` and the pulse `C772` follows |
| `specs/film_g02.spec` | FILM / G-02 (Transient Fuel Film Target `0x3D0A6`) | 52 assertions pass: a load step adds the target difference once (`FFF8513C` +`0x111`) to every cylinder's film (`FFF85114`..); each injection of a cylinder keeps k = `0xFC40`/65536 of it; a fall subtracts but the applied term is floored at 0 (lower limit `0x3D070`); `C720` = base + 4 x (`FFF8C8A4` - `0x8000`) |
| `specs/pedal_d62.spec` | PEDAL / D-62 (Accelerator Pedal Scaling `0x62AA6`) | 37 assertions pass: both pedal sensors through `0x62AA6` (sensor 2 via the axis copy `0x62AE6`); `FFF88DEE` = min(`FE6` × scaled pedal / 255, `C1CE`) and `FFF89372` likewise; floor 298 → 164; sensor-1 fault → sensor 2, capped at 15 %; `FFF88DEE` reaches the Requested Torque lookup as r6 |
| `specs/axissrc_d56.spec` | AXISSRC / D-56 (Post-Start Idle Air Decay Delay (TGV Closed) `0x2E4C4`) | 14 assertions pass: the coolant latch `FUN_0008C814` (edge, sensor-fault default 70 °C, no edge); D-56 and its sibling `0x2D824` are looked up with the same X (stack arg n4 = `FFF88DD6`) and start type |
| `specs/gkwh_d66.spec` | GKWH / D-66 gear-advice controls (absolute unit unresolved) | 21 assertions pass in 2 unmodified stock cases. Final scale check: no independent absolute anchor; 993 reachable records, 5 explicit KNOWN-SZ mode differences and 0 unclassified mismatches, not raw agreement |
| `specs/cruise_max_d67_d72.spec` | CRUISE_MAX / D-67..D-72 (Cruise Maximum Speed) | 23 assertions pass: selector `FUN_00173170` returns the right cell for all six table choices (units / option / alternate); the cruise task writes `FFF8C0B2` = 114 km/h with flags clear and 90 mph with the units bit set |
| `specs/atcvt_g19.spec` | ATCVT / G-19 (Idle Speed Target (In Drive, AT/CVT) `0x2D33B`) | 18 assertions pass: gate `FUN_001051F4` truth table (bit0 OR (NOT latch AND cal `0x2ADE5` bit1)); reader `FUN_00102430` closed / open; the idle task looks up G-19 when the previous cycle left `FFF8ADA4` bit4 set |
| `specs/vdc_d65.spec` | VDC / D-65 (VDC Torque Request Correction `0x3E58C`) | 12 assertions pass: lookup input = request byte × 16 (or × 20) + 10000 − torque estimate + 10000, floor 8000; the word argument `FFF88C46` is ignored on that path; held lookup on a `p9` edge |
| `specs/fuel_cut_sources.spec` | Fuel-cut sources (WS3 dependency) | 10 assertions pass: `FFF8ABFD` bit3 and `FFF8AC04` bit7 each zero the injector pulse in `FUN_000E3B48`; `FFF8AC04` bit7 passes `FFF893E3` bit1 only when `FFF81276` == 0xA5 |
| `specs/warmup_axes.spec` | FUEL_ROLE warm-up inputs and Y-axis identity | 23 assertions pass: speed-density air `FUN_0012C10C` at 101,325 Pa / 298 K / 2000 rpm = 2,369.45 g/min, chained to `C910` and load 91.625 %; warm-up enrichment `FUN_000DFFB0` gets X = `FFF88DD4`, Y = `FFF8ABB6`, `FFF8D424`, TGV weight `FFF8BA80` from `FUN_000D6778`; `FUN_000C76B8` sets `FFF8ABB6` = engine load `FFF8B3E6` >> 8 (load % from air `FFF8C910` and rpm: 50 % at 2000 rpm, 25 % at 4000 rpm with the same air, 0 at 0 rpm, saturates at `0xFF`) |
| `specs/scale255_split.spec` | SCALE255 final per-table split check | 54 assertions pass: 16 exact stock blend-weight controls plus two cranking-mode controls; saturated w=0 complement; no call stubs or ROM overrides. This does not identify which table owns the aggregate /255. |
| `specs/scale255_d23_d24.spec` | SCALE255 / D-23, D-24 | 14 assertions pass: open/closed RPM-mult blend in `FUN_000D8054` = ((65536 - w) * closed >> 16) + (w * open >> 16), stock cells 255 give 254 at every w; linear with a patched cell (227 at w = 0x8000, 199 at w = 0) |
| `specs/cam_blends_d09_d16.spec` | CAM / D-09..D-16 (blends, flag) | 20 assertions pass: parent `0x16203C` (missing upstream; added to `functions.csv` 2026-12-02); `FFF8AE6E` bit7 switches intake and exhaust outputs; A/B weight linear u16/65535 (endpoints and quarter points exact); TGV weight `FFF8BA80` is the intake `param_9` |
| `specs/egrreq_u03.spec` | EGRREQ / U-03 | 20 assertions pass: `FFF8B05E` bit5 set at `0x146C04` (`FUN_001469C0`) when all six conditions of `FUN_00146F50` hold; each condition knocked out alone clears it |
| `specs/egr_permit.spec` | EGR-enable permit (WS3 dependency) | 48 assertions pass: all gates of `FUN_0010A02C` with their call-site sources; one knockout per gate; `0x37C0B` bit6 only adds `FFF8ABB6` <= 0xFA; the `FFF99846` bit1 bypass overrides every gate |
| `specs/failsafe_bit0_path.spec` | `FFF893A0` bit0 consumer path (WS3 dependency) | 8 assertions pass: bit0 -> `FFF8919E` bit0 (`0x12133A`, needs `FFF88E0E` > 0x6666) -> forces cam flag `FFF8AE69` bit3 to 0 in `FUN_00120034` |
| `specs/s0_requests_plan_items.spec` | S0 requests D-31/D-32/D-33, U-02 | 12 assertions pass: each selector arm at `0xDE54C`/`0xDE55C`/`0xDE56C` calls `0x1AF974` with descriptor `0x669D4`/`0x669E0`/`0x669EC`; `0x72F10` reaches the layout-B lookup `0x7408` at `0xAFF64` |
| `specs/s0_requests_round2.spec` | S0 harness requests, round 2 | 47 assertions pass: 20 cranking-fuel decay arms (`0x1AF974`), `0xDE08E`, `0xEF96C`, the U-02 array (`0x7408`, both paths), Idle Base Air (`0x75CC`, entry `0x100FCC`), MAF scaling (`0x6A74`), injector 2/4 rail offset (`0x684C` via `0x6D12C`), P0088 limit read in a delay slot, the RAM descriptor `FFF85A04` (initialised-data copy) |
| `specs/checksum_proof.spec` (generated by `gen_checksum_proof.py`) | WS1 write pipeline: firmware integrity checks | 38 assertions pass: stock, the pipeline's `no_edit` and `one_cell_test_edit` outputs pass the boot marker check `0xC54` (`FFF99819` bit1 clear), the application background sum `FUN_000A4C0C` (total `0x5AA5`, `FFF99819` bit6 and `FFF8A792` bit0 clear) and the RoutineControl checksum `0x319E` (response `0x71`); the one-cell edit with the stock correction word fails both sums; a broken `0x6000` marker fails all three. Edited images exist only as `mem` lines in emulator memory |

Search tools (results are leads, read the store site before citing it):

| Script | Mode | What it does |
|---|---|---|
| `LF79AddFunctions.java` | `script-rw` | Creates functions at uncatalogued prologues (`movmu.l Rm,@-r15`, `sts.l pr,@-r15`) in the code bands; stock image: 387 added (total 10,847), incl. the CAM parent `0x16203C` |
| `LF79DecompScan.java` | `script` | Decompiles every function and reports C lines that name target addresses (about 4 minutes) |
| `LF79WriteHunt.java` | `script` | Emulates every function in three input variants and reports stores that set target bits (about 90 s) |
| `LF79LookupObserver.java` | `script` | Emulates every function (RAM 0 and 0xFF) and logs each call into a lookup routine: call site, r4 descriptor, routine, data pointers; output `data/harness_lookup_observations.csv`, feeding `data/indirect_descriptor_refs.csv` (S0 contract, `S0_DESCRIPTOR_RESOLVER.md` section 7) |
| `LF79ReadHunt.java` | `script` | Emulates every function in three input variants and reports every load from target ROM ranges (pc, return address); answers "which code reads this data" |
| `LF79SiteObserver.java` | `script` | Emulates every function (RAM 0 and 0xFF) and records, at listed sites, the next PC (call target) and r4-r7 after stepping the site; output `data/harness_site_observations.csv` (S0 TARGET_UNKNOWN / ARRAY_MEMBER sites) |
| `LF79Flow.java` + `tools/find_missing_functions.py` | `script` / Python | Per-seed recursive-descent body on SLEIGH and on Capstone (same rules); finds missing function starts (call / thunk targets, prologues after padding; `pointed` mode for named starts referenced from pointer tables or, with kind `task_table`, from the OS task table) and accepts only those whose bodies agree in both decoders (`data/functions_added.csv`) |
| `LF79Reach.java` + `tools/flow_reach.py` | `script` / Python | Recursive-descent reachability from a containing function on SLEIGH and on Capstone (same rules): confirms that a catalogued entry is a code label inside another function |
| `LF79FalseEntries.java` | `script` | Lists `functions.csv` entries that a flow-decoded PC-relative load reads as a literal (pool words mistaken for function starts); used for the 2026-12-02 clean-up |
| `LF79Decompile.java`, `LF79FuncBounds.java` | `script` | Decompiled C / Ghidra body bounds for given addresses |

Emulation fidelity notes (Ghidra SuperH spec):
- Branch-delay-slot PC-relative loads are gated (none exist in this ROM).
- `mov.{b,w,l} Rn,@-Rn` stores the pre-decrement value on hardware but the decremented value in SLEIGH;
  `LF79Emu.java` corrects it after each such instruction.
- FPU rounding: the ECU runs with FPSCR = `0x00040001` (round to zero, denormals flushed). SLEIGH float p-code rounds
  to nearest; `LF79Emu.java` recomputes `fadd`/`fsub`/`fmul`/`fdiv` and `float FPUL,FRn` (single precision) exactly
  with round-to-zero / DN and the SH quiet NaN `0x7FBFFFFF`.
- Known limitation: FPSCR exception flag / cause bits, `ftrc` saturation on NaN / infinity / overflow, `fsqrt`,
  `fmac` and double precision are as SLEIGH models them. The CPU self-test's check `0x88` therefore fails in
  emulation (`cpu_selftest.spec`).

Two-disassembler check: export Ghidra's SLEIGH decode of byte ranges and compare it with Capstone
(boundaries, mnemonics, registers, PC-relative literal addresses):

```sh
devbox run -- Findings/LF79103P/emu/run_headless.sh script LF79Listing.java "$PWD/build/ghidra.tsv" 10a02c-10a52a
devbox run -- python3 Findings/LF79103P/tools/cross_decode.py build/ghidra.tsv 10a02c-10a52a
```

| Ranges | Covers | Instructions | Mismatches |
|---|---|---|---|
| `108b98-109adc`, `10a02c-10a52a`, `d1924-d2c40` | EGR task, EGR model and detector, base-timing selector and caller (first part) | 4,363 | 0 |
| `8e7ea-8fafc`, `d09bc-d0d68`, `d2c40-d3678` | DTC/fail-safe evaluator, rev-limit selector, base-timing caller (rest) | 3,668 | 0 |
| `120034-120e44`, `12a564-12a674`, `1af974-1af9e0`, `d40b4-d43bc`, `d63a4-d6b24`, `e24fc-e2738`, `e2dec-e3008`, `e3b48-e3c70` | CAM flag writer and latch, fuel aggregator and final hop | 3,437 | 0 (9 KNOWN-SZ) |
| `d7abc-d8040`, `d8054-d8590` | SCALE255 cranking fuel, logical extents (functions.csv splits `D8054` at `0xD828C`) | 1,151 | 0 |
| `161fc8-163378`, `164518-164dec`, `168370-1688ac` | CAM parent (real start `0x16203C`), intake and exhaust blends | 3,623 | 0 (20 KNOWN-SZ) |
| `1469c0-146c58`, `146f50-147240`, `146880-1468b2`, `1e2564-1e265e`, `8b9c4-8bb84` | EGRREQ setter, condition function and clear; `FFF8938A` / `FFF892DB` gate writers | 970 | 0 |
| `c54-c8a`, `319e-321a`, `3582-3590`, `884-892`, `a4c0c-a4cc2` | Boot marker check, RoutineControl checksum, word-sum loops, background sum | 172 | 0 |
| `120e44-1221fa`, `128de4-128eda`, `1285ec-128700`, `129ae0-129af0`, `12a4d4-12a4f6`, `12cac0-12cad4` | `FFF893A0` bit0 consumer path | 2,290 | 0 |
| `7408-745e`, `75cc-7644`, `1af974-1af9de`, `de52c-de744`, `afd5e-affd8`, `fcabc-fcce4` | Lookup routines and call sites for the S0 plan-item requests | 894 | 0 |
| `e2398-e23e0`, `e2408-e2422`, `d6f6c-d797e` | FUEL_ROLE aggregator link and per-cylinder stage | 1,162 | 0 |
| `e4a68-e4a8e`, `e4ea8-e4f1e`, `774ae-775e8`, `9051e-9056c`, `79b3e-79cba` | Fuel-cut flags, engine-state machine, counter copy | 397 | 0 |
| `dffb0-e016c`, `d6778-d6b12`, `9d418-9da88`, `e245c-e24ea`, `118b2c-118c7e` | Warm-up enrichment and caller, attempt-counter machine, `C71C` and `BA58` writers | 1,580 | 0 |

Ghidra's `fmov.s` is treated as Capstone's `fmov` (same encodings when FPSCR.SZ = 0). KNOWN-SZ: the
32-bit `FMOV @(disp12,Rn)` forms are `fmov.s` (disp x4) when FPSCR.SZ = 0 and `fmov.d` (disp x8) when
SZ = 1; Capstone always decodes `fmov.d`. `main` clears SZ and PR (mask `0xFFE7FFFF` at `0xCFC`, applied at
`0xCA8`-`0xCB0`; emulated from SZ = PR = 1 at reset: FPSCR `0x00240001` at `0xCB2`), so Ghidra's reading is
the one the firmware executes.

`import` creates the project, adds blocks `RAM` (`0xFFF80000`-`0xFFF9FFFF`) and `IO`
(`0xFFFE0000`-`0xFFFFFFFF`, volatile), and disassembles from every start in `data/functions.csv`
(no auto-analysis). Result on the stock image with the 7,774-entry list: every catalogued entry is a Ghidra function
start (checked with `LF79FuncBounds.java`), 606,553 instructions. The import log's `functions=` value counts only the
functions its last loop creates; entries that already have a function (created as a call target of an earlier one)
are not counted, so it is lower than the number of entries. Earlier imports: 7,511 entries, 599,702 instructions;
7,201 entries, 568,637 instructions; 10,528 seeds, 588,434 instructions.

## Second disassembler

radare2 6.2.0 cannot serve as an independent SH-2A decoder for this image: its native `sh` plugin
decodes `mov.l @(disp,PC)` (`0xDnnn`) as `invalid` and lacks SH-2A forms, and its `sh.cs` plugin is
Capstone-backed and ignores `cfg.bigendian`. The independent pair is Ghidra SLEIGH and Capstone.

## Delay-slot gate (OPEN_QUESTIONS_PLAN.md §1.1)

Ghidra's `superh.sinc` computes `mov.w`/`mov.l @(disp,PC)` and `mova` addresses from
`inst_start + 4` in every position, including a branch delay slot. `LF79DelaySlots.java` classifies
every pair flagged by `tools/delay_slot_screen.py` and writes `data/delay_slot_resolution.csv`.

Result on the stock image (re-run 2026-12-02 on `functions.csv` with 7,774 entries; 7,492 and 7,511 gave the same pairs, fresh Ghidra import; the screen sweeps
every byte between catalogued starts linearly, so the 291 added starts re-align two sweeps and the 134 earlier pairs
become 132 in 92 functions; the two that dropped were a POOL and a PTR_TABLE word): none is a
delayed branch in code.

| Verdict | Count | Meaning |
|---|---|---|
| `POOL` | 77 | A PC-relative load elsewhere reads the flagged word as a literal |
| `SH2A_32BIT_TAIL` | 28 | The "branch" is the second word of a 32-bit SH-2A instruction; all 28 follow a `0x3nm9` bit-manipulation word (`bld.b`/`bset.b`/... `#imm3,@(disp12,Rn)`), which `delay_slot_screen.py` does not skip |
| `PTR_TABLE` | 26 | The "branch" is half of an entry in a run of 3 or more ROM/RAM/IO pointers |
| `MANUAL` | 1 | `0x006278` (in `FUN_00004098`): reviewed by hand, data. The words `0x01000000 0x000B9958 0x00204060 0x80A0C0E0` are a constant table, not code |

(Earlier runs: 10,528 entries POOL 74 / PTR_TABLE 31; 7,914 and 7,293 entries POOL 88 / PTR_TABLE 17 on the old
project. POOL counts follow how many literal loads Ghidra decodes from the seeds; every pair stays a non-branch.)

Because no real site exists, the two candidate rules (slot-relative and branch-destination-relative)
cannot be told apart from a real delay-slot load in this image. On the flagged pairs, the
slot-relative address gives ROM/RAM pointers and the destination-relative address mostly lands on
instruction words; that is consistent with Ghidra's rule but is not proof, because those pairs are
not code. The harness therefore keeps the gate: emulation stops on any executed delay-slot
PC-relative load instead of choosing a rule.
