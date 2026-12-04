# LF79103P table map

Merged RomRaider definition tables for the 2017 USDM WRX 6MT calibration **LF79103P**.

Inheritance chain: `LF79103P` → `LF79100P` → `FA20DIT_BASE`.
LF79103P itself has no table overrides (checksum only); addresses come from LF79100P unless noted.
Source: `FA20DIT_RomRaider.xml` from [Jengacat/subaru-dit-defs](https://github.com/Jengacat/subaru-dit-defs) (beta).
This map is a read-only extract. The stock bin was not modified.

**Total tables:** 1539

## How to read this

- **Category** is the RomRaider path (`Parent//Child`).
- **Address** is `storageaddress` on the table (hex). Axis addresses, when the axis is a live ROM table rather than a static label, are in the axis columns.
- **Scaling** is the `Default` scaling when several exist; otherwise the first scaling in the definition.
- **Defined in / address from** show which `<rom>` block supplied the structure and the storage address.
- DTC switch tables pack two cells (Enabled, Fail-Safe) in one table; Fail-Safe is `skipCells+1` bytes after the listed address (92,288 bytes / `0x16880` on this ROM). The `mask` is the bit in a shared byte.
- **21 table(s)** use a `FA20DIT_BASE` address because LF79100P did not override them. All 21 were later **checked against the LF79103P image by disassembly** (table descriptors and code cross-references), and every address is correct for this bin. See [`FINDINGS.md`](FINDINGS.md), section 3.

## Undocumented calibration (not in the definitions)

Calibration words that the code reads but no definition names are listed in `data/undocumented_calibration.csv`
(address, layout, axes, descriptor, reader, stock values, role and evidence). They are **not** rows of this map, so
`tools/write_pipeline` cannot select them; treat them as keep-stock until a cluster confirms their role. Found so far:
the transient fuel film retention tables `0x3CFBB` (axes `0x3CFAB` / `0x3CFB3`), `0x3D00B`, `0x3CFFB`, the film-term
negative gain `0x3D040` and upper limit `0x3D050`, the film increment scale `0x3D090`, the engine displacement
`0x22BE2` used by the air-mass and load calculations, the gas-constant byte `0x333CC` and its parallel constant byte `0x333D0`, the gear-advice margins `0x3F906` / `0x3F908`, and the AT/CVT idle-gate flag byte `0x2ADE5` (`CAMPAIGN.md` §4.1, FILM / G-02 and D-34).

## Categories

- [Airflow & Engine Model//Airflow / Load Model](#airflow-engine-model-airflow-load-model) — 31 tables
- [Airflow & Engine Model//Exhaust & Temperature Models](#airflow-engine-model-exhaust-temperature-models) — 33 tables
- [AVCS (Cam Timing)//AVCS Control & Feedback](#avcs-cam-timing-avcs-control-feedback) — 58 tables
- [AVCS (Cam Timing)//Exhaust Targets](#avcs-cam-timing-exhaust-targets) — 13 tables
- [AVCS (Cam Timing)//Intake Targets](#avcs-cam-timing-intake-targets) — 13 tables
- [Boost Control//Boost Feedback & Compensations](#boost-control-boost-feedback-compensations) — 19 tables
- [Boost Control//Boost Targets](#boost-control-boost-targets) — 2 tables
- [Boost Control//Wastegate Duty](#boost-control-wastegate-duty) — 2 tables
- [Diagnostics & Switches//Calibration Switches](#diagnostics-switches-calibration-switches) — 10 tables
- [Diagnostics & Switches//DTC Switches](#diagnostics-switches-dtc-switches) — 228 tables
- [Diagnostics & Switches//Monitor Thresholds](#diagnostics-switches-monitor-thresholds) — 9 tables
- [EGR & TGV//EGR](#egr-tgv-egr) — 51 tables
- [EGR & TGV//TGV](#egr-tgv-tgv) — 20 tables
- [Fueling//Catalyst Heating & Stratified Start](#fueling-catalyst-heating-stratified-start) — 29 tables
- [Fueling//Closed Loop & Fuel Trims](#fueling-closed-loop-fuel-trims) — 31 tables
- [Fueling//Cranking & Start](#fueling-cranking-start) — 108 tables
- [Fueling//Decel Fuel Cut](#fueling-decel-fuel-cut) — 20 tables
- [Fueling//Evap Purge](#fueling-evap-purge) — 18 tables
- [Fueling//Injection Timing](#fueling-injection-timing) — 21 tables
- [Fueling//Injectors & Rail Pressure](#fueling-injectors-rail-pressure) — 49 tables
- [Fueling//Open Loop & Enrichment Targets](#fueling-open-loop-enrichment-targets) — 27 tables
- [Fueling//Transient Fueling](#fueling-transient-fueling) — 38 tables
- [Idle//Idle Airflow](#idle-idle-airflow) — 72 tables
- [Idle//Idle Control & Feedback](#idle-idle-control-feedback) — 17 tables
- [Idle//Idle Speed Targets](#idle-idle-speed-targets) — 39 tables
- [Ignition Timing//Base Timing](#ignition-timing-base-timing) — 7 tables
- [Ignition Timing//Idle & Closed-Pedal Timing](#ignition-timing-idle-closed-pedal-timing) — 23 tables
- [Ignition Timing//Knock Control](#ignition-timing-knock-control) — 52 tables
- [Ignition Timing//Knock Detection](#ignition-timing-knock-detection) — 57 tables
- [Ignition Timing//Retards & Transient Timing](#ignition-timing-retards-transient-timing) — 62 tables
- [Ignition Timing//Timing Compensations](#ignition-timing-timing-compensations) — 10 tables
- [Sensors](#sensors) — 34 tables
- [Torque & Throttle//Requested Torque](#torque-throttle-requested-torque) — 85 tables
- [Torque & Throttle//Throttle Control & Throttle Model](#torque-throttle-throttle-control-throttle-model) — 44 tables
- [Torque & Throttle//Torque Limits & Engine Protection](#torque-throttle-torque-limits-engine-protection) — 57 tables
- [Torque & Throttle//Torque Model](#torque-throttle-torque-model) — 53 tables
- [Vehicle Functions//Brake Override & VDC](#vehicle-functions-brake-override-vdc) — 10 tables
- [Vehicle Functions//CAN-side](#vehicle-functions-can-side) — 13 tables
- [Vehicle Functions//Cruise Control](#vehicle-functions-cruise-control) — 28 tables
- [Vehicle Functions//Radiator Fan, Charging & A/C](#vehicle-functions-radiator-fan-charging-a-c) — 46 tables

## Airflow & Engine Model//Airflow / Load Model

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Manifold Model Falling Transient Hysteresis | 2D | uint16 | 0x3486A | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Falling Transient Hysteresis (Neutral) | 2D | uint16 | 0x3482A | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Falling Transient Threshold | 2D | int16 | 0x346EA | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Falling Transient Threshold (Neutral) | 2D | int16 | 0x347EA | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Falling-MAP Initial Duration | 3D | uint8 | 0x3402A | 16×16 | s | x*0.01 | Manifold Pressure | Engine Speed |
| Manifold Model Falling-MAP Initial Duration (Neutral) | 3D | uint8 | 0x348AA | 4×4 | s | x*0.01 | Manifold Pressure | Engine Speed |
| Manifold Model Falling-MAP Initial Duration (TGV Closed) | 3D | uint8 | 0x33F2A | 16×16 | s | x*0.01 | Manifold Pressure | Engine Speed |
| Manifold Model Gain Multiplier (Falling MAP, Initial) | 3D | uint8 | 0x342AA | 16×16 | multiplier | x/128 | Manifold Pressure | Engine Speed |
| Manifold Model Gain Multiplier (Falling MAP, Initial, Neutral) | 3D | uint8 | 0x348CA | 4×4 | multiplier | x/128 | Manifold Pressure | Engine Speed |
| Manifold Model Gain Multiplier (Falling MAP, Initial, TGV Closed) | 3D | uint8 | 0x341AA | 16×16 | multiplier | x/128 | Manifold Pressure | Engine Speed |
| Manifold Model Gain Multiplier (Falling MAP, Recovery) | 3D | uint8 | 0x3452A | 16×16 | multiplier | x/128 | Manifold Pressure | Engine Speed |
| Manifold Model Gain Multiplier (Falling MAP, Recovery, Neutral) | 3D | uint8 | 0x348EA | 4×4 | multiplier | x/128 | Manifold Pressure | Engine Speed |
| Manifold Model Gain Multiplier (Falling MAP, Recovery, TGV Closed) | 3D | uint8 | 0x3442A | 16×16 | multiplier | x/128 | Manifold Pressure | Engine Speed |
| Manifold Model Rising Transient Gain Multiplier | 2D | uint8 | 0x333BC | —×16 | multiplier | x/128 |  | Engine Speed |
| Manifold Model Rising Transient Hysteresis | 2D | uint16 | 0x347AA | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Rising Transient Hysteresis (Neutral) | 2D | uint16 | 0x3476A | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Rising Transient Threshold | 2D | int16 | 0x346AA | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Rising Transient Threshold (Neutral) | 2D | int16 | 0x3472A | —×16 | psi | x/256*0.1450377 |  | Manifold Pressure |
| Manifold Model Start Correction MAF Gain | 2D | uint8 | 0x33EFA | —×16 | multiplier | x/64 |  | Coolant Temp |
| Manifold Model Start Correction RPM Threshold | 2D | uint8 | 0x33F0A | —×16 | RPM | x*6.25 |  | Coolant Temp at Start |
| Manifold Pressure Rate Span (RPM) | 2D | uint8 | 0x33E10 | —×10 | ms | x*10 |  | Engine Speed |
| Throttle Area from Throttle Position (Airflow Model) | 2D | uint16 | 0x3D478 | —×16 | mm^2 (effective throttle area) | x/20 |  | Throttle Opening |
| Throttle Flow Coefficient (Forward Flow) | 1D | int8 | 0x334B8 |  | coefficient | x/64 |  |  |
| Throttle Flow Coefficient (Reverse Flow) | 1D | int8 | 0x334B9 |  | coefficient | x/64 |  |  |
| Throttle Flow Curve (Area per RPM, MAP Fallback Model) | 2D | uint16 | 0x3D4B8 | —×32 | raw | x |  | Input |
| Throttle Flow Filter Weight | 2D | uint16 | 0x33498 | —×16 | fraction per 4 ms | x/65536 |  | Pressure Ratio |
| Throttle Flow Function | 2D | uint32 | 0x33418 | —×16 | flow function (x1.349) | x/4294967296 |  | Pressure Ratio |
| Throttle Flow Temperature Correction | 2D | uint16 | 0x334CA | —×16 | multiplier | 0.75+x/131072 |  | Temperature |
| Volumetric Efficiency (AVCS Not Ready) | 3D | uint16 | 0x33B04 | 16×22 | VE % | x/327.68 | Manifold Pressure | Engine Speed |
| Volumetric Efficiency (TGV Closed) | 3D | uint16 | 0x33584 | 16×22 | VE % | x/327.68 | Manifold Pressure | Engine Speed |
| Volumetric Efficiency (TGV Open) | 3D | uint16 | 0x33844 | 16×22 | VE % | x/327.68 | Manifold Pressure | Engine Speed |

## Airflow & Engine Model//Exhaust & Temperature Models

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| A/F Sensor Exhaust Model Condensate at Start | 3D | uint32 | 0x4CE64 | 16×16 | condensate (model units) | x | Intake Air Temp | Coolant Temp |
| A/F Sensor Exhaust Model Condensation Flow Factor | 2D | uint16 | 0x4D484 | —×16 | multiplier | x/256 |  | Airflow |
| A/F Sensor Exhaust Model Saturation Vapour Pressure | 2D | uint32 | 0x4D634 | —×16 | psia | x/8192*0.1450377 |  | Temperature |
| A/F Sensor Exhaust Temp Model Base | 3D | uint16 | 0x4D264 | 16×16 | degrees F | (x/32-50)*1.8+32 | Engine Load | Engine Speed |
| A/F Sensor Exhaust Temp Model Filter | 2D | uint16 | 0x4D674 | —×8 | fraction per pass | x/(65536+x) |  | Coolant Temp |
| A/F Sensor Exhaust Temp Model Hot Restart Factor (2D) | 3D | uint8 | 0x4D780 | 8×8 | multiplier | x/256 | Temperature Drop | Temperature |
| A/F Sensor Exhaust Temp Model Retard Factor | 2D | uint8 | 0x4D6E8 | —×16 | multiplier | (x+128)/256 |  | Timing Retard |
| A/F Sensor Exhaust Temp Model Timing Factor | 2D | uint16 | 0x4D464 | —×16 | multiplier | x/128 |  | Ignition Timing |
| Exhaust Temperature Estimate 2 Enrichment Adder | 3D | int16 | 0x1FF12 | 20×24 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Estimate 2 Filter (Falling) | 3D | uint8 | 0x13B56 | 12×16 | fraction per 80 ms | x/256 | Engine Load | Engine Speed |
| Exhaust Temperature Estimate 2 Filter (Rising) | 3D | uint8 | 0x13A96 | 12×16 | fraction per 80 ms | x/256 | Engine Load | Engine Speed |
| Exhaust Temperature Estimate 2 Map (Enriched) | 3D | uint16 | 0x13796 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Estimate 2 Map (No Enrichment) | 3D | uint16 | 0x13916 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Estimate 2 Map (Standstill High Load) | 3D | uint16 | 0x16598 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Estimate 2 Second Filter | 3D | uint8 | 0x136C4 | 12×16 | fraction per 80 ms | x/256 | Engine Load | Engine Speed |
| Exhaust Temperature Model Filter A (Falling) | 3D | uint8 | 0x19FB0 | 12×16 | fraction per 80 ms | x/256 | Engine Load | Engine Speed |
| Exhaust Temperature Model Filter A (Rising) | 3D | uint8 | 0x19E30 | 12×16 | fraction per 80 ms | x/256 | Engine Load | Engine Speed |
| Exhaust Temperature Model Filter B (Falling) | 3D | uint8 | 0x1A8E8 | 16×12 | fraction per 80 ms | x/256 | Multiplier | Airflow |
| Exhaust Temperature Model Filter B (Rising) | 3D | uint8 | 0x1A768 | 16×12 | fraction per 80 ms | x/256 | Multiplier | Airflow |
| Exhaust Temperature Model Fuel Cut Decay | 2D | uint16 | 0x1AC68 | —×12 | fraction per 80 ms | x/65536 |  | Airflow |
| Exhaust Temperature Model Fuel Cut Step | 3D | uint16 | 0x1A2E8 | 16×12 | exhaust model units | x | Multiplier | Airflow |
| Exhaust Temperature Model Map A (Enriched) | 3D | uint16 | 0x19B30 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map A (No Enrichment) | 3D | uint16 | 0x19CB0 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map A (Standstill High Load) | 3D | uint16 | 0x1A130 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map A Enrichment Adder | 3D | int16 | 0x202D2 | 20×24 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map B (Enriched) | 3D | uint16 | 0x1A468 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map B (No Enrichment) | 3D | uint16 | 0x1A5E8 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map B (Standstill High Load) | 3D | uint16 | 0x1AA68 | 12×16 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Map B Enrichment Adder | 3D | int16 | 0x20692 | 20×24 | exhaust model units | x | Engine Load | Engine Speed |
| Exhaust Temperature Model Retard Multiplier A (Enriched) | 2D | uint16 | 0x1ACD0 | —×16 | multiplier | x/256 |  | Timing Retard |
| Exhaust Temperature Model Retard Multiplier A (No Enrichment) | 2D | uint16 | 0x1ACF0 | —×16 | multiplier | x/256 |  | Timing Retard |
| Exhaust Temperature Model Retard Multiplier B (Enriched) | 2D | uint16 | 0x1AC80 | —×16 | multiplier | x/256 |  | Timing Retard |
| Exhaust Temperature Model Retard Multiplier B (No Enrichment) | 2D | uint16 | 0x1ACA0 | —×16 | multiplier | x/256 |  | Timing Retard |

## AVCS (Cam Timing)//AVCS Control & Feedback

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| AVCS Activation Delay After Start | 2D | uint16 | 0x4424A | —×16 | s | x*0.02 |  | Coolant Temp |
| AVCS Activation Delay After Start (Cam 2) | 2D | uint16 | 0x4424A | —×16 | s | x*0.02 |  | Coolant Temp |
| AVCS Activation Delay After Start (Second) | 2D | uint16 | 0x46548 | —×16 | s | x*0.02 |  | Coolant Temp |
| AVCS Activation Delay After Start (Second, Cam 2) | 2D | uint16 | 0x46548 | —×16 | s | x*0.02 |  | Coolant Temp |
| AVCS Barometric Blend | 2D | uint16 | 0x478F8 | —×16 | % A tables | x/655.35 |  | Barometric Pressure |
| AVCS Minimum Oil Temp (IAT at Start) | 2D | uint8 | 0x4426A | —×16 | degrees F | (x/1.6-40)*1.8+32 |  | Intake Air Temp |
| Exhaust AVCS Enable Delay After Start | 3D | uint16 | 0x465A2 | 6×4 | count | x | Oil Temp | Count |
| Exhaust AVCS Feedback Duty (Cam 1) | 3D | uint16 | 0x23466 | 9×13 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Exhaust AVCS Feedback Duty (Cam 2) | 3D | uint16 | 0x2336A | 9×13 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Exhaust AVCS Feedback Duty (Idle, Cam 1) | 3D | uint16 | 0x45D50 | 9×13 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Exhaust AVCS Feedback Duty (Idle, Cam 2) | 3D | uint16 | 0x45E8C | 9×13 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Exhaust AVCS Feedback Oil Factor (Idle, Negative Error) | 2D | uint8 | 0x45E5A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Idle, Negative Error, Cam 2) | 2D | uint8 | 0x45E5A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Idle, Positive Error) | 2D | uint8 | 0x45E4A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Idle, Positive Error, Cam 2) | 2D | uint8 | 0x45E4A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Normal, Negative Error) | 2D | uint8 | 0x45E6A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Normal, Negative Error, Cam 2) | 2D | uint8 | 0x45E6A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Normal, Positive Error) | 2D | uint8 | 0x45E3A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Feedback Oil Factor (Normal, Positive Error, Cam 2) | 2D | uint8 | 0x45E3A | —×16 | multiplier | x/128 |  | Oil Temp |
| Exhaust AVCS Minimum RPM (Oil Temp) | 2D | uint16 | 0x45C44 | —×7 | RPM | x*0.1953125 |  | Oil Temp |
| Exhaust AVCS OCV Adaptation Step (Cam 1) | 2D | uint16 | 0x46026 | —×13 | per 20 ms | x/32768 |  | OCV Current |
| Exhaust AVCS OCV Adaptation Step (Cam 2) | 2D | uint16 | 0x46080 | —×13 | per 20 ms | x/32768 |  | OCV Current |
| Exhaust AVCS OCV Battery Voltage Compensation | 2D | uint16 | 0x46040 | —×7 | multiplier | x/32768 |  | Battery Voltage (Filtered) |
| Exhaust AVCS OCV Coil Factor (Oil Temp) | 2D | uint16 | 0x46004 | —×4 | multiplier | x/32768 |  | Oil Temp |
| Exhaust AVCS OCV Coil Factor (Oil Temp, Settled) | 2D | uint16 | 0x45FFC | —×4 | multiplier | x/32768 |  | Oil Temp |
| Exhaust AVCS OCV Current Integral Step | 2D | int16 | 0x4600C | —×13 | per 20 ms | x/32768 |  | OCV Current |
| Exhaust AVCS OCV Expected Current | 2D | uint16 | 0x4604E | —×12 | A (inferred) | x/26214.4 |  | Duty |
| Exhaust AVCS Rate Feedback Duty (Cam 1) | 3D | uint16 | 0x4628A | 4×4 | % duty | x/327.68-100 | Cam Rate | Engine Speed |
| Exhaust AVCS Rate Feedback Duty (Cam 2) | 3D | uint16 | 0x4626A | 4×4 | % duty | x/327.68-100 | Cam Rate | Engine Speed |
| Exhaust OCV Base Duty (Cam 1, Legacy Path) | 2D | uint8 | 0x31C9C | —×21 | % duty | x*0.4 |  | Engine Speed |
| Exhaust OCV Base Duty (Cam 2, Legacy Path) | 2D | uint8 | 0x31CB1 | —×21 | % duty | x*0.4 |  | Engine Speed |
| High Pedal Entry Threshold | 2D | uint16 | 0x3EFF2 | —×4 | % | x/655.35 |  | Barometric Pressure |
| High Pedal Exit Threshold | 1D | uint16 | 0x3E69A |  | % | x/655.35 |  |  |
| High Pedal Tip-In Rate Threshold | 2D | uint16 | 0x3E61A | —×6 | % | x/655.35 |  | Accelerator Pedal |
| Intake AVCS Enable Delay After Start | 3D | uint16 | 0x465A2 | 6×4 | count | x | Oil Temp | Count |
| Intake AVCS Feedback Duty (Cam 1) | 3D | uint16 | 0x23268 | 9×12 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Intake AVCS Feedback Duty (Cam 2) | 3D | uint16 | 0x2317E | 9×12 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Intake AVCS Feedback Duty (Idle, Cam 1) | 3D | uint16 | 0x44E88 | 9×12 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Intake AVCS Feedback Duty (Idle, Cam 2) | 3D | uint16 | 0x44FB2 | 9×12 | % duty | x/327.68-100 | Cam Error | Engine Speed |
| Intake AVCS Feedback Oil Factor (Idle, Negative Error) | 2D | uint8 | 0x44F80 | —×16 | multiplier | x/128 |  | Oil Temp |
| Intake AVCS Feedback Oil Factor (Idle, Positive Error) | 2D | uint8 | 0x44F70 | —×16 | multiplier | x/128 |  | Oil Temp |
| Intake AVCS Feedback Oil Factor (Normal, Negative Error) | 2D | uint8 | 0x44F90 | —×16 | multiplier | x/128 |  | Oil Temp |
| Intake AVCS Feedback Oil Factor (Normal, Positive Error) | 2D | uint8 | 0x44F60 | —×16 | multiplier | x/128 |  | Oil Temp |
| Intake AVCS Fixed Duty Minimum Oil Temp (IAT at Start) | 2D | uint8 | 0x46516 | —×16 | degrees F | (x/1.6-40)*1.8+32 |  | Intake Air Temp |
| Intake AVCS Fixed Duty Window After Start | 2D | uint16 | 0x46526 | —×16 | s | x*0.02 |  | Coolant Temp |
| Intake AVCS Minimum RPM (Oil Temp) | 2D | uint16 | 0x44D68 | —×7 | RPM | x*0.1953125 |  | Oil Temp |
| Intake AVCS OCV Adaptation Step (Cam 1) | 2D | uint16 | 0x4513A | —×13 | per 20 ms | x/32768 |  | OCV Current |
| Intake AVCS OCV Adaptation Step (Cam 2) | 2D | uint16 | 0x45194 | —×13 | per 20 ms | x/32768 |  | OCV Current |
| Intake AVCS OCV Battery Voltage Compensation | 2D | uint16 | 0x45154 | —×7 | multiplier | x/32768 |  | Battery Voltage (Filtered) |
| Intake AVCS OCV Coil Factor (Oil Temp) | 2D | uint16 | 0x45118 | —×4 | multiplier | x/32768 |  | Oil Temp |
| Intake AVCS OCV Coil Factor (Oil Temp, Settled) | 2D | uint16 | 0x45110 | —×4 | multiplier | x/32768 |  | Oil Temp |
| Intake AVCS OCV Current Integral Step | 2D | int16 | 0x45120 | —×13 | per 20 ms | x/32768 |  | OCV Current |
| Intake AVCS OCV Expected Current | 2D | uint16 | 0x45162 | —×12 | A (inferred) | x/26214.4 |  | Duty |
| Intake AVCS Rate Feedback Duty (Cam 1) | 3D | uint16 | 0x4624A | 4×4 | % duty | x/327.68-100 | Cam Rate | Engine Speed |
| Intake AVCS Rate Feedback Duty (Cam 2) | 3D | uint16 | 0x4622A | 4×4 | % duty | x/327.68-100 | Cam Rate | Engine Speed |
| Intake AVCS Rate Feedback Oil Factor | 2D | uint8 | 0x462CA | —×16 | multiplier | x/128 |  | Oil Temp |
| Intake OCV Base Duty (Cam 1, Legacy Path) | 2D | uint8 | 0x2F000 | —×21 | % duty | x*0.4 |  | Engine Speed |
| Intake OCV Base Duty (Cam 2, Legacy Path) | 2D | uint8 | 0x2F015 | —×21 | % duty | x*0.4 |  | Engine Speed |

## AVCS (Cam Timing)//Exhaust Targets

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Exhaust Cam Coolant Factor | 2D | uint8 | 0x45C14 | —×16 | multiplier | x/128 |  | Coolant Temp |
| Exhaust Cam Coolant Offset 2A (High Pedal, Altitude) | 3D | int16 | 0x48A38 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Coolant Offset 2B (High Pedal, Sea Level) | 3D | int16 | 0x487F8 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Coolant Offset 3A (TGV Closed, Altitude) | 3D | int16 | 0x485B8 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Coolant Offset 3B | 3D | int16 | 0x48378 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Coolant Offset A (Altitude) | 3D | int16 | 0x476B8 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Coolant Offset B (Sea Level) | 3D | int16 | 0x45994 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Target 1A (TGV Open, Normal, Altitude) | 3D | int16 | 0x47238 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Target 1B (TGV Open, Normal, Sea Level) | 3D | int16 | 0x45514 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Target 2A (TGV Open, High Pedal, Altitude) | 3D | int16 | 0x47478 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Target 2B (TGV Open, High Pedal, Sea Level) | 3D | int16 | 0x45754 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Target 3A (TGV Closed, Altitude) | 3D | int16 | 0x46FF8 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |
| Exhaust Cam Target 3B (TGV Closed, Sea Level) | 3D | int16 | 0x452D4 | 16×18 | deg retard | x*180/65536 | Engine Load | Engine Speed |

## AVCS (Cam Timing)//Intake Targets

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Intake Cam Coolant Factor | 2D | uint8 | 0x44CF0 | —×16 | multiplier | x/128 |  | Coolant Temp |
| Intake Cam Coolant Offset 2A (High Pedal, Altitude) | 3D | int16 | 0x47BF8 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Coolant Offset 2B (High Pedal, Sea Level) | 3D | int16 | 0x47978 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Coolant Offset 3A (TGV Closed, Altitude) | 3D | int16 | 0x480F8 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Coolant Offset 3B | 3D | int16 | 0x47E78 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Coolant Offset A (Altitude) | 3D | int16 | 0x46D78 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Coolant Offset B (Sea Level) | 3D | int16 | 0x44A70 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Target 1A (TGV Open, Normal, Altitude) | 3D | int16 | 0x46878 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Target 1B (TGV Open, Normal, Sea Level) | 3D | int16 | 0x44570 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Target 2A (TGV Open, High Pedal, Altitude) | 3D | int16 | 0x46AF8 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Target 2B (TGV Open, High Pedal, Sea Level) | 3D | int16 | 0x447F0 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Target 3A (TGV Closed, Altitude) | 3D | int16 | 0x465F8 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |
| Intake Cam Target 3B (TGV Closed, Sea Level) | 3D | int16 | 0x442F0 | 16×20 | deg advance | x*180/65536 | Engine Load | Engine Speed |

## Boost Control//Boost Feedback & Compensations

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Boost Feedback Activation Threshold | 2D | int16 | 0x31BB2 | —×16 | psi | x/256*0.1450377 |  | Engine Speed |
| Boost Feedback Minimum RPM | 1D | uint16 | 0x31362 |  | RPM | x*0.1953125 |  |  |
| Boost Integral Maximum | 1D | int16 | 0x3135C |  | WGDC % | x/256 |  |  |
| Boost Integral Minimum | 1D | int16 | 0x3135A |  | WGDC % | x/256 |  |  |
| Boost Integral Negative IAT Gain | 2D | uint8 | 0x3139C | —×16 | multiplier | x/128 |  | Intake Air Temp (F): -40.6, -22.6, -4.6, 13.4, 31.4, 49.3, 67.3, 85.3, 103.3, 121.3, 139.2, 157.2, 175.2, 193.2, 211.2, 229.1 |
| Boost Integral Positive Error Deadband | 1D | int16 | 0x31356 |  | psi | x/256*0.1450377 |  |  |
| Boost Integral Positive IAT Gain | 2D | uint8 | 0x313AC | —×16 | multiplier | x/128 |  | Intake Air Temp (F): -40.6, -22.6, -4.6, 13.4, 31.4, 49.3, 67.3, 85.3, 103.3, 121.3, 139.2, 157.2, 175.2, 193.2, 211.2, 229.1 |
| Boost Integral Step (Negative Error) | 2D | int16 | 0x313CC | —×9 | WGDC % per 20 ms | x/256 |  | Boost Error |
| Boost Integral Step (Positive Error) | 2D | int16 | 0x313DE | —×9 | WGDC % per 20 ms | x/256 |  | Boost Error |
| Boost Proportional | 2D | int16 | 0x313F0 | —×9 | WGDC % | x/256 |  | Boost Error |
| Boost Proportional IAT Gain | 2D | uint8 | 0x313BC | —×16 | multiplier | x/128 |  | Intake Air Temp (F): -40.6, -22.6, -4.6, 13.4, 31.4, 49.3, 67.3, 85.3, 103.3, 121.3, 139.2, 157.2, 175.2, 193.2, 211.2, 229.1 |
| Low-DAM Boost Cut Arming Count | 1D | uint8 | 0x31408 |  | cells | x |  |  |
| Low-DAM Boost Cut Cell Threshold | 1D | int16 | 0x3140C |  | degrees (FLKC) | x/256*0.3515625 |  |  |
| Low-DAM Boost Cut DAM Release | 1D | uint8 | 0x3140A |  | DAM | x/16 |  |  |
| Low-DAM Boost Cut DAM Threshold | 1D | uint8 | 0x31409 |  | DAM | x/16 |  |  |
| Target Boost Baro Compensation | 3D | uint8 | 0x31AC8 | 8×9 | multiplier | x/128 | Barometric Pressure | Engine Speed |
| Target Boost IAT Compensation | 2D | uint8 | 0x31431 | —×16 | multiplier | x/128 |  | Intake Air Temp (F): -40.6, -22.6, -4.6, 13.4, 31.4, 49.3, 67.3, 85.3, 103.3, 121.3, 139.2, 157.2, 175.2, 193.2, 211.2, 229.1 |
| Wastegate Duty Baro Compensation | 3D | uint8 | 0x3180E | 10×9 | multiplier | x/128 | Barometric Pressure | Engine Speed |
| Wastegate Duty IAT Compensation | 2D | uint8 | 0x31330 | —×16 | multiplier | x/128 |  | Intake Air Temp (F): -40.6, -22.6, -4.6, 13.4, 31.4, 49.3, 67.3, 85.3, 103.3, 121.3, 139.2, 157.2, 175.2, 193.2, 211.2, 229.1 |

## Boost Control//Boost Targets

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Boost Limit | 2D | uint8 | 0x31B10 | —×19 | psi (gauge) | (x+13.297-101.325)*0.1450377 |  | Engine Speed |
| Target Boost | 3D | uint16 | 0x31868 | 16×19 | psi (gauge) | ((x+3404)/256-101.325)*0.1450377 | Target Torque | Engine Speed |

## Boost Control//Wastegate Duty

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Wastegate Duty Initial | 3D | uint16 | 0x31456 | 14×17 | WGDC % | x/256 | Target Torque | Engine Speed |
| Wastegate Duty Maximum | 3D | uint16 | 0x31632 | 14×17 | WGDC % | x/256 | Target Torque | Engine Speed |

## Diagnostics & Switches//Calibration Switches

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Base Timing: Pedal-Released Tables Enable | BitwiseSwitch | bit | 0x1071E |  |  |  |  | bit 0: Enabled |
| EGR Enable | BitwiseSwitch | bit | 0x37C0A |  |  |  |  | bit 5: Enabled |
| Multi-Injection Allowed During High-Pedal Latch 1 | BitwiseSwitch | bit | 0x31CF5 |  |  |  |  | bit 0: Allowed |
| Multi-Injection Allowed During High-Pedal Latch 2 | BitwiseSwitch | bit | 0x31CF5 |  |  |  |  | bit 1: Allowed |
| Multi-Injection Allowed During High-Pedal Latch 3 | BitwiseSwitch | bit | 0x31CF5 |  |  |  |  | bit 2: Allowed |
| Open Loop Fueling: Use Alternate Map | BitwiseSwitch | bit | 0x37C0E |  |  |  |  | bit 4: Alternate map |
| Target Torque Rise: Enable Path B | BitwiseSwitch | bit | 0x2A800 |  |  |  |  | bit 6: Path B enabled |
| Transmission Coding: Automatic/CVT | BitwiseSwitch | bit | 0x37C08 |  |  |  |  | bit 1: Automatic/CVT |
| Transmission Coding: From Input Port | BitwiseSwitch | bit | 0x37C0A |  |  |  |  | bit 6: From input port |
| VE: Use AVCS-Not-Ready Table | BitwiseSwitch | bit | 0x3491C |  |  |  |  | bit 0: Enabled |

## Diagnostics & Switches//DTC Switches

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| (P000A) Intake Camshaft Position Slow Response (Bank 1) | 3D mask=01 | uint8 | 0x4CAC4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P000A |
| (P000B) Exhaust Camshaft Position Slow Response (Bank 1) | 3D mask=02 | uint8 | 0x4CAC4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P000B |
| (P000C) Intake Camshaft Position Slow Response (Bank 2) | 3D mask=04 | uint8 | 0x4CAC4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P000C |
| (P000D) Exhaust Camshaft Position Slow Response (Bank 2) | 3D mask=08 | uint8 | 0x4CAC4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P000D |
| (P0010) Intake Camshaft Position Actuator Circuit (Bank 1) | 3D mask=01 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0010 |
| (P0011) Intake Camshaft Timing Over-Advanced or System Performance (Bank 1) | 3D mask=04 | uint8 | 0x4CA7C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0011 |
| (P0013) Exhaust Camshaft Position Actuator Circuit (Bank 1) | 3D mask=04 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0013 |
| (P0014) Exhaust Camshaft Timing Over-Advanced or System Performance (Bank 1) | 3D mask=02 | uint8 | 0x4CAAB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0014 |
| (P0016) Crankshaft/Camshaft Position Correlation (Bank 1 Sensor A) | 3D mask=80 | uint8 | 0x4CAA9 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0016 |
| (P0017) Crankshaft/Camshaft Position Correlation (Bank 1 Sensor B) | 3D mask=80 | uint8 | 0x4CAAC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0017 |
| (P0018) Crankshaft/Camshaft Position Correlation (Bank 2 Sensor A) | 3D mask=40 | uint8 | 0x4CAA9 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0018 |
| (P0019) Crankshaft/Camshaft Position Correlation (Bank 2 Sensor B) | 3D mask=40 | uint8 | 0x4CAAC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0019 |
| (P0020) Intake Camshaft Position Actuator Circuit (Bank 2) | 3D mask=02 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0020 |
| (P0021) Intake Camshaft Timing Over-Advanced or System Performance (Bank 2) | 3D mask=08 | uint8 | 0x4CA7C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0021 |
| (P0023) Exhaust Camshaft Position Actuator Circuit (Bank 2) | 3D mask=08 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0023 |
| (P0024) Exhaust Camshaft Timing Over-Advanced or System Performance (Bank 2) | 3D mask=01 | uint8 | 0x4CAAB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0024 |
| (P0030) HO2S Heater Control Circuit (Bank 1 Sensor 1) | 3D mask=20 | uint8 | 0x4CA98 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0030 |
| (P0031) HO2S Heater Control Circuit Low (Bank 1 Sensor 1) | 3D mask=80 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0031 |
| (P0032) HO2S Heater Control Circuit High (Bank 1 Sensor 1) | 3D mask=20 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0032 |
| (P0037) HO2S Heater Control Circuit Low (Bank 1 Sensor 2) | 3D mask=40 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0037 |
| (P0038) HO2S Heater Control Circuit High (Bank 1 Sensor 2) | 3D mask=10 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0038 |
| (P0068) MAP/MAF - Throttle Position Correlation | 3D mask=08 | uint8 | 0x4CA97 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0068 |
| (P0071) Ambient Air Temperature Sensor Range/Performance | 3D mask=04 | uint8 | 0x4CAD1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0071 |
| (P0072) Ambient Air Temperature Sensor Circuit Low | 3D mask=01 | uint8 | 0x4CAD1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0072 |
| (P0073) Ambient Air Temperature Sensor Circuit High | 3D mask=02 | uint8 | 0x4CAD1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0073 |
| (P0087) Fuel Rail/System Pressure Too Low | 3D mask=01 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0087 |
| (P0088) Fuel Rail/System Pressure Too High | 3D mask=02 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0088 |
| (P0096) Intake Air Temperature Sensor 2 Circuit Range/Performance | 3D mask=10 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0096 |
| (P0097) Intake Air Temperature Sensor 2 Circuit Low | 3D mask=01 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0097 |
| (P0098) Intake Air Temperature Sensor 2 Circuit High | 3D mask=02 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0098 |
| (P0101) Mass Air Flow Circuit Range/Performance | 3D mask=80 | uint8 | 0x4CA97 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0101 |
| (P0102) Mass Air Flow Circuit Low | 3D mask=01 | uint8 | 0x4CA71 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0102 |
| (P0103) Mass Air Flow Circuit High | 3D mask=02 | uint8 | 0x4CA71 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0103 |
| (P0107) Manifold Absolute Pressure Circuit Low | 3D mask=10 | uint8 | 0x4CA87 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0107 |
| (P0108) Manifold Absolute Pressure Circuit High | 3D mask=20 | uint8 | 0x4CA87 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0108 |
| (P0111) Intake Air Temperature Sensor 1 Circuit Range/Performance | 3D mask=04 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0111 |
| (P0112) Intake Air Temperature Sensor 1 Circuit Low | 3D mask=01 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0112 |
| (P0113) Intake Air Temperature Sensor 1 Circuit High | 3D mask=02 | uint8 | 0x4CA86 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0113 |
| (P0116) Engine Coolant Temperature Circuit Range/Performance | 3D mask=40 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0116 |
| (P0117) Engine Coolant Temperature Circuit Low | 3D mask=01 | uint8 | 0x4CA73 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0117 |
| (P0118) Engine Coolant Temperature Circuit High | 3D mask=02 | uint8 | 0x4CA73 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0118 |
| (P0122) Throttle Position Sensor A Circuit Low | 3D mask=10 | uint8 | 0x4CA72 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0122 |
| (P0123) Throttle Position Sensor A Circuit High | 3D mask=20 | uint8 | 0x4CA72 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0123 |
| (P0125) Insufficient Coolant Temperature for Closed Loop Fuel Control | 3D mask=08 | uint8 | 0x4CA73 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0125 |
| (P0128) Coolant Thermostat (Below Regulating Temperature) | 3D mask=01 | uint8 | 0x4CA8A | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0128 |
| (P0130) O2 Sensor Circuit (Bank 1 Sensor 1) | 3D mask=80 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0130 |
| (P0131) O2 Sensor Circuit Low Voltage (Bank 1 Sensor 1) | 3D mask=04 | uint8 | 0x4CA85 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0131 |
| (P0132) O2 Sensor Circuit High Voltage (Bank 1 Sensor 1) | 3D mask=10 | uint8 | 0x4CA85 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0132 |
| (P0133) O2 Sensor Circuit Slow Response (Bank 1 Sensor 1) | 3D mask=01 | uint8 | 0x4CA81 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0133 |
| (P0134) O2 Sensor Circuit No Activity Detected (Bank 1 Sensor 1) | 3D mask=02 | uint8 | 0x4CA98 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0134 |
| (P0137) O2 Sensor Circuit Low Voltage (Bank 1 Sensor 2) | 3D mask=01 | uint8 | 0x4CA85 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0137 |
| (P0138) O2 Sensor Circuit High Voltage (Bank 1 Sensor 2) | 3D mask=40 | uint8 | 0x4CA85 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0138 |
| (P013A) O2 Sensor Slow Response - Rich to Lean (Bank 1 Sensor 2) | 3D mask=80 | uint8 | 0x4CABF | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P013A |
| (P013B) O2 Sensor Slow Response - Lean to Rich (Bank 1 Sensor 2) | 3D mask=40 | uint8 | 0x4CABF | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P013B |
| (P013E) O2 Sensor Delayed Response - Rich to Lean (Bank 1 Sensor 2) | 3D mask=08 | uint8 | 0x4CABF | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P013E |
| (P013F) O2 Sensor Delayed Response - Lean to Rich (Bank 1 Sensor 2) | 3D mask=04 | uint8 | 0x4CABF | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P013F |
| (P0141) O2 Sensor Heater Circuit (Bank 1 Sensor 2) | 3D mask=20 | uint8 | 0x4CA80 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0141 |
| (P014C) O2 Sensor Slow Response - Rich to Lean (Bank 1 Sensor 1) | 3D mask=80 | uint8 | 0x4CABC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P014C |
| (P014D) O2 Sensor Slow Response - Lean to Rich (Bank 1 Sensor 1) | 3D mask=40 | uint8 | 0x4CABC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P014D |
| (P015A) O2 Sensor Delayed Response - Rich to Lean (Bank 1 Sensor 1) | 3D mask=08 | uint8 | 0x4CABC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P015A |
| (P015B) O2 Sensor Delayed Response - Lean to Rich (Bank 1 Sensor 1) | 3D mask=04 | uint8 | 0x4CABC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P015B |
| (P0171) System Too Lean (Bank 1) | 3D mask=40 | uint8 | 0x4CA82 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0171 |
| (P0172) System Too Rich (Bank 1) | 3D mask=80 | uint8 | 0x4CA82 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0172 |
| (P0191) Fuel Rail Pressure Sensor A Circuit Range/Performance | 3D mask=80 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0191 |
| (P0192) Fuel Rail Pressure Sensor A Circuit Low | 3D mask=01 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0192 |
| (P0193) Fuel Rail Pressure Sensor A Circuit High | 3D mask=02 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0193 |
| (P0196) Engine Oil Temperature Sensor Range/Performance | 3D mask=40 | uint8 | 0x4CAA1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0196 |
| (P0197) Engine Oil Temperature Sensor Low | 3D mask=01 | uint8 | 0x4CAA0 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0197 |
| (P0198) Engine Oil Temperature Sensor High | 3D mask=80 | uint8 | 0x4CAA1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0198 |
| (P0222) Throttle Position Sensor B Circuit Low | 3D mask=01 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0222 |
| (P0223) Throttle Position Sensor B Circuit High | 3D mask=02 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0223 |
| (P0230) Fuel Pump Primary Circuit | 3D mask=02 | uint8 | 0x4CA97 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0230 |
| (P023F) manufacturer-specific / not named | 3D mask=40 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P023F |
| (P0244) Turbocharger Wastegate Solenoid A Range/Performance | 3D mask=08 | uint8 | 0x4CA8C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0244 |
| (P0245) Turbocharger Wastegate Solenoid A Low | 3D mask=01 | uint8 | 0x4CA8C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0245 |
| (P0246) Turbocharger Wastegate Solenoid A High | 3D mask=02 | uint8 | 0x4CA8C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0246 |
| (P0300) Random/Multiple Cylinder Misfire Detected | 3D mask=80 | uint8 | 0x4CAC8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0300 |
| (P0301) Cylinder 1 Misfire Detected | 3D mask=01 | uint8 | 0x4CA83 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0301 |
| (P0302) Cylinder 2 Misfire Detected | 3D mask=02 | uint8 | 0x4CA83 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0302 |
| (P0303) Cylinder 3 Misfire Detected | 3D mask=04 | uint8 | 0x4CA83 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0303 |
| (P0304) Cylinder 4 Misfire Detected | 3D mask=08 | uint8 | 0x4CA83 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0304 |
| (P0327) Knock Sensor 1 Circuit Low (Bank 1) | 3D mask=04 | uint8 | 0x4CA72 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0327 |
| (P0328) Knock Sensor 1 Circuit High (Bank 1) | 3D mask=08 | uint8 | 0x4CA72 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0328 |
| (P0332) Knock Sensor 2 Circuit Low (Bank 2) | 3D mask=40 | uint8 | 0x4CA71 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0332 |
| (P0333) Knock Sensor 2 Circuit High (Bank 2) | 3D mask=80 | uint8 | 0x4CA71 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0333 |
| (P0335) Crankshaft Position Sensor A Circuit | 3D mask=01 | uint8 | 0x4CA70 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0335 |
| (P0336) Crankshaft Position Sensor A Circuit Range/Performance | 3D mask=04 | uint8 | 0x4CA70 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0336 |
| (P0340) Camshaft Position Sensor A Circuit (Bank 1) | 3D mask=10 | uint8 | 0x4CA9E | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0340 |
| (P0341) Camshaft Position Sensor A Circuit Range/Performance (Bank 1) | 3D mask=40 | uint8 | 0x4CAC8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0341 |
| (P0345) Camshaft Position Sensor A Circuit (Bank 2) | 3D mask=08 | uint8 | 0x4CA9E | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0345 |
| (P0346) Camshaft Position Sensor A Circuit Range/Performance (Bank 2) | 3D mask=20 | uint8 | 0x4CAC8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0346 |
| (P0351) Ignition Coil A Primary/Secondary Circuit | 3D mask=20 | uint8 | 0x4CAC3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0351 |
| (P0352) Ignition Coil B Primary/Secondary Circuit | 3D mask=10 | uint8 | 0x4CAC3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0352 |
| (P0353) Ignition Coil C Primary/Secondary Circuit | 3D mask=08 | uint8 | 0x4CAC3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0353 |
| (P0354) Ignition Coil D Primary/Secondary Circuit | 3D mask=04 | uint8 | 0x4CAC3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0354 |
| (P0365) Camshaft Position Sensor B Circuit (Bank 1) | 3D mask=04 | uint8 | 0x4CA9E | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0365 |
| (P0366) Camshaft Position Sensor B Circuit Range/Performance (Bank 1) | 3D mask=10 | uint8 | 0x4CAC8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0366 |
| (P0390) Camshaft Position Sensor B Circuit (Bank 2) | 3D mask=02 | uint8 | 0x4CA9E | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0390 |
| (P0391) Camshaft Position Sensor B Circuit Range/Performance (Bank 2) | 3D mask=08 | uint8 | 0x4CAC8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0391 |
| (P0400) Exhaust Gas Recirculation Flow | 3D mask=10 | uint8 | 0x4CA82 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0400 |
| (P0403) Exhaust Gas Recirculation Control Circuit | 3D mask=04 | uint8 | 0x4CAC8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0403 |
| (P0420) Catalyst System Efficiency Below Threshold (Bank 1) | 3D mask=01 | uint8 | 0x4CA82 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0420 |
| (P0441) Evaporative Emission System Incorrect Purge Flow | 3D mask=20 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0441 |
| (P0451) Evaporative Emission System Pressure Sensor Range/Performance | 3D mask=10 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0451 |
| (P0452) Evaporative Emission System Pressure Sensor Low | 3D mask=80 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0452 |
| (P0453) Evaporative Emission System Pressure Sensor High | 3D mask=40 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0453 |
| (P0455) Evaporative Emission System Leak Detected (Large Leak) | 3D mask=08 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0455 |
| (P0456) Evaporative Emission System Leak Detected (Very Small Leak) | 3D mask=08 | uint8 | 0x4CA82 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0456 |
| (P0458) Evaporative Emission System Purge Control Valve Circuit Low | 3D mask=40 | uint8 | 0x4CA7C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0458 |
| (P0459) Evaporative Emission System Purge Control Valve Circuit High | 3D mask=80 | uint8 | 0x4CA7C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0459 |
| (P0461) Fuel Level Sensor A Circuit Range/Performance | 3D mask=40 | uint8 | 0x4CA73 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0461 |
| (P0462) Fuel Level Sensor A Circuit Low | 3D mask=10 | uint8 | 0x4CA73 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0462 |
| (P0463) Fuel Level Sensor A Circuit High | 3D mask=20 | uint8 | 0x4CA73 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0463 |
| (P04AC) Evaporative Emission System Purge Control Valve 'B' Circuit Low | 3D mask=08 | uint8 | 0x4CAC9 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P04AC |
| (P04AD) Evaporative Emission System Purge Control Valve 'B' Circuit High | 3D mask=10 | uint8 | 0x4CAC9 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P04AD |
| (P04AF) Evaporative Emission System Purge Control Valve 'B' Stuck Closed | 3D mask=01 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P04AF |
| (P04DB) Crankcase Ventilation System Disconnected | 3D mask=80 | uint8 | 0x4CAC9 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P04DB |
| (P04F0) Evaporative Emission System High Pressure Purge Line Performance | 3D mask=20 | uint8 | 0x4CAAB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P04F0 |
| (P0500) Vehicle Speed Sensor A [slot 12] | 3D mask=10 | uint8 | 0x4CA71 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0500 |
| (P0500) Vehicle Speed Sensor A [slot 779] | 3D mask=08 | uint8 | 0x4CAD1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0500 |
| (P0506) Idle Control System RPM Lower Than Expected | 3D mask=08 | uint8 | 0x4CA7A | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0506 |
| (P0507) Idle Control System RPM Higher Than Expected | 3D mask=10 | uint8 | 0x4CA7A | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0507 |
| (P050A) Cold Start Idle Air Control System Performance | 3D mask=02 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P050A |
| (P050B) Cold Start Ignition Timing Performance | 3D mask=01 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P050B |
| (P050E) Cold Start Engine Exhaust Temperature Too Low | 3D mask=04 | uint8 | 0x4CAAC | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P050E |
| (P0512) Starter Request Circuit | 3D mask=01 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0512 |
| (P0557) Brake Booster Pressure Sensor Circuit Low | 3D mask=40 | uint8 | 0x4CAC4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0557 |
| (P0558) Brake Booster Pressure Sensor Circuit High | 3D mask=20 | uint8 | 0x4CAC4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0558 |
| (P0560) System Voltage | 3D mask=20 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0560 |
| (P0562) System Voltage Low | 3D mask=40 | uint8 | 0x4CA8B | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0562 |
| (P0563) System Voltage High | 3D mask=80 | uint8 | 0x4CA8B | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0563 |
| (P0604) Internal Control Module RAM Error | 3D mask=40 | uint8 | 0x4CA70 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0604 |
| (P0605) Internal Control Module ROM Error | 3D mask=20 | uint8 | 0x4CA9E | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0605 |
| (P0606) Control Module Processor | 3D mask=40 | uint8 | 0x4CAC7 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0606 |
| (P060A) Internal Control Module Monitoring Processor Performance | 3D mask=10 | uint8 | 0x4CAC7 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P060A |
| (P060B) Internal Control Module A/D Processing Performance | 3D mask=08 | uint8 | 0x4CAC7 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P060B |
| (P0616) Starter Relay Circuit Low | 3D mask=02 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0616 |
| (P0617) Starter Relay Circuit High | 3D mask=04 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0617 |
| (P0627) Fuel Pump A Control Circuit/Open | 3D mask=08 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0627 |
| (P0628) Fuel Pump A Control Circuit Low | 3D mask=10 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0628 |
| (P0629) Fuel Pump A Control Circuit High | 3D mask=20 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0629 |
| (P062D) Fuel Injector Driver Circuit Performance (Bank 1) | 3D mask=04 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P062D |
| (P062F) Internal Control Module EEPROM Error | 3D mask=04 | uint8 | 0x4CAC7 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P062F |
| (P0685) ECM/PCM Power Relay Control Circuit/Open | 3D mask=10 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0685 |
| (P0700) Transmission Control System (MIL Request) | 3D mask=80 | uint8 | 0x4CAA0 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0700 |
| (P081A) Starter Disable Circuit Low | 3D mask=80 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P081A |
| (P0851) Park/Neutral Switch Input Circuit Low | 3D mask=08 | uint8 | 0x4CA76 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0851 |
| (P0852) Park/Neutral Switch Input Circuit High | 3D mask=80 | uint8 | 0x4CA76 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P0852 |
| (P1134) manufacturer-specific / not named | 3D mask=20 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1134 |
| (P113A) manufacturer-specific / not named | 3D mask=80 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P113A |
| (P1160) manufacturer-specific / not named | 3D mask=04 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1160 |
| (P1191) manufacturer-specific / not named | 3D mask=04 | uint8 | 0x4CAD5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1191 |
| (P1261) manufacturer-specific / not named | 3D mask=08 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1261 |
| (P1262) manufacturer-specific / not named | 3D mask=10 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1262 |
| (P1263) manufacturer-specific / not named | 3D mask=20 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1263 |
| (P1264) manufacturer-specific / not named | 3D mask=40 | uint8 | 0x4CAD4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1264 |
| (P1449) manufacturer-specific / not named | 3D mask=04 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1449 |
| (P1451) manufacturer-specific / not named | 3D mask=02 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1451 |
| (P1458) manufacturer-specific / not named | 3D mask=40 | uint8 | 0x4CAAB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1458 |
| (P1459) manufacturer-specific / not named | 3D mask=80 | uint8 | 0x4CAAB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1459 |
| (P1492) manufacturer-specific / not named | 3D mask=01 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1492 |
| (P1493) manufacturer-specific / not named | 3D mask=02 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1493 |
| (P1494) manufacturer-specific / not named | 3D mask=04 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1494 |
| (P1495) manufacturer-specific / not named | 3D mask=08 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1495 |
| (P1496) manufacturer-specific / not named | 3D mask=10 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1496 |
| (P1497) manufacturer-specific / not named | 3D mask=20 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1497 |
| (P1498) manufacturer-specific / not named | 3D mask=40 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1498 |
| (P1499) manufacturer-specific / not named | 3D mask=80 | uint8 | 0x4CA78 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P1499 |
| (P2004) Intake Manifold Runner Control Stuck Open (Bank 1) | 3D mask=01 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2004 |
| (P2005) Intake Manifold Runner Control Stuck Open (Bank 2) | 3D mask=04 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2005 |
| (P2006) Intake Manifold Runner Control Stuck Closed (Bank 1) | 3D mask=02 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2006 |
| (P2007) Intake Manifold Runner Control Stuck Closed (Bank 2) | 3D mask=08 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2007 |
| (P2009) Intake Manifold Runner Control Circuit Low (Bank 1) | 3D mask=10 | uint8 | 0x4CAA5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2009 |
| (P2012) Intake Manifold Runner Control Circuit Low (Bank 2) | 3D mask=20 | uint8 | 0x4CAA5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2012 |
| (P2016) Intake Manifold Runner Position Sensor/Switch Circuit Low (Bank 1) | 3D mask=01 | uint8 | 0x4CAA5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2016 |
| (P2017) Intake Manifold Runner Position Sensor/Switch Circuit High (Bank 1) | 3D mask=02 | uint8 | 0x4CAA5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2017 |
| (P2021) Intake Manifold Runner Position Sensor/Switch Circuit Low (Bank 2) | 3D mask=04 | uint8 | 0x4CAA5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2021 |
| (P2022) Intake Manifold Runner Position Sensor/Switch Circuit High (Bank 2) | 3D mask=08 | uint8 | 0x4CAA5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2022 |
| (P2088) A Camshaft Position Actuator Control Circuit Low (Bank 1) | 3D mask=80 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2088 |
| (P2089) A Camshaft Position Actuator Control Circuit High (Bank 1) | 3D mask=40 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2089 |
| (P2090) B Camshaft Position Actuator Control Circuit Low (Bank 1) | 3D mask=08 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2090 |
| (P2091) B Camshaft Position Actuator Control Circuit High (Bank 1) | 3D mask=04 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2091 |
| (P2092) A Camshaft Position Actuator Control Circuit Low (Bank 2) | 3D mask=20 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2092 |
| (P2093) A Camshaft Position Actuator Control Circuit High (Bank 2) | 3D mask=10 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2093 |
| (P2094) B Camshaft Position Actuator Control Circuit Low (Bank 2) | 3D mask=02 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2094 |
| (P2095) B Camshaft Position Actuator Control Circuit High (Bank 2) | 3D mask=01 | uint8 | 0x4CA9F | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2095 |
| (P2096) Post Catalyst Fuel Trim System Too Lean (Bank 1) | 3D mask=40 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2096 |
| (P2097) Post Catalyst Fuel Trim System Too Rich (Bank 1) | 3D mask=80 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2097 |
| (P2101) Throttle Actuator Control Motor Circuit Range/Performance | 3D mask=20 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2101 |
| (P2102) Throttle Actuator Control Motor Circuit Low | 3D mask=08 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2102 |
| (P2103) Throttle Actuator Control Motor Circuit High | 3D mask=10 | uint8 | 0x4CA9C | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2103 |
| (P2109) Throttle/Pedal Position Sensor A Minimum Stop Performance | 3D mask=01 | uint8 | 0x4CA9B | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2109 |
| (P2119) Throttle Actuator Control Throttle Body Range/Performance | 3D mask=80 | uint8 | 0x4CAC7 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2119 |
| (P2122) Throttle/Pedal Position Sensor/Switch D Circuit Low | 3D mask=10 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2122 |
| (P2123) Throttle/Pedal Position Sensor/Switch D Circuit High | 3D mask=20 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2123 |
| (P2127) Throttle/Pedal Position Sensor/Switch E Circuit Low | 3D mask=04 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2127 |
| (P2128) Throttle/Pedal Position Sensor/Switch E Circuit High | 3D mask=08 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2128 |
| (P2135) Throttle/Pedal Position Sensor/Switch A/B Voltage Correlation | 3D mask=40 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2135 |
| (P2138) Throttle/Pedal Position Sensor/Switch D/E Voltage Correlation | 3D mask=02 | uint8 | 0x4CA9D | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2138 |
| (P2146) Fuel Injector Group A Supply Voltage Circuit/Open | 3D mask=40 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2146 |
| (P2158) Vehicle Speed Sensor B | 3D mask=10 | uint8 | 0x4CAD1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2158 |
| (P2195) O2 Sensor Signal Biased/Stuck Lean (Bank 1 Sensor 1) | 3D mask=10 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2195 |
| (P2196) O2 Sensor Signal Biased/Stuck Rich (Bank 1 Sensor 1) | 3D mask=08 | uint8 | 0x4CAC5 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2196 |
| (P219A) Bank 1 Air-Fuel Ratio Imbalance | 3D mask=80 | uint8 | 0x4CABD | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P219A |
| (P2227) Barometric Pressure Sensor A Circuit Range/Performance | 3D mask=10 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2227 |
| (P2228) Barometric Pressure Sensor A Circuit Low | 3D mask=80 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2228 |
| (P2229) Barometric Pressure Sensor A Circuit High | 3D mask=40 | uint8 | 0x4CAA4 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2229 |
| (P2270) O2 Sensor Signal Biased/Stuck Lean (Bank 1 Sensor 2) | 3D mask=40 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2270 |
| (P2271) O2 Sensor Signal Biased/Stuck Rich (Bank 1 Sensor 2) | 3D mask=80 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2271 |
| (P2401) Evaporative Emission System Leak Detection Pump Control Circuit Low | 3D mask=20 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2401 |
| (P2402) Evaporative Emission System Leak Detection Pump Control Circuit High | 3D mask=40 | uint8 | 0x4CABE | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2402 |
| (P2404) Evaporative Emission System Leak Detection Pump Sense Circuit Range/Performance | 3D mask=20 | uint8 | 0x4CABE | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2404 |
| (P2419) Evaporative Emission System Switching Valve Control Circuit Low | 3D mask=10 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2419 |
| (P2420) Evaporative Emission System Switching Valve Control Circuit High | 3D mask=08 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2420 |
| (P2530) Ignition Switch Run Position Circuit | 3D mask=01 | uint8 | 0x4CAC9 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2530 |
| (P2610) ECM/PCM Internal Engine Off Timer Performance | 3D mask=04 | uint8 | 0x4CABB | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2610 |
| (P2627) O2 Sensor Pumping Current Trim Circuit/Open (Bank 1 Sensor 1) | 3D mask=04 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2627 |
| (P2628) O2 Sensor Pumping Current Trim Circuit Low (Bank 1 Sensor 1) | 3D mask=08 | uint8 | 0x4CAD6 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2628 |
| (P2A01) O2 Sensor Circuit Range/Performance (Bank 1 Sensor 2) | 3D mask=20 | uint8 | 0x4CAD3 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | P2A01 |
| (U0073) Control Module Communication Bus Off | 3D mask=40 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0073 |
| (U0101) Lost Communication with TCM | 3D mask=08 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0101 |
| (U0122) Lost Communication with Vehicle Dynamics Control Module | 3D mask=20 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0122 |
| (U0140) Lost Communication with Body Control Module | 3D mask=02 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0140 |
| (U0155) Lost Communication with Instrument Panel Cluster Control Module | 3D mask=08 | uint8 | 0x4CAC1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0155 |
| (U0402) Invalid Data Received from TCM | 3D mask=04 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0402 |
| (U0416) Invalid Data Received from Vehicle Dynamics Control Module | 3D mask=10 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0416 |
| (U0422) Invalid Data Received from Body Control Module | 3D mask=01 | uint8 | 0x4CAB8 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0422 |
| (U0423) Invalid Data Received from Instrument Panel Control Module | 3D mask=04 | uint8 | 0x4CAC1 | 2×1 | 1 = yes, 0 = no | x | DTC Enabled \| Triggers Fail-Safe: Enabled, Fail-Safe | U0423 |

## Diagnostics & Switches//Monitor Thresholds

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| A/F Imbalance Monitor Crank Roughness Threshold 1 | 3D | uint16 | 0x4EB54 | 16×16 | crank roughness (ECU units) | x | Engine Load | Engine Speed |
| A/F Imbalance Monitor Crank Roughness Threshold 2 | 3D | uint16 | 0x4E754 | 16×16 | crank roughness (ECU units) | x | Engine Load | Engine Speed |
| A/F Imbalance Monitor Swing Threshold 1 | 3D | uint32 | 0x4E354 | 8×8 | lambda per pass | x/8192 | Engine Load | Engine Speed |
| A/F Imbalance Monitor Swing Threshold 2 | 3D | uint32 | 0x4E454 | 8×8 | lambda per pass | x/8192 | Engine Load | Engine Speed |
| Cold Start Timing Monitor Band (Coolant) | 2D | int8 | 0x5649A | —×16 | degrees | x/2 |  | Coolant Temp |
| P0087 Rail Pressure Deviation Limit | 1D | uint16 | 0x62BC8 |  | psi | x*0.0884730 |  |  |
| P0087 Rail Pressure Low Limit | 2D | uint16 | 0x62BCC | —×16 | psi | x*0.0884730 |  | Engine Speed |
| P0088 Rail Pressure Deviation Limit | 1D | uint16 | 0x62BCA |  | psi | x*0.0884730 |  |  |
| P0088 Rail Pressure High Limit | 1D | uint16 | 0x62BB8 |  | psi | x*0.0884730 |  |  |

## EGR & TGV//EGR

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| EGR Active Threshold | 1D | uint8 | 0x350C1 |  | % EGR | x/12.8 |  |  |
| EGR Active Threshold Hysteresis | 1D | uint8 | 0x350C0 |  | % EGR | x/12.8 |  |  |
| EGR Coolant Timing Adjustment (TGV Closed) | 3D | uint8 | 0x390B0 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Coolant Timing Adjustment Coolant Multiplier | 2D | uint8 | 0x39370 | —×16 | multiplier | x/255 |  | Coolant Temp |
| EGR Enable Battery Voltage Minimum | 1D | uint8 | 0x34931 |  | V | x/12.8 |  |  |
| EGR Enable Coolant Maximum | 1D | uint8 | 0x34924 |  | degrees F | (x-50)*1.8+32 |  |  |
| EGR Enable Coolant Minimum | 1D | uint8 | 0x34922 |  | degrees F | (x-50)*1.8+32 |  |  |
| EGR Enable Exhaust Pressure Margin | 1D | uint8 | 0x3511D |  | psi | x*0.1450377 |  |  |
| EGR Enable Intake Air Temp Minimum | 1D | uint8 | 0x35CED |  | degrees F | (x-50)*1.8+32 |  |  |
| EGR Enable Load Maximum | 1D | uint8 | 0x3511C |  | g/rev | x*0.012929 |  |  |
| EGR Enable Load Minimum | 1D | uint8 | 0x3492E |  | g/rev | x*0.012929 |  |  |
| EGR Enable Minimum Air after Start | 2D | uint32 | 0x35B3C | —×16 | accumulated air (ECU units) | x |  | Coolant Temp |
| EGR Enable RPM Maximum | 1D | uint16 | 0x3492A |  | RPM | x*0.1953125 |  |  |
| EGR Enable RPM Minimum | 1D | uint16 | 0x34926 |  | RPM | x*0.1953125 |  |  |
| EGR Enable Vehicle Speed Minimum | 1D | uint8 | 0x35286 |  | km/h | x |  |  |
| EGR Target Flow Coolant Multiplier | 3D | uint8 | 0x350C4 | 8×8 | multiplier | x/128 | Engine Load | Coolant Temp |
| EGR Target Rate (Alternate, TGV Closed) | 3D | uint8 | 0x34ABA | 16×16 | % EGR | x/6.4 | Input | Engine Speed |
| EGR Target Rate (Alternate, TGV Closed, Multi-Injection) | 3D | uint8 | 0x353F4 | 16×16 | % EGR | x/6.4 | Input | Engine Speed |
| EGR Target Rate (Alternate, TGV Open) | 3D | uint8 | 0x349BA | 16×16 | % EGR | x/6.4 | Input | Engine Speed |
| EGR Target Rate (Alternate, TGV Open, Multi-Injection) | 3D | uint8 | 0x352F4 | 16×16 | % EGR | x/6.4 | Input | Engine Speed |
| EGR Target Rate (TGV Closed) | 3D | uint8 | 0x34CBA | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate (TGV Closed, Multi-Injection) | 3D | uint8 | 0x355F4 | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate (TGV Open) | 3D | uint8 | 0x34BBA | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate (TGV Open, Multi-Injection) | 3D | uint8 | 0x354F4 | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate Coolant Multiplier | 2D | uint8 | 0x35144 | —×16 | multiplier | x/255 |  | Coolant Temp |
| EGR Target Rate DAM Multiplier | 2D | uint16 | 0x35292 | —×10 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| EGR Target Rate Maximum | 1D | uint8 | 0x34932 |  | % EGR | x/6.4 |  |  |
| EGR Target Rate Reduction Multiplier | 3D | uint8 | 0x35156 | 16×16 | multiplier | x/255 | Engine Load | Engine Speed |
| EGR Target Rate Tip-Out Limit (TGV Closed) | 3D | uint8 | 0x358FA | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate Tip-Out Limit (TGV Closed, Multi-Injection) | 3D | uint8 | 0x359FA | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate Tip-Out Limit (TGV Open) | 3D | uint8 | 0x356FA | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Target Rate Tip-Out Limit (TGV Open, Multi-Injection) | 3D | uint8 | 0x357FA | 16×16 | % EGR | x/6.4 | Engine Load | Engine Speed |
| EGR Timing Advance (Multi-Injection, TGV Closed) | 3D | uint8 | 0x3A318 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance (Multi-Injection, TGV Open) | 3D | uint8 | 0x3A5D8 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance (TGV Closed) | 3D | uint8 | 0x38DD0 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance (TGV Open) | 3D | uint8 | 0x38F30 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance DAM Term (Multi-Injection, TGV Closed) | 3D | uint8 | 0x3A478 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance DAM Term (Multi-Injection, TGV Open) | 3D | uint8 | 0x3A738 | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance DAM Term (TGV Closed) | 3D | uint8 | 0x2AACE | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance DAM Term (TGV Open) | 3D | uint8 | 0x2AC2E | 16×22 | degrees | (x-128)/2 | Engine Load | Engine Speed |
| EGR Timing Advance DAM Term Weight | 2D | uint16 | 0x2AABA | —×10 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| EGR Timing Advance DAM Term Weight (Multi-Injection) | 2D | uint16 | 0x2AABA | —×10 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| EGR Tip-Out Limit Duration | 2D | uint16 | 0x35B0A | —×8 | s | x*0.01 |  | Pressure |
| EGR Upstream Pressure Baro Adder | 3D | uint8 | 0x35BBC | 16×16 | psi | x*0.096684 | Engine Load | Engine Speed |
| EGR Upstream Pressure Baro Adder Multiplier | 2D | int16 | 0x35B9C | —×16 | multiplier | x/128 |  | Barometric Pressure |
| EGR Upstream Pressure Estimate | 3D | uint8 | 0x34F9A | 16×16 | psia | x*0.096684 | Engine Load | Engine Speed |
| EGR Valve Feedback Integral Maximum | 1D | int16 | 0x350BC |  | steps | x/128 |  |  |
| EGR Valve Feedback Integral Minimum | 1D | int16 | 0x350BA |  | steps | x/128 |  |  |
| EGR Valve Flow Feedback Integral Step | 2D | int16 | 0x350AA | —×8 | steps per 10 ms | x/16384 |  | EGR Flow |
| EGR Valve Flow Model | 3D | uint16 | 0x34DEA | 16×12 | g/s | x/1500 | EGR Valve Position | EGR Valve Pressure Difference |
| EGR Valve Position from Target Flow | 2D | uint16 | 0x3495A | —×16 | steps | x/128 |  | EGR Flow |

## EGR & TGV//TGV

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| TGV Air Quantity Maximum (Enter) | 1D | uint16 | 0x40502 |  | g/s | x/300 |  |  |
| TGV Air Quantity Maximum (Exit) | 1D | uint16 | 0x40500 |  | g/s | x/300 |  |  |
| TGV Close Delay | 2D | uint16 | 0x404EC | —×8 | s | x*0.01 |  | Vehicle Speed |
| TGV Coolant Minimum | 1D | uint16 | 0x404FC |  | degrees F | (x/409.6-40)*1.8+32 |  |  |
| TGV Coolant Minimum (Warm-Up Fallback) | 1D | uint16 | 0x404FE |  | degrees F | (x/409.6-40)*1.8+32 |  |  |
| TGV Drive Duty (Closing) | 2D | uint8 | 0x4048A | —×8 | % duty | x*0.4 |  | TGV Position |
| TGV Drive Duty (Opening) | 2D | uint8 | 0x40482 | —×8 | % duty | x*0.4 |  | TGV Position |
| TGV IAT Threshold | 2D | uint16 | 0x4050E | —×8 | degrees F | (x/409.6-40)*1.8+32 |  | Vehicle Speed |
| TGV Motor Duty Compensation | 3D | uint16 | 0x4040A | 4×8 | multiplier | x/16384 | Battery Voltage | Coolant Temp |
| TGV Open Fraction from Position (Closing) | 2D | uint16 | 0x404C0 | —×6 | % open | x/655.35 |  | Voltage |
| TGV Open Fraction from Position (Opening) | 2D | uint16 | 0x404B4 | —×6 | % open | x/655.35 |  | Voltage |
| TGV Torque Threshold Enter (Drive Mode 2, Sport) | 2D | uint16 | 0x405DE | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Enter (Drive Mode 3, Intelligent) | 2D | uint16 | 0x4055E | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Enter (Drive Modes 1/4, Default/Sport Sharp) | 2D | uint16 | 0x4059E | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Enter (Start Modes) | 2D | uint16 | 0x40624 | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Exit (Drive Mode 2, Sport) | 2D | uint16 | 0x405BE | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Exit (Drive Mode 3, Intelligent) | 2D | uint16 | 0x4053E | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Exit (Drive Modes 1/4, Default/Sport Sharp) | 2D | uint16 | 0x4057E | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Exit (Start Modes) | 2D | uint16 | 0x40604 | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| TGV Torque Threshold Offset | 3D | uint16 | 0x28E26 | 8×8 | ft-lb | (x/80-200)*0.7375621 | FFF88AE6 (unidentified) | Engine Speed |

## Fueling//Catalyst Heating & Stratified Start

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Catalyst Heating Coolant Maximum | 1D | uint8 | 0x31DC2 |  | degrees F | (x-50)*1.8+32 |  |  |
| Catalyst Heating Coolant Minimum | 1D | uint8 | 0x31DC3 |  | degrees F | (x-50)*1.8+32 |  |  |
| Catalyst Heating Injection Angle | 3D | int16 | 0x12786 | 16×8 | deg BTDC | 720-x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Injection Angle 2 | 2D | int16 | 0x12886 | —×16 | deg BTDC (neg = ATDC) | -x/2 |  | Spark Angle |
| Catalyst Heating Maximum Time | 1D | uint16 | 0x31DD4 |  | s | x*0.01 |  |  |
| Catalyst Heating Phase 2 Exit Threshold (Neutral Switch Off) | 2D | uint8 | 0x31D9A | —×16 | % torque from spark | x/2.56 |  | Coolant Temp |
| Catalyst Heating Phase 2 Exit Threshold (Neutral Switch On) | 2D | uint8 | 0x32758 | —×16 | % torque from spark | x/2.56 |  | Coolant Temp |
| Catalyst Heating Phase 2 Injection Angle (TGV Closed) | 3D | int16 | 0x1F28A | 16×8 | deg BTDC | 720-x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle (TGV Closed, AT/CVT Coding) | 3D | int16 | 0x2136A | 16×8 | deg BTDC | 720-x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle (TGV Normal) | 3D | int16 | 0x1266C | 16×8 | deg BTDC | 720-x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle (TGV Normal, AT/CVT Coding) | 3D | int16 | 0x2146A | 16×8 | deg BTDC | 720-x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Adder (TGV Closed) | 3D | int16 | 0x1F18A | 16×8 | deg later | x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Adder (TGV Normal) | 3D | int16 | 0x15020 | 16×8 | deg later | x/2 | Spark Angle | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Base (TGV Closed) | 3D | int16 | 0x1EA0A | 16×16 | deg BTDC | 720-x/2 | Coolant Temp | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Base (TGV Normal) | 3D | int16 | 0x12454 | 16×16 | deg BTDC | 720-x/2 | Coolant Temp | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Base Adder (TGV Closed) | 3D | int16 | 0x1F08A | 8×16 | deg later | x/2 | Engine Load | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Base Adder (TGV Normal) | 3D | int16 | 0x14EB8 | 8×16 | deg later | x/2 | Engine Load | Engine Speed |
| Catalyst Heating Phase 2 Injection Angle Base Spark Adder (TGV Closed) | 3D | int8 | 0x1EC0A | 16×16 | deg later | x/2 | Coolant Temp | Spark Angle |
| Catalyst Heating Phase 2 Injection Angle Base Spark Adder (TGV Normal) | 3D | int8 | 0x16497 | 16×16 | deg later | x/2 | Coolant Temp | Spark Angle |
| Catalyst Heating Phase 2 Maximum Time | 2D | uint16 | 0x32768 | —×16 | s | x*0.01 |  | Coolant Temp |
| Catalyst Heating Rail Pressure Minimum | 1D | uint16 | 0x31DC6 |  | psi | x*0.0884730 |  |  |
| Catalyst Heating Readiness Idle Stability Time | 3D | uint16 | 0x31D1A | 8×8 | s | x*0.01 | RPM Difference | RPM Change |
| Catalyst Heating Second Injection Share | 1D | uint8 | 0x32754 |  | % of fuel | x/2.56 |  |  |
| Catalyst Heating Spark Retard | 2D | uint8 | 0x21DBE | —×8 | degrees retard | x/2 |  | Requested Spark Torque Share |
| Catalyst Heating Spark Retard (Phase 2) | 2D | uint8 | 0x38248 | —×16 | degrees retard | x/2 |  | Requested Spark Torque Share |
| Spark Angle Before Running (Coolant) | 2D | int8 | 0x21D88 | —×16 | degrees BTDC | x/2 |  | Coolant Temp |
| Start Split Injection Second Share | 3D | uint8 | 0x32714 | 8×8 | % of fuel | x/2.56 | Coolant Temp | Engine Speed |
| Start Split Injection Second Share (Idle) | 3D | uint8 | 0x326D3 | 8×8 | % of fuel | x/2.56 | Coolant Temp | Engine Speed |
| Start Split Injection Second Share (Idle, Alternate) | 3D | uint8 | 0x33234 | 8×8 | % of fuel | x/2.56 | Coolant Temp | Engine Speed |

## Fueling//Closed Loop & Fuel Trims

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Closed Loop Integral Error Shaping (Cold, Negative Error) | 2D | int16 | 0x567A0 | —×16 | % (equivalence ratio) | x/327.68 |  | Closed Loop Error |
| Closed Loop Integral Error Shaping (Cold, Positive Error) | 2D | int16 | 0x56760 | —×16 | % (equivalence ratio) | x/327.68 |  | Closed Loop Error |
| Closed Loop Integral Error Shaping (Idle, Negative Error) | 2D | int16 | 0x56720 | —×16 | % (equivalence ratio) | x/327.68 |  | Closed Loop Error |
| Closed Loop Integral Error Shaping (Idle, Positive Error) | 2D | int16 | 0x56700 | —×16 | % (equivalence ratio) | x/327.68 |  | Closed Loop Error |
| Closed Loop Integral Error Shaping (Warm, Negative Error) | 2D | int16 | 0x56780 | —×16 | % (equivalence ratio) | x/327.68 |  | Closed Loop Error |
| Closed Loop Integral Error Shaping (Warm, Positive Error) | 2D | int16 | 0x56740 | —×16 | % (equivalence ratio) | x/327.68 |  | Closed Loop Error |
| Closed Loop Integral Gain (Negative Error) | 3D | uint8 | 0x566C0 | 8×8 | gain | x | Engine Load | Engine Speed |
| Closed Loop Integral Gain (Positive Error) | 3D | uint8 | 0x56680 | 8×8 | gain | x | Engine Load | Engine Speed |
| Closed Loop Learning Averaging Passes | 3D | uint16 | 0x364E6 | 8×8 | s | x*0.02 | Engine Load | Engine Speed |
| Closed Loop Learning Step | 2D | uint16 | 0x56538 | —×8 | % fuel per update | x/655.36 |  | Fuel Correction |
| Closed Loop Minimum Target | 1D | uint16 | 0x36B8E |  | AFR (gasoline) | x/43194*14.7 |  |  |
| Closed Loop Target (Catalyst Monitor Active) | 3D | uint16 | 0x56A14 | 16×17 | AFR (gasoline) | x/43194*14.7 | Engine Load | Engine Speed |
| Closed Loop Target (TGVs Closed, EGR Active) | 3D | uint16 | 0x56814 | 16×16 | AFR (gasoline) | x/43194*14.7 | Engine Load | Engine Speed |
| Closed Loop Target (TGVs Closed, EGR Off) | 3D | uint16 | 0x362D6 | 16×16 | AFR (gasoline) | x/43194*14.7 | Engine Load | Engine Speed |
| Closed Loop Target (TGVs Open, EGR Active) | 3D | uint16 | 0x36566 | 16×16 | AFR (gasoline) | x/43194*14.7 | Engine Load | Engine Speed |
| Closed Loop Target (TGVs Open, EGR Off) | 3D | uint16 | 0x36766 | 16×16 | AFR (gasoline) | x/43194*14.7 | Engine Load | Engine Speed |
| Closed Loop Target Cold-Start Trim (TGVs Closed) | 3D | uint16 | 0x377F4 | 16×16 | AFR change | (x-32768)/43194*14.7 | Accumulated Air | Coolant Temp |
| Closed Loop Target Cold-Start Trim (TGVs Open) | 3D | uint16 | 0x36E40 | 16×16 | AFR change | (x-32768)/43194*14.7 | Accumulated Air | Coolant Temp |
| Closed Loop Target Lean Limit (TGVs Closed, Normal Mode) | 3D | uint16 | 0x37532 | 8×16 | AFR change | (x-32768)/43194*14.7 | Engine Load | Coolant Temp |
| Closed Loop Target Lean Limit (TGVs Closed, Other Modes) | 3D | uint16 | 0x3698E | 8×16 | AFR change | (x-32768)/43194*14.7 | Engine Load | Coolant Temp |
| Closed Loop Target Lean Limit (TGVs Open, Normal Mode) | 3D | uint16 | 0x37632 | 8×16 | AFR change | (x-32768)/43194*14.7 | Engine Load | Coolant Temp |
| Closed Loop Target Lean Limit (TGVs Open, Other Modes) | 3D | uint16 | 0x36A8E | 8×16 | AFR change | (x-32768)/43194*14.7 | Engine Load | Coolant Temp |
| Closed Loop Target Override | 3D | uint16 | 0x36BB0 | 16×16 | AFR (gasoline) | 14.7*32768/x | Engine Load | Engine Speed |
| LTFT Coolant Scaling (Negative) | 2D | uint8 | 0x56567 | —×16 | multiplier | x/128 |  | Coolant Temp |
| LTFT Coolant Scaling (Positive) | 2D | uint8 | 0x56557 | —×16 | multiplier | x/128 |  | Coolant Temp |
| LTFT Floor (Restricted) | 1D | uint8 | 0x56555 |  | % trim | (x-128)/2.56 |  |  |
| LTFT Load Range Boundary 1 | 1D | uint8 | 0x564DA |  | g/rev | x*0.012929 |  |  |
| LTFT Load Range Boundary 2 | 1D | uint8 | 0x564DB |  | g/rev | x*0.012929 |  |  |
| LTFT Load Range Boundary 3 | 1D | uint8 | 0x564DC |  | g/rev | x*0.012929 |  |  |
| LTFT Load Range Boundary 4 | 1D | uint8 | 0x564DD |  | g/rev | x*0.012929 |  |  |
| LTFT RPM Range Boundary | 1D | uint16 | 0x56550 |  | RPM | x*0.1953125 |  |  |

## Fueling//Cranking & Start

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| After-Start Enrichment 1 (TGV Closed) | 3D | uint16 | 0x1E88A | 16×4 | % enrichment | x/2.56 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment 1 (TGV Open) | 3D | uint16 | 0x1EE4A | 16×4 | % enrichment | x/2.56 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment 2 (TGV Closed) | 3D | uint16 | 0x1E90A | 16×4 | % enrichment | x/2.56 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment 2 (TGV Open) | 3D | uint16 | 0x1EECA | 16×4 | % enrichment | x/2.56 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment 3 (TGV Closed) | 3D | uint16 | 0x1E98A | 16×4 | % enrichment | x/2.56 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment 3 (TGV Open) | 3D | uint16 | 0x1EF4A | 16×4 | % enrichment | x/2.56 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment Coolant Multiplier (Repeat Start) | 2D | uint8 | 0x12104 | —×16 | multiplier | x/128 |  | Coolant Temp |
| After-Start Enrichment Decay 1 (TGV Closed) | 3D | uint8 | 0x1ED8A | 16×4 | s (fade length) | x*0.16 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment Decay 1 (TGV Open) | 3D | uint8 | 0x1EFCA | 16×4 | s (fade length) | x*0.16 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment Decay 2 (TGV Closed) | 3D | uint8 | 0x1EDCA | 16×4 | s (fade length) | x*0.16 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment Decay 2 (TGV Open) | 3D | uint8 | 0x1F00A | 16×4 | s (fade length) | x*0.16 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment Decay 3 (TGV Closed) | 3D | uint8 | 0x1EE0A | 16×4 | s (fade length) | x*0.16 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment Decay 3 (TGV Open) | 3D | uint8 | 0x1F04A | 16×4 | s (fade length) | x*0.16 | Coolant Temp | Start Type FFF8A6E7 |
| After-Start Enrichment RPM Multiplier | 2D | uint8 | 0x120E4 | —×16 | multiplier | x/128 |  | Engine Speed |
| Cranking Fuel (First Attempt) | 2D | uint16 | 0x1211C | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel (Repeat Attempt) | 2D | uint16 | 0x16918 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel (Repeat Attempt, Special Start) | 2D | uint16 | 0x16938 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel (Stall Window, First Attempt) | 2D | uint16 | 0x1213C | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel (Stall Window, Repeat Attempt) | 2D | uint16 | 0x16958 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel (Stall Window, Repeat Attempt, Special Start) | 2D | uint16 | 0x16978 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Barometric Multiplier | 2D | uint8 | 0x2A86B | —×16 | multiplier | x/256 |  | Barometric Pressure |
| Cranking Fuel Base (Unused Routine) | 2D | uint16 | 0x1645E | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Coolant Multiplier (Restart after Key-Off) | 2D | uint8 | 0x151BA | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Coolant Multiplier (Restart after Stall) | 2D | uint8 | 0x151CA | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Coolant Multiplier (Special Start) | 2D | uint8 | 0x167C8 | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Coolant Multiplier (Unused Routine, Restart after Key-Off) | 2D | uint8 | 0x163DD | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Coolant Multiplier (Unused Routine, Restart after Stall) | 2D | uint8 | 0x163ED | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Coolant Multiplier (Unused Routine, Special Start) | 2D | uint8 | 0x16B68 | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Decay (First Attempt) | 2D | uint16 | 0x14C68 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Decay (Repeat Attempt) | 2D | uint16 | 0x14C88 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Decay (Stall Window, First Attempt) | 2D | uint16 | 0x14CA8 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Decay (Stall Window, Repeat Attempt) | 2D | uint16 | 0x14CC8 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Decay (Unused Routine) | 2D | uint16 | 0x163FE | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay (Unused Routine, Repeat Crank) | 2D | uint16 | 0x1641E | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (First Start) | 2D | uint16 | 0x167D8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Restart after Key-Off) | 2D | uint16 | 0x167F8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Restart after Stall) | 2D | uint16 | 0x16818 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Special Start) | 2D | uint16 | 0x16838 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Special Start, Initial) | 2D | uint16 | 0x16858 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Stall Window, First Start) | 2D | uint16 | 0x16878 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Stall Window, Restart after Key-Off) | 2D | uint16 | 0x16898 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Stall Window, Restart after Stall) | 2D | uint16 | 0x168B8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Stall Window, Special Start) | 2D | uint16 | 0x168D8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Decay by Start Type (Stall Window, Special Start, Initial) | 2D | uint16 | 0x168F8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Pedal Multiplier | 2D | uint8 | 0x128C6 | —×16 | x (relative to 32) | x/32 |  | Accelerator Pedal |
| Cranking Fuel Pedal Multiplier (Special Start) | 2D | uint8 | 0x16B78 | —×16 | x (relative to 32) | x/32 |  | Accelerator Pedal |
| Cranking Fuel RPM Multiplier (TGV Closed) | 3D | uint8 | 0x12A52 | 16×9 | multiplier | x/255 | Coolant Temp | Engine Speed |
| Cranking Fuel RPM Multiplier (TGV Open) | 3D | uint8 | 0x12AE2 | 16×9 | multiplier | x/255 | Coolant Temp | Engine Speed |
| Cranking Fuel RPM Multiplier (Unused Routine) | 3D | uint8 | 0x1634C | 16×9 | multiplier | x/255 | Coolant Temp | Engine Speed |
| Cranking Fuel Secondary (First Attempt) | 2D | uint16 | 0x2A82A | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Secondary (Repeat Attempt) | 2D | uint16 | 0x16AE8 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Secondary (Repeat Attempt, Special Start) | 2D | uint16 | 0x16B08 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Secondary (Stall Window, First Attempt) | 2D | uint16 | 0x2A84A | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Secondary (Stall Window, Repeat Attempt) | 2D | uint16 | 0x16B28 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Secondary (Stall Window, Repeat Attempt, Special Start) | 2D | uint16 | 0x16B48 | —×16 | ms | x*0.008 |  | Coolant Temp |
| Cranking Fuel Secondary Coolant Multiplier (Restart after Key-Off) | 2D | uint8 | 0x1519A | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Secondary Coolant Multiplier (Restart after Stall) | 2D | uint8 | 0x151AA | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Secondary Coolant Multiplier (Special Start) | 2D | uint8 | 0x16998 | —×16 | multiplier | x/255 |  | Coolant Temp |
| Cranking Fuel Secondary Decay (First Attempt) | 2D | uint16 | 0x14BE8 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Secondary Decay (Repeat Attempt) | 2D | uint16 | 0x14C08 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Secondary Decay (Stall Window, First Attempt) | 2D | uint16 | 0x14C28 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Secondary Decay (Stall Window, Repeat Attempt) | 2D | uint16 | 0x14C48 | —×16 | fraction per pass | x/65536 |  | Temperature |
| Cranking Fuel Secondary Decay by Start Type (First Start) | 2D | uint16 | 0x169A8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Restart after Key-Off) | 2D | uint16 | 0x169C8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Restart after Stall) | 2D | uint16 | 0x169E8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Special Start) | 2D | uint16 | 0x16A08 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Special Start, Initial) | 2D | uint16 | 0x16A28 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Stall Window, First Start) | 2D | uint16 | 0x16A48 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Stall Window, Restart after Key-Off) | 2D | uint16 | 0x16A68 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Stall Window, Restart after Stall) | 2D | uint16 | 0x16A88 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Stall Window, Special Start) | 2D | uint16 | 0x16AA8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Decay by Start Type (Stall Window, Special Start, Initial) | 2D | uint16 | 0x16AC8 | —×16 | fraction per pass | x/65536 |  | Coolant Temp |
| Cranking Fuel Secondary Low Rail Pressure Multiplier | 2D | uint8 | 0x1552A | —×16 | multiplier | x/64 |  | Coolant Temp |
| Cranking Fuel Secondary RPM Multiplier (TGV Closed) | 3D | uint8 | 0x12932 | 16×9 | multiplier | x/255 | Coolant Temp | Engine Speed |
| Cranking Fuel Secondary RPM Multiplier (TGV Open) | 3D | uint8 | 0x129C2 | 16×9 | multiplier | x/255 | Coolant Temp | Engine Speed |
| Cranking Prime Pulse Coolant Multiplier | 2D | uint8 | 0x18C22 | —×16 | x (relative to 32) | x/32 |  | Coolant Temp |
| Low Rail Pressure Start Enrichment | 2D | uint16 | 0x15540 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 1 (First Start) | 2D | uint16 | 0x16122 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 1 (Restart after Key-Off) | 2D | uint16 | 0x16142 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 1 (Restart after Stall) | 2D | uint16 | 0x16162 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 1 (Special Start) | 2D | uint16 | 0x16768 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 2 (First Start) | 2D | uint16 | 0x161E2 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 2 (Restart after Key-Off) | 2D | uint16 | 0x16202 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 2 (Restart after Stall) | 2D | uint16 | 0x16222 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 2 (Special Start) | 2D | uint16 | 0x167A8 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 3 (First Start) | 2D | uint16 | 0x16182 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 3 (Restart after Key-Off) | 2D | uint16 | 0x161A2 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 3 (Restart after Stall) | 2D | uint16 | 0x161C2 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment 3 (Special Start) | 2D | uint16 | 0x16788 | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Running After-Start Enrichment Decay 1 (First Start) | 2D | uint8 | 0x16242 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 1 (Restart after Key-Off) | 2D | uint8 | 0x16252 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 1 (Restart after Stall) | 2D | uint8 | 0x16262 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 1 (Special Start) | 2D | uint8 | 0x16B88 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 2 (First Start) | 2D | uint8 | 0x162A2 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 2 (Restart after Key-Off) | 2D | uint8 | 0x162B2 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 2 (Restart after Stall) | 2D | uint8 | 0x162C2 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 2 (Special Start) | 2D | uint8 | 0x16BA8 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 3 (First Start) | 2D | uint8 | 0x16272 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 3 (Restart after Key-Off) | 2D | uint8 | 0x16282 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 3 (Restart after Stall) | 2D | uint8 | 0x16292 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Running After-Start Enrichment Decay 3 (Special Start) | 2D | uint8 | 0x16B98 | —×16 | s (fade length) | x*0.16 |  | Coolant Temp |
| Start Enrichment (Coolant Window Override) | 2D | uint16 | 0x120AC | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Start Enrichment (Load) RPM Multiplier | 2D | uint8 | 0x120D0 | —×16 | multiplier | x/128 |  | Engine Speed |
| Start Enrichment (Load, TGV Closed) | 3D | uint16 | 0x12BA2 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Engine Load |
| Start Enrichment (Load, TGV Open) | 3D | uint16 | 0x12DA2 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Engine Load |
| Start Enrichment Additive (Load, TGV Closed) | 3D | uint16 | 0x15592 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Engine Load |
| Start Enrichment Additive (Load, TGV Open) | 3D | uint16 | 0x15792 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Engine Load |
| Start History Reset Delay (Coolant) | 2D | uint16 | 0x1420A | —×16 | s | x*0.04 |  | Coolant Temp |

## Fueling//Decel Fuel Cut

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Decel Fuel Cut Delay | 3D | uint8 | 0x2438C | 8×8 | s | x*0.01 | Engine Speed | Temperature |
| Decel Fuel Cut Full-Cut Shortcut Hold | 2D | uint16 | 0x28DD0 | —×8 | s | x*0.01 |  | Engine Speed |
| Decel Fuel Cut Resume RPM Adder (A/C, Alternate) | 2D | uint8 | 0x2404F | —×8 | RPM | x*25 |  | Input |
| Decel Fuel Cut Resume RPM Adder (Coolant) | 2D | uint8 | 0x24002 | —×16 | RPM | x*25 |  | Coolant Temp |
| Decel Fuel Cut Resume RPM Adder (Low Speed) | 2D | uint8 | 0x24032 | —×16 | RPM | x*25 |  | Coolant Temp |
| Decel Fuel Cut Staging Time (Alternate Set, A/C Off) | 3D | uint16 | 0x27378 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Alternate Set, A/C On) | 3D | uint16 | 0x27228 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 1, A/C Off) | 3D | uint16 | 0x27258 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 1, A/C On) | 3D | uint16 | 0x27108 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 2, A/C Off) | 3D | uint16 | 0x27288 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 2, A/C On) | 3D | uint16 | 0x27138 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 3, A/C Off) | 3D | uint16 | 0x272B8 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 3, A/C On) | 3D | uint16 | 0x27168 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 4, A/C Off) | 3D | uint16 | 0x272E8 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 4, A/C On) | 3D | uint16 | 0x27198 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 5, A/C Off) | 3D | uint16 | 0x27318 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 5, A/C On) | 3D | uint16 | 0x271C8 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 6, A/C Off) | 3D | uint16 | 0x27348 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Gear 6, A/C On) | 3D | uint16 | 0x271F8 | 4×6 | s | x*0.01 | Cut Count | RPM Band |
| Decel Fuel Cut Staging Time (Neutral) | 2D | uint16 | 0x273AC | —×2 | s | x*0.01 |  | Speed |

## Fueling//Evap Purge

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Purge Air Density (IAT, Baro) | 3D | uint8 | 0x2BAD8 | 8×8 | g/L (air density) | x/128 | Barometric Pressure | Intake Air Temp |
| Purge Injector Minimum Pulse Margin | 2D | uint8 | 0x2BB8A | —×8 | microseconds | x*8 |  | Rail Pressure |
| Purge Learning Weight (Purge Flow) | 2D | uint8 | 0x2BBC4 | —×8 | multiplier | x/256 |  | Airflow |
| Purge Learning Weight (Purge Rate) | 2D | uint8 | 0x2BBAB | —×8 | multiplier | x/256 |  | Purge Rate |
| Purge Learning Weight (Trim Deviation) | 2D | uint8 | 0x2BBA3 | —×8 | multiplier | x/256 |  | Trim Deviation |
| Purge Rate (Open-Loop Enrichment) | 2D | uint8 | 0x2BA41 | —×4 | % of intake air | x/2.56 |  | Engine Load |
| Purge Rate Cut Recovery Step (Idle) | 2D | uint16 | 0x406EC | —×4 | % of purge rate per update | x/655.36 |  | Fuel Correction |
| Purge Rate Cut Recovery Step (Off-Idle) | 2D | uint16 | 0x406F4 | —×4 | % of purge rate per update | x/655.36 |  | Fuel Correction |
| Purge Rate Limit (Fallback) | 3D | uint8 | 0x2BB18 | 8×8 | % of intake air | x/2.56 | Engine Load | Engine Speed |
| Purge Rate Limit (Idle) | 2D | uint8 | 0x2BA56 | —×8 | % of intake air | x/2.56 |  | Purge Vapour Concentration |
| Purge Rate Limit (Idle, Input Bit Clear) | 2D | uint8 | 0x2BA5E | —×8 | % of intake air | x/2.56 |  | Purge Vapour Concentration |
| Purge Rate Limit (Off-Idle) | 2D | uint8 | 0x2BA66 | —×8 | % of intake air | x/2.56 |  | Purge Vapour Concentration |
| Purge Rate Limit Coolant Multiplier | 2D | uint8 | 0x2BA8E | —×16 | multiplier | x/255 |  | Coolant Temp |
| Purge Rate Ramp Step (Idle) | 2D | uint8 | 0x2BA9F | —×4 | % of intake air | x/2.56 |  | Purge Vapour Concentration |
| Purge Rate Ramp Step (Off-Idle) | 2D | uint8 | 0x2BAA3 | —×4 | % of intake air | x/2.56 |  | Purge Vapour Concentration |
| Purge Valve Duty | 3D | uint8 | 0x2B93C | 16×16 | % duty | x/2.56 | Manifold Vacuum | Airflow |
| Purge Valve Maximum Flow | 2D | uint16 | 0x2BB68 | —×8 | L/s (air volume) | x/300 |  | Manifold Vacuum |
| Purge Valve Minimum Duty | 3D | uint8 | 0x4071C | 8×4 | % duty | x/2.56 | Manifold Vacuum | Battery Voltage |

## Fueling//Injection Timing

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Cranking Injection Timing | 3D | int16 | 0x123B2 | 8×8 | deg BTDC | 720-x/2 | Coolant Temp | Engine Speed |
| Cranking Injection Timing (Stop-Start Restart) | 2D | int16 | 0x16312 | —×16 | deg BTDC | 720-x/2 |  | Coolant Temp |
| Double Injection Quantity Window High | 2D | uint16 | 0x18784 | —×16 | ms | x*0.0008 |  | Engine Speed |
| Double Injection Quantity Window Low | 2D | uint16 | 0x18764 | —×16 | ms | x*0.0008 |  | Engine Speed |
| Double Injection Split | 3D | uint8 | 0x18680 | 8×8 | % of fuel | x/1.28 | Engine Load | Engine Speed |
| Injection Timing (Double Injection, 1st) | 3D | int16 | 0x18400 | 8×8 | deg BTDC | x/2 | Engine Load | Engine Speed |
| Injection Timing (Double Injection, 2nd) | 3D | int16 | 0x18480 | 8×8 | deg BTDC | x/2 | Engine Load | Engine Speed |
| Injection Timing (High Pedal) | 3D | int16 | 0x15202 | 8×16 | deg BTDC | 720-x/2 | Engine Load | Engine Speed |
| Injection Timing (Single Injection) | 3D | int16 | 0x1228E | 8×16 | deg BTDC | 720-x/2 | Engine Load | Engine Speed |
| Injection Timing (Triple Injection, 1st) | 3D | int16 | 0x18500 | 8×8 | deg BTDC | x/2 | Engine Load | Engine Speed |
| Injection Timing (Triple Injection, 2nd) | 3D | int16 | 0x18580 | 8×8 | deg BTDC | x/2 | Engine Load | Engine Speed |
| Injection Timing (Triple Injection, 3rd) | 3D | int16 | 0x18600 | 8×8 | deg BTDC | x/2 | Engine Load | Engine Speed |
| Injection Timing Additive | 3D | int16 | 0x14D40 | 8×16 | deg later | x/2 | Engine Load | Engine Speed |
| Injection Timing Additive Multiplier | 3D | uint8 | 0x14E40 | 8×8 | multiplier | x/255 | Intake Air Temp | FFF88A9D (unidentified) |
| Start Injection Angle (Fuel Mode 0) | 3D | int16 | 0x12164 | 16×8 | deg BTDC | 720-x/2 | Coolant Temp | Engine Speed |
| Start Injection Angle (Stop-Start Restart, High Rail Pressure) | 2D | int16 | 0x162D2 | —×16 | deg BTDC | 720-x/2 |  | Coolant Temp |
| Start Injection Angle (Stop-Start Restart, Low Rail Pressure) | 2D | int16 | 0x162F2 | —×16 | deg BTDC | 720-x/2 |  | Coolant Temp |
| Triple Injection Quantity Window High | 2D | uint16 | 0x187C4 | —×16 | ms | x*0.0008 |  | Engine Speed |
| Triple Injection Quantity Window Low | 2D | uint16 | 0x187A4 | —×16 | ms | x*0.0008 |  | Engine Speed |
| Triple Injection Split 1 | 3D | uint8 | 0x186C0 | 8×8 | % of fuel | x/1.28 | Engine Load | Engine Speed |
| Triple Injection Split 2 | 3D | uint8 | 0x18700 | 8×8 | % of fuel | x/1.28 | Engine Load | Engine Speed |

## Fueling//Injectors & Rail Pressure

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Base Fuel Quantity Limit | 1D | uint16 | 0x2A792 |  | g/rev air (at Injector Scaling 2918) | x*0.0012268 |  |  |
| HPFP Command Maximum Base | 1D | uint16 | 0x495B4 |  | deg crank (HPFP frame) | x/10 |  |  |
| HPFP Command Minimum | 1D | uint16 | 0x495B2 |  | deg crank (HPFP frame) | x/10 |  |  |
| HPFP Command Range | 1D | uint16 | 0x495BA |  | deg crank (HPFP frame) | x/10 |  |  |
| HPFP Feedforward Command | 3D | uint16 | 0x49E4E | 20×16 | deg crank (HPFP frame) | x/10 | Engine Speed | Fuel Quantity |
| HPFP Integral Step | 2D | uint16 | 0x49BF0 | —×16 | gain | x |  | Engine Speed |
| HPFP Integral Threshold | 2D | uint16 | 0x49C30 | —×8 | psi | x*0.0884730 |  | Fuel Quantity |
| HPFP Proportional Gain | 2D | uint16 | 0x49C10 | —×16 | gain | x |  | Engine Speed |
| HPFP Solenoid End Offset | 2D | uint16 | 0x499EC | —×16 | deg crank (HPFP frame) | x/10 |  | Engine Speed |
| HPFP Solenoid Window End Limit | 3D | uint16 | 0x497EC | 16×16 | deg crank (HPFP frame) | x/10 | Engine Speed | Battery Voltage |
| HPFP Solenoid Window Start | 3D | uint16 | 0x495BC | 16×16 | deg crank (HPFP frame) | x/10 | Engine Speed | Battery Voltage |
| Injector 2/4 Rail Pressure Offset | 3D | int16 | 0x643D0 | 16×16 | psi | x*0.0884730 | Engine Load | Engine Speed |
| Injector Flow Compensation (Injectors 1/3) | 2D | uint16 | 0x40F3A | —×16 | multiplier | x/256 |  | Rail Pressure |
| Injector Flow Compensation (Injectors 2/4) | 2D | uint16 | 0x16738 | —×16 | multiplier | x/256 |  | Rail Pressure (Alternate) |
| Injector Latency | 2D | int16 | 0x40F90 | —×16 | microseconds | x*0.8 |  | Rail Pressure |
| Injector Latency Adder | 2D | int16 | 0x15162 | —×16 | microseconds | x*0.8 |  | Rail Pressure |
| Injector Minimum Pulse Width | 2D | uint16 | 0x128A6 | —×16 | microseconds | x*0.8 |  | Rail Pressure |
| Injector Scaling | 1D | uint16 | 0x22BDE |  | g/s at 0.3 MPa (ECU reference) | 7610.3/x |  |  |
| Per-Injector Fuel Multiplier 1 (Double Injection) | 3D | uint8 | 0x18140 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 1 (Single Injection) | 3D | uint8 | 0x18100 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 1 (Triple Injection) | 3D | uint8 | 0x18180 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 2 (Double Injection) | 3D | uint8 | 0x18200 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 2 (Single Injection) | 3D | uint8 | 0x181C0 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 2 (Triple Injection) | 3D | uint8 | 0x18240 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 3 (Double Injection) | 3D | uint8 | 0x182C0 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 3 (Single Injection) | 3D | uint8 | 0x18280 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 3 (Triple Injection) | 3D | uint8 | 0x18300 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 4 (Double Injection) | 3D | uint8 | 0x18380 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 4 (Single Injection) | 3D | uint8 | 0x18340 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Multiplier 4 (Triple Injection) | 3D | uint8 | 0x183C0 | 8×8 | multiplier | x/128 | Engine Load | Engine Speed |
| Per-Injector Fuel Trim 1 | 3D | uint8 | 0x133C8 | 20×9 | multiplier | x/128 | Engine Speed | Injector Pulse Width |
| Per-Injector Fuel Trim 2 | 3D | uint8 | 0x1347C | 20×9 | multiplier | x/128 | Engine Speed | Injector Pulse Width |
| Per-Injector Fuel Trim 3 | 3D | uint8 | 0x13530 | 20×9 | multiplier | x/128 | Engine Speed | Injector Pulse Width |
| Per-Injector Fuel Trim 4 | 3D | uint8 | 0x135E4 | 20×9 | multiplier | x/128 | Engine Speed | Injector Pulse Width |
| Rail Pressure Fail-Safe Target A | 1D | uint16 | 0x49DB4 |  | psi | x*0.0884730 |  |  |
| Rail Pressure Fail-Safe Target B | 1D | uint16 | 0x49DB2 |  | psi | x*0.0884730 |  |  |
| Target Rail Pressure | 3D | uint8 | 0x49A0C | 16×16 | psi | x*13.270950 | Engine Speed | Engine Load |
| Target Rail Pressure (Catalyst Heating) | 1D | uint16 | 0x49B2E |  | psi | x*0.0884730 |  |  |
| Target Rail Pressure (Combustion Mode 0) | 3D | uint8 | 0x49B48 | 4×8 | psi | x*13.270950 | Engine Speed | Coolant Temp |
| Target Rail Pressure (Combustion Mode 1) | 2D | uint16 | 0x49DDA | —×16 | psi | x*0.0884730 |  | Coolant Temp |
| Target Rail Pressure (Combustion Mode 1, AT/CVT Coding) | 2D | uint16 | 0x4A114 | —×16 | psi | x*0.0884730 |  | Coolant Temp |
| Target Rail Pressure (Combustion Mode 1, Fallback) | 2D | uint16 | 0x4A0D4 | —×16 | psi | x*0.0884730 |  | Coolant Temp |
| Target Rail Pressure (Combustion Mode 1, Fallback, AT/CVT Coding) | 2D | uint16 | 0x4A0F4 | —×16 | psi | x*0.0884730 |  | Coolant Temp |
| Target Rail Pressure (Combustion Mode 3, Pedal Applied) | 2D | uint16 | 0x49E1A | —×16 | psi | x*0.0884730 |  | Coolant Temp |
| Target Rail Pressure (Combustion Mode 3, Pedal Released) | 2D | uint16 | 0x49DFA | —×16 | psi | x*0.0884730 |  | Coolant Temp |
| Target Rail Pressure (Combustion Mode 4, Start Delay) | 3D | uint8 | 0x49B78 | 4×8 | psi | x*13.270950 | Engine Speed | Coolant Temp |
| Target Rail Pressure (Pedal Released) | 2D | uint8 | 0x49B98 | —×16 | psi | x*13.270950 |  | Coolant Temp |
| Target Rail Pressure Additive | 3D | int8 | 0x49C71 | 16×16 | psi | x*13.270950 | Engine Speed | Engine Load |
| Target Rail Pressure Additive Multiplier | 3D | uint8 | 0x49D71 | 8×8 | multiplier | x/255 | Intake Air Temp | FFF88A9D (unidentified) |

## Fueling//Open Loop & Enrichment Targets

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Additional Enrichment A | 3D | uint16 | 0x15992 | 20×24 | % enrichment | x/2.56 | Engine Load | Engine Speed |
| Additional Enrichment B | 3D | uint16 | 0x15D52 | 20×24 | % enrichment | x/2.56 | Engine Load | Engine Speed |
| Additional Enrichment Throttle Threshold | 2D | uint16 | 0x141E4 | —×16 | % throttle | x/443.84 |  | Engine Speed |
| Fuel Factor Correction (RPM x Load) | 3D | uint8 | 0x36028 | 24×24 | % fuel | (x-128)/2.56 | Engine Load | Engine Speed |
| Low-DAM Enrichment | 3D | uint16 | 0x17DE6 | 16×16 | % enrichment | x/327.68 | Engine Load | Engine Speed |
| Low-DAM Enrichment DAM Multiplier | 2D | uint8 | 0x18026 | —×8 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| Open Loop Delay Load Threshold | 2D | uint8 | 0x15582 | —×16 | g/rev | x*0.012929 |  | Engine Speed |
| Open Loop Fueling Floor (Outside Closed Loop) | 3D | uint8 | 0x17CE6 | 16×16 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling | 3D | uint8 | 0x191D0 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling (Alternate) | 3D | uint8 | 0x193B0 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling (TGV Closed, AVCS Active) | 3D | uint8 | 0x18DB2 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling (TGV Closed, AVCS Inactive) | 3D | uint8 | 0x1AD20 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling (TGV Open, AVCS Active) | 3D | uint8 | 0x18F92 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling (TGV Open, AVCS Inactive) | 3D | uint8 | 0x1AF00 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling (TGV/AVCS Group, Alternate) | 3D | uint8 | 0x13DB5 | 20×24 | AFR (gasoline) | 3763.2/(256+x) | Engine Load | Engine Speed |
| Primary Open Loop Fueling Additive | 3D | uint8 | 0x19950 | 20×24 | % enrichment | x/2.56 | Engine Load | Engine Speed |
| Primary Open Loop Fueling Additive (TGV/AVCS Group) | 3D | uint8 | 0x13F95 | 20×24 | % enrichment | x/2.56 | Engine Load | Engine Speed |
| Primary Open Loop Fueling Additive DAM Multiplier | 2D | uint8 | 0x1AC38 | —×16 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| Primary Open Loop Fueling Additive DAM Multiplier (TGV/AVCS Group) | 2D | uint8 | 0x17C2C | —×16 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| Primary Open Loop Fueling Subtractive | 3D | int16 | 0x19590 | 20×24 | % enrichment | x/2.56 | Engine Load | Engine Speed |
| Primary Open Loop Fueling Subtractive (TGV/AVCS Group) | 3D | int16 | 0x16C1C | 20×24 | % enrichment | x/2.56 | Engine Load | Engine Speed |
| Primary Open Loop Fueling Subtractive DAM Multiplier | 2D | uint8 | 0x1AC28 | —×16 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| Primary Open Loop Fueling Subtractive DAM Multiplier (TGV/AVCS Group) | 2D | uint8 | 0x17C1C | —×16 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| Warm-Up Enrichment (Coolant Window Override) | 2D | uint16 | 0x2A87E | —×16 | % enrichment | x/2.56 |  | Coolant Temp |
| Warm-Up Enrichment (TGV Closed) | 3D | uint16 | 0x12FA2 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Engine Load |
| Warm-Up Enrichment (TGV Open) | 3D | uint16 | 0x131A2 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Engine Load |
| Warm-Up Enrichment RPM Multiplier | 2D | uint8 | 0x2A89E | —×16 | multiplier | x/128 |  | Engine Speed |

## Fueling//Transient Fueling

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Event Fuel Adder Decay Step (A7E2 bit0 Clear) | 3D | uint16 | 0x17A1C | 16×16 | % fuel per 10 ms | x/655.36 | Coolant Temp | Engine Speed |
| Event Fuel Adder Decay Step (A7E2 bit0 Set) | 3D | uint16 | 0x1781C | 16×16 | % fuel per 10 ms | x/655.36 | Coolant Temp | Engine Speed |
| Event Fuel Adder Initial Hold (A7E2 bit0 Clear) | 3D | uint16 | 0x1761C | 16×16 | s | x*0.01 | Coolant Temp | Engine Speed |
| Event Fuel Adder Initial Hold (A7E2 bit0 Set) | 3D | uint16 | 0x1741C | 16×16 | s | x*0.01 | Coolant Temp | Engine Speed |
| Fuel Cut Recovery Enrichment (Pedal Pressed) | 3D | uint8 | 0x15308 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Time |
| Fuel Cut Recovery Enrichment (Pedal Released) | 3D | uint8 | 0x15408 | 16×16 | % enrichment | x/2.56 | Coolant Temp | Time |
| Standstill Tip-In Enrichment | 2D | uint8 | 0x40F5E | —×16 | % enrichment | x/20.48 |  | Temperature |
| Standstill Tip-In Enrichment Decay | 2D | uint8 | 0x40F7E | —×16 | % enrichment per 10 ms | x/327.68 |  | Temperature |
| Standstill Tip-In Enrichment Hold Time | 2D | uint8 | 0x40F6E | —×16 | s | x*0.01 |  | Temperature |
| TGV Transition Enrichment (Closing) | 3D | int16 | 0x14308 | 16×16 | % fuel | x/655.36 | Engine Load | Engine Speed |
| TGV Transition Enrichment (Closing, Alternate) | 3D | int16 | 0x14508 | 16×16 | % fuel | x/655.36 | Engine Load | Engine Speed |
| TGV Transition Enrichment Coolant Multiplier | 2D | uint16 | 0x14BC8 | —×16 | multiplier | x/32768 |  | Coolant Temp |
| TGV Transition Enrichment Decay Step (Closing) | 2D | uint16 | 0x14B08 | —×16 | % fuel per 10 ms | x/655.36 |  | Engine Speed |
| TGV Transition Enrichment Decay Step (Closing, Alternate) | 2D | uint16 | 0x14B28 | —×16 | % fuel per 10 ms | x/655.36 |  | Engine Speed |
| TGV Transition Enrichment Decay Step (Opening) | 2D | uint16 | 0x14B48 | —×16 | % fuel per 10 ms | x/655.36 |  | Engine Speed |
| TGV Transition Enrichment Decay Step (Opening, Alternate) | 2D | uint16 | 0x14B68 | —×16 | % fuel per 10 ms | x/655.36 |  | Engine Speed |
| TGV Transition Enrichment Hold Time (Closing) | 2D | uint8 | 0x14B88 | —×16 | s | x*0.01 |  | Engine Speed |
| TGV Transition Enrichment Hold Time (Opening) | 2D | uint8 | 0x14B98 | —×16 | s | x*0.01 |  | Engine Speed |
| Tip-In Extra Pulse Angle | 2D | uint16 | 0x15182 | —×8 | deg BTDC | 180-x/2 |  | Engine Speed |
| Tip-In Extra Pulse Coolant Multiplier | 2D | uint8 | 0x3CEC6 | —×16 | multiplier | x/64 |  | Coolant Temp |
| Tip-In Extra Pulse Coolant Multiplier (Neutral) | 2D | uint8 | 0x3CEA6 | —×16 | multiplier | x/64 |  | Coolant Temp |
| Tip-In Extra Pulse RPM Multiplier | 2D | uint8 | 0x3CEB6 | —×16 | multiplier | x/128 |  | Engine Speed |
| Transient Fuel Film Gain (Coolant) | 2D | uint8 | 0x3D146 | —×16 | multiplier | x/64 |  | Coolant Temp |
| Transient Fuel Film Gain (Coolant, AT/CVT) | 2D | uint8 | 0x3D126 | —×16 | multiplier | x/64 |  | Coolant Temp |
| Transient Fuel Film Gain (Coolant, MT Coding) | 2D | uint8 | 0x3D136 | —×16 | multiplier | x/64 |  | Coolant Temp |
| Transient Fuel Film Gain RPM Multiplier | 2D | uint8 | 0x3D02B | —×21 | multiplier | x/128 |  | Engine Speed |
| Transient Fuel Film Gain RPM Multiplier (Negative Film) | 2D | uint8 | 0x3D01B | —×16 | multiplier | x/128 |  | Engine Speed |
| Transient Fuel Film Target | 3D | uint16 | 0x3D0A6 | 8×8 | mg fuel (film target, at gain 1.0) | x*0.002975 | Engine Speed | Fuel Load |
| Transient Fuel Film Term Lower Limit | 2D | uint16 | 0x3D070 | —×16 | film term | x-32768 |  | Coolant Temp |
| Transient Fuel Injected-Cylinder Mask (Event Index 0) | 2D | uint8 | 0x3CEEA | —×4 | cylinder bit mask | x |  | Injection Events |
| Transient Fuel Injected-Cylinder Mask (Event Index 1) | 2D | uint8 | 0x3CEEE | —×4 | cylinder bit mask | x |  | Injection Events |
| Transient Fuel Injected-Cylinder Mask (Event Index 2) | 2D | uint8 | 0x3CEF2 | —×4 | cylinder bit mask | x |  | Injection Events |
| Transient Fuel Injected-Cylinder Mask (Event Index 3) | 2D | uint8 | 0x3CEF6 | —×4 | cylinder bit mask | x |  | Injection Events |
| Transient Fuel Throttle-Rate Gain | 2D | uint8 | 0x3CF9B | —×16 | gain | x |  | Coolant Temp |
| Transient Fuel Throttle-Rate Gain (AT/CVT) | 2D | uint8 | 0x3CF7B | —×16 | gain | x |  | Coolant Temp |
| Transient Fuel Throttle-Rate Gain (MT Coding) | 2D | uint8 | 0x3CF8B | —×16 | gain | x |  | Coolant Temp |
| Transient Fuel Throttle-Rate RPM Multiplier | 2D | uint8 | 0x3CF66 | —×21 | multiplier | x/256 |  | Engine Speed |
| Transient Fuel Throttle-Rate Term Minimum | 2D | uint16 | 0x3CF3C | —×16 | us (pulse at 0.3 MPa reference) | (x-32768)*3.2 |  | Coolant Temp |

## Idle//Idle Airflow

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| A/C Idle Air (Alternate, Engine Speed) | 3D | uint16 | 0x3DE9C | 6×12 | idle air (base-air units) | x/2 | Engine Speed | Input |
| A/C Idle Air (Alternate, Target RPM) | 3D | uint16 | 0x3DF2C | 6×12 | idle air (base-air units) | x/2 | Engine Speed | Input |
| A/C Idle Air Initial Kick (A/C Load Sw Off, Neutral Sw Off, Above 14 km/h) | 2D | uint16 | 0x3DDCE | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw Off, Neutral Sw Off, Below 14 km/h) | 2D | uint16 | 0x3DDEE | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw Off, Neutral Sw On, Above 14 km/h) | 2D | uint16 | 0x3DE0E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw Off, Neutral Sw On, Below 14 km/h) | 2D | uint16 | 0x3DE2E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw On, Neutral Sw Off, Above 14 km/h) | 2D | uint16 | 0x3DD4E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw On, Neutral Sw Off, Below 14 km/h) | 2D | uint16 | 0x3DD6E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw On, Neutral Sw On, Above 14 km/h) | 2D | uint16 | 0x3DD8E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (A/C Load Sw On, Neutral Sw On, Below 14 km/h) | 2D | uint16 | 0x3DDAE | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Initial Kick (Alternate) | 2D | uint16 | 0x3DE52 | —×7 | idle air (base-air units) | x/2 |  | CAN Code |
| A/C Idle Air Kick Duration (Alternate) | 2D | uint16 | 0x3DE60 | —×7 | s | x*0.01 |  | CAN Code |
| A/C Idle Air Steady (A/C Load Sw Off, Neutral Sw Off, Above 14 km/h) | 2D | uint16 | 0x3DCCE | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw Off, Neutral Sw Off, Below 14 km/h) | 2D | uint16 | 0x3DCEE | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw Off, Neutral Sw On, Above 14 km/h) | 2D | uint16 | 0x3DD0E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw Off, Neutral Sw On, Below 14 km/h) | 2D | uint16 | 0x3DD2E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw On, Neutral Sw Off, Above 14 km/h) | 2D | uint16 | 0x3DC4E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw On, Neutral Sw Off, Below 14 km/h) | 2D | uint16 | 0x3DC6E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw On, Neutral Sw On, Above 14 km/h) | 2D | uint16 | 0x3DC8E | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| A/C Idle Air Steady (A/C Load Sw On, Neutral Sw On, Below 14 km/h) | 2D | uint16 | 0x3DCAE | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Electrical Load Idle Air Hold Release (Alternator Command) | 2D | uint8 | 0x2D2E8 | —×6 | release flag (>= 10 = release) | x |  | Alternator Command |
| Idle Air Adder (CAN 0x280 Stage) | 2D | uint16 | 0x2D300 | —×8 | idle air (base-air units) | x/2 |  | Stage |
| Idle Air Adder (CAN 0x370 Load Value) | 2D | uint16 | 0x2D2BC | —×11 | idle air (base-air units) | x/2 |  | CAN Value |
| Idle Air Altitude Factor (Key-On/Cranking) | 2D | uint8 | 0x3DB44 | —×16 | multiplier | x/32 |  | Barometric Pressure |
| Idle Air Altitude Factor (Running, A/C Off) | 2D | uint8 | 0x3DB54 | —×16 | multiplier | x/32 |  | Barometric Pressure |
| Idle Air Altitude Factor (Running, A/C On) | 2D | uint8 | 0x3DB64 | —×16 | multiplier | x/32 |  | Barometric Pressure |
| Idle Air from Throttle Area (Torque Request) | 2D | uint16 | 0x2D426 | —×16 | idle air (ECU units) | x |  | Throttle Area |
| Idle Air Reduction In Drive (AT/CVT, Coolant) | 2D | int16 | 0x2CA42 | —×16 | idle air (base-air units) | x/2 |  | Coolant Temp |
| Idle Air Reduction In Drive (AT/CVT, RPM Error) | 3D | int16 | 0x2CA92 | 16×8 | idle air (base-air units) | x/2 | Coolant Temp | RPM Difference |
| Idle Air Target-Change Feed-Forward | 2D | int16 | 0x2D282 | —×9 | idle air (base-air units) | x/2 |  | RPM Difference |
| Idle Air Target-Change Feed-Forward (AT/CVT, State 0/5) | 2D | int16 | 0x2D2A6 | —×9 | idle air (base-air units) | x/2 |  | RPM Difference |
| Idle Air Trim (Charging Command) | 2D | int16 | 0x2CB94 | —×4 | idle air (base-air units) | x/2 |  | Alternator Command |
| Idle Base Air (AT/CVT, Mode 6) | 2D | uint16 | 0x2C23A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (AT/CVT, Mode 6, TGV Closed) | 2D | uint16 | 0x2C15A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Cold Idle, Mode 4) | 2D | uint16 | 0x2C1FA | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Cold Idle, Mode 4, TGV Closed) | 2D | uint16 | 0x2C11A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Mode 5) | 2D | uint16 | 0x2C21A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Mode 5, TGV Closed) | 2D | uint16 | 0x2C13A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Post-Start, Modes 1/2) | 2D | uint16 | 0x2C1BA | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Post-Start, Modes 1/2, TGV Closed) | 2D | uint16 | 0x2C0DA | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Warm Start, Mode 3) | 2D | uint16 | 0x2C1DA | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Warm Start, Mode 3, TGV Closed) | 2D | uint16 | 0x2C0FA | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Warm-Up Drive-Off, AT/CVT, Mode 8) | 2D | uint16 | 0x2C27A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Warm-Up Drive-Off, AT/CVT, Mode 8, TGV Closed) | 2D | uint16 | 0x2C19A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Warm-Up Drive-Off, Mode 7) | 2D | uint16 | 0x2C25A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Base Air (Warm-Up Drive-Off, Mode 7, TGV Closed) | 2D | uint16 | 0x2C17A | —×16 | idle air (ECU units) | x |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle RPM-Drop Recovery Air (Drop Continuing) | 2D | uint16 | 0x2D608 | —×8 | idle air (base-air units) | x/2 |  | RPM Change |
| Idle RPM-Drop Recovery Air (Drop Slowing) | 2D | uint16 | 0x2D5F8 | —×8 | idle air (base-air units) | x/2 |  | RPM Change |
| Low Voltage Idle Request Threshold (Alternator Command) | 2D | uint16 | 0x3D99C | —×3 | V | x/3276.8 |  | Alternator Command |
| Minimum Idle Air (Moving in Gear) | 3D | uint8 | 0x2C2B4 | 16×21 | idle air (base-air units) | x*128 | Coolant Temp | Engine Speed |
| Post-Start Idle Air (Initial) | 3D | uint16 | 0x2D680 | 16×4 | idle air (base-air units) | x/2 | Coolant Temp | Start Type FFF8A6E7 |
| Post-Start Idle Air (Initial, TGV Closed) | 3D | uint16 | 0x2D700 | 16×4 | idle air (base-air units) | x/2 | Coolant Temp | Start Type FFF8A6E7 |
| Post-Start Idle Air (Stop-Start Restart) | 3D | uint16 | 0x2D964 | 16×5 | idle air (base-air units) | x/2 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Idle Air (Stop-Start Restart, TGV Closed) | 3D | uint16 | 0x2DA04 | 16×5 | idle air (base-air units) | x/2 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Idle Air Decay | 3D | uint16 | 0x2D784 | 16×5 | multiplier per 40 ms | x/65536 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Idle Air Decay (TGV Closed) | 3D | uint16 | 0x2D8C4 | 16×5 | multiplier per 40 ms | x/65536 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Idle Air Decay Delay | 3D | uint16 | 0x2D824 | 16×5 | s | x*0.01 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Idle Air Decay Delay (TGV Closed) | 3D | uint16 | 0x2E4C4 | 16×5 | s | x*0.01 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Decay | 3D | uint16 | 0x2DAAA | 16×5 | multiplier per 40 ms | x/65536 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Decay (TGV Closed) | 3D | uint16 | 0x2E1A4 | 16×5 | multiplier per 40 ms | x/65536 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air End Time | 3D | uint16 | 0x2DBEA | 16×5 | s | x*0.01 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air End Time (TGV Closed) | 3D | uint16 | 0x2E2E4 | 16×5 | s | x*0.01 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air IAT Add | 2D | uint16 | 0x2C9D0 | —×16 | idle air (base-air units) | x/2 |  | Intake Air Temp |
| Post-Start Staged Air Level | 3D | uint16 | 0x2DC8A | 16×5 | idle air (base-air units) | x/2 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Level (TGV Closed) | 3D | uint16 | 0x2E384 | 16×5 | idle air (base-air units) | x/2 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Ramp Step | 3D | uint16 | 0x2DD2A | 16×5 | idle air (base-air units) | x/2 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Ramp Step (TGV Closed) | 3D | uint16 | 0x2E424 | 16×5 | idle air (base-air units) | x/2 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Start Time | 3D | uint16 | 0x2DB4A | 16×5 | s | x*0.01 | Coolant Temp | Selector FFF8A6E8 |
| Post-Start Staged Air Start Time (TGV Closed) | 3D | uint16 | 0x2E244 | 16×5 | s | x*0.01 | Coolant Temp | Selector FFF8A6E8 |
| Pull-Away Anti-Stall Air | 2D | uint16 | 0x2D618 | —×8 | idle air (base-air units) | x/2 |  | RPM Difference |
| Pull-Away Anti-Stall Reference Decay | 2D | uint16 | 0x2D628 | —×8 | RPM change per combustion event | x*0.1953125 |  | Engine Speed |
| Pull-Away Anti-Stall Reference Offset | 2D | uint16 | 0x2D638 | —×8 | RPM | x*0.1953125 |  | Engine Speed |

