# LF79103P - fail-safe (limp-home) behavior

Workstream WS3 (`CAMPAIGN.md` §7.1, §7.2). Branch `ws/failsafe-docs`. Status: **protection documentation + EGR DTC consumer evidence** (2026-12-03).

## 0. Purpose and scope

This document records which faults engage which fail-safe protections in the stock LF79103P calibration, and which
calibration cells carry those protections. Its purpose is to keep an open-source tune from weakening a protection by
accident. It is not a guide to the internals of the fuel-cut or limiter logic, and it does not describe how to avoid a
fault response.

In scope:

1. Parameter-level behavior from the RomRaider defs and guide (Jengacat `subaru-dit-defs`), quoted as their claims.
2. Mechanism-level summary of results that `CAMPAIGN.md` already holds as CONFIRMED or REFUTED, with addresses and
   evidence.
3. A "keep these protections intact" table (§7, data in `data/failsafe_protected_cells.csv`).
4. A DTC-to-limit map, including the EGR-related DTCs (§6).
5. Open dependencies and read-only LIVE logging proposals.

Out of scope: new instruction-level decoding of cut and limiter internals outside the bounded PEDALLIM static/emulator
campaign analysis. That exception does not authorize switch edits, live-state forcing or additional limiter work.
No fault is provoked on a car. Nothing here flashes or talks to an ECU.

## 1. Evidence tags

| Tag | Meaning |
|---|---|
| **STATIC** | Byte-exact chain in Capstone and Ghidra SLEIGH (0 mismatches) plus a `tools/verify_findings.py` assertion. The `CAMPAIGN.md` §4.1 entry is cited. |
| **EMULATOR** | Observed in the Ghidra P-code harness (`emu/`), spec file cited. |
| **DEFS** | Stated by the RomRaider defs or guide. Not independently verified here. |
| **LIVE-needed** | Can only be settled by read-only logging on the car. See §9. |
| *inferred* | Not proven by any of the above. Kept until a STATIC, EMULATOR or LIVE result replaces it. |

ROM: `2017_WRX_FA20DIT_6MTread_image.bin`, SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`.
Stock values in this document are read from that image.

Remaining physical/unit claims retain **UNDECIDABLE-STATIC** scope; **DEFS**, CONFIRMED, REFUTED and PARTIAL tags are not promoted or replaced. Linked §7.3 rows name the exact additional evidence. Unresolved static provenance, readers, registers and metadata are not automatically car-only gates; [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) preserves that distinction.

## 2. Parameter level (what the defs and guide say)

All rows are **DEFS** unless the Evidence column says otherwise.

| Item | Address | Stock | Defs claim |
|---|---|---|---|
| Per-DTC *Enabled* cell | `0x4CA70` + offset, bit mask | per DTC | 1 = the code can set and report. 0 = it never sets (its monitor still runs). |
| Per-DTC *Fail-Safe* cell | `0x632F0` + offset (= Enabled + `0x16880`) | per DTC; 119 of 228 defs-mapped DTC bits set | 1 = a failed test raises the fail-safe request. The defs say what that request limits is "not yet decoded". |
| Fail-Safe Rev Limit (Rail Pressure Fault) | `0x107D0` | 31232 = 6100 rpm | DEFS describes cylinder-wide cut above this limit. Software selection requires `FFF8926A` bit7. The tested P0088 deviation-high term supplies bit7; absolute high supplies bit6 instead (§§3/5.3). |
| Fail-Safe Rev Limit (Injector Driver Fault) | `0x107D2` | 31232 = 6100 rpm | Same, while an injector-driver fault has put the fuel system in its low-pressure fail-safe. |
| Fail-Safe Rev Limit (Unused Fault Flag) | `0x107D4` | 31232 = 6100 rpm | The known evaluator does not set `FFF892DA` bit2, but the selector and rail-target B consumer read it. **STATIC + EMULATOR (§3, §5.2); global stock activation unproven.** |
| Fail-Safe Rev Limit Hysteresis | `0x107CC` | 512 = 100 rpm | How far rpm must fall below an active limit before fuel returns. |
| Fail-Safe Rev Limit Minimum Above Idle Target | `0x107CE` | 1024 = 200 rpm | A fail-safe limit is never set lower than idle target plus this. |
| Throttle Limit (Fuel Pressure Fault) | `0x1078C`, 16 cells by rpm | 95.3 % at 400 rpm, falling to 17.5 % at 4000 rpm, 6.0 % from 4400 rpm up | Limp throttle cap while a fuel-pressure fault (P0087, P0088, P0192/P0193 and related) is pending. |
| Throttle Limit (Injector Circuit Fault) | `0x107AC`, 16 cells by rpm | identical to `0x1078C` | Limp throttle cap while an injector or injector-driver fault (P1261-P1264, P2146, P062D) is set. |
| Rail Pressure Fail-Safe Target A | `0x49DB4` | 574 = 50.8 psi | DEFS labels an injector-driver target. Software selects A by `FFF892DA` bit1; raw output and remaining physical limits are in [§5.2](#52-stock-fail-safe-rail-target-selector). |
| Rail Pressure Fail-Safe Target B | `0x49DB2` | 574 = 50.8 psi | B is selected by `FFF892DA` bit2; both predicates select the unsigned minimum. A global stock activation path is unproven; see [§5.2](#52-stock-fail-safe-rail-target-selector). |
| P0088 Rail Pressure High Limit | `0x62BB8` | 24590 = 2175.6 psi | Raw armed trip >24590+4098, recovery <=24590; absolute-high term sets `FFF8926A` bit6 in the tested chain (§5.3). Nominal pressure/time labels remain DEFS; P0088 does not imply unconditional selection of `0x107D0`. |
| P0088 Rail Pressure Deviation Limit | `0x62BCA` | 9836 = 870.2 psi | Raw measured-target >9836 in mode3 with both healthy comparator bits; the deviation-high term sets `FFF8926A` bit7 (§5.3). Nominal ~10 s and pressure units are not independently proven. |

The throttle-cap axis is `0x2B894` (shared by both tables); read as uint16 × 0.1953125 it gives 400, 800 … 4800, 5600,
6400, 7200, 8000 rpm (*inferred* scaling: the defs give the axis label "Engine Speed" only).

The guide itself calls the DTC-to-limit bit mapping "inferred" and mentions a "second fault-latched cut source"
("probably limp mode, not in the definition") without defining it. §3 replaces the first point with STATIC evidence;
the second stays open (§8).

## 3. The fail-safe rev limit (confirmed)

Source: `CAMPAIGN.md` §4 row FAILSAFE and §4.1 "FAILSAFE / U-06"; cross-decode of `8e7ea-8fafc`, `d09bc-d0d68`,
`d2c40-d3678` (3,668 instructions, 0 mismatches, commit `a280462`); `emu/specs/failsafe_u06.spec` (24 assertions);
6 `verify_findings.py` assertions.

| Claim | Tag |
|---|---|
| The rev-limit selector is `0xD09BC`, called at `0xD322C` from the base-timing caller `0xD29F0`. | STATIC |
| The selector is **not** driven by the shared flag `FFF893A0` (bit0, bit1 or any bit). Setting `FFF893A0` to `0x01`, `0x02` or `0xFF` changes no write of the caller. | STATIC + EMULATOR (`sel_893a0_*`) |
| Input `FFF8926A` bit7 selects limit `0x107D0`. The bit is set by evaluator `FUN_0008E7EA` from the P0087 / P0088 deviation group (`0x4CAD4` bits 0, 1) combined with `FFF8A17E` bits1/0. The absolute-high P0088 term instead sets `FFF8926A` bit6 in the tested chain (§5.3). | STATIC + EMULATOR (`sel_8926a_bit7`) |
| Input `FFF892DA` bit1 selects limit `0x107D2`. The bit is set by the same evaluator from the P062D / P2146 group (`0x4CAD4` bit 2, `0x4CAD6` bit 6) combined with `FFF8A107` / `FFF8A292`. | STATIC + EMULATOR (`sel_892da_bit1`) |
| Input `FFF892DA` bit2 selects limit `0x107D4`. The known evaluator sets bits 0, 1 and 3, not bit2, in the existing controls. This is not a global stock-inactivity proof; bit2 also selects rail target B ([§5.2](#52-stock-fail-safe-rail-target-selector)). | STATIC + EMULATOR (`sel_892da_bit2`, `ev_all_inputs_set`, `ev_bit2_preserved`, `ev_stock_dtc_live`) |
| Applied limit = the minimum of the limits of the active faults, never lower than idle target + `0x107CE`. With no fault active the limit is `0xFFFF` (no limit). | STATIC + EMULATOR (`sel_base`: outputs `FFF8B55E` / `FFF8B560` = `0xFFFF`) |
| Hysteresis value `0x107CC` = 100 rpm. Its use as "fall below limit before fuel returns" is the defs' description. | value STATIC; meaning DEFS |
| The evaluator runs its flag logic only when `FFF99809` bit3 is set or the byte `FFF8B251` = `0xA5`; otherwise it clears its flag bytes. | STATIC (entry gate literal `0x8E914` / `0x8E918`); EMULATOR (spec header) |
| The selector also reads `FFF891BC` bit2 and a local argument; their role is not documented here. | STATIC (input list only) |

**P0088 qualification - raw threshold routes confirmed.** The selector assertion remains bit7 -> `0x107D0`, not P0088 -> `0x107D0`. Section 5.3 proves the stock-enabled absolute-high term `0x62BB8` -> bit6 and deviation-high term `0x62BCA` -> bit7 through matched named-P0088 chains. This is not proof that either branch lacks other later/indirect protections. Keep both thresholds and DTC protection cells stock; units, cadence and physical response remain outside the proof.

**Remaining evidence (UNDECIDABLE-STATIC):** [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe).

### 3.1 State diagram (parameter level)

The diagram shows the behavior the confirmed inputs and constants imply. Transitions on rpm (cut and restore) are the
**DEFS** description, not an emulator observation.

```mermaid
stateDiagram-v2
    [*] --> NoFault
    NoFault: No fail-safe limit\napplied limit = 0xFFFF
    Limited: Fail-safe limit active\nlimit = min(active of 0x107D0, 0x107D2, 0x107D4)\nfloor = idle target + 0x107CE
    Cut: rpm above limit\nfuel cut (DEFS)
    NoFault --> Limited: FFF8926A.7 set (P0087/P0088 deviation group)\nor FFF892DA.1 set (P062D/P2146 group)\n[no known evaluator source for FFF892DA.2]
    Limited --> Cut: rpm > limit (DEFS)
    Cut --> Limited: rpm < limit - 0x107CC (100 rpm) (DEFS)
    Limited --> NoFault: all input flags clear\n(clear path not documented, see §8)
