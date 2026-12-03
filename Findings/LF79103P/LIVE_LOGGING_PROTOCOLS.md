# LF79103P — safe live-logging protocols for the three DYNAMIC unknowns

*Written 2026-12-01. Protocols only — nothing here has been run. Covers the three plan clusters that cannot be
settled from the ROM alone: **START** (start-type fueling, 12 items), **OCV** (oil-control-valve current scaling for
cam timing, D-01–D-08) and **TGV** (tumble-generator-valve drive duty, D-18/D-19). They are phase **D2** in
`OPEN_QUESTIONS_PLAN.md`: **read-only SSM/OBD logging on the car, no flash, no SSM writes.** Every threshold marked
"proposed" is a conservative starting value to be replaced by the baseline measured in the first stock capture, and
needs Matt's sign-off before use. Danger ranking of these clusters: `FLASH_DANGER_RANKING.md` §3.*

## 0. Ground rules (apply to every session)

**What is being measured.** The plan's hypotheses, each with a falsifier (plan §1):

| Cluster | Hypothesis (H) | Falsified if |
|---|---|---|
| START | The three start-type tables map to start-type states: first start, restart after key-off, restart after a stall with ignition still on | Observed values do not map 1:1 to those scenarios, or writer conditions do not involve IG-off vs stall |
| OCV | OCV current scaling is `x/26214.4` (2.5 A full scale) in amps | Measured current is not proportional to the logged value with a unity scale, > 5 % off |
| TGV | The *Opening*/*Closing* duty tables drive the valve toward its open / closed stop | The table labelled Opening is active while the valve moves toward the closed stop |

**Hard constraints.**
1. **Read-only.** The OBDX Pro is the canonical read-and-write cable. Use a verified OBDX Pro-compatible
   free/open-source logger using SSM *read* commands; application/driver compatibility must be established first.
   The Tactrix OpenPort is discontinued and unavailable, not a fallback.
   **Never use the logger's write command** (the defs guide warns it uses the same index table as the patched L-slots and a write could change learned A/F trim). No flashing, no fault injection, no pulled
   fuses/connectors.
2. **Verify what is in the ECU before trusting any number.** Read the calibration ID over SSM and confirm it is
   `LF79103P`; note whether the current calibration is stock or a Cobb/Accessport tune. Logs reflect whatever
   calibration is loaded *now*, which may differ from the stock bin analysed statically (plan L0).
3. **Two people for anything that moves.** One drives; the other watches the laptop and calls aborts. No
   screen-watching while driving. Public-road legality and speed limits apply; use an empty road/lot where
   stated.
4. **Stock SSM exposes ~46 parameters** (the defs guide numbers them J01–J46). The Jengacat logging patch adds
   **24 RAM channels L01–L24** (base timing, combustion mode, cam targets L22/L23, FBKC/FLKC/KCA L04–L06, rail
   pressure target + actual, target boost/torque, fine injector pulse width L24) and auto-fixes the checksum.
   **The patch requires a flash (plan L1)**, so D2 sessions run on stock SSM only and use the stock channels below;
   L-channels are marked *(patched only)* wherever they would help.
5. **Universal warm-up / settling gate before any A-B-A capture** — do not start an A or B arm until all hold:
   - front O2 / A/F sensor active: **60–90 s** after start;
   - AVCS active: **10–15 s at idle**, and only with **coolant ≥ ~160 °F (≈ 71 °C)**;
   - **after any flash or ECU reset the FA20 runs an AVCS + front-O2 diagnostic sweep of up to ~3 min** — wait it
     out and discard that data;
   - the same warm-up state (coolant, IAT) in every arm being compared (plan: matched ECT, IAT, gear, rpm band).
6. **Repeats.** The plan's evidence standard for on-car reads is ≥ 3 (preferably 5) repeats per arm, with the effect
   exceeding the A-arm run-to-run spread. Cold-start captures (START type 1) can only be taken once per
   cold-soak, so they need separate mornings.
7. **Environment.** Note ambient temperature, fuel, battery state. A battery maintainer is not used during
   start captures (it would mask cranking-voltage dip) but the battery must be healthy; log battery voltage (J12).

**Common abort criteria (any session, stop and key off safely):**

| Condition | Proposed limit |
|---|---|
| Any new CEL / MIL flashing, or a stored/pending DTC appearing during the session | Abort; do not clear it before reading it |
| Knock activity: FBKC/FLKC (L04/L05, patched) non-zero, or **DAM (J14, `x/16`) falls below its pre-session value** | Abort and note the cell |
| Lean/rich excursion: A/F lambda (J35, `x/128`) outside the logged baseline band, or fuel correction (J21) pegged | Abort if lambda is > 0.10 lean of baseline for > 2 s at steady state |
| Coolant (J02) above normal operating range, or oil-pressure/temperature warning | Abort at coolant > 105 °C (221 °F) (proposed) |
| Unstable idle: hunting / flare outside the baseline band (baseline ± 300 rpm) or stall | Abort, rest 60 s |
| Cranking longer than 8–10 s without firing, or two failed starts in a row | Stop; wait 30–60 s; do not repeat more than twice (flooding, battery) |
| Fuel rail pressure (OBD PID 0x23, stock; L09/L10 patched) outside baseline | Abort |
| Laptop/adapter glitch (lost samples > 1 s) | Abort the arm and discard it |

### L0 stock round-trip prerequisite

The canonical gate is defined in [FLASH_DANGER_RANKING.md §5](FLASH_DANGER_RANKING.md#5-how-to-read-this-against-the-99-flash-safety-bar)
and mirrored below. This is a prerequisite for later modified flashes, not authorization to flash during these read-only logging sessions.

#### FLASH-VALIDATION SEQUENCE (canonical, defined by Matt 2026-12-02)

The mandatory stock round-trip gate before ANY modified flash:
  1. Unmarry the Cobb Accessport (this loads the stock image back into the ECU).
  2. Read the ECU image.
  3. Analyze the read locally and confirm it matches the expected stock image (hash, size, markers, checksum) before anything else.
  4. Only after steps 1-3 pass, perform the write of the modified tune.
Steps 1-3 (the stock round-trip) MUST pass before any tune write; this is the prerequisite gate. It stands alongside the no-brick principle: never brick the ECU, because it is a car Matt drives every few days.

**Step 3 local gate:** use the [strict stock-read verifier](tools/write_pipeline/README.md#strict-stock-read-verification-canonical-step-3)
against the exact dump from step 2. All size, stock SHA-256, ID/marker and FA20Sum16 checks must pass;
any failure stops the sequence. This tool only reads a local file and grants no hardware or flash authorization.

## 1. Parameters used

From the Jengacat logger definitions and the defs guide (`A02`): conversions are the SSM value `x`. The first column
gives the SSM/RomRaider id where known. Rows marked † come from the session notes (earlier web research on
FA20DIT logging) and were **not independently re-verified in this pass**; the J-rows were read from
`logger/FA20DIT_Logger.xml` (J42 address `0x000040` confirmed).

| Quantity | Id / address | Conversion |
|---|---|---|
| Engine speed | J01 | rpm = x/4 |
| Coolant temperature | J02 | °C = x − 40 |
| Intake air temperature | J03 | °C = x − 40 |
| Ignition timing (fired) | J04 | ° = (x − 128)/2 |
| Barometric pressure | J09 | kPa = x |
| Battery voltage | J12 | V = x × 0.08 (inferred) |
| Vehicle speed | J13 | km/h = x (inferred; 10 km/h if VDC lost) |
| **DAM** | J14 | x/16 (1.0 = 16) |
| A/F lambda | J35 | λ = x/128 |
| Fuel correction | J21 | % = (x − 128)/1.28 |
| Long-term fuel trim | J28 | % = (x − 128)·100/128 |
| Injector pulse width (coarse) | J37 | ms = x × 0.256 |
| Intake / exhaust cam angle | J29–J32 | ° = x − 50 (inferred) |
| **Intake OCV current** cam1 / cam2 | **J42** (`0x40`) / J43 (`0x41`) † | A = x × 0.032 (≡ mA = x × 32) |
| Exhaust OCV current cam1 / cam2 | J44 / J45 | A = x × 0.032 |
| **OCV duty intake R / L** † | `P0x03E` / `P0x03F` | % = x / 2.55 |
| **TGV voltage R / L** † | `P0x033` / `P0x034` | V = x × 0.02 |
| **TGV Drive Switch** † | SSM switch | 1 = TGVs open |
| **TGV Output Switch** † | SSM switch | 1 = ECU commanding a position change |
| **TGV Map Ratio** † | SSM parameter | open/closed blend multiplier |
| Fuel rail pressure | OBD PID `0x23` | kPa = x × 10 (actual, stock) |
| Commanded lambda | OBD PID `0x44` | λ = x/32768 |
| Cam targets (patched only) | L22 / L23 | ° = signed x·180/65536 |
| Base timing, FBKC/FLKC/KCA, combustion mode (patched only) | L03–L08 | see defs guide A02.2 |

Sample rate: the fastest the adapter sustains for the selected set (keep the set small: fewer parameters = more
samples per second); log to file and keep the raw log with the ECU calibration ID and ambient notes.

## 2. START — start-type fueling

**Question:** do the start-type tables map to *first start / restart after key-off / restart after stall with IG
on* (12 items; the static pre-step decides the start-type index first, then one D2 session covers them all)?
**Fueling stages the logs should show** (plan / guide A15, C01): priming → cranking → after-start enrichment (ASE) →
warm-up enrichment (WUE), as curves vs coolant temperature; stratified warm-up (split injection) at idle, any
throttle flips to homogeneous.

**Preconditions.** Engine and fuel system healthy; battery good; the static start-type decision made if possible
(otherwise the logs are descriptive only). Three scenarios, each its own capture:

| Capture | Scenario | How to produce it safely |
|---|---|---|
| **S1** | **First start after cold soak** (key-off ≥ 8 h, coolant ≈ IAT ≈ ambient) | Car parked overnight; key-on engine-off for 10 s (baseline), then one normal start |
| **S2** | **Restart after key-off**, warm | After a warm drive, key off, wait 10 min (engine bay still hot), restart |
| **S3** | **Restart after a stall with ignition still on** | Stationary on level ground, parking brake on, manual in 1st, clutch released smoothly to stall — in an empty lot. Not at speed, not on a slope, not by pulling fuses or killing the engine electrically (that creates DTCs) |

**Procedure (single start per arm).**
1. Cold start only for S1, **stationary, in neutral, parking brake on, no accessories, A/C off, throttle untouched**
   (no pedal at start; on this engine any throttle flips the combustion mode, which would contaminate the
   single-variable design).
2. Start logging 10 s before key-on (baseline), key-on engine-off 10 s, then crank once. Keep the engine at idle.
3. Hold at idle for the warm-up gate above (≥ 90 s for O2, plus the AVCS 10–15 s gate once coolant ≥ 71 °C); capture the
   full ASE/WUE decay in the same arm. No driving in this arm.
4. S2 and S3 are captured the same way (idle, no throttle), warm, back-to-back at the end of a trip.
5. Maximum **two start attempts per arm**; no repeated cranking.

**A-B-A structure (read-only).** The variable is the *scenario* only; everything else fixed (stationary, neutral,
no throttle, A/C off, same fuel): **A = S1 (cold)** → **B = S2 (warm restart)** → **A′ = S1 again on another
morning**. S3 is a third level compared against S2 (same temperature, different state). Because S1 needs a cold
soak, repeats are one per morning: ≥ 3 mornings for the S1 arms; S2/S3 are repeatable in one trip, ≥ 3 each.

**Watch on the logs:** engine speed vs time (crank-to-idle transient, flare height, settling time), injector pulse
width J37 (coarse, 0.256 ms steps; use L24 if/when patched), A/F lambda J35 (only valid after sensor activation),
fuel correction J21 / LTFT J28, coolant J02 and IAT J03 at each start, battery voltage J12 (cranking dip), rail
pressure (PID 0x23), combustion mode (L08, patched), ignition timing J04. For the hypothesis: the pulse-width /
enrichment time-course in S1 vs S2 vs S3 must differ in the way the three start-type tables predict, and the
S3 curve must differ from S2 even at equal coolant temperature.

**START-specific abort criteria:** cranking > 8–10 s; no start after 2 attempts; flare > ~1,000 rpm above the
baseline fast-idle; rpm hunting beyond baseline ± 300 rpm; lambda > 0.10 lean or visibly rich smoke/fuel smell;
any CEL; coolant/IAT readings implausible (sensor fault); battery < 9.5 V during crank (proposed).

## 3. TGV — tumble-generator-valve drive duty

**Question:** does the table labelled *Opening* drive the valve toward the open stop, and *Closing* toward the
closed stop (D-18, D-19)? The TGV duty itself is **not** an SSM channel; direction and timing are inferred from
the position feedback.

**Procedure A — key-on, engine-off (zero risk):** car stationary, ignition on, engine not started. Log TGV voltage
R/L (`P0x033/034`), Drive Switch, Output Switch for 30 s. Any commanded motion at key-on (valve exercise) shows
the voltage trace move; record direction and travel time.

**Procedure B — cold-start transition (inside the START S1 arm):** the TGVs are expected to be closed for tumble
during warm-up and open later. Same stationary log as START S1; additionally log Drive Switch, Output Switch and
Map Ratio, plus engine speed, coolant. Record the instants Output Switch goes to 1 and the direction the voltage
then moves; Drive Switch = 1 means open, so after a 0 → 1 transition the voltage should move monotonically
toward its stop value.

**Procedure C — warm part-throttle (inside the OCV session below):** steady cruise exposes the open/closed
**Map Ratio** (blend multiplier) as load changes; log Map Ratio alongside TGV voltage.

**A-B-A:** A = TGV closed state (cold idle), B = TGV open state (after warm-up / throttle), A′ = closed again after
the next cold soak or after a key-off/on cycle if the valve parks closed. Single variable = commanded state.

**Watch:** voltage vs time per bank (R and L must agree), monotonic travel, no stalls in the trace (voltage stuck
mid-travel), Output Switch ↔ Drive Switch ordering, any DTC. **The plan's falsifier needs the static pre-step** to
say which duty table is active at each moment; the D2 data then only needs to show direction. Without it, the
log shows *that* and *how fast* the valve moves, not *which table* drove it.

**TGV abort criteria:** voltage stuck / one bank not following (possible sticking valve or fault); any TGV-related
CEL; rough idle or stall at any transition (stop and keep idling; do not repeat).

## 4. OCV — oil-control-valve current scaling for cam timing

**Question:** is the OCV current scale `x/26214.4` (table values, 16-bit, 2.5 A full scale) consistent with the
logged current (SSM byte × 0.032 A, up to 8.16 A)? The two documented full-scales differ — which is exactly what
the test must settle.

**Procedure — warm part-throttle steady cruise (specific gear, speed limit, empty road):**
1. Warm-up gate met (coolant ≥ 71 °C, AVCS active, O2 active), LTFT/DAM baseline noted. Two people.
2. **3rd gear, level empty road, steady speed ≤ 40 mph (≈ 65 km/h), never above the posted limit**, fixed pedal at
   a *light* steady load (below the point where boost is requested). Hold each arm ≥ 20 s after the
   cam angle settles. No boost, no WOT, no hard transients.
3. Capture: OCV duty R/L (`P0x03E/03F`, % = x/2.55), OCV current intake R/L (J42/J43, A = x × 0.032), cam
   advance/retard actuals (J29–J32) and, if patched, cam targets L22/L23; rpm, load, pedal (J33), coolant, IAT, DAM.
4. **Internal consistency check (passive, no hardware):** for a resistive-inductive coil, steady-state
   current ≈ duty × battery voltage / R. Log duty, current and battery voltage across the arms: the ratio
   `current / (duty × Vbatt)` must be constant. This tests proportionality (the "unity scale" half of the falsifier),
   not the absolute scale.
5. **Absolute scale (optional hardware):** clamp a DC-capable low-range current probe or a scope shunt around the
   OCV drive wire *without cutting it*, and compare to J42 at the same instants. Alternatively measure the coil
   resistance **with the key off** and predict current = duty × Vbatt / R. Not required for the first pass; do not
   back-probe or open the harness without care.

**A-B-A:** one variable = steady-state load (hence cam target): **A** = light steady cruise at cell 1, **B** =
slightly higher steady load at cell 2 (cam target changes), **A′** = back to cell 1. Same gear, speed band, coolant
and IAT; ≥ 3 repeats per arm; the effect on duty/current must exceed the A-arm spread, and revert in A′.

**Watch:** OCV current vs duty vs battery voltage; actual cam angle tracking the target (patched) or moving
smoothly; no current stuck at 0 or full scale; DAM/FLKC unchanged; lambda/fuel correction stable.

**OCV abort criteria:** common list above plus: cam actuals oscillating (hunting) beyond baseline; current reading
pegged at 0 or full-scale; any AVCS-related DTC; coolant outside range; unexpected knock (FBKC/FLKC or DAM drop).

## 5. Overlap — which sessions can be combined safely

| Session | Covers | Notes |
|---|---|---|
| **Session 1 — cold start (stationary)** | START S1 (first start) **+** TGV closed→open transition (Proc. B) **+** AVCS warm-up observation (10–15 s gate) **+** WUE decay | One cold soak = one capture; ≥ 3 mornings. Entirely stationary, no throttle. |
| **Session 2 — warm part-throttle steady cruise** | OCV current vs cam target **+** TGV blend ratio (Map Ratio, Proc. C) | Needs Session 1's warm-up gate satisfied; can follow Session 1 in the same trip. |
| **Session 3 — stationary key-off restart** | START S2 | Warm engine, key-off 10 min, restart. |
| **Session 4 — stationary stall-restart** | START S3 | Warm, stationary, empty lot. |

**Safe to chain in one trip:** Session 1 → (warm-up gate) → Session 2 → park → Session 3 → Session 4. Sessions 3
and 4 are stationary captures at the end of the trip.
**Do not combine:** Session 1's cold start with *any* driving in the same arm (breaks the cold-start single-variable
design); Session 4 (deliberate stall) with a recent high-load drive or any session needing the O2/AVCS gate
immediately after (wait for restabilisation); TGV Procedure A at key-on is harmless to combine with Session 1's
pre-start baseline.
The only scenario that cannot be repeated within one day is START S1 (needs a fresh cold soak).

## 6. Not covered / dependencies

- Cam-target channels (L22/L23), FBKC/FLKC, base timing, rail target and combustion mode need the **logging patch**
  (plan L1: stock round-trip first). Until then, D2 uses the stock channels; knock monitoring is coarse
  (J22/J23 raw, DAM J14).
- The START hypothesis depends on the static start-type decision (S2 pre-step). The TGV falsifier depends on the
  static duty-table decision. The OCV scale depends on the cam/OCV static descriptor trace (S0 resolver).
- The sensor ids marked † (`P0x03E`/`03F`, `P0x033`/`034`, TGV switches/map ratio) should be confirmed against the
  RomRaider/SSM definition for this ECU before the first session; the J42–J45 current channels are confirmed in the
  Jengacat logger definition.