## Idle//Idle Control & Feedback

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Idle Converter Slip Threshold (In Gear, AT/CVT) | 2D | int16 | 0x2C846 | —×16 | RPM difference | x*0.1953125 |  | Coolant Temp |
| Idle Converter Slip Threshold (Neutral, AT/CVT) | 2D | int16 | 0x2C826 | —×16 | RPM difference | x*0.1953125 |  | Coolant Temp |
| Idle Feedback Carry-Over Decay (Negative) | 2D | uint16 | 0x2C928 | —×12 | idle air (base-air units) per 10 ms | x/2 |  | RPM Change |
| Idle Feedback Carry-Over Decay (Positive) | 2D | uint16 | 0x2C910 | —×12 | idle air (base-air units) per 10 ms | x/2 |  | RPM Change |
| Idle Feedback Carry-Over Limit (Negative) | 2D | uint8 | 0x2C962 | —×10 | multiplier | x/255 |  | Throttle above Idle |
| Idle Feedback Carry-Over Limit (Positive) | 2D | uint8 | 0x2C958 | —×10 | multiplier | x/255 |  | Throttle above Idle |
| Idle Learn Bias | 2D | int16 | 0x2D3AE | —×6 | idle air (base-air units) | x/2 |  | Drive History |
| Idle Learn Bias Index Step | 2D | int16 | 0x2D3C2 | —×8 | index steps per 2 s | x |  | Vehicle Speed |
| Idle Learn Filter Gain (A/C Off) | 2D | uint16 | 0x2D3E4 | —×6 | fraction per pass | x/65536 |  | Time |
| Idle Learn Filter Gain (A/C On) | 2D | uint16 | 0x2D3FC | —×6 | fraction per pass | x/65536 |  | Time |
| Idle Learn Filter Gain (Before First Transfer) | 2D | uint16 | 0x2D414 | —×6 | fraction per pass | x/65536 |  | Time |
| Idle Speed Feedback Gain Multiplier (Time in Feedback) | 2D | uint16 | 0x2C47C | —×20 | multiplier | x/4096 |  | Time |
| Idle Speed Feedback Map (Target MAP Offset) | 3D | uint16 | 0x2C56E | 25×11 | psi | (x-32768)/1024*0.1450377 | RPM Difference | RPM Change |
| Idle Speed Feedback RPM Error Factor (Above Target) | 2D | uint16 | 0x2C502 | —×8 | multiplier | x/2048 |  | RPM Difference |
| Idle Speed Torque Feedback D | 3D | uint16 | 0x2420C | 16×8 | ft-lb | (x/80-200)*0.7375621 | RPM Difference | Engine Speed |
| Idle Speed Torque Feedback P | 3D | uint16 | 0x24066 | 16×8 | ft-lb | (x/80-200)*0.7375621 | RPM Difference | Engine Speed |
| Idle Speed Torque Feedback Reference Torque | 2D | uint16 | 0x241BC | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |

## Idle//Idle Speed Targets

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| CAN Idle Speed Request (Alternate) | 2D | uint16 | 0x3DFF8 | —×10 | RPM | x*0.1953125 |  | CAN Code |
| CAN Idle Speed Request Remap (Alternate) | 2D | uint16 | 0x3E040 | —×10 | RPM | x*0.1953125 |  | Engine Speed |
| CAN Idle Speed Request Remap (Flag Set, Alternate) | 2D | uint16 | 0x3E054 | —×10 | RPM | x*0.1953125 |  | Engine Speed |
| Idle Post-Start Mode Exit Coolant | 2D | uint16 | 0x2C098 | —×16 | degrees F | (x/409.6-40)*1.8+32 |  | Coolant Temp at Start |
| Idle Speed Minimum (Baro, Oil Temp) | 3D | uint8 | 0x2D4F2 | 8×8 | RPM | x*12.5 | Oil Temp | Barometric Pressure |
| Idle Speed Target (Cold Idle, Mode 4) | 2D | uint16 | 0x2BCCC | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Speed Target (In Drive, AT/CVT) | 2D | uint8 | 0x2D33B | —×16 | RPM | x*12.5 |  | Coolant Temp |
| Idle Speed Target (Post-Start, Modes 1/2) | 2D | uint16 | 0x2BC8C | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Speed Target (Warm Idle, AT/CVT, Mode 6) | 2D | uint16 | 0x2BD0C | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Speed Target (Warm Idle, Mode 5) | 2D | uint16 | 0x2BCEC | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Speed Target (Warm Start, Mode 3) | 2D | uint16 | 0x2BCAC | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Speed Target (Warm-Up Drive-Off, AT/CVT, Mode 8) | 2D | uint16 | 0x2BD4C | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Speed Target (Warm-Up Drive-Off, Mode 7) | 2D | uint16 | 0x2BD2C | —×16 | RPM | x*0.1953125 |  | Coolant Temp (F): -40, -22, -4, 14, 32, 50, 68, 86, 104, 122, 140, 158, 176, 194, 212, 230 |
| Idle Target Ramp Rate (AT/CVT, Mode 1 to 6) | 2D | int16 | 0x2C04C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 2 to 6) | 2D | int16 | 0x2BE4C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 2 to 8) | 2D | int16 | 0x2BE6C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 3 to 6) | 2D | int16 | 0x2BE8C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 3 to 8) | 2D | int16 | 0x2BEAC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 4 to 6) | 2D | int16 | 0x2BECC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 5 to 6) | 2D | int16 | 0x2BEEC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 6 to 4) | 2D | int16 | 0x2BF0C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 6 to 5) | 2D | int16 | 0x2BF2C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 7 to 6) | 2D | int16 | 0x2BF4C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 7 to 8) | 2D | int16 | 0x2BF6C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 8 to 5) | 2D | int16 | 0x2BF8C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 8 to 6) | 2D | int16 | 0x2BFAC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (AT/CVT, Mode 8 to 7) | 2D | int16 | 0x2BFCC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Fallback Latch) | 2D | int16 | 0x2E6E4 | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Fallback Latch, AT/CVT) | 2D | int16 | 0x2E6C4 | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 1 to 2) | 2D | int16 | 0x2BFEC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 1 to 3) | 2D | int16 | 0x2C00C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 1 to 5) | 2D | int16 | 0x2C02C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 2 to 5) | 2D | int16 | 0x2BD6C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 2 to 7) | 2D | int16 | 0x2BD8C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 3 to 5) | 2D | int16 | 0x2BDAC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 3 to 7) | 2D | int16 | 0x2BDCC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 4 to 5) | 2D | int16 | 0x2BDEC | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 5 to 4) | 2D | int16 | 0x2BE0C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |
| Idle Target Ramp Rate (Mode 7 to 5) | 2D | int16 | 0x2BE2C | —×16 | RPM per 10 ms | x/20.48 |  | Coolant Temp |