```

The cut/restore arrows above are the **DEFS** description, not measured injector events. The separate REVCUT reset contract in [§3.3](#33-revcut-reset-and-fail-safe-boundary) does not establish actual fuel return or elapsed cut duration; those remain **UNDECIDABLE-STATIC**.

### 3.2 DTC to flag to consumer

```mermaid
flowchart LR
    subgraph ROM_cells[Calibration cells]
        EN[DTC Enabled bitmap 0x4CA70]
        FS[DTC Fail-Safe bitmap 0x632F0]
    end
    ST[DTC status bitmap FFF81360]
    EV[Evaluator FUN_0008E7EA\nentry 0x8E7EA\ngate FFF99809.3 or FFF8B251 = 0xA5]
    EN --> EV
    FS --> EV
    ST --> EV
    L1[live FFF8A17E] --> EV
    L2[live FFF8A107 / FFF8A292] --> EV
    EV -->|stock-enabled deviation terms; see 5.3| F926A7[FFF8926A bit7]
    EV -->|P062D/P2146| F892DA1[FFF892DA bit1]
    EV -->|P1261-P1264| F892DA0[FFF892DA bit0]
    EV --> F892DA3[FFF892DA bit3]
    EV -->|any current DTC with Fail-Safe cell set| F893A00[FFF893A0 bit0]
    EV -->|status byte 97 bits 0-2| F893A01[FFF893A0 bit1]
    F926A7 --> SEL[Rev-limit selector 0xD09BC\ncall 0xD322C]
    F892DA1 --> SEL
    SEL --> OUT[FFF8B55E / FFF8B560\napplied fail-safe limit]
    F893A01 --> C1[0xD45B6 -> FUN_000D8B70 -> FFF8B5F6]
    F893A01 --> C2[0xD8BA0 -> FFF8B5F8]
    F893A01 --> C3[0xD4D76 -> FUN_000DF2EC -> FFF8B67E-FFF8B684]
    F893A00 --> C4[FUN_00120E44 -> FUN_00128DE4 -> FFF8919E bit0\n-> cam flags FFF8AE69 bit3, FFF8AE6C bits 7/6]
    F892DA0 --> Q1[readers not traced]
    F892DA3 --> Q2[main/model injector limp-cap selectors]
```

Edges from the evaluator to `FFF8926A` / `FFF892DA` and from those flags to the selector are STATIC + EMULATOR. The
`FFF893A0` edges are STATIC (`can_diag.md` §3). C1-C3 are STATIC for the read site. C4 is STATIC + EMULATOR
(`emu/specs/failsafe_bit0_path.spec`). The physical role of every consumer is open or *inferred* (§4).

### 3.3 REVCUT reset and fail-safe boundary

The integrated [dfd9fbb](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/dfd9fbb5bd553a2ef83487b2d0bf77953a856045) proof concerns the separate numeric REVCUT component `FUN_000C9EC4`, called by `FUN_000CD818`. It updates local latch `FFF840C5` and output slot `FFF8B492`; it is not the fail-safe selector `FUN_000D09BC` and its `FFF8B55E` / `FFF8B560` outputs in §3.

For the stock full-pair selection, let `r` and `m` be the unsigned raw RPM and MAP inputs. Activation has priority:

```text
if r >= entry:
    latch = 1
elif r <= reset and m < MAP_reset:
    latch = 0
otherwise:
    retain the prior latch
