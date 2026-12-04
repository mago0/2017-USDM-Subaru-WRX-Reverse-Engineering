# LF79103P — flash-danger ranking of the open unknowns

*Written 2026-12-01 from `OPEN_QUESTIONS_PLAN.md` (107 items, generated against `subaru-dit-defs @ 2d82d0f`, plan
commit `b282214`, scope update `44cd7e4`). This is analysis only: nothing here has been flashed, and nothing is a
tuning recommendation. Status values are the plan's as of this writing; the live status of each cluster is tracked
in `CAMPAIGN.md` §4.*

## 0. What "danger" means here

The question ranked: **if Matt flashes a modified ROM to his 2017 WRX right now, which open unknown, if wrong,
could cause engine damage, a stall, runaway boost, a brick, or silently defeat a CEL / limp-mode safety net?**
A wrong assumption only bites if a table in that cluster is *edited* (or an edit elsewhere depends on its
meaning), so every line below is conditional on touching or relying on that item.

Tags: **STATIC** = decidable from the ROM bytes and disassembly alone (plan tiers S1–S3); **DYNAMIC** = needs an
emulator (D1) or read-only on-car logging (D2) — see `LIVE_LOGGING_PROTOCOLS.md`; **LIVE** = needs a flashed
calibration on the running engine. Plan item IDs (`D-nn`, `G-nn`, `U-nn`) refer to
`data/open_questions_items.csv`.

**Scope notes (as asked):**
- **Runaway boost is not on this list.** The boost / wastegate / target-boost tables are *already known* in the
  definitions (they are not among the 107 "inferred" or "unknown" items), so the open unknowns do not put boost
  control in question. Boost danger comes from the *edit itself*, not from an unresolved meaning.
- **Bricking risk is not in the calibration unknowns.** It lives in the LIVE/hardware item **U-07 (`HW`)**:
  checksum validity of the flashed image, the logging-patch integrity, a verified full read before any write,
  and a stock round-trip flash (plan phases L0/L1). No calibration table can brick the ECU by itself; a bad
  checksum or interrupted write can.

Residual physical/unit claims below remain **UNDECIDABLE-STATIC** unless their stated evidence proves that exact claim. §7.3 links identify remaining gates, not new test permissions. Hypothetical risk descriptions and DEFS names are not physical validation; static-only or metadata gaps absent from the 25 named rows remain under the [§7.3 scope limits](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03), not invented car-only gates.

## 1. Tier 1 — could destroy the engine; all STATIC (ROM-solvable)