## Ignition Timing//Base Timing

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Base Timing (EGR Active, TGV Closed) | 3D | int8 | 0x1042C | 16×22 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Base Timing (EGR Active, TGV Open) | 3D | int8 | 0x102CC | 16×22 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Base Timing (EGR Off, TGV Closed) | 3D | int8 | 0x1016C | 16×22 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Base Timing (EGR Off, TGV Open) | 3D | int8 | 0x1000C | 16×22 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Ignition Dwell Time | 3D | uint8 | 0x380F5 | 16×16 | ms | x*0.1041667 | Battery Voltage | Engine Speed |
| Minimum Ignition Timing | 1D | int8 | 0x380DD |  | degrees BTDC | x/2 |  |  |
| Minimum Ignition Timing (Coolant) | 2D | int8 | 0x380E2 | —×16 | degrees BTDC | x/2 |  | Coolant Temp |

## Ignition Timing//Idle & Closed-Pedal Timing

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Base Timing (Pedal Released, TGV Closed) | 3D | int8 | 0x11C98 | 16×16 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Base Timing (Pedal Released, TGV Open) | 3D | int8 | 0x1061E | 16×16 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Closed-Pedal Timing Coolant Compensation | 2D | int8 | 0x2AA64 | —×16 | degrees | x/2 |  | Coolant Temp |
| Closed-Pedal Timing Coolant Compensation RPM Multiplier | 2D | int8 | 0x2AA74 | —×16 | multiplier | x/128 |  | Engine Speed |
| Closed-Pedal Timing Target | 2D | uint8 | 0x2A900 | —×16 | degrees | (x-32)/2 |  | Engine Speed |
| Closed-Pedal Timing Target (AT Drive Range) | 2D | uint8 | 0x2A8F0 | —×16 | degrees | (x-32)/2 |  | Engine Speed |
| Ignition Timing Cap (Pedal Released, TGV Closed) | 3D | int8 | 0x3C28A | 16×16 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Ignition Timing Cap (Pedal Released, TGV Open) | 3D | int8 | 0x3C38A | 16×16 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Post-Start Closed-Pedal Timing Advance (Coolant at Start) | 2D | int8 | 0x39DD0 | —×16 | degrees | x/2 |  | Coolant Temp at Start |
| Start Spark Target Base (Mode 1) | 3D | int8 | 0x31F4A | 16×16 | degrees BTDC | x/2 | Coolant Temp | Engine Speed |
| Start Spark Target Base (Mode 1, AT/CVT) | 3D | int8 | 0x3204A | 16×16 | degrees BTDC | x/2 | Coolant Temp | Engine Speed |
| Start Spark Target Base (Mode 1, AT/CVT, Warm-Up Fallback) | 3D | int8 | 0x32BF4 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Engine Speed |
| Start Spark Target Base (Mode 1, Warm-Up Fallback) | 3D | int8 | 0x32AF4 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Engine Speed |
| Start Spark Target Re-Entry Adder (Mode 1) | 3D | int8 | 0x327A8 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Re-Entry Adder (Mode 1, AT/CVT) | 3D | int8 | 0x328C8 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Re-Entry Adder (Mode 1, AT/CVT, Warm-Up Fallback) | 3D | int8 | 0x32F34 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Re-Entry Adder (Mode 1, Warm-Up Fallback) | 3D | int8 | 0x32E14 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Run-Time Adder (Mode 1) | 3D | int8 | 0x3224A | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Run-Time Adder (Mode 1, AT/CVT) | 3D | int8 | 0x3234A | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Run-Time Adder (Mode 1, AT/CVT, Warm-Up Fallback) | 3D | int8 | 0x33134 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Run-Time Adder (Mode 1, Warm-Up Fallback) | 3D | int8 | 0x33034 | 16×16 | degrees BTDC | x/2 | Coolant Temp | Count |
| Start Spark Target Torque Adder (Mode 1) | 3D | int8 | 0x3214A | 16×8 | degrees BTDC | x/2 | Coolant Temp | Torque Fraction |
| Start Spark Target Torque Adder (Mode 1, Warm-Up Fallback) | 3D | int8 | 0x32CF4 | 16×8 | degrees BTDC | x/2 | Coolant Temp | Torque Fraction |