```

Thus reset requires RPM at or below reset **AND** MAP strictly below the reset ceiling, on the non-activation path. Entry word `0x2431C` and reset word `0x2431A` both equal 34304 stock; MAP ceiling `0x243E2` is 39603 raw. At RPM input 34304, activation wins even with low MAP. The effective stock clear edge is RPM <=34303 with MAP <39603. MAP equality holds an existing latch; high MAP alone does not activate an inactive latch. The definitions' nominal RPM labels are not a new physical-unit measurement.

The caller supplies RPM from `FFF8D424` and MAP from `FFF89384`. Clearing this latch does not remove the component's other request (`FFF8ABDB` bit6); the proof establishes conditional numeric output/replacement behavior, not a universal cap or an injector mask. **Actual fuel return and cut duration remain UNDECIDABLE-STATIC** within this boundary. Invocation sequences are not elapsed-time samples; downstream actuation, scheduler cadence and real RPM/MAP trajectories are not established.

**P0088 interaction supported by the evidence.** Section 5.3's matched absolute-high chain sets `FFF8926A` bit6, while deviation high sets bit7; both set current P0088. Bit7 supplies the known `0x107D0` fail-safe selector predicate. A P0088 label alone is therefore not one uniform rev-limit/cut action. The cited proofs do not establish that REVCUT latch clearing releases those fail-safe predicates, that bit6 lacks later/indirect protections, or which mechanism dominates a real combined event. Nominal limit values alone do not prove global ordering, fuel return or cut duration.

Evidence: `emu/specs/revcut_reset.spec`, 69 cases / 274 assertions; `data/revcut_reset_crosscheck.tsv`, `data/revcut_reset_crosscheck_ranges.txt` and `data/revcut_reset_flow_agreement.csv`, two selected graphs / 2,610 compared records / zero disagreements. `CAMPAIGN.md` §4.1 REVCUT records the native-read, caller-slot and hold-band limits. Keep all paired RPM, speed-mode, MAP and other protection controls stock. No calibration edit, physical fault test or flash authorization follows.

**Remaining evidence (UNDECIDABLE-STATIC):** [REVCUT G-01 fuel return / cut duration](CAMPAIGN.md#gate-revcut).

### 3.4 DFC_AC and CRUISE_SEL - separate numeric boundaries

The integrated [DFC_AC / CRUISE_SEL S2 evidence](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/2a2a7a55f657e2ce4bdaf3f9858f7c861474c33d) establishes raw component contracts, not additional DTC-to-actuator protection paths. `CAMPAIGN.md` §4.1 DFC_AC and CRUISE_SEL records the detailed predicates, native caller bindings and permanent two-tool artifacts.

**DFC_AC.** `FUN_000C8948` selects four raw thresholds from gear/band sets using the caller-bound selector `FFF8AF75` bit7. Captured thresholds can persist when selector, gear or band changes; those changes alone are not a recapture guarantee. The active counter can inherit qualification history on its rising edge. Numeric stages check counter >= threshold in priority order 4/3/2/1, else 0; equality matches and tied thresholds can skip stages. The companion boolean is stage !=0, not a proven injector mask or cylinder count.

`FUN_000CD818` supplies both this component and REVCUT (§3.3), but the DFC proof runs only the isolated component, not that whole caller or a combined physical event. **Seconds, physical air-conditioning (A/C) state, cylinder action, fuel return and harshness remain UNDECIDABLE-STATIC** within this boundary. The definitions' x0.01 scale and repeated native invocations are not an independent clock anchor. This result does not identify which protection wins or show that a DFC stage releases another cut request. Keep tables, axes, capture/qualification controls and units metadata stock.

**CRUISE_SEL.** `FUN_0016FF9C` chooses six raw map/companion-curve pairs by exact mode-byte equality to 2 or 3 (otherwise the default family) and option 0/1. Caller `FUN_0016D14C` binds the mode to `FFF8AE8B`, option to `FFF81274` bit4 and enable to `FFF89259` bit6. Enabled final output is the minimum of selected map, companion curve and rolling ceiling; that ceiling is stored separately from the previous map-limited output. The first enabled invocation after the local guard was clear forces ceiling FFFF; subsequent calls use the raw step/fixed-cap control. Disable clears the local guard and returns the documented 0/FFFF/FFFF outputs, not a global fault-clear or key-off guarantee.

Only the isolated component is emulated. **Actual cruise operation, Sport/Intelligent names, meter hardware meaning, pedal equivalence, percent scaling and actuator response remain UNDECIDABLE-STATIC** within this boundary. A raw numeric minimum does not establish physical arbitration with the fail-safe rev limits, limp caps or DFC stages. This is separate from the existing CRUISE_MAX result, which is not reopened. Keep all maps, companion curves, axes, rolling-cap controls and units metadata stock.

Evidence: `emu/specs/dfc_ac_s2.spec` (220 cases / 3,338 assertions; 1,036 compared instruction records) and `emu/specs/cruise_sel_s2.spec` (152 / 1,180; 399 records), with their `data/dfc_ac_s2_*` / `data/cruise_sel_s2_*` crosscheck and flow-agreement artifacts. Both have zero full-instruction mismatches in the selected graphs. The S2 fixtures are component-only; no live cut/A/C stimulus, actuator test, ROM edit or flash authorization follows.

**Remaining evidence (UNDECIDABLE-STATIC):** [DFC_AC G-03-G-14 seconds / A-C / cylinders](CAMPAIGN.md#gate-dfc-ac); [CRUISE_SEL D-73-D-78 physical names/percent](CAMPAIGN.md#gate-cruise-sel).

## 4. The shared fail-safe flag `FFF893A0`

Source: `can_diag.md` §3 (bit layout, setters, readers: Confirmed) and `CAMPAIGN.md` §4.1 FAILSAFE (bit1 consumers).

| Bit | Producer | Condition | Consumers | Stock effect | Tag |
|---|---|---|---|---|---|
| bit0 | Evaluator `FUN_0008E7EA`: `bclr` `0x8F61C`, `bset` `0x8F626` | A DTC is current (status bitmap `FFF81360`) and its Fail-Safe cell (`0x632F0`, offsets 0-102) is set | One reader: `FUN_00120E44` (read at `0x121304`) → `FUN_00128DE4` (arg 3) → `FFF8919E` bit0 (`bst.b` at `0x12133A`). `FFF8919E` bit0 is 1 whenever `FFF893A0` bit0 is set. It forces cam flag `FFF8AE69` bit3 to 0 (`FUN_00129AE0`), feeds `FFF8AE6C` bits 7/6 (`FUN_001285EC`, `FUN_0012A4D4`), sets `FFF8AEF3` (`FUN_0012CAC0`) and `FFF8D36D` bit3 | A cam (AVCS) fault mode: *inferred*, not proven | STATIC + EMULATOR (`failsafe_bit0_path.spec`, 8 assertions; cross-decode 2,290 instructions, 0 mismatches; CAMPAIGN §4.1 "WS3 dependencies", `2b502d9`) |
| bit1 | Evaluator: `bclr` `0x8FA2E`, `bset` `0x8FA38` | Status bitmap byte offset 97, bits 0-2. The evaluator is the only writer found (an earlier "second writer" `FUN_0008FF5C` was literal-pool data, withdrawn in `0438473`) | Readers in `FUN_000D4510` and `FUN_000D49D0`, including `0xD45B6` → `FUN_000D8B70` → `FFF8B5F6`; sibling `0xD8BA0` → `FFF8B5F8`; `0xD4D76` → `FUN_000DF2EC` → `FFF8B67E`-`FFF8B684` | **None in stock**: each consumer only swaps a default constant (`0x1B0E8`, `0x1B0EA`, `0x1B0F4`, `0x1B0F6`, all 0) for a lookup whose table (`0x1E57C`, `0x1E59C`, ...) is also all zero | STATIC |
| whole byte | `0x8E832` (mov.b) on the evaluator's ungated path | Cleared when the entry gate is not met | - | - | STATIC |

So the producers of `FFF893A0` bits 0 and 1 are known (the evaluator), and bit0 has one consumer path, into the cam
flags. What is still open is the physical meaning of that cam-flag path and the role of the outputs `FFF8B5F6` /
`FFF8B5F8`. None of the `FFF893A0` consumers found applies a rev limit.

Note: in the defs-derived DTC map, status offset 97 bits 0-2 are P0072, P0073 and P0071 (ambient air temperature). That
would make bit1 an "ambient temperature sensor fault" flag, and the zero-default swaps above a sensor fallback. This
assumes the status bitmap uses the same layout as the Enabled bitmap: *inferred*, not confirmed.

**Remaining evidence (UNDECIDABLE-STATIC):** [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe); [PEDALLIM U-01, zero `FFF8B5F6/F8` roles and unnamed metadata](CAMPAIGN.md#gate-pedallim).

## 5. Other fail-safe flags from the same evaluator

| Flag | Set at | Condition (CAMPAIGN) | Readers | Tag |
|---|---|---|---|---|
| `FFF892DA` bit0 | `0x8F810` | P1261-P1264 group | not fully traced | STATIC (setter); readers open |
| `FFF892DA` bit3 | `0x8F8FE` | union of the existing injector-group source inputs; retains while evaluator stays active | main/model limp-cap selection in `FUN_000D3920` / `FUN_0018BF70`, through real callers | STATIC + EMULATOR (§5.1); no global lifetime or actuator guarantee |
| `FFF892DA` bit2 | no setter in the known evaluator | global source unproven | rev-limit `0x107D4` and rail-target B selectors ([§5.2](#52-stock-fail-safe-rail-target-selector)) | STATIC + EMULATOR |

The limp throttle caps (`0x1078C`, `0x107AC`) have verified selector/raw-ceiling contracts in
[§5.1](#51-stock-mainmodel-limp-cap-curves). The rail-pressure fail-safe targets (`0x49DB4`, `0x49DB2`) now have
raw selector/output contracts in [§5.2](#52-stock-fail-safe-rail-target-selector). Physical actuator response and
complete upstream DTC/status provenance are not established by these component results.

### 5.1 Stock main/model limp-cap curves

Curves `0x1078C` / `0x107AC` are no longer defs-only. The current software proof is in `CAMPAIGN.md` §4.1
"FAILSAFE protective cells": seven reachable graphs / 4,462 compared records / zero mismatches, eight byte checks,
and `emu/specs/failsafe_limp_caps.spec` with 188 stock-only cases / 526 assertions.

- Main caller `FUN_000D29F0` and model caller `FUN_0018BB80` select the injector curve from `FFF892DA` bit3,
  and the pressure curve from `FFF891BC` bit2 OR bit4. Components `FUN_000D3920` / `FUN_0018BF70` write
  `FFF8B5CE` / `FFF8C230`, the existing third MONITOR comparison pair.
- A selected fault branch produces the smaller of its converted raw baseline and its RPM lookup. It replaces the
  prior selected intermediate, not necessarily the smaller of every prior limiter. Identical stock curves are
  distinguished by logged descriptor calls, never patched cells. Shared main/model calibration does not independently
  validate a change to the protected cells.
- During an active evaluator call, the pressure bits are recomputed from `FFF8B248` bits0/1 and `FFF8B247` bits0..6.
  Injector aggregate bit3 is set from `FFF8A271` bits1..4, `FFF8A292` bits6/7 and `FFF8A107` bits0..3, and retains
  after those inputs clear while the evaluator stays active. Its inactive gate clears it. This is a local evaluator
  contract, not proof that key-off is its only clear path.
- Keep both curves and shared conversion words `0x2B88E..0x2B893` stock. Complete upstream status/DTC provenance,
  physical actuator behavior and timing are not established by these component tests. No live fault injection,
  protection removal or flash authorization follows from this result.

**Remaining evidence (UNDECIDABLE-STATIC):** [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe).

### 5.2 Stock fail-safe rail-target selector

`FUN_0016CD74`, called by `FUN_0016C518`, selects A (`0x49DB4`) from `FFF892DA` bit1 and B (`0x49DB2`)
from bit2, then writes raw target `FFF8C062`. A alone selects A; B alone selects B; both use the unsigned minimum,
with the B final-read path on equality. With neither flag the normal-state target selector runs instead.
Both stock scalars are 574, so distinct native read/branch controls establish identity without changing the ROM.

The post-selector mode byte `0x4A0CE` is zero stock, leaving its conditional override paths inactive; bound words
`0x4A0D0` / `0x4A0D2` are 0 / 65535. Keep these consumed controls stock along with A/B. Non-stock activation
is not emulated. The nominal 50.8 psi conversion comes from the defs, not an independent pressure measurement.

The known injector aggregate sets bit1 from `FFF8A292` bits6/7 and `FFF8A107` bits0..3, retains it during an active
evaluator call after those inputs clear, and clears it at the evaluator's inactive gate. Bit2 has no setter in this
known evaluator: a synthetic seeded bit is preserved while active and cleared while inactive. This is not proof
of a global B activation path, exhaustive other writers, or key-off as the only clear event.

Evidence in `CAMPAIGN.md` §4.1 and `emu/specs/failsafe_rail_targets.spec`: 70 stock-only cases / 152 assertions,
3,007 compared records over six selected graphs, zero mismatches or known-mode exceptions, six byte checks.
Keep the pressure targets and all protection switches stock; no physical regulation or flash authorization follows.

**Remaining evidence (UNDECIDABLE-STATIC):** [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe).

### 5.3 Stock P0088 high/deviation detector
`FUN_00082B9E` reads measured word `FFF88C14` and target `FFF8C062`. With its component qualification
conditions met, two distinct terms contribute to the same P0088 aggregate. All calibration remains stock.

| Term | Raw condition and local lifetime |
|---|---|
| Absolute high `0x62BB8` =24590; hysteresis `0x62BBA` =4098 | Healthy hysteresis bit `FFF89017.2` holds through raw 28688; failure begins strictly above 28688. After failure, healthy resumes at or below 24590. The intermediate band depends on the preceding bit. Failure counter `FFF8A184`: prior >=200 sets `FFF8A17E.2` (mask04), then increments: 201 consecutive eligible failing calls from zero. Recovery `FFF8A186`: prior >=1000 clears that term and sets recovery mark `FFF89017.4`. |
| Deviation high `0x62BCA` =9836 | Both low/high healthy bits (`FFF89017` mask06) must be set. Raw mode `FFF8B10E` =3 loads 9836 into `FFF8A2B8`; failure is strictly `measured - target >9836`, a signed 32-bit difference of unsigned words. Other modes load 65535: the failure predicate is disabled, but its recovery path is not frozen. Failure counter `FFF8A18C`: prior >=1000 sets `FFF8A17E.0` (mask01), then increments: 1001 calls from zero. Recovery `FFF8A18E`: prior >=1000 clears that term and sets `FFF89017.6`. |

Counters saturate at 65535 through native `0x89C`. Healthy calls clear their failure counter; failing calls
clear their recovery counter. Recovery from zero also requires 1001 eligible healthy calls. Aggregate
`FFF8A17E.6` (mask40) sets if either high term is present; clearing requires both terms absent and both
recovery marks. `FFF8A2BB` signals the aggregate decision. These are local software lifetimes, not a global
key-off rule or a diagnostic-clear procedure.

Qualification includes `FFF891F6.1`, zero `FFF89566`, clear `FFF9DD60.5`, expired `FFF8901A`, absolute target
change <=820, prior stable-target count >=150 and run-counter condition `FFF88E06`. That threshold is 1000
with latched qualification `FFF81077.0`, otherwise 10000. The local pressure/RPM qualification counter
sets that latch only after prior count >=100. Ineligibility resets all eight failure/recovery counters and
arms healthy bits mask06, **not** the latched fault terms. An inactive-then-eligible sequence verifies the
hysteresis initialization. These inputs are component preconditions, not full-car or authentication proof.

**Same diagnostic code, different protection routes.** Stock descriptor index801 at `0x7223C` binds
source `FFF8A17E` mask40 and ready `FFF8A2BB`; dictionary `0x74AC2` contains `0x0088`. Matched high/deviation
cases run the real detector, dispatcher `0xA175C`, consumer `0xA1FF0` and evaluator `0x8E7EA`. Only the
dispatcher's index801 argument is supplied at its entry; no current DTC bit is seeded. Both produce current
P0088 at `FFF813C4.1`; matched healthy controls produce neither that code nor the compared protection
flags. With stock enable bits, **absolute high sets `FFF8926A.6`, whereas deviation high sets `.7`**.
The known §3 rev-limit input is `.7`: the named code alone does not establish that input. No universal
absence of later/indirect rev limiting or physical action is inferred for the absolute-high path.

Evidence: `emu/specs/failsafe_p0088.spec`, **45 cases / 211 assertions**, all RETURNED with no hard gates;
`data/failsafe_p0088_{crosscheck.tsv,crosscheck_ranges.txt,flow_agreement.csv}`: ten selected graphs,
**3,562 two-tool records, zero disagreements/mismatches/known-mode exceptions**. The unchanged linear catalog screen reports one literal-pool false hit: `0x82FEE` is the lower half
of pointer `0x82FEC` = `FFF8A18A`, not an instruction in either agreeing graph. Actual code `0x82FF0` is
targeted by non-delayed `bf` at `0x82F16`. Nine other catalog screens and all 23 reached fragments are clean;
no detector change, instruction exclusion or hard-gate bypass is used. Nine `verify_findings.py` byte checks.

The raw sampled word, target, mode, counters and stock diagnostic binding are confirmed. Absolute pressure
units, sensor transformation, mode3's physical meaning, real scheduler invocation/cadence, the definitions'
approximately 2/10 seconds, complete car eligibility and actuator response are **not proven by this boundary**.
Protection switches, thresholds, margins and timers remain keep-stock; `FFF99846` / `FFF8ABFD` are not supplied
or forced. No hardware, live fault provocation, calibration patch, authentication stimulus, modified image
or flashing is authorized.

**Remaining evidence (UNDECIDABLE-STATIC):** [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe).

## 6. Which DTCs drive which fail-safe limit

"Drives" means: the DTC's cells are inputs to the flag that selects the limit. Cell addresses are Enabled =
`0x4CA70` + offset and Fail-Safe = `0x632F0` + offset (= Enabled + `0x16880`), same mask. Stock values are from the ROM;
DTC names and offsets are from the defs-derived table map.

| Fail-safe limit or flag | DTCs | Enabled / Fail-Safe cells (mask) | Stock En / FS | Link evidence |
|---|---|---|---|---|
| Rev limit `0x107D0` via `FFF8926A` bit7 | P0087 / P0088 deviation group; P0088 deviation-high route proved in §5.3 | `0x4CAD4` / `0x63354` (`0x01`, `0x02`) | 1 / 1 each | STATIC + EMULATOR for bit7 -> limit (§3) and tested P0088 deviation-high -> bit7 (§5.3); absolute-high -> bit6 separately [§7.3 gate](CAMPAIGN.md#gate-failsafe) |
| Rev limit `0x107D2` via `FFF892DA` bit1 | P062D, P2146 | `0x4CAD4` / `0x63354` (`0x04`); `0x4CAD6` / `0x63356` (`0x40`) | 1 / 1 each | STATIC + EMULATOR (§3) [§7.3 gate](CAMPAIGN.md#gate-failsafe) |
| Rev limit `0x107D4` via `FFF892DA` bit2 | no known evaluator source; global activation unproven (§5.2) | - | - | STATIC + EMULATOR (§3) [§7.3 gate](CAMPAIGN.md#gate-failsafe) |
| `FFF892DA` bit0 (readers not traced) | P1261, P1262, P1263, P1264 | `0x4CAD4` / `0x63354` (`0x08`-`0x40`) | 1 / 1 each | STATIC (setter `0x8F810`) |
| Throttle cap `0x1078C` | P0087, P0088, P0192, P0193 "and related" | `0x4CAD4`, `0x4CAD5` / `0x63354`, `0x63355` | 1 / 1 each | Named-DTC attribution remains DEFS; selector/raw-ceiling contracts: [§5.1](#51-stock-mainmodel-limp-cap-curves) [§7.3 gate](CAMPAIGN.md#gate-failsafe) |
| Throttle cap `0x107AC` | P1261-P1264, P2146, P062D | as above | 1 / 1 each | Named-DTC attribution remains DEFS; selector/raw-ceiling contracts: [§5.1](#51-stock-mainmodel-limp-cap-curves) [§7.3 gate](CAMPAIGN.md#gate-failsafe) |
| Rail fail-safe target `0x49DB4` | Known injector-driver aggregate at `FFF892DA` bit1; P062D/P2146 mapping as above | as above | 1 / 1 each | STATIC + EMULATOR for flag/target path (§5.2); complete upstream provenance not reproven |
| Rail fail-safe target B `0x49DB2` | `FFF892DA` bit2; global stock source unproven | no mapped cells | - | STATIC + EMULATOR for raw predicate/target/output contract ([§5.2](#52-stock-fail-safe-rail-target-selector)); not a global activation proof |
| Generic fail-safe request `FFF893A0` bit0 | every DTC whose Fail-Safe cell is set (119 of 228 defs-mapped bits in stock) | whole `0x632F0` bitmap, all offsets 0-102 | per DTC | STATIC (producer; `FINDINGS.md` §6, `can_diag.md` §3); effect: cam-flag path (§4), meaning *inferred* |
| `FFF893A0` bit1 (no stock effect) | status offset 97 bits 0-2 = P0072, P0073, P0071 (*inferred*, §4) | `0x4CAD1` / `0x63351` (`0x01`-`0x04`) | 1 / 0 each | STATIC (producer); DTC identity *inferred* |

### 6.1 EGR-related DTCs

The defs-derived map holds two EGR DTCs. Their stock state was already recorded in `FINDINGS.md` §2; the Fail-Safe
addresses below follow the `+0x16880` rule and match the stock bytes recorded there (`0xD0`, `0x84`).

| DTC | Enabled cell | Stock | Fail-Safe cell | Stock | Fail-safe limit driven | Evidence |
|---|---|---|---|---|---|---|
| P0400 EGR Flow | `0x4CA82` mask `0x10` (byte `0xD9`) | 1 (armed) | `0x63302` mask `0x10` (byte `0xD0`) | 1 | Fail-Safe membership feeds shared `FFF893A0` bit0 and its cam-flag path. Separately, current status `FFF81372` bit4 directly sets `FFF891B8` bit7, an EGR-permit inhibit independent of its Enabled and Fail-Safe bits. The shared flag does not directly select the rev limits above. | STATIC + EMULATOR (`egr_delete_protections.spec`; §6.2) |
| P0403 EGR Control Circuit | `0x4CAC8` mask `0x04` (byte `0xF8`) | 0 (disabled in stock) | `0x63348` mask `0x04` (byte `0x84`) | 1 | A synthetic current status `FFF813B8` bit2 still contributes to the shared mask flag despite Enabled = 0. Its contribution to the separate `FFF891B8` bit7 inhibit group is Enabled-filtered, absent in stock and present in the Enabled-overlay control. Actual status generation/retention is not proven by injecting a status bit. | STATIC + EMULATOR (`egr_delete_protections.spec`; §6.2); live behavior UNDECIDABLE-STATIC |

Related EGR controls (not DTCs), from `CAMPAIGN.md` §4.1 BASETIMING:

| Item | Address | Stock | What is known | Evidence |
|---|---|---|---|---|
| EGR Enable switch (the EGR off switch) | `0x37C0A` bit5 | 1 (byte `0x20`) | With `FFF99846` bit1 clear, clearing the enable makes permit zero; after the producer updates EGR-active, the normal selector branch uses EGR-off timing. Diagnostic bypass, stale task outputs and the separate pedal-released branch prevent an unconditional map guarantee; see `egr_timing_path.md` | STATIC + EMULATOR (`emu/specs/basetiming_d60.spec`, `egr_permit.spec`) [§7.3 basetiming-cam](CAMPAIGN.md#gate-basetiming-cam) |
| Gate selector (undefined in defs; earlier called a "second EGR enable", corrected) | `0x37C0B` bit6 | 1 (byte `0x45`) | Not an enable. When set it requires `FFF8ABB6` <= 250 fresh / 255 held (`FFF85226`); clearing it ignores only that condition, not EGR Enable or fault inhibits | STATIC + EMULATOR (`egr_gate_selector.spec`, 57 assertions; CAMPAIGN §4.1 EGRGATE) [§7.3 egrprotect](CAMPAIGN.md#gate-egrprotect) |
| EGR Target Rate Reduction Multiplier | `0x35156-0x35255` | 114-255 (244 cells at 255) | In caller mode 0, both `FFF8B05E` bits 5/6 and `FFF8B924` >= 500 gate the table; otherwise hold/reset. Output `FFF8ADDB` feeds downstream EGR factors; keep stock | STATIC + EMULATOR (`egrreq_multiplier_u03.spec`, 109 assertions; CAMPAIGN EGRREQ) [§7.3 gate](CAMPAIGN.md#gate-egrreq) |
| EGR vehicle-speed minimum | `0x35286` / hysteresis `0x35287` | 2 km/h / 1 | Inclusive speed gate inside `FUN_0010A02C`: 2 km/h fresh, 1 km/h while `FFF8522C` is set; keep both bytes stock | STATIC + EMULATOR (`egrvss_d17.spec`, 18 assertions; CAMPAIGN EGRVSS) Raw comparison CONFIRMED; physical speed mapping UNDECIDABLE-STATIC: [§7.3 gate](CAMPAIGN.md#gate-egrvss) |

The full EGR-enable permit is mapped by the harness thread (CAMPAIGN §4.1 "WS3 dependencies", `egr_permit.spec`, 48
assertions) and is not repeated here. It includes fault-flag inhibits: `FFF891B8` bits 1/2/6/7, `FFF8926A` bits 0/3, `FFF891B9` bit5, `FFF891BA` bit1 and `FFF88A3B` bit5 must be clear for EGR to be permitted. P0400 current status directly sets `FFF891B8` bit7; P0403 contributes to that same group through its Enabled filter (§6.2). Other group memberships remain open (§8). The EGRREQ setter of `FFF8B05E` bit5 is at `0x146C04` (CAMPAIGN, `b7da21f`).

EGR is an emissions control, and P0400 / P0403 are OBD emissions monitors. This section records their cells and what
they are linked to so that edits elsewhere do not change them by accident. It is not a procedure for removing EGR or
suppressing its codes; §7 lists these cells as keep-stock.

**Remaining evidence (UNDECIDABLE-STATIC):** [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam); [EGRPROTECT actual delete-case state](CAMPAIGN.md#gate-egrprotect); [EGRREQ U-03 remaining anchors](CAMPAIGN.md#gate-egrreq); [EGRVSS D-17 speed mapping](CAMPAIGN.md#gate-egrvss).

### 6.2 Physically deleted EGR - protection-handling analysis

**Analysis only, not flash-ready.** Physical EGR absence and an existing EGR-delete tune do not establish the active calibration bits, current DTC state, readiness, EGR-active flag or cam response. No cell values are approved for a delete here; the keep-stock policy remains unchanged.

Keep the following control and protection paths distinct; distinct observed selectors do not prove that all upstream fault sources are independent.

| Path | Proven stock-code behavior | What it does not establish |
|---|---|---|
| DTC Enabled cells | P0403 Enabled filters its current-status contribution to the `FFF891B8` bit7 inhibit group. P0400's direct status test in that group is not Enabled-filtered. Monitor-arming descriptions originate in the defs | Clearing Enabled does not prove an existing status/history bit disappears, that a monitor never runs, or that readiness completes [§7.3 egrprotect](CAMPAIGN.md#gate-egrprotect) |
| DTC Fail-Safe cells | Current status AND Fail-Safe membership contributes to shared `FFF893A0` bit0. P0400/P0403 are members among many; the shared flag leads to `FFF8919E` bit0 and cam-control flags | Removing one membership does not clear other members or remove the separate direct EGR-permit inhibit [§7.3 egrprotect](CAMPAIGN.md#gate-egrprotect) |
| EGR Enable / gate selector | `0x37C0A` bit5 participates in the permit chain; `0x37C0B` bit6 selects the extra load condition, not a second enable. Conditional timing consequences are in `egr_timing_path.md` | Neither switch erases existing DTC state. Bypass `FFF99846` bit1, task freshness and the independent pedal-released branch prevent an unconditional map guarantee [§7.3 basetiming-cam](CAMPAIGN.md#gate-basetiming-cam) [§7.3 EGRPROTECT](CAMPAIGN.md#gate-egrprotect) |
| Stock limp-cap curves | [§5.1](#51-stock-mainmodel-limp-cap-curves) proves main/model selection of `0x1078C` by `FFF891BC` bits2/4 and `0x107AC` by `FFF892DA` bit3 | These are selected-branch raw ceilings, not forced minimum openings or a measured actuator response. Named-DTC provenance remains incomplete; matching shared-calibration main/model outputs does not validate an edit [§7.3 FAILSAFE](CAMPAIGN.md#gate-failsafe) |
| Rail-target A/B scalars | [§5.2](#52-stock-fail-safe-rail-target-selector) proves A `0x49DB4` / B `0x49DB2` from `FFF892DA` bits1/2 to raw output `FFF8C062`; both predicates use the unsigned minimum | This is target replacement, not a proven ceiling against every normal target. Global B activation, absolute pressure units and physical regulation remain unproven; post-selector controls stay stock [§7.3 failsafe](CAMPAIGN.md#gate-failsafe) |
| Normal REVCUT latch reset | [§3.3](#33-revcut-reset-and-fail-safe-boundary) requires the non-activation path, raw RPM <=reset **AND** raw MAP <reset ceiling; activation wins at stock RPM equality | A local latch clear is not proof of fuel return or cut duration. Other requests and the distinct P0088 bit6/bit7 routes remain separate proof boundaries; combined physical ordering is unproven [§7.3 revcut](CAMPAIGN.md#gate-revcut) |
| DFC_AC raw staging | [§3.4](#34-dfc_ac-and-cruise_sel---separate-numeric-boundaries): selected/captured quartet, qualification and numeric stages; shared caller with REVCUT is statically bound | Seconds, physical A/C state and cylinder action remain UNDECIDABLE-STATIC. A stage is not a proven physical cut/release or priority over other requests [§7.3 dfc-ac](CAMPAIGN.md#gate-dfc-ac) |
| CRUISE_SEL numeric request | [§3.4](#34-dfc_ac-and-cruise_sel---separate-numeric-boundaries): raw mode/option map and companion selection, separately stored rolling ceiling and local enable guard | Physical mode/meter/pedal names and actuator response remain UNDECIDABLE-STATIC. The numeric minimum is not proven arbitration with DTC fail-safe, DFC or limp-cap paths [§7.3 cruise-sel](CAMPAIGN.md#gate-cruise-sel) |

The limp-cap selectors above are not the EGR inhibit `FFF891B8` bit7 or the shared cam-path flag `FFF893A0` bit0. Do not infer that clearing EGR status clears those cap selectors or that the injector aggregate clears only at key-off. In the tested evaluator sequences, an already-set injector bit3 persists after its source inputs clear while evaluation stays active; pressure bits are recomputed (§5.1). These are bounded software contracts, not an exhaustive no-interaction proof. Keep both curves and their shared conversion words stock.

Rail-target bits1/2 are also distinct from the injector limp-cap selector bit3 in `FFF892DA`. Bit1 additionally selects the known injector rev-limit branch; an EGR code or cleared shared cam flag is not a substitute for observing these predicates. The stock A/B words and their post-selector controls remain protected. These links do not establish physical pressure response or an exhaustive absence of upstream interactions.

The direct link is `FFF81372` bit4 (P0400 current status) -> test `0x8EAAE` -> `FFF891B8` bit7 -> model p22 (stack n17) -> EGR permit inhibit. P0403 uses offset `0x58` bit2 through Enabled AND current status at `0x8EA42`; stock Enabled = 0 removes that contribution, but not its separate Fail-Safe membership. Zero Fail-Safe membership therefore does not imply zero EGR inhibit, and a disabled monitor does not mean an already-present status is ignored everywhere.

`emu/specs/egr_delete_protections.spec` has 18 cases / 60 assertions, no stubs. Synthetic statuses exercise the stock evaluator, its entry gate, the task's p22 argument and chained shared-flag/cam consumers. Controlled Enabled, Fail-Safe and EGR-Enable overlays exist only in emulator memory to distinguish paths; they are not proposed calibration settings. With all other statuses zero:

| Offline observation | Shared bit0 | `FFF891B8` bit7 |
|---|---|---|
| No status | 0 | 0 |
| P0400 status, stock cells | 1 | 1 |
| P0400 status, its Fail-Safe membership removed in emulator memory | 0 | 1 |
| P0400 status, its Enabled bit cleared in emulator memory | 1 | 1 |
| P0403 status, stock Enabled = 0 / Fail-Safe = 1 | 1 | 0 |
| P0403 status, Enabled set in emulator memory | 1 | 1 |
| P0403 status, Enabled set and Fail-Safe membership removed in emulator memory | 0 | 1 |

A further control removes P0400's membership while P0403 status remains; shared bit0 stays set. Clearing EGR Enable in emulator memory also leaves a seeded P0400 status's flag effects intact. These are status-consumer semantics, not proof of which statuses a real disabled monitor generates.

The evaluator is active with `FFF99809` bit3 or `FFF8B251 == 0xA5`. Its inactive path clears the relevant flags. P0400 is not the only source of its inhibit group, and diagnostic bypass can override the permit requirement. Existing `egr_permit.spec` knockout and bypass cases remain applicable.

Two-tool evidence is Ghidra SLEIGH + Capstone over `8e7ea-8f62c` (1,662 instructions, 0 mismatches), plus the existing independently decoded task/permit and bit0-to-cam chains. Six byte checks pin bitmap bases, the distinct P0400/P0403 tests, shared-flag stores and task wiring. DTC names follow the definitions; raw bytes are from the unchanged stock image.

**UNDECIDABLE-STATIC for this physical delete case:** active calibration, monitor execution/readiness/status retention, runtime bypass/task state and physical cam/ignition effects require the observations in `CAMPAIGN.md` §4.1 EGR-delete protection handling. Stock emulation cannot validate an existing third-party tune. No diagnostic clears, actuator tests, forced faults or flash operations are performed or proposed.


### 6.2.1 Detection boundary and stock cell ledger

**Detection is not the same as handling an existing status.** The integrated [EGR consumer proof](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/6b360a26ae147155c08a644ac6c92fc6d542dd61) and the 18-case / 60-assertion fixture above start from synthetic current-status bits. They prove status-consumer flag behavior and task-argument wiring, with the separate permit/cam contracts cited above, not the EGR monitors' sensor-to-fault decisions.

| Monitor label from the definitions | Proven status-consumer input | Detection contract not established by the cited proof |
|---|---|---|
| P0400 EGR Flow | `FFF81372` bit4; its direct permit-inhibit contribution and separate masked shared-flag path are described above | Which measured/modelled flow quantity, comparison, threshold, qualification and debounce generate the status; whether physical EGR absence generates it in a particular calibration/operating state |
| P0403 EGR Control Circuit | `FFF813B8` bit2; stock Enabled filters the inhibit contribution, not its separate Fail-Safe-mask contribution | Which electrical observation, threshold, qualification and debounce generate the status; actual monitor execution, retention and readiness with stock Enabled = 0 or an unidentified third-party calibration |

These detection and live-state questions remain **UNDECIDABLE-STATIC within the cited evidence**. The EGR-active detector `FUN_0010A4D4` and output `FFF8ADD1` bit7 in `egr_timing_path.md` describe permit/rate-dependent software state; that result is not a P0400/P0403 fault-detection contract or a measurement of actual EGR flow. Neither a missing valve nor an absent reported code identifies the monitor or timing-map state.

[§6.1](#61-egr-related-dtcs) is the stock cell ledger: EGR Enable `0x37C0A` bit5 and gate selector `0x37C0B` bit6 are distinct from P0400 Enabled / Fail-Safe (`0x4CA82` / `0x63302`, mask `0x10`) and P0403 Enabled / Fail-Safe (`0x4CAC8` / `0x63348`, mask `0x04`). Stock bytes are `0x20`, `0x45`, `0xD9`, `0xD0`, `0xF8` and `0x84`, respectively. The gate selector is not a second EGR enable. Keep stock includes retaining P0403 Enabled = 0; it does not mean changing every diagnostic bit to one.

The [handling matrix](#62-physically-deleted-egr---protection-handling-analysis), [keep-stock table](#7-keep-these-protections-intact) and `data/failsafe_protected_cells.csv` remain unchanged in policy. EGR inhibit/shared-cam flags do not by themselves establish the separate limp-cap, rail-target or P0088 rev-limit predicates. Conversely, distinct selectors do not prove that all upstream sources or physical outcomes are independent. Do not infer that altering an EGR/DTC cell would preserve unrelated protection, clear retained status, complete readiness or validate a third-party tune. No ROM edits, suppression settings or flash operations are proposed.

**Remaining evidence (UNDECIDABLE-STATIC):** [EGRPROTECT actual delete-case state](CAMPAIGN.md#gate-egrprotect); [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam).

## 7. Keep these protections intact

These cells carry protections or feed the EGR controls covered here. A tune built from this project should leave them at stock.
`FLASH_DANGER_RANKING.md` §5 already gates edits to Tier 1/2 tables on a CONFIRMED cluster; this table adds the
fail-safe cells explicitly. Full list with storage and scaling: `data/failsafe_protected_cells.csv`.

| Cells | Stock | Protection it carries | Evidence | Rule |
|---|---|---|---|---|
| `0x107D0`, `0x107D2` | 6100 rpm | Rev limits for `FFF8926A` bit7 / `FFF892DA` bit1 predicates; P0088 deviation-high supplies bit7 in §5.3 | STATIC + EMULATOR | keep stock |
| `0x107CC`, `0x107CE` | 100 rpm, 200 rpm | Hysteresis and floor of that limit | value STATIC; meaning DEFS | keep stock |
| `0x107D4` | 6100 rpm | bit2-selected branch; global stock activation unproven | STATIC + EMULATOR for consumer/known-evaluator boundary | no reason to edit |
| `0x1078C`, `0x107AC` | Nominal 95.3 % at the low end, 6.0 % at the high end | Main/model raw limp-cap selectors and ceilings | STATIC + EMULATOR (§5.1); physical response outside proof | keep stock |
| `0x49DB4`, `0x49DB2` | 574 raw; nominal 50.8 psi per defs | Raw A/B rail-target selection | STATIC + EMULATOR (§5.2); physical units/response outside proof | keep stock |
| `0x62BB8`, `0x62BCA` | 2175.6 psi, 870.2 psi | P0088 detection thresholds | STATIC + EMULATOR for raw conditions/counters/named-P0088 routes (§5.3); units/cadence remain unproven | keep stock; re-check if target rail pressure is ever raised |
| Enabled and Fail-Safe cells of P0087, P0088, P062D, P2146, P1261-P1264, P0191-P0193, P1191 (`0x4CAD4`-`0x4CAD6`, `0x63354`-`0x63356`) | all 1 / 1 | Feed the fuel-system fail-safe groups | STATIC (P0087/P0088/P062D/P2146 links); DEFS (others) | keep stock (both cells) |
| P0400 / P0403 cells (`0x4CA82`, `0x63302` mask `0x10`; `0x4CAC8`, `0x63348` mask `0x04`), EGR Enable `0x37C0A` bit5, `0x37C0B` bit6 | as §6.1 | Emissions monitors and EGR permit | STATIC | keep stock |
| EGR reduction map `0x35156-0x35255`; speed minimum/hysteresis `0x35286` / `0x35287`; selected load upper bound/hysteresis `0x3511C` / `0x34930` | as §6.1; load 250 / 5 | Feed request-gated EGR target and permit conditions | STATIC + EMULATOR (CAMPAIGN EGRREQ / EGRVSS / EGRGATE) | keep stock |
| Key-authentication (immobilizer-like) fuel cut: flag `FFF8ABFD` bit3 (RAM), logic in `FUN_000E4EA8` and `FUN_0009D418` | stock code | Fuel cut on failed key authentication (security logic) | STATIC (CAMPAIGN §4.1, `71b6285`) | keep stock; not analysed here; no calibration cell identified |
| All Fail-Safe cells `0x632F0`-`0x63356` | stock bitmap | Feed `FFF893A0` bit0 | STATIC (`can_diag.md` §3) | keep stock until the meaning of the bit0 cam-flag path (§4) is known |

An existing keep-stock protection summary is in [FLASH_DANGER_RANKING.md §2.1](FLASH_DANGER_RANKING.md#21-protection-carrying-cells-keep-stock). Both summaries retain the keep-stock rule; a confirmed software path is not calibration-edit or flash authorization.

## 8. Open dependencies and notes

| Item | Owner | Why it matters here |
|---|---|---|
| Physical meaning of the `FFF893A0` bit0 path (`FFF8919E` bit0 → cam flags `FFF8AE69` bit3, `FFF8AE6C` bits 7/6, `FFF8AEF3`) | harness thread / LIVE | Path traced (`failsafe_bit0_path.spec`); "cam (AVCS) fault mode" is *inferred*. Physical effect remains UNDECIDABLE-STATIC; [§7.3 gate](CAMPAIGN.md#gate-failsafe) |
| Remaining DTCs behind EGR-permit fault inhibits (`FFF891B8` bits 1/2/6/7, `FFF8926A` bits 0/3, `FFF891B9` bit5, `FFF891BA` bit1, `FFF88A3B` bit5) | harness thread | P0400 and Enabled-filtered P0403 links to `FFF891B8` bit7 are resolved (§6.2); other memberships and live effects remain open Static/source scope remains unresolved, not a car-only test: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| Writer of `FFF99846` bit1 (EGR permit bypass) | harness thread / LIVE | No setter found in the recorded static searches (CAMPAIGN `b7da21f`). Not written in emulation across boot, key-on, crank and run (`efd7581`, `emu/specs/stimulus_run.spec`). Diagnostic/test meaning remains inferred. [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam) can establish runtime regime, not identify an unknown writer from absence; writer provenance remains a static gap |
| The guide's "second fault-latched cut source" | harness thread | No DTC fault latch found. The fuel-cut sources in `FUN_000E3B48` are `FFF8ABFD` bit3, `FFF8AC04` bit7 and the crank state with zero pulse (CAMPAIGN §4.1 FUEL_ROLE). `FFF8AC04` bit7 is a test/diagnostic cut. `FFF8ABFD` bit3 is the best candidate, and it is an immobilizer-like key-authentication cut (`71b6285`), not a DTC fail-safe. See §7; it is security logic and is not analysed in this document Static/source scope remains unresolved, not a car-only test: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| Plausibility state machine | harness thread | Not found as a distinct unit (`2b502d9`) Static/source scope remains unresolved, not a car-only test: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| Readers of `FFF892DA` bit0 (P1261-P1264); known bit3 limp-cap readers are documented | harness thread / later WS3 pass | §5, §5.1 Static/source scope remains unresolved, not a car-only test: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| Remaining upstream DTC mapping for `0x1078C` / `0x107AC` | harness / S0 | Limp-cap selector/raw-ceiling contracts are resolved in [§5.1](#51-stock-mainmodel-limp-cap-curves); rail-target consumers are resolved in [§5.2](#52-stock-fail-safe-rail-target-selector); complete named-DTC provenance remains open Static/source scope remains unresolved, not a car-only test: [§7.3 scope](CAMPAIGN.md#73-bounded-round-closeout-and-remaining-evidence-gates---2026-12-03) |
| Role of `FFF8B5F6` / `FFF8B5F8` | open | UNDECIDABLE-STATIC: [PEDALLIM U-01, zero `FFF8B5F6/F8` roles and unnamed metadata](CAMPAIGN.md#gate-pedallim) requires a semantic/consumer anchor first; stock-zero observations do not name the unit or role (§4) |

Resolved by the harness thread since the skeleton: the full EGR-enable permit inside `FUN_0010A02C` (`egr_permit.spec`), the EGRREQ `FFF8B05E` bit5 setter (`0x146C04`), and the `FFF893A0` bit0 consumer path (`failsafe_bit0_path.spec`). See CAMPAIGN §4.1.

Open notes (not reviewed, not part of this document's claims):

- A static pass in this workstream raised a question about which DTC bitmap gates the rev-limit flags. It is held back
  pending review and is not used anywhere above.
- `tools/track.py` crashes Capstone 5.0.6 (segfault) on eight words of the image when it scans the full range. Scans for
  this document were run in 64 KiB chunks with those words masked in memory (scratch wrapper, not committed).

### 8.1 START startup selectors - separate PARTIAL boundary

The integrated [START producer trace c9edc7d](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/commit/c9edc7d39f5273ce7a7cc10145c930c529a9b7b8) is **PARTIAL**, not a completed startup-protection or physical-scenario proof. `CAMPAIGN.md` §4.1 START producer static trace records pointer-relative bindings from caller `FUN_000D49D0`: primary fuel/initial-idle selector `FFF8AC9A` to writer `FUN_000E20FC`, and separate auxiliary/delay selector `FFF8AC9B` to `FUN_000E2020`. Do not collapse these into one selector or assign a common three-state physical meaning.

Creation predicates are **STATIC ONLY**. The restricted producer fixture (`start_type_producer_static.spec`, 12 cases / 72 assertions) supplies zero boolean creation inputs and saved selector bytes; copy/retention of a nonzero saved byte is not nonzero creation evidence. The whole caller and positive creation combinations were not emulated. The separate primary-consumer proof (`start_type_consumers.spec`, 31 cases / 114 assertions) does not close that gap. Physical cold/restart/stall names, lifecycle reachability and task ordering remain unproven; all 12 START D2 item statuses remain **NOT STARTED**.

This trace does not establish that assigning a START selector releases an EGR inhibit, shared cam flag, limp-cap request, P0088 rev-limit predicate or REVCUT latch. It also does not prove global independence or physical priority between those paths. The [handling matrix](#62-physically-deleted-egr---protection-handling-analysis), [limiter boundary](#33-revcut-reset-and-fail-safe-boundary) and keep-stock policy remain applicable. The registered START comparison byte `0x16496` stays stock 0; no timing unit, nonstock setting, ROM edit or physical protection behavior follows from its raw comparison. See the START row in [FLASH_DANGER_RANKING.md](FLASH_DANGER_RANKING.md) §3.

**Remaining evidence (UNDECIDABLE-STATIC):** [START D-21/D-22/D-25-D-33/D-55](CAMPAIGN.md#gate-start).

## 9. LIVE proposals (read-only logging only)

These are observation candidates, not authorization to collect data. Use existing recordings or a separately authorized read-only plan under [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe) and [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam). Verified image/logger mappings and adequate time resolution are prerequisites; normal driving is not automatically an approved test. Do not provoke faults, clear diagnostics or force bypass/key state.

| Question | Candidate raw signals | Bounded interpretation / §7.3 gate |
|---|---|---|
| Runtime fail-safe flags | `FFF8926A`, `FFF892DA`, `FFF893A0` | No preassigned all-zero live guarantee; [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe) |
| Applied fail-safe limit | `FFF8B55E`, `FFF8B560` | `0xFFFF` is the component result with selector predicates clear, not a guarantee for every normal drive; [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe) |
| Evaluator entry gate | `FFF99809` bit3, `FFF8B251` | Observe alongside current status; [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe) |
| Outputs with unknown role | `FFF8B5F6`, `FFF8B5F8` | UNDECIDABLE-STATIC; zero cannot establish semantics and no unique live test is defined; [PEDALLIM U-01, zero `FFF8B5F6/F8` roles and unnamed metadata](CAMPAIGN.md#gate-pedallim) |
| `FFF893A0` bit0 path | `FFF8919E` bit0, `FFF8AE69` bit3 | Other conditions can keep `FFF8919E` bit0 set even with shared bit0 clear; do not infer a healthy-car invariant; [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe) |
| EGR permit bypass flag | `FFF99846` | Emulation absence is not a live bit1=0 or no-writer proof; [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam) |
