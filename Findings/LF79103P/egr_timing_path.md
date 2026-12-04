# LF79103P - EGR Enable and base-timing selection

## Verdict

**CONFIRMED, conditional:** clearing EGR Enable (`0x037C0A` bit5) makes the permit output zero when diagnostic bypass `FFF99846` bit1 is clear. After the EGR-state task updates its outputs, `FFF8ADD1` bit7 is zero. The normal EGR-sensitive branch of the base-timing selector then uses the EGR-off maps. This is not an unconditional guarantee across diagnostic bypass, skipped task execution or the separate pedal-released map branch.

The earlier UNPROVEN verdict in this document is superseded by the two-disassembler and emulator results in `CAMPAIGN.md` §4.1 BASETIMING. This document records stock behavior, not a calibration-edit or flashing procedure.

Target image SHA-256 is `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`. The SH-2A image is big-endian, base 0. The stock ROM file remains unchanged.

**Remaining evidence (UNDECIDABLE-STATIC):** [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam).

## 1. Switch-to-selector chain

| Step | Evidence |
|---|---|
| Read EGR Enable | `0x108D8A` reads calibration byte `0x37C0A`; `0x108D8C` tests bit5. The caller passes its boolean value as model p8, stack argument n3. |
| Enforce the permit | In `FUN_0010A02C`, `0x10A3BE` reads that argument; a zero takes `bt/s` at `0x10A3C4` to `0x10A49A`, which sets permit to zero. The earlier bypass test can skip this requirement (§3). |
| Store permit | `bst.b #0` at `0x108F10` writes the permit to `FFF8ADCF` bit0. |
| Compute EGR-active | `FUN_0010A4D4` receives that bit as r4 at the call returning to `0x109146`. Its output is permit AND the rate-threshold result. |
| Store EGR-active | `bst.b #7` at `0x109150` writes the detector output to `FFF8ADD1` bit7. |
| Supply selector | Caller `FUN_000D29F0` reads `FFF8ADD1` at `0xD2A36` and passes bit7 as selector r6 to `FUN_000D1924`. |

The detector has state `FFF85230`. Stock calibration `0x350C1` is 38 and hysteresis `0x350C0` is 6. It activates at target rate 19 and stays active down to 16. Permit zero makes its output zero even if the rate-comparison state remains set. The earlier reference to `0x35090` was incorrect for this threshold.

## 2. Map choice

`FUN_000D1924` selects discretely among six descriptors. In the normal EGR-sensitive branch, EGR-active and TGV state select the following four maps.

| EGR-active | TGV | Descriptor | Data |
|---|---|---|---|
| 0 | Open | `0x65BA0` | `0x1000C` |
| 0 | Closed | `0x65BB4` | `0x1016C` |
| 1 | Open | `0x65B78` | `0x102CC` |
| 1 | Closed | `0x65B8C` | `0x1042C` |

The other two descriptors, `0x65BC8` and `0x65BDC`, belong to the separate pedal-released branch. An inactive EGR flag does not mean those independent selection conditions disappear. The selector is not an EGR-rate blend.

## 3. Conditions and limits