## Ignition Timing//Knock Control

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Base Timing DAM Blend (DAM 0) | 3D | uint8 | 0x39FD4 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Base Timing DAM Blend (DAM 1) | 3D | uint8 | 0x3A134 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Base Timing DAM Blend Alternate (DAM 0) | 3D | uint8 | 0x3BD6A | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Base Timing DAM Blend Alternate (DAM 1) | 3D | uint8 | 0x3BECA | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Base Timing DAM Blend B (DAM 0) | 3D | uint8 | 0x39E74 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Base Timing DAM Blend B (DAM 1) | 3D | uint8 | 0x389F6 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| DAM Initial Value | 1D | uint8 | 0x2277A |  | DAM | x/16 |  |  |
| DAM Step | 1D | uint8 | 0x22BD8 |  | DAM | x/256 |  |  |
| DAM Step Gain (FLKC Cell) | 2D | uint16 | 0x22B36 | —×35 | DAM per step count | x*90/16777216 |  | FLKC Cell |
| DAM Step-Up Knock-Free Events | 1D | uint16 | 0x22B7C |  | count | x |  |  |
| FBKC Maximum Retard | 1D | uint8 | 0x22763 |  | degrees | x*0.3515625 |  |  |
| FBKC Recovery Step | 1D | uint8 | 0x22761 |  | degrees | x*0.3515625 |  |  |
| FBKC Recovery Step (State 0x0F) | 1D | uint8 | 0x22760 |  | degrees | x*0.3515625 |  |  |
| FBKC Retard Step (Knock, State 0x0E) | 1D | uint8 | 0x22764 |  | degrees | x*0.3515625 |  |  |
| FBKC Retard Step (Knock, State 7) | 1D | uint8 | 0x22765 |  | degrees | x*0.3515625 |  |  |
| FBKC Retard Step (Secondary Knock, State 0x0D) | 1D | uint8 | 0x22767 |  | degrees | x*0.3515625 |  |  |
| FBKC Retard Step (Secondary Knock, State 6) | 1D | uint8 | 0x22766 |  | degrees | x*0.3515625 |  |  |
| FBKC Window RPM Maximum | 1D | uint16 | 0x2276A |  | RPM | x*0.1953125 |  |  |
| FBKC Window RPM Minimum | 1D | uint16 | 0x22774 |  | RPM | x*0.1953125 |  |  |
| FLKC Advance Learning Inhibit Zones | 2D | uint8 | 0x2F0FA | —×35 | flag (1 = set) | x |  | Knock Zone |
| FLKC Counted-Cell Learned Value Threshold | 2D | int16 | 0x22B92 | —×8 | degrees (FLKC) | x/256*0.3515625 |  | Dynamic Advance Multiplier |
| FLKC Range Boundary Load 1 | 1D | uint16 | 0x22730 |  | g/rev | x/256*0.012929 |  |  |
| FLKC Range Boundary Load 2 | 1D | uint16 | 0x22732 |  | g/rev | x/256*0.012929 |  |  |
| FLKC Range Boundary Load 3 | 1D | uint16 | 0x22734 |  | g/rev | x/256*0.012929 |  |  |
| FLKC Range Boundary Load 4 | 1D | uint16 | 0x22736 |  | g/rev | x/256*0.012929 |  |  |
| FLKC Range Boundary RPM 1 | 1D | uint16 | 0x2273A |  | RPM | x*0.1953125 |  |  |
| FLKC Range Boundary RPM 2 | 1D | uint16 | 0x2273C |  | RPM | x*0.1953125 |  |  |
| FLKC Range Boundary RPM 3 | 1D | uint16 | 0x2273E |  | RPM | x*0.1953125 |  |  |
| FLKC Range Boundary RPM 4 | 1D | uint16 | 0x22740 |  | RPM | x*0.1953125 |  |  |
| FLKC Range Boundary RPM 5 | 1D | uint16 | 0x22742 |  | RPM | x*0.1953125 |  |  |
| FLKC Range Boundary RPM 6 | 1D | uint16 | 0x22744 |  | RPM | x*0.1953125 |  |  |
| FLKC Range Load Hysteresis | 1D | uint16 | 0x22738 |  | g/rev | x/256*0.012929 |  |  |
| FLKC Range RPM Hysteresis | 1D | uint16 | 0x22746 |  | RPM | x*0.1953125 |  |  |
| KCA DAM Curve A | 2D | uint8 | 0x2FC9C | —×17 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| KCA DAM Curve B | 2D | uint8 | 0x2FCAD | —×17 | multiplier | x/128 |  | Dynamic Advance Multiplier |
| Knock Correction Advance Max A (TGV Closed) | 3D | uint8 | 0x227F0 | 16×21 | degrees | x*0.3515625 | Engine Load | Engine Speed |
| Knock Correction Advance Max A (TGV Open) | 3D | uint8 | 0x22940 | 16×21 | degrees | x*0.3515625 | Engine Load | Engine Speed |
| Knock Correction Advance Max B (TGV Closed) | 3D | uint8 | 0x2F9DA | 16×21 | degrees | x*0.3515625 | Engine Load | Engine Speed |
| Knock Correction Advance Max B (TGV Open) | 3D | uint8 | 0x2FB2A | 16×21 | degrees | x*0.3515625 | Engine Load | Engine Speed |
| Knock Event Cylinder Count Limit (Feedback) | 1D | uint8 | 0x30CD1 |  | count | x |  |  |
| Knock Event Cylinder Count Limit (Fine Learning) | 1D | uint8 | 0x30CD4 |  | count | x |  |  |
| Knock Event Detector: Knocking Cylinders | BitwiseSwitch | bit | 0x3DFC0 |  |  |  |  | bit 0: On |
| Knock Event Detector: Low Timing | BitwiseSwitch | bit | 0x3DFBF |  |  |  |  | bit 0: On |
| Knock Event Feedback Correction Hysteresis | 1D | uint8 | 0x30CD3 |  | degrees | x*0.3515625 |  |  |
| Knock Event Feedback Correction Threshold | 1D | int8 | 0x30CD2 |  | degrees | x*0.3515625 |  |  |
| Knock Event Fine Learning Correction Hysteresis | 1D | uint8 | 0x30CD6 |  | degrees | x*0.3515625 |  |  |
| Knock Event Fine Learning Correction Threshold | 1D | int8 | 0x30CD5 |  | degrees | x*0.3515625 |  |  |
| Knock Event Low Timing DAM Factor | 2D | uint8 | 0x30F18 | —×16 | fraction | x/128 |  | Dynamic Advance Multiplier |
| Knock Event Low Timing Floor | 3D | int8 | 0x30D18 | 16×16 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Knock Event Low Timing Floor (DAM Adder) | 3D | int8 | 0x30E18 | 16×16 | degrees BTDC | x/2 | Engine Load | Engine Speed |
| Knock Event Low Timing Hysteresis | 1D | uint8 | 0x30CD0 |  | degrees BTDC | x/2 |  |  |
| Knock Event Low Timing Passes | 1D | uint8 | 0x30CCF |  | count | x |  |  |