| # | Cluster (plan items) | If wrong | Type | Plan status |
|---|---|---|---|---|
| 1 | **SCALE255** (D-23, D-24: *Cranking Fuel RPM Multiplier*, TGV Closed / Open, `0x012A52`, `0x012AE2`) | The composite conversion and blend are established, not a unique /255-vs-/256 assignment to each table. An aggregate output measurement cannot assign commuting gain labels without an independent unity anchor. Do not extrapolate a common convention to other tables or change the unit metadata. | STATIC + EMULATOR (`CAMPAIGN.md` §4.1 final SCALE255; 54 stock-only assertions) | **REFUTED** (three independent /255 stages) / **UNDECIDABLE-STATIC** (per-table allocation); Tier 1 retained [§7.3 scale255](CAMPAIGN.md#gate-scale255) |
| 2 | **BASETIMING** (D-60: the four *Base Timing* maps, EGR Active/Off × TGV Open/Closed, `0x01000C`–`0x01042C`) | **CONFIRMED, conditional:** enable clear makes permit and the updated EGR-active flag zero when `FFF99846` bit1 is clear and the producer task runs. The normal selector branch then uses EGR-off maps; the separate pedal-released branch still applies. Bypass or stale state can select a different regime. Incorrect advance remains a knock / pre-ignition risk; physical EGR absence does not establish firmware flag state. See `egr_timing_path.md` and CAMPAIGN §4.1. | STATIC (S2) + EMULATOR; LIVE state confirmation not performed | **CONFIRMED** (conditional code path: two-tool 4,363 instructions, 0 mismatches; `basetiming_d60.spec` 34 assertions). Risk rank retained; no edit or flash authorization. [§7.3 basetiming-cam](CAMPAIGN.md#gate-basetiming-cam) |
| 3 | **FUEL_ROLE** (D-34: *Warm-Up Enrichment (TGV Open)*, `0x0131A2`) | Role/axis is inferred (coolant axis, fuel-factor "largest of five enrichment sources"). If the table is actually on another axis or feeds a different term, edits move fuel in the wrong regime. The plan item resolves the *warm-up-enrichment* role specifically; the broader question "which table is commanded fuel vs a trim" is the same S1 descriptor-to-fuel-factor trace applied to every fuel table Matt wants to edit. | STATIC (S1) | Path **CONFIRMED** (additive term into the injector pulse); axes identified: X coolant `FFF88DD4`, Y engine load `FFF8ABB6` (Base Timing load `FFF8B3E6` >> 8, %; `CAMPAIGN.md` §4.1) |
| 4 | **DAM** (D-61: *DAM Step Gain (FLKC Cell)*, `0x022B36`) | Cell-indexed signed state-8 gain confirmed: raw * 90 / 16777216 DAM per step count, increasing DAM for positive steps and decreasing it for negative steps; other update states bypass this gain. Editing it (or timing that assumes a DAM floor) can still weaken knock protection; Tier 1 risk retained. | STATIC (S3), emulator confirmation (D1); **never provoke knock on the car** | **CONFIRMED** (`CAMPAIGN.md` §4.1 DAM; two-tool + 160 emulator assertions) |

## 2. Tier 2 — defeats a safety net or limp mode; all STATIC

| # | Cluster (plan items) | If wrong | Type | Plan status |
|---|---|---|---|---|
| 5 | **FAILSAFE** (U-06: *DTC [Fail-Safe] switches (all codes)*; shared flag `0xFFF893A0` in `can_diag.md` §3; mechanism in `FAILSAFE_STATE_MACHINE.md`) | The fail-safe rev-limit branches (`0x107D0` / `0x107D2`, 6100 rpm) are selected by `FFF8926A` bit7 / `FFF892DA` bit1, not by `0xFFF893A0`. P0088 is not an unconditional rev-limit selector: matched stock-enabled chains in §5.3 prove absolute-high -> `FFF8926A` bit6 versus deviation-high -> bit7; units, cadence and physical response remain unproven. `0xFFF893A0` bit0 (any current DTC with its Fail-Safe cell set) leads to cam flags (`FFF8919E` bit0 → `FFF8AE69` bit3); its physical meaning (likely a cam fault mode) is *inferred*. Bit1 consumers have no stock effect. Clearing a Fail-Safe or Enabled switch of a fuel-system DTC, or editing a fail-safe limit table, can silently remove a protection, not just a CEL. | STATIC (S3) + emulator; **no LIVE fault injection** | **PARTIAL**: rev-limit inputs, the stock main/model limp-cap components (`0x1078C` / `0x107AC`), the raw rail-target selector (`0x49DB4` / `0x49DB2`), and the `0xFFF893A0` bit0/bit1 paths meet the evidence standard (`CAMPAIGN.md` §4 FAILSAFE, §4.1 WS3 dependencies); physical meaning of the bit0 cam-flag path open [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| 6 | **MONITOR** (D-63, D-64, G-15, G-16, G-17, G-18: throttle/torque *monitor copies*) | The stock copies match their main tables. Independent main/model comparisons with raw-count tolerances and persistence can set P0606 and the shared fail-safe request; arming/readiness gates apply. Editing only one path can cause a model disagreement, while matching both paths does not prove an arbitrary edit safe. Monitor thresholds remain keep-stock; Tier 2 risk retained. | STATIC (S3), emulator (D1); **LIVE not allowed** (safety function) | **CONFIRMED** (`CAMPAIGN.md` §4.1 MONITOR; P0606/current fault and fail-safe request reproduced) |
| 7 | **PEDALLIM** (U-01: *Pedal Limits Disable*, `0x0625C3`) | Bit 7 inhibits a timer/request path into a numeric cap and selects a neutral auxiliary boost factor (already neutral after its factory producer). The full three-limit/fallback wording is underidentified; other limits and final overrides are not removed by this proof. Keep the switch stock. | STATIC + EMULATOR (`CAMPAIGN.md` §4.1 PEDALLIM; 1,887 assertions) | **UNDECIDABLE-STATIC** (full wording); component contracts proven [§7.3 pedallim](CAMPAIGN.md#gate-pedallim) |

### 2.1 Protection-carrying cells: keep stock

From `FAILSAFE_STATE_MACHINE.md` §7 (full list with storage, scaling and evidence: `data/failsafe_protected_cells.csv`).
These cells carry or feed a fault protection or an emissions control. A tune from this project leaves them at stock; any
change needs its own CONFIRMED cluster and an owner decision first.

| Cells | Stock | Protection | Evidence |
|---|---|---|---|
| `0x107D0`, `0x107D2` (fail-safe rev limits), `0x107CC` (hysteresis), `0x107CE` (floor above idle) | 6100 / 6100 / 100 / 200 rpm | Rev limit for flag-selected rail/injector branches; tested P0088 deviation-high supplies bit7, absolute-high supplies bit6 separately (§5.3) | STATIC + EMULATOR (values; meaning of `0x107CC` / `0x107CE` from defs) [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| `0x1078C`, `0x107AC` | Nominal 95.3 % at the low end and 6.0 % at the high end | Main/model limp-cap selectors and raw numeric ceilings; pressure/injector status groups | STATIC + EMULATOR (188 cases / 526 assertions, 4,462 two-tool records, 8 byte checks; CAMPAIGN §4.1); keep stock, no physical actuator guarantee [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| `0x49DB4`, `0x49DB2` | 574 raw; nominal 50.8 psi from defs | A/B predicates and raw replacement/minimum target at `FFF8C062` | STATIC + EMULATOR (70 cases / 152 assertions, 3,007 two-tool records, 6 byte checks; CAMPAIGN §4.1); keep stock, physical pressure response not proven [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| `0x62BB8`, `0x62BCA` | 2175.6 / 870.2 psi (defs nominal) | P0088 detection thresholds | static + emulator: 45 cases / 211 assertions; 3,562 two-tool records; raw hysteresis/counter/mode qualification and named P0088 with distinct absolute/deviation protection flags confirmed (§5.3). Nine byte checks; keep stock. Units, cadence and physical response not proven. [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| Enabled + Fail-Safe cells of P0087, P0088, P062D, P2146, P1261-P1264, P0191-P0193, P1191 (`0x4CAD4`-`0x4CAD6`, `0x63354`-`0x63356`) | all 1 / 1 | Feed the fuel-system fail-safe groups | STATIC (P0087/P0088/P062D/P2146); defs (others) [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| All Fail-Safe cells `0x632F0`-`0x63356` | stock bitmap | Feed `0xFFF893A0` bit0 (cam-flag path) | STATIC + EMULATOR [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| P0400 / P0403 cells (`0x4CA82` / `0x63302` mask `0x10`; `0x4CAC8` / `0x63348` mask `0x04`), EGR Enable `0x37C0A` bit5, gate selector `0x37C0B` bit6 | 1/1, 0/1, 1, 1 | Shared cam-flag membership plus direct P0400 / Enabled-filtered P0403 permit inhibits; EGR Enable and gate selector remain distinct | STATIC + EMULATOR (`egr_delete_protections.spec`; CAMPAIGN §4.1) [§7.3 egrprotect](CAMPAIGN.md#gate-egrprotect) |
| EGR reduction map `0x35156`-`0x35255`, speed minimum/hysteresis `0x35286` / `0x35287`, selected load upper bound/hysteresis `0x3511C` / `0x34930` | reduction 114-255; speed 2 / 1; load 250 / 5 | Request-gated EGR target and permit controls | STATIC + EMULATOR (CAMPAIGN EGRREQ / EGRVSS / EGRGATE) [§7.3 egrreq](CAMPAIGN.md#gate-egrreq) |

Also keep stock, but not a table row (no calibration cell identified, so `write_pipeline` cannot select it): the
immobilizer-like key-authentication fuel cut (flag `FFF8ABFD` bit3 in RAM, logic in `FUN_000E4EA8` / `FUN_0009D418`;
`CAMPAIGN.md` §4.1, `71b6285`). It is security logic and is not analysed. Code is never inside an edit whitelist.

## 3. Tier 3 — driveability (stall / hesitation / flare), unlikely to damage the engine on its own

**STATIC (ROM-solvable):**

| Cluster (plan items) | If wrong | Plan status |
|---|---|---|
| **REVCUT** (G-01: *Rev Limit Full Cut Reset RPM*, `0x02431A`) | Raw latch clears below activation only when RPM<=reset and MAP<reset ceiling. With activation fixed, lowering reset cannot make that latch clear earlier on a MAP-compliant falling-RPM trace; raising it cannot lengthen its RPM hold band, and activation priority clips its effect at stock equality. This does not prove injector return or elapsed cut/feel. Keep all paired RPM, speed-mode and MAP controls stock. | **UNDECIDABLE-STATIC** (full fuel-return/cut-per-bounce claim); raw component and band direction proven: 69 cases / 274 assertions, 2,610 two-tool records, eight byte checks; `CAMPAIGN.md` §4.1 REVCUT; [limiter/fail-safe distinction](FAILSAFE_STATE_MACHINE.md#33-revcut-reset-and-fail-safe-boundary) [§7.3 revcut](CAMPAIGN.md#gate-revcut) |
| **DASHPOT** (D-57 / D-58: *Idle Feedback Carry-Over Limit*, `0x02C962` / `0x02C958`) | Bounds on a held prior feedback carry-over (x/255), released by RPM-change tables and added to the air request. Changes alter off-idle air retention/release; not a proven pure-integral term or a continuity guarantee in all modes. | **CONFIRMED** (`CAMPAIGN.md` §4.1 DASHPOT; 104 emulator assertions); Tier 3 idle/driveability risk Bounded static/software result, not a new car-only gate: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| **TIPIN** (D-35: *Tip-In Extra Pulse RPM Multiplier*, `0x03CEB6`) | Latent extra-pulse candidate scales by RPM gain /128 and can be held by event token. The identified stock arm cannot newly set from reset because an additional unsigned context compare is impossible; this is not a guarantee for arbitrary RAM/other calibration changes. Keep the undefined arm thresholds stock. | **CONFIRMED** (`CAMPAIGN.md` §4.1 TIPIN; 897 emulator assertions); Tier 3 latent driveability risk, not an active-stock-pulse claim Bounded static/software result, not a new car-only gate: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| **CAT** (D-20: *Catalyst Heating Readiness Idle Stability Time*, `0x031D1A`) | Controls readiness for mode progression and delayed spark/fuel compensation events; changing it changes startup behavior rather than merely a passive readiness label. Other gates remain active. | **CONFIRMED** (`CAMPAIGN.md` §4.1 CAT; 100 emulator assertions); Tier 3 startup/driveability, no direct physical heat-output claim Bounded static/software result, not a new car-only gate: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| **FILM** (G-02: *Transient Fuel Film Target*, `0x03D0A6`) | Role now confirmed: a rise adds the difference to each cylinder's fuel, kept ×0.985 per injection (decay tables `0x3CFBB`, `0x3D00B`, `0x3CFFB`, undefined in the definitions); a fall never removes fuel in stock (lower limit `0x3D070`). Editing the target changes tip-in fuel size. | **CONFIRMED** (`CAMPAIGN.md` §4.1, STATIC + EMULATOR) Bounded static/software result, not a new car-only gate: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| **PEDAL** (D-62: *Accelerator Pedal Scaling*, `0x062AA6`) | Software role is confirmed by the cited path; physical extrapolation is not established here; editing also changes the second pedal channel → throttle response / pedal plausibility. | **CONFIRMED** (`CAMPAIGN.md` §4.1): shapes both pedal sensors; sensor 1's result is the Requested Torque pedal input; keep axis `0x62AE6` equal to `0x62AC6` Static/metadata limits: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| **EGRREQ** (U-03: *EGR Target Rate Reduction Multiplier*, `0x035156`) | Request setter and caller-mode multiplier path meet the evidence standard. Both `FFF8B05E` bits 5/6 and `FFF8B924` >= 500 gate the table; other states hold/reset it. Stock cells include 12 values below 255; smaller lookup results reduce downstream output subject to slew. Effective /255 normalization is confirmed from the exact shared constant and stock companion 255; float rounding means 255 is not a bit-exact no-op. Unanchored physical input units/state labels remain UNDECIDABLE-STATIC. Keep stock. | CONFIRMED (path: 1,751 two-tool comparisons, 109 consumer/input + 20 setter assertions; CAMPAIGN §4.1) [§7.3 egrreq](CAMPAIGN.md#gate-egrreq) |
| **EGRVSS** (D-17: *EGR Enable Vehicle Speed Minimum*, `0x035286`) | Inclusive minimum 2 km/h, held threshold 1 km/h using hysteresis `0x35287`; comparator state `FFF8522C` in `FUN_0010A02C`. Other permit gates and diagnostic bypass still apply. Keep both bytes stock. | CONFIRMED (two-tool + emulator: six boundary cases / 18 assertions; 5 byte checks; CAMPAIGN §4.1) [§7.3 egrvss](CAMPAIGN.md#gate-egrvss) The km/h label is nominal from definitions; physical speed mapping remains UNDECIDABLE-STATIC. |

**DYNAMIC (needs live logging; read-only SSM is enough — see `LIVE_LOGGING_PROTOCOLS.md`):**

| Cluster (plan items) | If wrong | Plan status |
|---|---|---|
| **START** (12 items: D-21, D-22, D-25–D-33, D-55; start-type fueling and startup selectors) | Hard start, flooding or stall on cold / restart / stall-restart; fuel and split-injection tables keyed to a start type that does not match the scenario. | OPEN / static pre-step **PARTIAL**: primary raw-consumer bindings proven (31 cases / 114 assertions; 1,661 two-tool records). Fuel/initial-idle selector is `FFF8AC9A`; `FFF8AC9B` is a separate delay/auxiliary input. Pointer-relative writers `E20FC` / `E2020` located; creation predicates are static-only (restricted zero-current-input copy/retention: 12 cases / 72 assertions, 403 two-tool records). Input/lifecycle meanings, unforced creation coverage and physical scenario assignment remain unproven; D2 not started. See the [fail-safe/startup boundary](FAILSAFE_STATE_MACHINE.md#81-start-startup-selectors---separate-partial-boundary). [§7.3 start](CAMPAIGN.md#gate-start) |
| **OCV** (D-01–D-08; oil-control-valve current scaling for cam timing) | Wrong current scale ⇒ cam timing error, rough idle, cam target not reached; the plan's hypothesis is `x/26214.4` (2.5 A full scale) for the table values, while the SSM byte is documented ×0.032 A (see `LIVE_LOGGING_PROTOCOLS.md` §4). | OPEN [§7.3 ocv](CAMPAIGN.md#gate-ocv) |
| **TGV** (D-18, D-19; tumble generator valve *Opening/Closing* drive duty) | Wrong-way duty → valve moves against its stop; hesitation, wrong base-timing/fuel regime if TGV state disagrees with the maps. | OPEN [§7.3 tgv](CAMPAIGN.md#gate-tgv) |

## 4. Not ranked here (provisional)

**GKWH / D-66 absolute scale:** the accepted gear-advice/quantity result does not establish x/32 = g/kWh. The bounded
consumer/helper check remains UNDECIDABLE-STATIC; five explicit decoder-mode differences are not raw agreement.
Keep the unit label inferred and unchanged. No unit-metadata edit or car test is authorized by the range/shape argument.

**Remaining evidence (UNDECIDABLE-STATIC):** [GKWH D-66 absolute x/32 = g/kWh](CAMPAIGN.md#gate-gkwh).

The remaining plan clusters were judged lower-danger for a first flash and are left unranked: [CAM](CAMPAIGN.md#gate-basetiming-cam) (8: 1x/2x cam
blends), AXISSRC, [CRUISE_MAX](CAMPAIGN.md#gate-cruise-max), [CRUISE_SEL](CAMPAIGN.md#gate-cruise-sel), [CRUISE_TAP](CAMPAIGN.md#gate-cruise-tap), [DFC_AC](CAMPAIGN.md#gate-dfc-ac), [AC](CAMPAIGN.md#gate-ac), [ALT](CAMPAIGN.md#gate-alt), [VDC / RCAN](CAMPAIGN.md#gate-vdc-rcan), [VDCFLAG](CAMPAIGN.md#gate-vdcflag), [GKWH](CAMPAIGN.md#gate-gkwh), [ATCVT](CAMPAIGN.md#gate-atcvt), [IDLELEARN](CAMPAIGN.md#gate-idlelearn), [CAN370](CAMPAIGN.md#gate-can370), [CAN280](CAMPAIGN.md#gate-can280). CAM and the state-machine item DASHPOT are in the static-cluster
validation set and will be re-ranked in `CAMPAIGN.md` as they resolve.

DFC_AC and CRUISE_SEL now have integrated raw S2 component contracts; see the [limiter/control boundary](FAILSAFE_STATE_MACHINE.md#34-dfc_ac-and-cruise_sel---separate-numeric-boundaries) and [handling matrix](FAILSAFE_STATE_MACHINE.md#62-physically-deleted-egr---protection-handling-analysis). DFC seconds, physical A/C state and cylinder action, and CRUISE physical names/actuator response remain UNDECIDABLE-STATIC. Neither result changes the unranked status here, approves calibration edits or proves combined protection priority.

**Remaining evidence (UNDECIDABLE-STATIC):** [DFC_AC G-03-G-14 seconds / A-C / cylinders](CAMPAIGN.md#gate-dfc-ac); [CRUISE_SEL D-73-D-78 physical names/percent](CAMPAIGN.md#gate-cruise-sel); [CRUISE_MAX D-67-D-72 post-limit action](CAMPAIGN.md#gate-cruise-max); [ATCVT G-19 actual applicability](CAMPAIGN.md#gate-atcvt).

Note (ATCVT / G-19, `CAMPAIGN.md` §4.1): *Idle Speed Target (In Drive, AT/CVT)* `0x2D33B` is **not** coded off on this
manual ROM; a runtime idle gate (enabled by the undefined flag byte `0x2ADE5`) can select it. Do not assume edits to
it are inert on the 6MT car; keep it stock unless idle behaviour is being tuned and logged.

## 5. How to read this against the 99% flash-safety bar

**Cable and write-path gate (owner decision 2026-12-02):** OBDX Pro is the canonical cable for both reads and
writes. Tactrix OpenPort is discontinued and unavailable, not a fallback. A J2534/CAN interface alone does not
prove that a tool can safely write this ECU. The pinned FastECU source implements SH72543R writes, but the
LF79103P + OBDX Pro combination and driver licensing remain unverified; see the
[write-path evidence and blockers](tools/write_pipeline/README.md#obdx-pro-read-and-write-path).
Free/open-source tooling, FA20Sum16 and marker checks, the expected stock SHA-256, the code-region diff,
and the stock round-trip/no-brick gates remain mandatory. No modified write is cleared by this documentation. Remaining exact-adapter/read/write/recovery evidence is in [HW U-07 / L0-L2, exact OBDX Pro qualification](CAMPAIGN.md#gate-hw). Listing these prerequisites does not authorize a stock read, stock round-trip, recovery or modified write; each still requires its separate owner approval.

1. **Do not edit any Tier 1 or Tier 2 table until its cluster is CONFIRMED** (with evidence reproduced in two
   disassemblers and encoded in `tools/verify_findings.py`, per the plan's evidence standard). Edits to a
   UNDECIDABLE-STATIC cluster require the exact linked §7.3 gate. Some require an independent source/scale anchor or a different vehicle/bench; a composite car log is not a universal substitute (notably [SCALE255 D-23/D-24, per-table /255-vs-/256 allocation](CAMPAIGN.md#gate-scale255) and [PEDALLIM U-01, zero `FFF8B5F6/F8` roles and unnamed metadata](CAMPAIGN.md#gate-pedallim)).
2. **Stock round-trip first (L0/L1):** read, checksum-verify, code-identity diff, flash the *unmodified* image
   and read it back. That is the only mitigation for the brick risk above.
3. **Edit one variable at a time, A/B/A** (plan §1), starting with the tuning-relevant items already best
   understood only after separate owner authorization. This ranking does not approve clearing EGR Enable or editing any keep-stock cell; closing a stock round-trip gate alone is not modified-write authorization.
4. Abort limits for any logging run are fixed in advance in `LIVE_LOGGING_PROTOCOLS.md`.

### FLASH-VALIDATION SEQUENCE (canonical, defined by Matt 2026-12-02)

The mandatory stock round-trip gate before ANY modified flash:
  1. Unmarry the Cobb Accessport (this loads the stock image back into the ECU).
  2. Read the ECU image.
  3. Analyze the read locally and confirm it matches the expected stock image (hash, size, markers, checksum) before anything else.
  4. Only after steps 1-3 pass, perform the write of the modified tune.
Steps 1-3 (the stock round-trip) MUST pass before any tune write; this is the prerequisite gate. It stands alongside the no-brick principle: never brick the ECU, because it is a car Matt drives every few days.

**Step 3 local gate:** use the [strict stock-read verifier](tools/write_pipeline/README.md#strict-stock-read-verification-canonical-step-3)
against the exact dump from step 2. All size, stock SHA-256, ID/marker and FA20Sum16 checks must pass;
any failure stops the sequence. This tool only reads a local file and grants no hardware or flash authorization.