- **Diagnostic bypass:** model p27, stack argument n22, is `FFF99846` bit1. When set, it bypasses all permit gates, including EGR Enable. `basetiming_d60.spec` observes permit 1 with the enable clear at both model and task level. No setter was found in the recorded searches; it was not written in the boot/key-on/crank/run emulation. That negative search does not prove it can never be set.
- **Task execution:** `FUN_00108B98` is gated by `FFF8938A` bit7 and `FFF892DB` bit6. Writers were found at `0x1E25A8` and in `FUN_0008B9C4` and siblings. Their operating conditions are not established here. If the producer does not run, its stored outputs can remain stale.
- **Gate selector, not second enable:** `0x37C0B` bit6 selects an extra load condition in `FUN_0010A02C`. With the bit set, `FFF8ABB6` must be <= 250 fresh or <= 255 while `FFF85226` is set. Clearing the selector removes only this condition; it does not disable EGR or remove fault inhibits. `egr_gate_selector.spec` has 57 assertions.
- **Speed anchor:** raw speed comparisons remain confirmed; independent vehicle-speed mapping remains UNDECIDABLE-STATIC under [§7.3 gate](CAMPAIGN.md#gate-egrvss).
- **Other permit conditions:** speed, fault flags and the remaining gates are mapped in `CAMPAIGN.md` §4.1 WS3 dependencies. `FFF8ADD2` bit6 is a separate EGR-permitted flag, not the selector's EGR-active input.

**Remaining evidence (UNDECIDABLE-STATIC):** [Parked `FFF99846.1`; BASETIMING / CAM physical regime](CAMPAIGN.md#gate-basetiming-cam); [EGRVSS D-17 speed mapping](CAMPAIGN.md#gate-egrvss).

## 4. Reproducible evidence

| Check | Result |
|---|---|
| Ghidra SLEIGH + Capstone, `108b98-109adc`, `10a02c-10a52a`, `d1924-d2c40` | 4,363 instructions, 0 mismatches; BASETIMING campaign evidence |
| `emu/specs/basetiming_d60.spec` | 34 assertions, including enable-to-argument mapping, enable-off permit, diagnostic bypass, detector argument and selector state |
| `emu/specs/selftest_egr_active.spec` | 15 assertions across the fresh/held rate boundaries and permit-off behavior |
| `emu/specs/egr_permit.spec` | 48 assertions across permit conditions |
| `tools/verify_findings.py` | 11 existing BASETIMING byte checks; additional EGRVSS, EGRREQ and gate-selector checks |

Run the harness through devbox. `emu/README.md` documents project import and script invocation. A spec can be run with the following command after import, using an isolated Ghidra project.

```sh
devbox run -- Findings/LF79103P/emu/run_headless.sh script LF79Emu.java \
  "$PWD/Findings/LF79103P/emu/specs/basetiming_d60.spec" \
  "$PWD/build/basetiming-report.txt"
```

The harness hash-checks the stock ROM before and after each run. Calibration changes used by existing BASETIMING cases affect emulator memory only, never the ROM file. Emulation does not establish live ignition safety.

## 5. Protection boundary for the physically deleted EGR case

The existing [EGR-delete protection note](FAILSAFE_STATE_MACHINE.md#621-detection-boundary-and-stock-cell-ledger) separates P0400/P0403 monitor detection from the proven handling of synthetic current statuses and links the stock cell ledger. The EGR-active detector described here is not proof of either fault monitor's sensor thresholds, debounce or readiness. Those detection contracts and actual delete-case state remain UNDECIDABLE-STATIC within the cited evidence.

The physical absence of EGR does not prove the firmware's EGR-active flag is clear. Evaluate the documented switch, bypass, task and selector conditions rather than treating hardware state as a substitute for firmware state.

P0400/P0403 Enabled and Fail-Safe cells are separate from EGR Enable and from base-timing selection. P0400 current status also directly sets `FFF891B8` bit7, an EGR-permit inhibit independent of its Fail-Safe membership. P0403 contributes to that group through Enabled AND status; stock Enabled is clear. Both statuses can separately feed the shared bit0 through their stock Fail-Safe masks. `FAILSAFE_STATE_MACHINE.md` §6.2 records the two-tool and 60-assertion offline proof; the emulator overlays are not delete-tune settings. `FAILSAFE_STATE_MACHINE.md` §6.1 records their stock values and the shared `FFF893A0` bit0 cam-flag path. These findings do not establish that suppressing a DTC has no other effect.

The [stock limp-cap contracts](FAILSAFE_STATE_MACHINE.md#51-stock-mainmodel-limp-cap-curves) are a separate protection boundary. Their verified selectors are `FFF891BC` bits2/4 and `FFF892DA` bit3, not the EGR inhibit or shared cam flag above. Their selected fault branches return raw ceilings, not proven physical throttle positions; agreement between main/model outputs using the same cells does not validate a calibration edit. See the [handling matrix](FAILSAFE_STATE_MACHINE.md#62-physically-deleted-egr---protection-handling-analysis) for the cross-reference and remaining limits.

The [rail-target A/B contracts](FAILSAFE_STATE_MACHINE.md#52-stock-fail-safe-rail-target-selector) are another separate selector boundary: `FFF892DA` bits1/2 select the raw `0x49DB4` / `0x49DB2` target at `FFF8C062`, not an EGR-enable setting. The selected values replace the normal target; they are not a proven universal ceiling. Global B activation and absolute pressure/physical response remain unproven. The [handling matrix](FAILSAFE_STATE_MACHINE.md#62-physically-deleted-egr---protection-handling-analysis) keeps these predicates distinct from the EGR and limp-cap flags.

Keep the documented EGR cells and unrelated fuel, pressure, throttle, cam and key-authentication protections at stock. `data/failsafe_protected_cells.csv` records the protected cells. A CONFIRMED code path does not authorize a calibration edit or flash, and this analysis does not validate or reproduce any existing third-party tune.

**Remaining evidence (UNDECIDABLE-STATIC):** [EGRPROTECT actual delete-case state](CAMPAIGN.md#gate-egrprotect); [EGRREQ U-03 remaining anchors](CAMPAIGN.md#gate-egrreq); [FAILSAFE U-06, P0088 and protection physical response](CAMPAIGN.md#gate-failsafe). Actual calibration/status, absolute EGR flow and unrelated protection response require their distinct anchors; one flag trace does not settle all three. The EGRREQ flow anchor needs an intact-EGR reference vehicle or bench, not physical absence in this system.