## Ignition Timing//Knock Detection

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Knock Background Window Step (Event 1, Channel 1) | 3D | int16 | 0x2FCCE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 2) | 3D | int16 | 0x2FD4E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 3) | 3D | int16 | 0x2FDCE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 4) | 3D | int16 | 0x2FE4E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 5) | 3D | int16 | 0x2FECE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 6) | 3D | int16 | 0x2FF4E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 7) | 3D | int16 | 0x2FFCE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 1, Channel 8) | 3D | int16 | 0x3004E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 1) | 3D | int16 | 0x300CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 2) | 3D | int16 | 0x3014E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 3) | 3D | int16 | 0x301CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 4) | 3D | int16 | 0x3024E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 5) | 3D | int16 | 0x302CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 6) | 3D | int16 | 0x3034E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 7) | 3D | int16 | 0x303CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 2, Channel 8) | 3D | int16 | 0x3044E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 1) | 3D | int16 | 0x304CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 2) | 3D | int16 | 0x3054E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 3) | 3D | int16 | 0x305CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 4) | 3D | int16 | 0x3064E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 5) | 3D | int16 | 0x306CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 6) | 3D | int16 | 0x3074E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 7) | 3D | int16 | 0x307CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 3, Channel 8) | 3D | int16 | 0x3084E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 1) | 3D | int16 | 0x308CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 2) | 3D | int16 | 0x3094E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 3) | 3D | int16 | 0x309CE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 4) | 3D | int16 | 0x30A4E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 5) | 3D | int16 | 0x30ACE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 6) | 3D | int16 | 0x30B4E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 7) | 3D | int16 | 0x30BCE | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Background Window Step (Event 4, Channel 8) | 3D | int16 | 0x30C4E | 8×8 | knock channel level | x | Engine Load | Engine Speed |
| Knock Threshold (Event 1, Full Window) | 3D | uint16 | 0x2F546 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 1, Short Window) | 3D | uint16 | 0x21E82 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 2, Full Window) | 3D | uint16 | 0x2F646 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 2, Short Window) | 3D | uint16 | 0x21F82 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 3, Full Window) | 3D | uint16 | 0x2F746 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 3, Short Window) | 3D | uint16 | 0x22082 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 4, Full Window) | 3D | uint16 | 0x2F846 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Threshold (Event 4, Short Window) | 3D | uint16 | 0x22182 | 8×16 | knock ratio sum (3 strongest channels) | x/256 | Engine Load | Engine Speed |
| Knock Window Extension Timing Hysteresis | 1D | uint8 | 0x2F143 |  | degrees BTDC | x/2 |  |  |
| Knock Window Extension Timing Threshold | 1D | int8 | 0x2F142 |  | degrees BTDC | x/2 |  |  |
| Knock Window Length | 2D | int16 | 0x226E0 | —×16 | degrees (crank) | x*180/65536 |  | Engine Speed |
| Knock Window Length Extension | 1D | uint16 | 0x2F140 |  | degrees (crank) | x*180/65536 |  |  |
| Knock Window Length Maximum | 1D | uint16 | 0x226DE |  | degrees (crank) | x*180/65536 |  |  |
| Knock Window Length Minimum | 1D | uint16 | 0x226DC |  | degrees (crank) | x*180/65536 |  |  |
| Knock Window Overlap Margin (Event 1) | 2D | uint8 | 0x2F05F | —×16 | degrees (crank) | x |  | Engine Speed |
| Knock Window Overlap Margin (Event 2) | 2D | uint8 | 0x2F06F | —×16 | degrees (crank) | x |  | Engine Speed |
| Knock Window Overlap Margin (Event 3) | 2D | uint8 | 0x2F07F | —×16 | degrees (crank) | x |  | Engine Speed |
| Knock Window Overlap Margin (Event 4) | 2D | uint8 | 0x2F08F | —×16 | degrees (crank) | x |  | Engine Speed |
| Knock Window Start | 2D | uint16 | 0x22704 | —×16 | degrees (crank) | x*180/65536 |  | Engine Speed |
| Knock Window Start Maximum | 1D | uint16 | 0x22702 |  | degrees (crank) | x*180/65536 |  |  |
| Knock Window Start Minimum | 1D | uint16 | 0x22700 |  | degrees (crank) | x*180/65536 |  |  |
| Secondary Knock Threshold (Event 1) | 2D | uint16 | 0x22A92 | —×16 | knock ratio sum (3 strongest channels) | x/256 |  | Engine Speed (RPM): 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500, 8000 |
| Secondary Knock Threshold (Event 2) | 2D | uint16 | 0x22AB2 | —×16 | knock ratio sum (3 strongest channels) | x/256 |  | Engine Speed (RPM): 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500, 8000 |
| Secondary Knock Threshold (Event 3) | 2D | uint16 | 0x22AD2 | —×16 | knock ratio sum (3 strongest channels) | x/256 |  | Engine Speed (RPM): 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500, 8000 |
| Secondary Knock Threshold (Event 4) | 2D | uint16 | 0x22AF2 | —×16 | knock ratio sum (3 strongest channels) | x/256 |  | Engine Speed (RPM): 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500, 8000 |

## Ignition Timing//Retards & Transient Timing

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| A/C Cut Timing Retard Hold (RPM) | 2D | uint8 | 0x3832E | —×8 | combustion events | x |  | Engine Speed |
| A/C Cut Timing Retard Step (Alternate Logic) | 2D | uint16 | 0x3831E | —×8 | degrees retard | x/512 |  | Input |
| Decel Fuel Cut Recovery Timing Ramp (Closed-Pedal Resume) | 2D | uint16 | 0x383A8 | —×8 | degrees per combustion event | (x-16384)/256 |  | Engine Speed |
| Decel Fuel Cut Recovery Timing Ramp (Pedal Resume) | 2D | uint16 | 0x38398 | —×8 | degrees per combustion event | (x-16384)/256 |  | Engine Speed |
| Decel Fuel Cut Resume Timing Retard | 2D | uint8 | 0x383EE | —×16 | degrees | (x-128)/2 |  | Coolant Temp |
| Ignition Timing Per-Cylinder Trim (Cylinder 1) | 3D | int8 | 0x40BFC | 8×8 | degrees | x/2 | Engine Load | Engine Speed |
| Ignition Timing Per-Cylinder Trim (Cylinder 2) | 3D | int8 | 0x40C3C | 8×8 | degrees | x/2 | Engine Load | Engine Speed |
| Ignition Timing Per-Cylinder Trim (Cylinder 3) | 3D | int8 | 0x40C7C | 8×8 | degrees | x/2 | Engine Load | Engine Speed |
| Ignition Timing Per-Cylinder Trim (Cylinder 4) | 3D | int8 | 0x40CBC | 8×8 | degrees | x/2 | Engine Load | Engine Speed |
| Ignition Timing Per-Cylinder Trim Enable | BitwiseSwitch | bit | 0x40BDB |  |  |  |  | bit 0: On |
| Surge Damping Throttle Flow Map | 3D | uint16 | 0x38D08 | 10×10 | % (32768 = 100) | x/327.68 | Engine Speed | Throttle Opening |
| Surge Damping Timing Combustion Mode Factor | 2D | uint8 | 0x38C91 | —×5 | multiplier | x/255 |  | Combustion Mode |
| Surge Damping Timing Coolant Factor | 2D | uint8 | 0x38CA6 | —×16 | multiplier | x/255 |  | Coolant Temp |
| Surge Damping Timing Coolant Factor (AT/CVT) | 2D | uint8 | 0x38C96 | —×16 | multiplier | x/255 |  | Coolant Temp |
| Surge Damping Timing Curve (AT/CVT Gear 1) | 2D | int8 | 0x38C31 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (AT/CVT Gear 2) | 2D | int8 | 0x38C41 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (AT/CVT Gear 3) | 2D | int8 | 0x38C51 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (AT/CVT Gear 4) | 2D | int8 | 0x38C61 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (AT/CVT Gear 5) | 2D | int8 | 0x38C71 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (AT/CVT Gear 6) | 2D | int8 | 0x38C81 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (Gear 1) | 2D | int8 | 0x38C39 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (Gear 2) | 2D | int8 | 0x38C49 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (Gear 3) | 2D | int8 | 0x38C59 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (Gear 4) | 2D | int8 | 0x38C69 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (Gear 5) | 2D | int8 | 0x38C79 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Curve (Gear 6) | 2D | int8 | 0x38C89 | —×8 | degrees | x/2 |  | Airflow Change |
| Surge Damping Timing Phase Factor (AT/CVT Gear 1) | 2D | uint8 | 0x38B8F | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (AT/CVT Gear 2) | 2D | uint8 | 0x38BAA | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (AT/CVT Gear 3) | 2D | uint8 | 0x38BC5 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (AT/CVT Gear 4) | 2D | uint8 | 0x38BE0 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (AT/CVT Gear 5) | 2D | uint8 | 0x38BFB | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (AT/CVT Gear 6) | 2D | uint8 | 0x38C16 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 1, Below 1800 RPM) | 2D | uint8 | 0x38B98 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 1, From 1800 RPM) | 2D | uint8 | 0x38BA1 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 2, Below 1800 RPM) | 2D | uint8 | 0x38BB3 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 2, From 1800 RPM) | 2D | uint8 | 0x38BBC | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 3, Below 1800 RPM) | 2D | uint8 | 0x38BCE | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 3, From 1800 RPM) | 2D | uint8 | 0x38BD7 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 4, Below 1800 RPM) | 2D | uint8 | 0x38BE9 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 4, From 1800 RPM) | 2D | uint8 | 0x38BF2 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 5, Below 1800 RPM) | 2D | uint8 | 0x38C04 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 5, From 1800 RPM) | 2D | uint8 | 0x38C0D | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 6, Below 1800 RPM) | 2D | uint8 | 0x38C1F | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Surge Damping Timing Phase Factor (Gear 6, From 1800 RPM) | 2D | uint8 | 0x38C28 | —×9 | multiplier | x/255 |  | RPM Swing Count |
| Timing Request Recovery Rate After Tip-Out | 2D | uint16 | 0x39424 | —×16 | degrees per 10 ms | (x-32)/2 |  | Engine Speed |
| Timing Retard High Load (1st Gear) | 3D | uint8 | 0x382C8 | 3×3 | degrees retard | x*23/256 | Engine Load | Engine Speed |
| Timing Retard High Load (2nd Gear) | 3D | uint8 | 0x382D1 | 3×3 | degrees retard | x*23/256 | Engine Load | Engine Speed |
| Timing Retard High Load (3rd Gear / Fault) | 3D | uint8 | 0x382DA | 3×3 | degrees retard | x*23/256 | Engine Load | Engine Speed |
| Timing Retard High Load (4th Gear) | 3D | uint8 | 0x382E3 | 3×3 | degrees retard | x*23/256 | Engine Load | Engine Speed |
| Timing Retard High Load (5th Gear) | 3D | uint8 | 0x382EC | 3×3 | degrees retard | x*23/256 | Engine Load | Engine Speed |
| Tip-In Retard Class 4 Start Throttle Maximum | 2D | uint8 | 0x3D446 | —×21 | % throttle | x/1.765 |  | Engine Speed |
| Tip-In Retard Class 4 Throttle Minimum | 2D | uint8 | 0x3D431 | —×21 | % throttle | x/1.765 |  | Engine Speed |
| Tip-In Retard Class Hold Throttle | 2D | uint8 | 0x3D45B | —×21 | % throttle | x/1.765 |  | Engine Speed |
| Tip-In Timing Retard Decay (Below 200 km/h) | 2D | uint8 | 0x40A3D | —×16 | degrees per combustion event | x/2 |  | Engine Speed |
| Tip-In Timing Retard Decay (From 200 km/h) | 2D | uint8 | 0x40A2D | —×16 | degrees per combustion event | x/2 |  | Engine Speed |
| Tip-In Timing Retard End (Below 200 km/h) | 2D | uint8 | 0x40A0D | —×16 | s | x*0.01 |  | Engine Speed |
| Tip-In Timing Retard End (From 200 km/h) | 2D | uint8 | 0x40A1D | —×16 | s | x*0.01 |  | Engine Speed |
| Tip-In Timing Retard Start (Below 200 km/h) | 2D | uint8 | 0x409ED | —×16 | s | x*0.01 |  | Engine Speed |
| Tip-In Timing Retard Start (From 200 km/h) | 2D | uint8 | 0x409FD | —×16 | s | x*0.01 |  | Engine Speed |
| Tip-In Timing Retard Temperature Adder | 2D | uint8 | 0x409BD | —×16 | degrees retard | x/2 |  | Temperature |
| Tip-Out Timing Retard | 3D | uint8 | 0x21E0C | 16×6 | degrees retard | x/2 | Pressure | Gear |
| Torque Reduction Spark Retard | 2D | uint8 | 0x38248 | —×16 | degrees retard | x/2 |  | Requested Spark Torque Share |

## Ignition Timing//Timing Compensations

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Base Timing Coolant Compensation (Alternate, Above 5000 RPM) | 2D | int8 | 0x40BC7 | —×16 | degrees | x/2 |  | Coolant Temp |
| Base Timing Coolant Compensation (Alternate, Below 5000 RPM) | 2D | int8 | 0x40BB7 | —×16 | degrees | x/2 |  | Coolant Temp |
| Base Timing Coolant Compensation (TGV Closed) | 2D | int16 | 0x3B182 | —×16 | degrees | x/10 |  | Coolant Temp |
| Base Timing Coolant Compensation (TGV Open) | 2D | int16 | 0x3B1A2 | —×16 | degrees | x/10 |  | Coolant Temp |
| Base Timing Coolant Compensation Weight (TGV Closed) | 3D | uint16 | 0x3A922 | 16×22 | % | x | Engine Load | Engine Speed |
| Base Timing Coolant Compensation Weight (TGV Open) | 3D | uint16 | 0x3ABE2 | 16×22 | % | x | Engine Load | Engine Speed |
| Base Timing IAT Compensation | 2D | int8 | 0x393A0 | —×16 | degrees | x/2 |  | Intake Air Temp |
| Base Timing IAT Compensation Multiplier | 3D | uint8 | 0x40A57 | 16×22 | multiplier | x/128 | Engine Load | Engine Speed |
| Filtered RPM Rate Timing Term | 2D | int16 | 0x3836C | —×5 | degrees | x*100/512 |  | Filtered RPM Change |
| Timing Request Enrichment Retard | 3D | uint8 | 0x38282 | 9×3 | degrees | (x-128)/2 | Engine Speed | Engine Load |

## Sensors

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| A/F Sensor Scaling (Near Stoich) | 2D | uint16 | 0x627BE | —×64 | AFR (gasoline) | x/43194*14.7 |  | A/F Sensor Signal |
| A/F Sensor Scaling (Wide Range) | 2D | uint16 | 0x6273E | —×64 | AFR (gasoline) | x/43194*14.7 |  | A/F Sensor Signal |
| Barometric Sensor Enable | BitwiseSwitch | bit | 0x235AD |  |  |  |  | bit 7: Enabled |
| Barometric Sensor Multiplier | 1D | uint16 | 0x31064 |  | kPa per V | x/5 |  |  |
| Barometric Sensor Offset | 1D | int16 | 0x31066 |  | kPa | x/256 |  |  |
| Battery Temperature Sensor Scaling | 2D | uint8 | 0x6485C | —×16 | degrees F | (x-50)*1.8+32 |  | Sensor Voltage |
| Coolant Temp Sensor Scaling | 2D | uint16 | 0x625D2 | —×32 | degrees F | (x/256-50)*1.8+32 |  | Sensor Voltage |
| Coolant Temp Sensor Voltage High Limit (P0118) | 1D | uint16 | 0x626F8 |  | V | x/13107.2 |  |  |
| Coolant Temp Sensor Voltage Low Limit (P0117) | 1D | uint16 | 0x626FA |  | V | x/13107.2 |  |  |
| Fuel Level Sensor Scaling | 2D | uint8 | 0x629C4 | —×16 | % fuel | x/2.19 |  | Fuel Sender |
| Intake Air Temp Sensor 2 Scaling | 2D | uint8 | 0x630B8 | —×32 | degrees F | (x-50)*1.8+32 |  | Sensor Voltage |
| Intake Air Temp Sensor 2 Voltage High Limit (P0098) | 1D | uint16 | 0x626EE |  | V | x/13107.2 |  |  |
| Intake Air Temp Sensor 2 Voltage Low Limit (P0097) | 1D | uint16 | 0x626F2 |  | V | x/13107.2 |  |  |
| Intake Air Temp Sensor Scaling | 2D | uint8 | 0x63098 | —×32 | degrees F | (x-50)*1.8+32 |  | Sensor Voltage |
| Intake Air Temp Sensor Voltage High Limit (P0113) | 1D | uint16 | 0x626F4 |  | V | x/13107.2 |  |  |
| Intake Air Temp Sensor Voltage Low Limit (P0112) | 1D | uint16 | 0x626F6 |  | V | x/13107.2 |  |  |
| MAF Sensor Scaling | 2D | uint32 | 0x30F64 | —×64 | g/s | x/76800 |  | MAF Sensor Voltage (V): 0.000, 0.078, 0.156, 0.234, 0.312, 0.391, 0.469, 0.547, 0.625, 0.703, 0.781, 0.859, 0.938, 1.016, 1.094, 1.172, 1.250, 1.328, 1.406, 1.484, 1.562, 1.641, 1.719, 1.797, 1.875, 1.953, 2.031, 2.109, 2.188, 2.266, 2.344, 2.422, 2.500, 2.578, 2.656, 2.734, 2.812, 2.891, 2.969, 3.047, 3.125, 3.203, 3.281, 3.359, 3.438, 3.516, 3.594, 3.672, 3.750, 3.828, 3.906, 3.984, 4.062, 4.141, 4.219, 4.297, 4.375, 4.453, 4.531, 4.609, 4.688, 4.766, 4.844, 4.922 |
| MAF Sensor Voltage Floor | 1D | uint16 | 0x62C6E |  | V | x/13107.2 |  |  |
| MAF Sensor Voltage High Limit (P0103) | 1D | uint16 | 0x626E6 |  | V | x/13107.2 |  |  |
| MAF Sensor Voltage Low Limit (P0102) | 1D | uint16 | 0x626EA |  | V | x/13107.2 |  |  |
| MAP Sensor Multiplier | 1D | uint16 | 0x64604 |  | kPa per V | x/5 |  |  |
| MAP Sensor Offset | 1D | int16 | 0x64606 |  | kPa | x/256 |  |  |
| MAP Sensor Voltage High Limit (P0108) | 1D | uint16 | 0x61DE6 |  | V | x/13107.2 |  |  |
| MAP Sensor Voltage Low Limit (P0107) | 1D | uint16 | 0x61DE4 |  | V | x/13107.2 |  |  |
| Oil Temp Sensor Scaling | 2D | uint16 | 0x6265E | —×32 | degrees F | (x/256-50)*1.8+32 |  | Sensor Voltage |
| Oil Temp Sensor Voltage High Limit (P0198) | 1D | uint16 | 0x62714 |  | V | x/13107.2 |  |  |
| Oil Temp Sensor Voltage Low Limit (P0197) | 1D | uint16 | 0x62718 |  | V | x/13107.2 |  |  |
| Rail Pressure Sensor Fault Value | 1D | uint16 | 0x6312C |  | psi | x*0.0884730 |  |  |
| Rail Pressure Sensor Gain | 1D | uint8 | 0x63124 |  | psi per V | x*9.05965 |  |  |
| Rail Pressure Sensor Maximum | 1D | uint16 | 0x63126 |  | psi | x*0.0884730 |  |  |
| Rail Pressure Sensor Voltage High Limit (P0193) | 1D | uint16 | 0x61DEA |  | V | x/13107.2 |  |  |
| Rail Pressure Sensor Voltage Low Limit (P0192) | 1D | uint16 | 0x61DE8 |  | V | x/13107.2 |  |  |
| Rail Pressure Sensor Zero-Pressure Voltage | 1D | uint16 | 0x63122 |  | V | x*5/1024 |  |  |
| Rear O2 Sensor Ready Heater Energy Threshold | 2D | uint16 | 0x56E0A | —×8 | rear O2 heater drive (accumulated counts) | x |  | Coolant Temp |

## Torque & Throttle//Requested Torque

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Accelerator Pedal Scaling | 2D | uint16 | 0x62AA6 | —×16 | % | x/655.35 |  | Accelerator Pedal Position |
| Accelerator Pedal Span | 1D | uint16 | 0x62A96 |  | V | x/13107.2 |  |  |
| Requested Torque (Drive Mode 1, Default) | 3D | uint16 | 0x24BEC | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 1, Default, AT/CVT) | 3D | uint16 | 0x255C4 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 1, Default, AT/CVT, Monitor) | 3D | uint16 | 0x50DE6 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 1, Default, Monitor) | 3D | uint16 | 0x5040E | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 2, Sport) | 3D | uint16 | 0x2455C | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 2, Sport, AT/CVT) | 3D | uint16 | 0x24F34 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 2, Sport, AT/CVT, Monitor) | 3D | uint16 | 0x50756 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 2, Sport, Monitor) | 3D | uint16 | 0x4FD7E | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 3, Intelligent) | 3D | uint16 | 0x248A4 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 3, Intelligent, AT/CVT) | 3D | uint16 | 0x2527C | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 3, Intelligent, AT/CVT, Monitor) | 3D | uint16 | 0x50A9E | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 3, Intelligent, Monitor) | 3D | uint16 | 0x500C6 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x25CA6 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 4, Sport Sharp, AT/CVT) | 3D | uint16 | 0x2595E | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Requested Torque (Drive Mode 4, Sport Sharp, AT/CVT, Monitor) | 3D | uint16 | 0x51180 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Requested Torque (Drive Mode 4, Sport Sharp, Monitor) | 3D | uint16 | 0x514C8 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal (Monitor) | Engine Speed |
| Target Torque Fall Ceiling (Alternate) | 3D | uint16 | 0x26BE6 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Ceiling (Low Speed) | 3D | uint16 | 0x2701E | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Ceiling (Normal) | 3D | uint16 | 0x26C4A | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Step A (Alternate) | 3D | uint16 | 0x26CC8 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Step A (Low Speed) | 3D | uint16 | 0x26F56 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Step A (Normal) | 3D | uint16 | 0x26D2C | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Step B (Alternate) | 3D | uint16 | 0x26E8C | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Step B (Low Speed) | 3D | uint16 | 0x26FBA | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Step B (Normal) | 3D | uint16 | 0x26EF0 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Threshold (Alternate) | 3D | uint16 | 0x26DAA | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Threshold (Low Speed) | 3D | uint16 | 0x27082 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Fall Threshold (Normal) | 3D | uint16 | 0x26E0E | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Path B Coolant Rise | 2D | uint16 | 0x29442 | —×16 | degrees F (difference) | (x/409.6-40)*1.8 |  | Coolant Temp |
| Target Torque Rise Path B Low-Speed Time | 2D | uint16 | 0x29482 | —×16 | s | x*0.01 |  | CAN Value |
| Target Torque Rise Path B Pedal-Released Low-Speed Time | 2D | uint16 | 0x29462 | —×16 | s | x*0.01 |  | CAN Value |
| Target Torque Rise Stage 2 Torque (Drive Mode 1, Default) | 3D | uint16 | 0x2642C | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Drive Mode 2, Sport) | 3D | uint16 | 0x26364 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Drive Mode 3, Intelligent) | 3D | uint16 | 0x263C8 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x26490 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Path B, Drive Mode 1, Default) | 3D | uint16 | 0x2937C | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Path B, Drive Mode 2, Sport) | 3D | uint16 | 0x29318 | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Path B, Drive Mode 3, Intelligent) | 3D | uint16 | 0x2934A | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Stage 2 Torque (Path B, Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x293E0 | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Drive Mode 1, Default) | 3D | uint16 | 0x26282 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Drive Mode 2, Sport) | 3D | uint16 | 0x261BA | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Drive Mode 3, Intelligent) | 3D | uint16 | 0x2621E | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x262E6 | 10×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Path B, Drive Mode 1, Default) | 3D | uint16 | 0x292D6 | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Path B, Drive Mode 2, Sport) | 3D | uint16 | 0x29272 | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Path B, Drive Mode 3, Intelligent) | 3D | uint16 | 0x292A4 | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Start Torque (Path B, Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x293AE | 5×5 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 1, Default) | 3D | uint16 | 0x26780 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 1, Default, AT/CVT Coding) | 3D | uint16 | 0x265D6 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 2, Sport) | 3D | uint16 | 0x266B8 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 2, Sport, AT/CVT Coding) | 3D | uint16 | 0x2650E | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 3, Intelligent) | 3D | uint16 | 0x2671C | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 3, Intelligent, AT/CVT Coding) | 3D | uint16 | 0x26572 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x267E4 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Drive Mode 4, Sport Sharp, AT/CVT Coding) | 3D | uint16 | 0x2663A | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 1, Default) | 3D | uint16 | 0x2901C | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 1, Default, AT/CVT Coding) | 3D | uint16 | 0x28F76 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 2, Sport) | 3D | uint16 | 0x28FB8 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 2, Sport, AT/CVT Coding) | 3D | uint16 | 0x28F12 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 3, Intelligent) | 3D | uint16 | 0x28FEA | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 3, Intelligent, AT/CVT Coding) | 3D | uint16 | 0x28F44 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x29080 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 (Path B, Drive Mode 4, Sport Sharp, AT/CVT Coding) | 3D | uint16 | 0x2904E | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 1 Pedal Multiplier | 2D | uint16 | 0x26B9C | —×6 | multiplier | x/255 |  | Accelerator Pedal |
| Target Torque Rise Step Stage 1 Pedal Multiplier (Path B) | 2D | uint16 | 0x2941E | —×6 | multiplier | x/255 |  | Accelerator Pedal |
| Target Torque Rise Step Stage 2 (Drive Mode 1, Default) | 3D | uint16 | 0x26AD4 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 1, Default, AT/CVT Coding) | 3D | uint16 | 0x2692A | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 2, Sport) | 3D | uint16 | 0x26A0C | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 2, Sport, AT/CVT Coding) | 3D | uint16 | 0x26862 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 3, Intelligent) | 3D | uint16 | 0x26A70 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 3, Intelligent, AT/CVT Coding) | 3D | uint16 | 0x268C6 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x26B38 | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Drive Mode 4, Sport Sharp, AT/CVT Coding) | 3D | uint16 | 0x2698E | 10×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 1, Default) | 3D | uint16 | 0x291CC | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 1, Default, AT/CVT Coding) | 3D | uint16 | 0x29126 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 2, Sport) | 3D | uint16 | 0x29168 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 2, Sport, AT/CVT Coding) | 3D | uint16 | 0x290C2 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 3, Intelligent) | 3D | uint16 | 0x2919A | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 3, Intelligent, AT/CVT Coding) | 3D | uint16 | 0x290F4 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 4, Sport Sharp) | 3D | uint16 | 0x29230 | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 (Path B, Drive Mode 4, Sport Sharp, AT/CVT Coding) | 3D | uint16 | 0x291FE | 5×5 | ft-lb per 10 ms | (x/80-200)*0.7375621 | Engine Speed | Gear |
| Target Torque Rise Step Stage 2 Pedal Multiplier | 2D | uint16 | 0x26BB4 | —×6 | multiplier | x/255 |  | Accelerator Pedal |
| Target Torque Rise Step Stage 2 Pedal Multiplier (Path B) | 2D | uint16 | 0x29436 | —×6 | multiplier | x/255 |  | Accelerator Pedal |

## Torque & Throttle//Throttle Control & Throttle Model

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Idle Air Request Limit (Coolant) | 2D | uint16 | 0x23664 | —×16 | idle air (ECU units) | x |  | Coolant Temp |
| Idle Air Request to Throttle Area | 2D | uint16 | 0x23644 | —×16 | mm^2 (effective throttle area) | x/10 |  | Idle Air |
| Idle Air Request to Throttle Area (Monitor) | 2D | uint16 | 0x4FD0C | —×16 | mm^2 (effective throttle area) | x/10 |  | Idle Air |
| Start Throttle Opening Add (Coolant) | 2D | uint16 | 0x2B8DC | —×16 | % throttle | x/460.09 |  | Coolant Temp |
| Start Throttle Opening Add (Monitor) | 2D | uint16 | 0x538F6 | —×16 | % throttle | x/460.09 |  | Coolant Temp |
| Throttle Air Spark Compensation Limit | 2D | uint16 | 0x107E8 | —×16 | multiplier | x/8192 |  | Ignition Timing |
| Throttle Area from Opening | 2D | uint16 | 0x23684 | —×16 | mm^2 (effective throttle area) | x/10 |  | Throttle Opening |
| Throttle Area from Opening (Monitor) | 2D | uint16 | 0x4F390 | —×16 | mm^2 (effective throttle area) | x/10 |  | Throttle Opening |
| Throttle Command Rate Term | 2D | uint16 | 0x2A7B6 | —×8 | raw | x |  | Throttle Command Change |
| Throttle Command Term | 2D | uint16 | 0x2A796 | —×8 | raw | x |  | Throttle Opening |
| Throttle Limit (Fuel Pressure Fault) | 2D | uint16 | 0x1078C | —×16 | % throttle | (x-10)/460.09 |  | Engine Speed |
| Throttle Limit (Injector Circuit Fault) | 2D | uint16 | 0x107AC | —×16 | % throttle | (x-10)/460.09 |  | Engine Speed |
| Throttle Limit (Rail Pressure Deviation) | 2D | uint16 | 0x2B8B4 | —×16 | % throttle | (x-10)/460.09 |  | Engine Speed |
| Throttle Limit (Unused Mode) | 2D | uint16 | 0x1076C | —×16 | % throttle | (x-10)/460.09 |  | Engine Speed |
| Throttle Offset Limit Baro Factor | 2D | uint8 | 0x11AE4 | —×8 | multiplier | x/128 |  | Barometric Pressure |
| Throttle Offset Limit IAT Factor | 2D | uint8 | 0x11AEC | —×8 | multiplier | x/128 |  | Intake Air Temp |
| Throttle Offset RPM Threshold (Coolant) | 2D | uint16 | 0x10850 | —×16 | RPM | x*0.1953125 |  | Coolant Temp |
| Throttle Offset Step Baro Factor | 2D | uint8 | 0x11AD4 | —×8 | multiplier | x/128 |  | Barometric Pressure |
| Throttle Offset Step IAT Factor | 2D | uint8 | 0x11ADC | —×8 | multiplier | x/128 |  | Intake Air Temp |
| Throttle Opening (Monitor) | 2D | uint16 | 0x53872 | —×16 | % throttle | x*400/706/256 |  | Throttle Area |
| Throttle Opening (Required Area) | 2D | uint16 | 0x2B534 | —×16 | % throttle | x*400/706/256 |  | Required Throttle Area FFF8AFB4 |
| Throttle Opening from Target Torque (Cruise, TGV Closed) | 3D | uint16 | 0x27484 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Closed, EGR) | 3D | uint16 | 0x278A4 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Closed, EGR, Monitor) | 3D | uint16 | 0x521A0 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Closed, Monitor) | 3D | uint16 | 0x51D80 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Open) | 3D | uint16 | 0x27CC4 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Open, EGR) | 3D | uint16 | 0x280E4 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Open, EGR, Monitor) | 3D | uint16 | 0x529E0 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (Cruise, TGV Open, Monitor) | 3D | uint16 | 0x525C0 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Closed) | 3D | uint16 | 0x23B6C | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Closed, EGR) | 3D | uint16 | 0x2858E | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Closed, EGR, Monitor) | 3D | uint16 | 0x52E8A | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Closed, Monitor) | 3D | uint16 | 0x4F878 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Open) | 3D | uint16 | 0x23708 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Open, EGR) | 3D | uint16 | 0x289AE | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Open, EGR, Monitor) | 3D | uint16 | 0x532AA | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening from Target Torque (TGV Open, Monitor) | 3D | uint16 | 0x4F414 | 24×22 | % throttle | x/655.35 | Target Torque | Engine Speed |
| Throttle Opening Map Reference Torque | 2D | uint16 | 0x23FB6 | —×21 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Throttle Opening Map Reference Torque (Monitor) | 2D | uint16 | 0x4FCC2 | —×21 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Throttle Required Area | 3D | uint16 | 0x108D2 | 24×26 | mm^2 (effective throttle area) | x/10 | Throttle Request FFF8AFA8 | Engine Speed |
| Throttle Required Area (Monitor) | 3D | uint16 | 0x53EDE | 24×26 | mm^2 (effective throttle area) | x/10 | Multiplier | Engine Speed |
| Throttle Torque Request Cap | 1D | uint16 | 0x1076A |  | ft-lb | (x/80-200)*0.7375621 |  |  |
| Torque Fraction from Throttle Area | 3D | uint16 | 0x22BE4 | 24×24 | multiplier | x/32768 | Throttle Area | Engine Speed |
| Torque Fraction from Throttle Area (Monitor) | 3D | uint16 | 0x51810 | 24×24 | multiplier | x/32768 | Throttle Area | Engine Speed |

## Torque & Throttle//Torque Limits & Engine Protection

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Cylinder Cut Torque Ratio (1 Cylinder) | 1D | uint8 | 0x2AE4F |  | % of unreduced torque | x/2.56 |  |  |
| Cylinder Cut Torque Ratio (2 Cylinders) | 1D | uint8 | 0x2AE50 |  | % of unreduced torque | x/2.56 |  |  |
| Cylinder Cut Torque Ratio (3 Cylinders) | 1D | uint8 | 0x2AE51 |  | % of unreduced torque | x/2.56 |  |  |
| Cylinder Cut Torque Ratio (4 Cylinders) | 1D | uint8 | 0x2AE52 |  | % of unreduced torque | x/2.56 |  |  |
| Cylinder Cut Torque Ratio Hysteresis | 1D | uint8 | 0x2AE53 |  | % of unreduced torque | x/2.56 |  |  |
| External Torque Limit Baro Factor | 2D | uint16 | 0x273C4 | —×8 | multiplier | x/16384 |  | Barometric Pressure |
| External Torque Limit IAT Factor | 2D | uint16 | 0x273E4 | —×8 | multiplier | x/16384 |  | Intake Air Temp |
| Fail-Safe Rev Limit (Injector Driver Fault) | 1D | uint16 | 0x107D2 |  | RPM | x*0.1953125 |  |  |
| Fail-Safe Rev Limit (Rail Pressure Fault) | 1D | uint16 | 0x107D0 |  | RPM | x*0.1953125 |  |  |
| Fail-Safe Rev Limit (Unused Fault Flag) | 1D | uint16 | 0x107D4 |  | RPM | x*0.1953125 |  |  |
| Fail-Safe Rev Limit Hysteresis | 1D | uint16 | 0x107CC |  | RPM | x*0.1953125 |  |  |
| Fail-Safe Rev Limit Minimum Above Idle Target | 1D | uint16 | 0x107CE |  | RPM | x*0.1953125 |  |  |
| Limit-State Spark: Normal Target in Rev/Overboost Cut | BitwiseSwitch | bit | 0x2AAAA |  |  |  |  | bit 7: Normal target |
| Limit-State Spark: Normal Target in Speed Limit | BitwiseSwitch | bit | 0x2AAAA |  |  |  |  | bit 6: Normal target |
| Maximum Torque (DAM) | 3D | uint16 | 0x24402 | 14×6 | ft-lb | (x/80-200)*0.7375621 | Engine Speed | Dynamic Advance Multiplier |
| Maximum Torque (IAT) | 3D | uint16 | 0x26036 | 12×14 | ft-lb | (x/80-200)*0.7375621 | Intake Air Temp | Engine Speed |
| Maximum Torque (Knock Event) | 3D | uint16 | 0x2A196 | 20×21 | ft-lb | (x/80-200)*0.7375621 | Accelerator Pedal | Engine Speed |
| Overboost Cut Hysteresis (Limit State) | 1D | uint16 | 0x243D8 |  | psi | x/256*0.1450377 |  |  |
| Overboost Cut Margin (Limit State) | 1D | uint16 | 0x243D6 |  | psi | x/256*0.1450377 |  |  |
| Overboost Delay | 1D | uint8 | 0x243E8 |  | s | x/100 |  |  |
| Overboost Flag Reset Margin | 1D | int16 | 0x243E6 |  | psi | x/256*0.1450377 |  |  |
| Overboost Limit | 2D | uint8 | 0x31BD2 | —×19 | psi (gauge) | (x+13.297-101.325)*0.1450377 |  | Engine Speed |
| Overboost Margin | 1D | uint16 | 0x243E4 |  | psi | x/256*0.1450377 |  |  |
| Park/Neutral RPM Limit (AT/CVT) | 1D | uint16 | 0x24506 |  | RPM | x*0.1953125 |  |  |
| Park/Neutral RPM Limit Hysteresis (AT/CVT) | 1D | uint16 | 0x24508 |  | RPM | x*0.1953125 |  |  |
| Pedal Limits Disable | BitwiseSwitch | bit | 0x625C3 |  |  |  |  | bit 7: Disabled |
| Rev Limit Full Cut Reset RPM | 1D | uint16 | 0x2431A |  | RPM | x*0.1953125 |  |  |
| Rev Limit Full Cut RPM | 1D | uint16 | 0x2431C |  | RPM | x*0.1953125 |  |  |
| Rev Limit Full Cut Speed Threshold | 1D | uint8 | 0x243DA |  | km/h | x |  |  |
| Rev Limit Full Cut Speed Threshold Hysteresis | 1D | uint8 | 0x243DB |  | km/h | x |  |  |
| Rev Limit Reset Maximum MAP | 1D | uint16 | 0x243E2 |  | psi (gauge) | ((x+3404)/256-101.325)*0.1450377 |  |  |
| Rev Limit Reset RPM | 1D | uint16 | 0x243D0 |  | RPM | x*0.1953125 |  |  |
| Rev Limit RPM | 1D | uint16 | 0x243CE |  | RPM | x*0.1953125 |  |  |
| Rev Limit Stage 1 RPM | 1D | uint16 | 0x24318 |  | RPM | x*0.1953125 |  |  |
| Rev Limit Stage 2 RPM (Stage 1 Hold) | 1D | uint16 | 0x24316 |  | RPM | x*0.1953125 |  |  |
| Rev/Boost Limit Torque (Base) | 2D | uint16 | 0x24360 | —×11 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Rev/Boost Limit Torque (Stage 1) | 2D | uint16 | 0x24334 | —×11 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Rev/Boost Limit Torque (Stage 2) | 2D | uint16 | 0x2434A | —×11 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Rev/Boost Limit Torque Caps Enable | BitwiseSwitch | bit | 0x2ADE6 |  |  |  |  | bit 0: Enabled |
| Rev/Boost Limit Torque Stage 1 MAP | 1D | uint16 | 0x24378 |  | psi (gauge) | ((x+3404)/256-101.325)*0.1450377 |  |  |
| Rev/Boost Limit Torque Stage 1 Reset MAP | 1D | uint16 | 0x24376 |  | psi (gauge) | ((x+3404)/256-101.325)*0.1450377 |  |  |
| Rev/Boost Limit Torque Stage 2 Hold MAP | 1D | uint16 | 0x243D4 |  | psi (gauge) | ((x+3404)/256-101.325)*0.1450377 |  |  |
| Vehicle Speed Limit | 1D | uint8 | 0x243CC |  | km/h | x |  |  |
| Vehicle Speed Limit (Pedal) | 2D | uint8 | 0x62B2A | —×4 | % of pedal request | x/2.55 |  | Speed |
| Vehicle Speed Limit (Pedal) Minimum RPM | 1D | uint16 | 0x62AA2 |  | RPM | x*0.1953125 |  |  |
| Vehicle Speed Limit (Pedal) Speed Signal Fault RPM Limit | 2D | uint8 | 0x62B06 | —×4 | % of pedal request | x/2.55 |  | Engine Speed |
| Vehicle Speed Limit (Pedal, Drive Mode 3, Intelligent) | 2D | uint8 | 0x62B1E | —×4 | % of pedal request | x/2.55 |  | Speed |
| Vehicle Speed Limit (Pedal, VDC Flag) | 2D | uint8 | 0x62B42 | —×4 | % of pedal request | x/2.55 |  | Speed |
| Vehicle Speed Limit (Pedal, VDC Flag) Minimum RPM | 1D | uint16 | 0x62AA4 |  | RPM | x*0.1953125 |  |  |
| Vehicle Speed Limit (Pedal, VDC Flag) Speed Signal Fault RPM Limit | 2D | uint8 | 0x62B12 | —×4 | % of pedal request | x/2.55 |  | Engine Speed |
| Vehicle Speed Limit (Pedal, VDC Flag, Drive Mode 3, Intelligent) | 2D | uint8 | 0x62B36 | —×4 | % of pedal request | x/2.55 |  | Speed |
| Vehicle Speed Limit Full Cut Speed | 1D | uint8 | 0x243E9 |  | km/h | x |  |  |
| Vehicle Speed Limit Full Cut Speed Hysteresis | 1D | uint8 | 0x2A7FC |  | km/h | x |  |  |
| Vehicle Speed Limit Minimum RPM | 1D | uint8 | 0x243DC |  | RPM | x*25 |  |  |
| Vehicle Speed Limit Offset | 1D | uint8 | 0x243D2 |  | km/h | x |  |  |
| Vehicle Speed Limit Reset Maximum MAP | 1D | uint16 | 0x243DE |  | psi (gauge) | ((x+3404)/256-101.325)*0.1450377 |  |  |
| Vehicle Speed Limit Reset Maximum MAP Hysteresis | 1D | uint16 | 0x243E0 |  | psi | x/256*0.1450377 |  |  |

## Torque & Throttle//Torque Model

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Air Quantity Filter Rate | 2D | uint16 | 0x2B86E | —×16 | fraction per pass | x/65536 |  | Engine Speed |
| Air Quantity for Torque | 3D | uint16 | 0x2B62E | 16×16 | raw | x | Torque | Engine Speed |
| Air-Path Lag Rate (Steady) | 2D | uint16 | 0x2B84E | —×16 | fraction per pass | x/65536 |  | Airflow |
| Air-Path Lag Rate (Torque Rising) | 2D | uint16 | 0x2B82E | —×16 | fraction per pass | x/65536 |  | Airflow |
| Engine Torque from Load (DAM 0, TGV Closed) | 3D | uint16 | 0x3EB6E | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 0, TGV Closed, EGR) | 3D | uint16 | 0x3F4E8 | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 0, TGV Open) | 3D | uint16 | 0x3ED9E | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 0, TGV Open, EGR) | 3D | uint16 | 0x3F6E8 | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 1.0, TGV Closed) | 3D | uint16 | 0x3E70E | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 1.0, TGV Closed, EGR) | 3D | uint16 | 0x3F0E8 | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 1.0, TGV Open) | 3D | uint16 | 0x3E93E | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (DAM 1.0, TGV Open, EGR) | 3D | uint16 | 0x3F2E8 | 16×16 | ft-lb | (x/80-200)*0.7375621 | Engine Load | Engine Speed |
| Friction and Pumping Torque Loss | 3D | uint16 | 0x2B054 | 24×24 | ft-lb | (x/80-200)*0.7375621 | Pressure | Engine Speed |
| Friction and Pumping Torque Loss (Monitor) | 3D | uint16 | 0x53970 | 24×24 | ft-lb | (x/80-200)*0.7375621 | Pressure | Engine Speed |
| Full-Load Reference Brake Torque | 2D | uint16 | 0x2B4D4 | —×24 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Full-Load Reference Brake Torque (Monitor) | 2D | uint16 | 0x53DF0 | —×24 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Full-Load Reference Torque IAT Factor | 2D | uint16 | 0x10732 | —×16 | multiplier | x/32768 |  | Intake Air Temp |
| Full-Load Reference Torque Loss | 2D | uint16 | 0x2B504 | —×24 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Full-Load Reference Torque Loss (Monitor) | 2D | uint16 | 0x53E20 | —×24 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Ignition Efficiency vs Retard | 2D | uint16 | 0x2AFAC | —×16 | multiplier | x/32768 |  | Timing Retard |
| Primary Ignition (TGV Closed, AVCS Active) | 3D | uint8 | 0x38476 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Primary Ignition (TGV Closed, AVCS Inactive) | 3D | uint8 | 0x385D6 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Primary Ignition (TGV Open, AVCS Active) | 3D | uint8 | 0x38736 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Primary Ignition (TGV Open, AVCS Inactive) | 3D | uint8 | 0x38896 | 16×22 | degrees | (x-32)/2 | Engine Load | Engine Speed |
| Spark Air Compensation Limiter | 3D | uint8 | 0x11F5A | 16×16 | multiplier | x/256 | Coolant Temp | Multiplier |
| Spark Air Compensation Limiter (Alt) | 3D | uint8 | 0x2AE9C | 16×16 | multiplier | x/256 | Coolant Temp | Multiplier |
| Spark Air Compensation Limiter (Alt, TGV Closed) | 3D | uint8 | 0x11B98 | 16×16 | multiplier | x/256 | Coolant Temp | Multiplier |
| Spark Air Compensation Limiter (TGV Closed) | 3D | uint8 | 0x11E5A | 16×16 | multiplier | x/256 | Coolant Temp | Multiplier |
| Spark Air Compensation Limiter Baro Factor | 3D | uint8 | 0x11B08 | 8×8 | multiplier | x/64 | Barometric Pressure | Multiplier |
| Spark Compensation Event Decay Step | 3D | uint16 | 0x118A6 | 16×16 | multiplier | x/8192 | Coolant Temp | Engine Speed |
| Spark Compensation Event Decay Step (Alt) | 3D | uint16 | 0x116A6 | 16×16 | multiplier | x/8192 | Coolant Temp | Engine Speed |
| Spark Compensation Event Hold Time | 2D | uint16 | 0x10E86 | —×16 | crank half-revolutions | x |  | Engine Speed |
| Spark Compensation Event Initial Hold | 3D | uint16 | 0x114A6 | 16×16 | raw | x | Coolant Temp | Engine Speed |
| Spark Compensation Event Initial Hold (Alt) | 3D | uint16 | 0x112A6 | 16×16 | raw | x | Coolant Temp | Engine Speed |
| Spark Compensation Event Start Value | 3D | uint16 | 0x110A6 | 16×16 | multiplier | x/8192 | Coolant Temp | Engine Speed |
| Spark Compensation Event Start Value (Alt) | 3D | uint16 | 0x10EA6 | 16×16 | multiplier | x/8192 | Coolant Temp | Engine Speed |
| Spark Compensation Filter Rate (High Pressure) | 2D | uint16 | 0x2AFD2 | —×8 | fraction per pass | x/65536 |  | Engine Speed |
| Torque Delay | 2D | uint16 | 0x10E46 | —×16 | crank half-revolutions | x |  | Engine Speed |
| Torque Model Filter Multiplier A | 2D | uint16 | 0x10872 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (Alt) | 2D | uint16 | 0x10892 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (Alt, Below Idle Target) | 2D | uint16 | 0x11B48 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (Alt, Below Idle Target, TGV Closed) | 2D | uint16 | 0x11DD8 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (Alt, TGV Closed) | 2D | uint16 | 0x11DB8 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (Below Idle Target) | 2D | uint16 | 0x11B68 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (Below Idle Target, TGV Closed) | 2D | uint16 | 0x11DF8 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier A (TGV Closed) | 2D | uint16 | 0x11D98 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier B | 2D | uint16 | 0x108B2 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier C | 2D | uint16 | 0x10830 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier C (Alt) | 2D | uint16 | 0x10810 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier C (Alt, TGV Closed) | 2D | uint16 | 0x11E18 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Model Filter Multiplier C (TGV Closed) | 2D | uint16 | 0x11E38 | —×16 | multiplier | x/512 |  | Coolant Temp |
| Torque Response Filter Weight (Throttle Closing) | 2D | uint16 | 0x10752 | —×8 | filter weight | x |  | Engine Speed |
| Torque Response Filter Weight (Throttle Opening) | 2D | uint16 | 0x40D06 | —×8 | filter weight | x |  | Engine Speed |

## Vehicle Functions//Brake Override & VDC

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Brake Booster Vacuum Model Manifold Threshold | 2D | uint16 | 0x4DF56 | —×5 | psi (MAP - baro) | (x-12800)/128*0.1450377 |  | Barometric Pressure |
| Brake Booster Vacuum Model Maximum | 2D | uint16 | 0x4DD9E | —×5 | psi | x/256*0.1450377 |  | Barometric Pressure |
| Brake Override Brake Pressure Threshold | 3D | uint8 | 0x4DDE0 | 6×5 | VDC brake pressure value | x | Vehicle Speed | Boost Error |
| Brake Override Deceleration Threshold (No Pressure Signal) | 3D | uint16 | 0x4DF72 | 4×3 | ms per km/h of speed drop | x | Vehicle Speed | Accelerator Pedal |
| Brake Override Delay | 3D | uint16 | 0x4DE1E | 4×5 | s | x*0.01 | Vehicle Speed | Accelerator Pedal |
| Brake Override Pedal Limit Floor | 2D | uint16 | 0x4DD6C | —×4 | % | x/655.35 |  | Vehicle Speed |
| Brake Override Pedal Limit Ramp-Down Rate | 2D | uint16 | 0x4DD64 | —×4 | % pedal per s | x*100/655.35 |  | Vehicle Speed |
| Brake Override Recovery Rate (Pedal Held) | 2D | uint16 | 0x4DD7C | —×4 | % pedal per s | x*100/655.35 |  | Vehicle Speed |
| Brake Override Recovery Time | 2D | uint16 | 0x4DDC2 | —×4 | s | x*0.01 |  | Vehicle Speed |
| VDC Torque Request Correction | 2D | uint16 | 0x3E58C | —×16 | ft-lb | (x-10000)/10*0.7375621 |  | Torque |

## Vehicle Functions//CAN-side

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| CAN Engine Torque Fuel-Cut Fade Rate | 2D | uint8 | 0x3EF9E | —×4 | fraction per 10 ms | x/255 |  | Engine Speed |
| Engine Torque from Load (CAN, DAM 0) | 3D | uint16 | 0x3E2EA | 16×16 | ft-lb | (x/10)*0.7375621 | Engine Load | Engine Speed |
| Engine Torque from Load (CAN, DAM 1.0) | 3D | uint16 | 0x3E0EA | 16×16 | ft-lb | (x/10)*0.7375621 | Engine Load | Engine Speed |
| Full-Load Air Flow Boost Limit Factor (CAN Torque) | 2D | uint8 | 0x3E52A | —×8 | multiplier | x/51.2 |  | Pressure Ratio |
| Full-Load Air Flow Estimate (CAN Torque) | 2D | uint16 | 0x3E4EA | —×16 | g/s | x/300 |  | Engine Speed |
| Full-Load Air Flow IAT Factor (CAN Torque) | 2D | uint8 | 0x3E534 | —×8 | multiplier | x/51.2 |  | Temperature Ratio |
| Full-Load Reference Pressure (CAN Torque) | 2D | uint16 | 0x3E50A | —×16 | psia | x/256*0.1450377 |  | Engine Speed |
| Gear Advice Consumption Map | 3D | uint16 | 0x3FE0A | 20×20 | g/kWh (inferred) | x/32 | Engine Speed | Torque |
| Gear Advice Downshift Maximum RPM (Alternate) | 2D | uint16 | 0x403AA | —×8 | RPM | x*0.1953125 |  | Gear |
| Gear Advice Upshift Minimum RPM | 3D | uint16 | 0x4012A | 8×8 | RPM | x*0.1953125 | Gear | Accelerator Pedal |
| Gear Advice Upshift Minimum RPM (Alternate) | 3D | uint16 | 0x401AA | 8×8 | RPM | x*0.1953125 | Gear | Accelerator Pedal |
| Gear Road Speed per 1000 RPM | 2D | uint16 | 0x4032A | —×8 | km/h per 1000 RPM | x/100 |  | Gear |
| Gear Road Speed per 1000 RPM (Alternate) | 2D | uint16 | 0x4033A | —×8 | km/h per 1000 RPM | x/100 |  | Gear |

## Vehicle Functions//Cruise Control

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Cruise Acceleration Cancel Threshold (Meter Cruise Option) | 2D | int16 | 0x3E6CC | —×7 | km/h per s | x/129.28 |  | Speed |
| Cruise Cancel Speed | 2D | uint16 | 0x4BC7C | —×16 | km/h | x/128 |  | Code |
| Cruise Excess Acceleration Threshold (Meter Cruise Option, Alternate) | 2D | int16 | 0x4B302 | —×5 | km/h per s | x/128 |  | Speed |
| Cruise Integrator Preset (After Tap) | 3D | int16 | 0x4C7EE | 9×9 | controller units | x*0.025 | Acceleration | Speed |
| Cruise Integrator Preset (Engage) | 3D | int16 | 0x4C728 | 9×9 | controller units | x*0.025 | Acceleration | Speed |
| Cruise Maximum Speed (km/h Meter) | 2D | uint16 | 0x4BDDC | —×16 | km/h | x/128 |  | Code |
| Cruise Maximum Speed (km/h Meter, Meter Cruise Option) | 2D | uint16 | 0x4BE5C | —×16 | km/h | x/128 |  | Code |
| Cruise Maximum Speed (km/h Meter, Meter Cruise Option, Alternate) | 2D | uint16 | 0x4BE1C | —×16 | km/h | x/128 |  | Code |
| Cruise Maximum Speed (mph Meter) | 2D | uint16 | 0x4BDFC | —×16 | km/h | x/128 |  | Code |
| Cruise Maximum Speed (mph Meter, Meter Cruise Option) | 2D | uint16 | 0x4BE7C | —×16 | km/h | x/128 |  | Code |
| Cruise Maximum Speed (mph Meter, Meter Cruise Option, Alternate) | 2D | uint16 | 0x4BE3C | —×16 | km/h | x/128 |  | Code |
| Cruise Pedal Equivalent (Drive Mode 2, Sport) | 3D | uint16 | 0x4AD1A | 16×16 | % | x/655.35 | Engine Speed | Torque |
| Cruise Pedal Equivalent (Drive Mode 2, Sport, Meter Cruise Option) | 3D | uint16 | 0x4AB1A | 16×16 | % | x/655.35 | Engine Speed | Torque |
| Cruise Pedal Equivalent (Drive Mode 3, Intelligent) | 3D | uint16 | 0x4A51A | 16×16 | % | x/655.35 | Engine Speed | Torque |
| Cruise Pedal Equivalent (Drive Mode 3, Intelligent, Meter Cruise Option) | 3D | uint16 | 0x4A31A | 16×16 | % | x/655.35 | Engine Speed | Torque |
| Cruise Pedal Equivalent (Other Drive Modes) | 3D | uint16 | 0x4A91A | 16×16 | % | x/655.35 | Engine Speed | Torque |
| Cruise Pedal Equivalent (Other Drive Modes, Meter Cruise Option) | 3D | uint16 | 0x4A71A | 16×16 | % | x/655.35 | Engine Speed | Torque |
| Cruise Set Speed Ramp While Accelerating | 2D | uint16 | 0x4AFCE | —×8 | km/h per s | x/128/0.02 |  | Speed |
| Cruise Speed Error Gain (Catch-Up) | 3D | uint16 | 0x4B8BA | 15×13 | gain | x | Speed | Acceleration |
| Cruise Speed Error Gain (Default) | 3D | uint16 | 0x4B5AE | 15×13 | gain | x | Speed | Acceleration |
| Cruise Speed Error Gain (Set-Speed Approach) | 3D | uint16 | 0x4C57E | 15×13 | gain | x | Speed | Acceleration |
| Cruise Speed Error Gain (State 0x23) | 3D | uint16 | 0x4B428 | 15×13 | gain | x | Speed | Acceleration |
| Cruise Speed Error Gain (State 0x40) | 3D | uint16 | 0x4C3C0 | 15×13 | gain | x | Speed | Acceleration |
| Cruise Speed Error Gain (State 0xB0) | 3D | uint16 | 0x4B734 | 15×13 | gain | x | Speed | Acceleration |
| Cruise Speed Error Gain (State 0xC0) | 3D | uint16 | 0x4C202 | 15×13 | gain | x | Speed | Acceleration |
| Cruise Torque Limit Offset | 2D | uint16 | 0x4B000 | —×16 | ft-lb | (x/80-200)*0.7375621 |  | Engine Speed |
| Cruise Vehicle Speed Filter Weight | 3D | uint16 | 0x4B064 | 4×5 | fraction per pass | x/65536 | Vehicle Speed | Vehicle Speed Error |
| Cruise Vehicle Speed from CAN Speed | 3D | uint16 | 0x4B08C | 16×16 | km/h | x/128 | Speed | Code |

## Vehicle Functions//Radiator Fan, Charging & A/C

| Table | Type | Storage type | Address | Size (X×Y) | Units | Expression | X axis | Y axis |
|---|---|---|---|---|---|---|---|---|
| Adaptive Charging Charge Limit | 1D | uint32 | 0x4223C |  | charge (ECU units) | x |  |  |
| Adaptive Charging Current Gain | 1D | uint16 | 0x4225E |  | mV per A | x |  |  |
| Adaptive Charging Integral Deadband Above | 1D | uint16 | 0x42240 |  | A | x/1000 |  |  |
| Adaptive Charging Integral Deadband Below | 1D | uint16 | 0x42242 |  | A | x/1000 |  |  |
| Adaptive Charging Integral Gain | 1D | uint16 | 0x42248 |  | mV per 1000 counts | x |  |  |
| Adaptive Charging Integral Maximum | 1D | int16 | 0x4224A |  | count | x |  |  |
| Adaptive Charging Integral Minimum | 1D | int16 | 0x4224C |  | count | x |  |  |
| Adaptive Charging Integral Step Down | 1D | uint16 | 0x42244 |  | count | x |  |  |
| Adaptive Charging Integral Step Up | 1D | uint16 | 0x42246 |  | count | x |  |  |
| Adaptive Charging Target Current | 2D | int32 | 0x4237C | —×16 | A | x/1000 |  | Percent |
| Adaptive Charging Time Limit | 1D | uint32 | 0x4222C |  | s | x*0.04 |  |  |
| Alternator Command from Target Voltage | 2D | uint16 | 0x42438 | —×16 | % duty (alternator, inferred) | x/16.67 |  | Voltage |
| Battery Capacity | 1D | uint8 | 0x4228C |  | Ah | x |  |  |
| Battery Charge Efficiency (Charging) | 2D | uint8 | 0x423DC | —×14 | % | x |  | Battery Sensor Value |
| Battery Charge Efficiency (Discharging) | 2D | uint8 | 0x423EA | —×14 | % | x |  | Battery Sensor Value |
| Battery Charged Check Window | 1D | uint32 | 0x42228 |  | s | x*0.04 |  |  |
| Battery Charged SOC Hysteresis | 1D | uint16 | 0x42238 |  | % | x/10 |  |  |
| Battery Charged SOC Threshold | 1D | uint16 | 0x42236 |  | % | x/10 |  |  |
| Battery State of Charge Reset Value | 1D | uint16 | 0x42C78 |  | % | x/10 |  |  |
| Charge Control Charge After Start (SOC) | 2D | uint16 | 0x432BC | —×8 | Ah | x/10 |  | Percent |
| Charge Control Delay After Start (SOC, Battery Sensor) | 3D | uint16 | 0x432AA | 3×3 | s | x | Battery Sensor Value | Percent |
| Charge Cycle Length | 1D | uint32 | 0x42230 |  | s | x*0.04 |  |  |
| Charging Feedback Deadband Above | 1D | uint16 | 0x42260 |  | V | x/1000 |  |  |
| Charging Feedback Deadband Below | 1D | uint16 | 0x42262 |  | V | x/1000 |  |  |
| Charging Feedback Integral Gain | 1D | uint16 | 0x42264 |  | % | x |  |  |
| Charging Feedback Integral Maximum | 1D | int16 | 0x4245C |  | V | x/1000 |  |  |
| Charging Feedback Integral Minimum | 1D | int16 | 0x4245E |  | V | x/1000 |  |  |
| Charging Feedback Integral Step Down | 1D | uint16 | 0x42266 |  | V | x/1000 |  |  |
| Charging Feedback Integral Step Up | 1D | uint16 | 0x42268 |  | V | x/1000 |  |  |
| Charging Feedback Minimum RPM | 1D | uint16 | 0x4226A |  | RPM | x*0.1953125 |  |  |
| Charging Feedback Proportional | 2D | int16 | 0x42482 | —×17 | V | x/1000 |  | Voltage |
| Charging Target Temperature Correction | 2D | int16 | 0x423BC | —×16 | V | x/1000 |  | Battery Sensor Value |
| Charging Target Temperature Correction Threshold | 1D | uint16 | 0x4227E |  | V | x/1000 |  |  |
| Charging Target Voltage (Accessory Load) | 1D | uint16 | 0x424AA |  | V | x/1000 |  |  |
| Charging Target Voltage (Adaptive) Maximum | 1D | uint16 | 0x4224E |  | V | x/1000 |  |  |
| Charging Target Voltage (Adaptive) Minimum | 1D | uint16 | 0x42250 |  | V | x/1000 |  |  |
| Charging Target Voltage (Battery Charged) | 1D | uint16 | 0x42280 |  | V | x/1000 |  |  |
| Charging Target Voltage (Mode 1) | 1D | uint16 | 0x4227C |  | V | x/1000 |  |  |
| Charging Target Voltage (Normal) | 1D | uint16 | 0x4227A |  | V | x/1000 |  |  |
| Charging Target Voltage at Start | 1D | uint16 | 0x4245A |  | V | x/1000 |  |  |
| Charging Target Voltage Maximum | 1D | uint16 | 0x424AE |  | V | x/1000 |  |  |
| Charging Target Voltage Minimum | 1D | uint16 | 0x424B0 |  | V | x/1000 |  |  |
| Radiator Fan Duty (A/C, CAN 0x280 Value) | 2D | uint16 | 0x3CDEA | —×9 | % duty | x/655.35 |  | CAN Value |
| Radiator Fan Duty (Coolant) | 2D | uint16 | 0x3CD9E | —×9 | % duty | x/655.35 |  | Coolant Temp |
| Radiator Fan Duty (Coolant, CAN 0x282 Value High) | 2D | uint16 | 0x3CDC2 | —×9 | % duty | x/655.35 |  | Coolant Temp |
| Radiator Fan Duty (Coolant, Flag A807 Set) | 2D | uint16 | 0x3CDB0 | —×9 | % duty | x/655.35 |  | Coolant Temp |

## Tables whose address was not overridden on LF79100P

These still carry the FA20DIT_BASE storage address. **Each one was checked against the LF79103P image and is correct** (see `FINDINGS.md`, section 3).

- `Base Timing: Pedal-Released Tables Enable` — 0x1071E (Diagnostics & Switches//Calibration Switches)
- `Base Timing (EGR Active, TGV Closed)` — 0x1042C (Ignition Timing//Base Timing)
- `Base Timing (EGR Active, TGV Open)` — 0x102CC (Ignition Timing//Base Timing)
- `Base Timing (EGR Off, TGV Closed)` — 0x1016C (Ignition Timing//Base Timing)
- `Base Timing (EGR Off, TGV Open)` — 0x1000C (Ignition Timing//Base Timing)
- `Throttle Air Spark Compensation Limit` — 0x107E8 (Torque & Throttle//Throttle Control & Throttle Model)
- `Throttle Torque Request Cap` — 0x1076A (Torque & Throttle//Throttle Control & Throttle Model)
- `Fail-Safe Rev Limit (Injector Driver Fault)` — 0x107D2 (Torque & Throttle//Torque Limits & Engine Protection)
- `Fail-Safe Rev Limit (Rail Pressure Fault)` — 0x107D0 (Torque & Throttle//Torque Limits & Engine Protection)
- `Fail-Safe Rev Limit (Unused Fault Flag)` — 0x107D4 (Torque & Throttle//Torque Limits & Engine Protection)
- `Fail-Safe Rev Limit Hysteresis` — 0x107CC (Torque & Throttle//Torque Limits & Engine Protection)
- `Fail-Safe Rev Limit Minimum Above Idle Target` — 0x107CE (Torque & Throttle//Torque Limits & Engine Protection)
- `Full-Load Reference Torque IAT Factor` — 0x10732 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Decay Step` — 0x118A6 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Decay Step (Alt)` — 0x116A6 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Hold Time` — 0x10E86 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Initial Hold` — 0x114A6 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Initial Hold (Alt)` — 0x112A6 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Start Value` — 0x110A6 (Torque & Throttle//Torque Model)
- `Spark Compensation Event Start Value (Alt)` — 0x10EA6 (Torque & Throttle//Torque Model)
- `Torque Delay` — 0x10E46 (Torque & Throttle//Torque Model)

