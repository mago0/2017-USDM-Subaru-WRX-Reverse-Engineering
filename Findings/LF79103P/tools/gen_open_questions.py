#!/usr/bin/env python3
"""Generate OPEN_QUESTIONS_PLAN.md + CSVs from a read-only clone of Jengacat/subaru-dit-defs.

Usage: gen_open_questions.py <subaru-dit-defs clone> <out dir (Findings/LF79103P)>
Status overlay: <out dir>/data/open_questions_status.csv (id, status, campaign_ref), maintained by hand from the
CAMPAIGN.md section 4 / 5 verdicts, sets each item's Status column; items without a row keep the built-in default.
Do not edit OPEN_QUESTIONS_PLAN.md or data/open_questions_*.csv by hand: edit the overlay or this script and re-run.
Enumerates, programmatically, every "inferred" marker that applies to LF79103P:
  * RomRaider chain FA20DIT_BASE -> LF79100P -> LF79103P (definitions/romraider/FA20DIT_RomRaider.xml)
  * cross-checked against EcuFlash FA20DIT_BASE_EcuFlash.xml + FA20DIT_LF79103P_EcuFlash.xml
  * docs/guide/*.md table claims, other explicit unknowns, CAN dictionary, hedges (appendix)
"""
import csv, json, re, subprocess, sys, collections
import xml.etree.ElementTree as ET
from pathlib import Path

SRC = Path(sys.argv[1]); OUT = Path(sys.argv[2])
SHA = subprocess.run(['git', '-C', str(SRC), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
RR = SRC / 'definitions/romraider/FA20DIT_RomRaider.xml'
EF_BASE = SRC / 'definitions/ecuflash/Imperial/FA20DIT_BASE_EcuFlash.xml'
EF_ROM = SRC / 'definitions/ecuflash/Imperial/FA20DIT_LF79103P_EcuFlash.xml'
INF = re.compile(r'inferred', re.I)

# ---------- RomRaider effective definition for LF79103P ----------
rr_lines = RR.read_text(encoding='utf-8').split('\n')
root = ET.parse(RR).getroot()
roms = {r.find('romid/xmlid').text: r for r in root.findall('rom') if r.find('romid/xmlid') is not None}
chain = ['FA20DIT_BASE', 'LF79100P', 'LF79103P']
assert roms['LF79103P'].get('base') == 'LF79100P' and roms['LF79100P'].get('base') == 'FA20DIT_BASE'
# block line ranges for line refs
starts = [i for i, l in enumerate(rr_lines) if l.startswith(' <rom')]
ends = [i for i, l in enumerate(rr_lines) if l.startswith(' </rom>')]
blk = {}
for s, e in zip(starts, ends):
    m = re.search(r'<xmlid>(\w+)', '\n'.join(rr_lines[s:s + 4]))
    if m and m.group(1) in chain: blk[m.group(1)] = (s, e)
def rr_line(rid, name):
    s, e = blk[rid]; pat = ('name="' + name + '"').replace('&', '&amp;')
    for i in range(s, e):
        l = rr_lines[i].lstrip()
        if l.startswith('<table') and pat in l: return i + 1
    return None
eff = {}
occ_rr = {}
for rid in chain:
    r = roms[rid]
    occ_rr[rid] = len(INF.findall(ET.tostring(r, encoding='unicode')))
    for t in r.findall('table'):
        n = t.get('name'); e = dict(eff.get(n, {'name': n}))
        d = t.find('description')
        if d is not None and d.text: e['desc'] = d.text; e['src'] = rid
        units = sorted({s.get('units') for s in t.iter('scaling') if s.get('units') and INF.search(s.get('units'))})
        if units: e['units'] = units; e.setdefault('src', rid)
        if t.get('category'): e['category'] = t.get('category')
        if t.get('storageaddress'): e['addr'] = t.get('storageaddress')
        e.setdefault('src', rid); eff[n] = e
n_eff = len(eff)
def_items = [e for e in eff.values() if INF.search(e.get('desc', '')) or e.get('units')]

# ---------- EcuFlash cross-check ----------
ef_lines = EF_BASE.read_text(encoding='utf-8').split('\n')
efb = ET.parse(EF_BASE).getroot(); efr = ET.parse(EF_ROM).getroot()
ef_addr = {t.get('name'): t.get('address') for t in efr.findall('table')}
ef_set = set()
for t in efb.findall('table'):
    txt = ET.tostring(t, encoding='unicode')
    if INF.search(txt): ef_set.add(t.get('name'))
ef_occ = len(INF.findall(EF_BASE.read_text(encoding='utf-8')))
rr_set = {e['name'] for e in def_items}
assert rr_set == ef_set, (rr_set ^ ef_set)
def ef_line(name):
    pat = f'<table name="{name}"'.replace('&', '&amp;')
    for i, l in enumerate(ef_lines):
        if l.lstrip().startswith(pat): return i + 1

# ---------- guide (TABLE_REFERENCE etc.) ----------
names_by_len = sorted(eff, key=len, reverse=True)
guide = []
for f in sorted((SRC / 'docs').rglob('*.md')) + [SRC / 'README.md', SRC / 'definitions/README.md', SRC / 'tools/README.md', SRC / 'logger/README.md']:
    for ln, l in enumerate(f.read_text(encoding='utf-8').split('\n'), 1):
        if INF.search(l):
            m = re.match(r'\|\s*\*\*(.+?)\*\*', l)
            tname = m.group(1) if m and m.group(1) in eff else None
            guide.append(dict(file=str(f.relative_to(SRC)), line=ln, table=tname, text=l.strip()))
guide_only_tables = [g for g in guide if g['table'] and g['table'] not in rr_set]

def sent(text, pat=INF):
    parts = re.split(r'(?<=[.;])\s+', text.replace('\n', ' '))
    return ' '.join(p.strip() for p in parts if pat.search(p))

# ---------- clusters ----------
C = collections.OrderedDict()
def cl(key, cls, phase, hyp, method, falsify, deps, confirm=''):
    C[key] = dict(cls=cls, phase=phase, hyp=hyp, method=method, falsify=falsify, deps=deps, confirm=confirm)

cl('SCALE255', 'STATIC', 'S1',
   'The RPM multiplier is applied so that raw 255 = x1.0.',
   'From the lookup call that reads the table at its data address, follow the returned value to the multiply. Record the exact arithmetic: `mulu`/`dmulu` + `shlr8` (=/256, so 255 = 0.996) vs a divide by 255 vs a float convert and multiply by a constant. Read the constant from the ROM bytes. Write it as a closed-form expression and add a `verify_findings.py` check on the instruction bytes.',
   'The arithmetic is not x/255: for example `>>8` (255 = 0.996, a 0.4% error) or a different reference such as 128 = x1.0.',
   'S0')
cl('FUEL_ROLE', 'STATIC', 'S1',
   'The table is a warm-up enrichment: its axis is coolant temperature and its output enriches fuel.',
   'Resolve the descriptor that points at the data address. Find the input-axis RAM variable passed to the lookup and show that it is the coolant variable: the same RAM address that the SSM coolant parameter (P2) reads in the ROM\'s SSM parameter table. Follow the output into the fuel-factor "largest of five enrichment sources" path.',
   'The axis variable is not ECT (for example IAT, oil temperature, or a time counter), or the output never reaches the fuel factor.',
   'S0', 'LIVE optional: on a cold start, log ECT and the A/F command, and compare the decay of extra fuel against the table curve.')
cl('FILM', 'STATIC', 'S1',
   'The target is a fuel-film mass: when the target rises, the difference is added to the next injections and then decays.',
   'Trace the consumer of the lookup result. Show a stored previous value, a difference (new − old), an add into the injection quantity, and a decay (exponential or step) applied per cycle. Identify the decay constant\'s calibration address.',
   'There is no difference/decay structure (for example a static multiplier), or the difference is not added to the fuel quantity.',
   'S0', 'DYNAMIC: drive the function in the emulator with a step in load and check that the injected-quantity delta matches the table delta, then decays.')
cl('TIPIN', 'STATIC', 'S3',
   '"Tip-in": the extra pulse is triggered by an opening rate of pedal/throttle (accel enrichment).',
   'Find the gate that enables the extra pulse. Trace each operand of its compare back to its producer and show that one is a time derivative (current − previous sample) of throttle angle, pedal, or load, compared with a positive threshold.',
   'The trigger fires on a closing rate, on rpm alone, or on a non-derivative input.',
   'S0', 'DYNAMIC: in the emulator, apply a step in throttle and check that the extra pulse appears only on positive steps.')
cl('START', 'DYNAMIC', 'D2',
   'The three start-type tables map to start-type states: first start, restart after key-off, and restart after a stall with the ignition still on.',
   'STATIC pre-step (S2): find the start-type index used to select among the (First / Key-Off / Stall) tables. Enumerate every writer of that RAM byte and the conditions at each (reset vector path, ignition/main-relay input port, rpm == 0 while IG on). DYNAMIC (D2, no flash): on the car, read the RAM byte with an SSM memory read (OBDX Pro with a verified compatible FOSS SSM logger, address from the static step) in three pre-registered scenarios, 3 repeats each: (a) battery reconnect then first crank, (b) key off ≥ 10 s then crank, (c) stall the engine at standstill (clutch release in 1st, brake held), then crank with the key still on.',
   'The observed values do not map 1:1 to the scenarios, or the writer conditions do not involve IG-off vs stall.',
   'S0; the static pre-step comes before D2; the same index covers the whole START cluster')
cl('CAT', 'STATIC', 'S3',
   'Catalyst-heating readiness: after the idle-stability time, catalyst heating proceeds (role "after that" inferred).',
   'Find the timer compared against this value and every consumer of the resulting flag. List what each consumer changes (combustion mode, ignition retard, rail pressure, stratified start).',
   'The flag gates nothing related to catalyst heating.',
   'S0')
cl('BASETIMING', 'STATIC', 'S2',
   'The four Base Timing maps are switched by the EGR module (EGR off vs EGR active), and by TGV.',
   'Already done (see egr_timing_path.md): selector `FUN_000D1924` picks EGR-active vs EGR-off from param_3 = RAM `0xFFF8ADD1` bit 7, and TGV from `0xFFF8AE44` bit 4. Bit 7 is written at `0x109150` from the hysteresis gate `FUN_0010A4D4` on the EGR-rate/model path (`FUN_0010A02C`; EGR Enable `0x037C0A` bit 5 is one input). New, byte-verified for this plan: descriptors `0x65B78`→`0x0102CC` (EGR Active, TGV Open), `0x65B8C`→`0x01042C` (EGR Active, TGV Closed), `0x65BA0`→`0x01000C` (EGR Off, TGV Open), `0x65BB4`→`0x01016C` (EGR Off, TGV Closed). These match Jengacat\'s LF79103P addresses exactly. Remaining: (1) show that `0x109150` lies in a function reachable only from the EGR task (call graph, Capstone + Ghidra); (2) settle blend vs select. The README says the maps are "blended ... by the EGR rate", but our trace shows a discrete descriptor choice. Search downstream of the selector for a second lookup plus a weighted mix by EGR rate. Add `verify_findings.py` checks for the four descriptor→data pointers.',
   'The writer of `0xFFF8ADD1` bit 7 is outside the EGR module, or its inputs are not EGR-derived. For the blend claim: no interpolation of on/off results exists downstream, which would make "blended" wrong for LF79103P.',
   'S0; egr_timing_path.md',
   'LIVE (tuning-relevant for the EGR-delete car): with the logging patch (L-params: base timing), log `0xFFF8ADD1` with an SSM memory read and check that base timing tracks the EGR-off maps once EGR Enable is cleared.')
cl('DAM', 'STATIC', 'S3',
   'This value is the DAM step gain applied from fine-learning (FLKC) cells.',
   'Trace the DAM update routine: find the RAM DAM variable (the SSM DAM parameter address), every writer, and where this calibration value enters (step size per update, condition on an FLKC cell value).',
   'The value does not enter the DAM update arithmetic.',
   'S0', 'DYNAMIC: in the emulator, set the FLKC cells and step the DAM routine to compare the DAM delta with the value. Do not provoke knock on the car.')
cl('PEDAL', 'STATIC', 'S1',
   'This table shapes the pedal position before it goes into the Requested Torque maps.',
   'Show that the lookup input is the accelerator-pedal RAM variable and that its output is used as the pedal axis of the Requested Torque lookups.',
   'The output feeds something other than the Requested Torque axis.',
   'S0', 'LIVE optional: log pedal % and requested torque, and compare the shape with the table.')
cl('MONITOR', 'STATIC', 'S3',
   'Each (Monitor) copy is read only by the torque/throttle monitor; a mismatch with the main table causes a plausibility fault.',
   'For each monitor table, find all code that loads its descriptor; it must be only monitor-path functions. Find the comparison between the monitor result and the main-path result, and the action when it exceeds a tolerance (DTC set, throttle limit/close, latch until restart). Follow that action to its DTC bit and output.',
   'Another path also reads the monitor copy, or a mismatch triggers no fault or limit.',
   'S0',
   'DYNAMIC (D1): Ghidra P-code emulation of the monitor function with main ≠ monitor inputs, checking the fault latch. LIVE testing is not allowed for this cluster: it is a safety function.')
cl('CAM', 'STATIC', 'S2',
   'Target 1x = normal driving, 2x = high pedal (about 90%+); A = altitude, B = sea level (barometric blend).',
   'Find the selector that chooses 1x vs 2x. Read its compare operand: the pedal RAM variable against a calibration threshold. Record the threshold address and value (expected about 90%). Confirm the A/B blend input is barometric pressure.',
   'The 1x/2x switch keys off something other than pedal (for example load or gear), or the threshold is far from about 90%.',
   'S0', 'LIVE optional (with the logging patch: L22/L23 cam targets): matched pulls at 85% and 95% pedal.')
cl('AXISSRC', 'STATIC', 'S1',
   'The table\'s axis input is coolant temperature (inferred from its sibling table).',
   'Resolve the descriptor and the lookup call. Show that the axis-input RAM address is the same coolant variable used by the sibling table.',
   'The axis variable differs from the sibling\'s coolant variable.',
   'S0')
cl('AC', 'DYNAMIC', 'D2',
   'The "A/C load switch" bit that selects these A/C idle-air tables is the A/C load/compressor signal.',
   'STATIC pre-step (S2): find the 16-way selector (A/C load sw × neutral sw × speed above/below 14 km/h). Trace the A/C-load bit to its source: an input port pin, or a CAN frame and bit (see the CAN dictionary, A/C bits). DYNAMIC (D2, no flash): with the engine idling, read that RAM bit with an SSM memory read while toggling the A/C button and blower, and passively capture CAN. Pre-register: the bit follows compressor engagement (audible clutch click and idle-up). Repeat 5 times.',
   'The bit does not follow A/C requests, or it follows something else (for example rear defrost or a fan stage).',
   'S0; the neutral-switch bit is resolved by the same pre-step')
cl('DFC_AC', 'STATIC', 'S2',
   'Decel fuel-cut staging tables are split by A/C off vs A/C engaged.',
   'Find the selector over the 12 staging tables (gear × A/C). Show that the A/C discriminator is the same A/C bit as in the AC cluster.',
   'The discriminator is not the A/C bit.',
   'S0; the AC static pre-step', 'DYNAMIC: confirm with the AC D2 observation.')
cl('DASHPOT', 'STATIC', 'S3',
   'Carry-over keeps the idle-feedback air when leaving idle and releases it gradually (dashpot-like).',
   'Trace the code on the idle → off-idle transition. Show that the feedback integral is copied into a carry-over variable, clamped by these limits (positive/negative), and decremented by a step per cycle.',
   'There is no gradual release (for example an immediate reset).',
   'S0', 'DYNAMIC: emulator step through an idle exit.')
cl('IDLELEARN', 'DYNAMIC', 'D2',
   'The idle learn bias compensates heat soak.',
   'STATIC pre-step: find the condition that applies the bias (hot restart, high IAT/ECT, or soak time). DYNAMIC (D2): read the bias RAM variable with an SSM memory read on a hot restart after a 10–20 min soak vs a cold start.',
   'The bias is applied independently of soak or temperature conditions.',
   'S0')
cl('EGRVSS', 'STATIC', 'S1',
   'EGR is enabled only above a minimum vehicle speed (vehicle-speed signal inferred).',
   'In the EGR-permitted logic (`FUN_0010922C`, disassembly/egr_permitted_10922c.asm, which writes the EGR-permitted flag `0xFFF8ADD2` bit 6), find the compare against this value. Show that its other operand is the vehicle-speed RAM variable, the same address as the SSM vehicle-speed parameter (fed from VDC CAN 0x0D4 wheel speeds).',
   'The compared variable is not vehicle speed.',
   'S0; EGR trace (egr_timing_path.md §4–5)')
cl('TGV', 'DYNAMIC', 'D2',
   'The Opening/Closing duty tables drive the TGV motor toward its open and closed stops.',
   'STATIC pre-step: show which table is used when target > actual position. DYNAMIC (D2, key-on engine-off, no flash): read the TGV position-sensor voltage (SSM) at key-on, when the ECU cycles the TGVs, and match the movement direction against which table is active.',
   'The table labelled Opening is active while the valve moves toward the closed stop.',
   'S0')
cl('CRUISE_SEL', 'STATIC', 'S2',
   'These pedal-equivalent tables are used by cruise control, one per drive mode (with or without the meter cruise option).',
   'Show that the lookup runs only when the cruise-active state is set, and that its output replaces the pedal input to torque request. Show that the drive-mode index matches SI-Drive (CAN 0x282, byte 5).',
   'The table is used with cruise off.',
   'S0')
cl('CRUISE_MAX', 'STATIC', 'S1',
   'These tables hold the maximum cruise speed, selected by meter units (km/h vs mph) and a meter cruise-option flag.',
   'Cheapest check first: read all six tables from the ROM bytes. If they are km/h vs mph versions of the same limit, the mph values × 1.609 should match the km/h values within rounding. Then find the compare between set speed and this value, and the source of the units bit (a meter CAN frame).',
   'The values are not unit-converted pairs, or the value does not limit the set speed.',
   'S0')
cl('CRUISE_TAP', 'DYNAMIC', 'D2',
   'State 0x23 / 0xB0 = after a short tap of the accelerate / coast switch.',
   'STATIC pre-step: decode the cruise state machine. Find the transitions into 0x23 and 0xB0 and the switch-press duration (timer) at each. DYNAMIC (D2): read the cruise state byte with an SSM memory read while tapping vs holding each switch, 5 repeats each.',
   'The state appears on hold rather than tap, or on the other switch.',
   'S0')
cl('VDC', 'STATIC', 'S2',
   'The correction input is the gap between the stability-control (VDC) torque request and actual engine torque.',
   'Trace the input to the CAN receive path. Expect the VDC torque request (CAN 0x0D2, bytes 0–1 → `0x116264` → `FFF8B470`, per the CAN dictionary) minus the estimated engine torque.',
   'The input does not come from the VDC CAN frame.',
   'S0', 'DYNAMIC: capture CAN 0x0D2 during a VDC intervention (a safe low-µ test is hard; optional).')
cl('OCV', 'DYNAMIC', 'D2',
   'The OCV current scaling (x/26214.4, so 2.5 A full scale) is in amps.',
   'STATIC part: trace the ADC channel and the conversion constant to the current RAM variable. DYNAMIC (D2, no flash): at warm idle and at 2,500 rpm, measure the OCV solenoid current with a DC clamp meter (or a series shunt and scope), and at the same time log SSM J42–J45 (OCV current). Fit measured vs logged over at least 3 operating points.',
   'The measured current is not proportional to the logged value with a unity scale, more than 5% off.',
   'S0')
cl('ALT', 'DYNAMIC', 'D2',
   'This command is the alternator field duty in %.',
   'STATIC: trace the RAM command to its output peripheral (timer/PWM channel). DYNAMIC (D2): scope the alternator control line duty vs logged J40 (alternator duty) at idle with electrical loads switched on and off.',
   'The scoped duty does not match the logged value.',
   'S0')
cl('GKWH', 'STATIC', 'S1',
   'The gear-advice consumption map is in g/kWh (brake-specific fuel consumption).',
   'Dimensional analysis: trace the map\'s consumer and show it is multiplied by power (torque × rpm) to form a fuel rate that is compared between gears.',
   'The consumer\'s arithmetic is not consistent with g/kWh (for example it is used as a torque or a time).',
   'S0', 'Low tuning value; do last within S1.')
cl('ATCVT', 'STATIC', 'S1',
   'Never used on a manual car.',
   'Show that the only code path loading this descriptor is gated by the transmission-type coding (a calibration switch or MT/AT flag), and read that switch\'s LF79103P value (MT).',
   'There is a reachable path on the MT coding.',
   'S0')
cl('REVCUT', 'STATIC', 'S1',
   'A lower full-cut reset rpm gives a longer cut per bounce (from guide A09: "6,850 for a longer cut per bounce, inferred").',
   'Trace the rev-limit full-cut hysteresis: fuel is cut at the limit and restored once rpm falls below this reset value. Show the compare direction and that no timer overrides it, so cut duration grows monotonically as the gap widens. Read the LF79103P values (limit and reset) from the ROM. Note: the guide figures are for reference ROM LF75404S.',
   'Fuel resumes on a timer, independent of the reset rpm, or the compare is the other way round.',
   'S0', 'LIVE optional: log rpm at 100 Hz on the limiter in neutral and measure the bounce period.')
cl('FAILSAFE', 'STATIC', 'S3',
   'The DTC Fail-Safe bit raises a fail-safe request; what that request limits is "not decoded yet".',
   'PARTIAL (can_diag.md §3): the fault masks collapse into RAM `0xFFF893A0`. Bit 0 is set/cleared at `0x08F626`/`0x08F61C` (DTC status bitmap & fail-safe mask bytes 99–102). Bit 1 is set/cleared at `0x08FA38`/`0x08FA2E` (byte 97, bits 0–2). About 14 readers sit in the limp-home/rev-limit block `0x0D45B6`–`0x0D4D7A` and at `0x121304` → `FUN_00128DE4`. Remaining: for each reader, decode what it limits (rev limit value and table, throttle/torque cap, boost/wastegate, rail pressure). Map each to a named Jengacat table such as Fail-Safe Rev Limit (Rail Pressure / Injector Driver Fault), and check the readers in Ghidra and Capstone.',
   'A reader of `0xFFF893A0` does nothing limiting, or the limits come from a different flag.',
   'S0; can_diag.md',
   'DYNAMIC (D1): in the emulator, set bit 0 or bit 1 and run the limp-home block, recording output values. No LIVE testing (do not induce faults on the engine).')
cl('EGRREQ', 'STATIC', 'S3',
   'The EGR target-rate reduction multiplier applies while some reduction request is active ("when the request is active is not known").',
   'Find the multiply by this value on the EGR target-rate path (near the EGR-rate model `FUN_0010A02C`) and trace the boolean/request that gates it back to its producers.',
   'No gating request exists (always applied).',
   'S0; EGR trace (egr_timing_path.md)')
cl('PEDALLIM', 'STATIC', 'S3',
   'Pedal Limits Disable skips the pedal-speed limiter plus "two other pedal limits whose purpose is not decoded".',
   'Find the branches gated by this switch. For each of the two undecoded limits, trace its inputs and cap value and name it by the inputs it uses.',
   'Fewer or more than two extra limits are gated, or they are not pedal limits.',
   'S0')
cl('VDCFLAG', 'DYNAMIC', 'D2',
   'A status flag from the VDC unit selects the Vehicle Speed Limit (Pedal, VDC Flag) table ("its meaning is not decoded").',
   'STATIC pre-step: find the CAN ID, byte and bit for the flag. DYNAMIC (D2): passive CAN capture and an SSM read of the flag while toggling the VDC-off button, during a TRAC/ABS self-test, and with the brake applied.',
   'The flag does not change under any of these stimuli. Widen the stimulus set before claiming a meaning.',
   'S0; the VDC cluster')
cl('CAN370', 'DYNAMIC', 'D2',
   'The CAN 0x370 load value is "probably electrical load (not confirmed)".',
   'Passive CAN capture of 0x370 bytes 0–1 at idle while stepping loads: headlights, rear defrost, blower 0→4, seat heaters. Pre-registered prediction: the value is monotonic with total load. Cross-check against the CAN 0x362 battery current (inferred A = 0.004x − 125) and a DC clamp on the battery cable.',
   'No monotonic response to electrical load.',
   'none (no ROM work needed)')
cl('CAN280', 'DYNAMIC', 'D2',
   'The CAN 0x280 stage is "Possibly the radiator fan stage, but that is a guess".',
   'Passive CAN capture of 0x280 while the fan stages change: A/C on (forces the fan), warm-up to the fan-on ECT, then off. Log ECT (SSM) and note fan speed by ear or with a current clamp. STATIC side: trace which sender feeds 0x280 into the idle-air adder.',
   'The stage value does not follow fan speed.',
   'none')
cl('HW', 'LIVE', 'L0–L2',
   'The definitions (and the checksum and logging patch) work on a real engine: "Nothing has been validated on a running engine or flashed to a car yet".',
   'L0 mandatory gate before ANY modified flash: (1) unmarry the Cobb Accessport to restore the stock image; (2) read the ECU image using the canonical OBDX Pro read-and-write cable; (3) analyze that read locally before anything else: exactly 2,097,152 bytes, SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`, markers and FA20Sum16 via `tools/checksum.py verify`, plus code-region identity against stock LF79103P; (4) only after steps 1-3 pass may a modified tune be written, subject to all remaining gates. See the canonical sequence and no-brick principle in `FLASH_DANGER_RANKING.md` section 5. OBDX Pro is canonical for reads AND writes; Tactrix OpenPort is discontinued and unavailable, not a fallback. FastECU implements SH72543R writes, but LF79103P + OBDX Pro compatibility and driver FOSS licensing remain unverified (`tools/write_pipeline/README.md`); do not treat this method as flash clearance. L1: after the tooling and safety gates are satisfied, write the unmodified stock image via OBDX Pro and qualified FOSS tooling and read it back; the hash must be equal (round-trip). Only after this stock round-trip passes may a modified write proceed. Then flash the Jengacat logging patch (`tools/logpatch/specs/logpatch_LF79103P.json`) and confirm that L01–L24 log sensibly (this is the first on-hardware validation of the checksum and logging patch for this calibration ID). L2: one-variable perturbation tests, A/B/A, at least 3 repeats per arm, with abort limits (knock retard > 2°, AFR more than 0.5 lean of target, coolant > 105 °C).',
   'The read-back hash differs, the checksum is rejected, or a perturbed table produces no logged effect (wrong address or role).',
   'All STATIC and DYNAMIC items that feed a perturbation test; the Accessport state')

def cluster_of(name):
    rules = [('Warm-Up Enrichment', 'FUEL_ROLE'), ('Tip-In', 'TIPIN'), ('Transient Fuel Film', 'FILM'),
             ('Decel Fuel Cut Staging', 'DFC_AC'), ('Cranking Fuel RPM Multiplier', 'SCALE255'),
             ('Restart after', 'START'), ('Running After-Start', 'START'), ('Post-Start Idle Air (Initial)', 'START'),
             ('Catalyst Heating Readiness', 'CAT'), ('Base Timing', 'BASETIMING'), ('DAM Step', 'DAM'),
             ('Accelerator Pedal Scaling', 'PEDAL'), ('(Monitor)', 'MONITOR'), (', Monitor)', 'MONITOR'),
             ('Cam Target', 'CAM'), ('Post-Start Idle Air Decay Delay', 'AXISSRC'), ('A/C Idle Air', 'AC'),
             ('Carry-Over', 'DASHPOT'), ('Idle Learn Bias', 'IDLELEARN'), ('EGR Enable Vehicle Speed', 'EGRVSS'),
             ('TGV Drive Duty', 'TGV'), ('Cruise Pedal Equivalent', 'CRUISE_SEL'), ('Cruise Maximum Speed', 'CRUISE_MAX'),
             ('Cruise Speed Error Gain', 'CRUISE_TAP'), ('VDC Torque Request', 'VDC'), ('AVCS OCV', 'OCV'),
             ('Alternator', 'ALT'), ('Charging Command', 'ALT'), ('Gear Advice', 'GKWH'), ('Idle Speed Target (In Drive', 'ATCVT'), ('Rev Limit Full Cut Reset', 'REVCUT')]
    for k, v in rules:
        if k in name: return v
    raise SystemExit('unclustered: ' + name)

status_of = {'BASETIMING': 'PARTIAL', 'FAILSAFE': 'PARTIAL', 'EGRVSS': 'OPEN (groundwork: EGR-permitted fn located)',
             'EGRREQ': 'OPEN (groundwork: EGR-rate model located)'}

rows = []
for i, e in enumerate(sorted(def_items, key=lambda e: (e.get('category', ''), e['name'])), 1):
    rid = e['src']; desc = e.get('desc', '')
    q = sent(desc) if INF.search(desc) else ''
    if e.get('units'): q = (q + ' ' if q else '') + 'Scaling units: "' + '", "'.join(e['units']) + '"'
    ck = cluster_of(e['name'])
    rows.append(dict(id=f'D-{i:02d}', kind='definition', table=e['name'], addr=('0x' + e['addr'].lower().replace('0x', '').zfill(6)) if e.get('addr') else '',
                     ef_addr=ef_addr.get(e['name'], ''), category=e.get('category', ''), quote=q, full=desc,
                     ref=f'definitions/romraider/FA20DIT_RomRaider.xml:{rr_line(rid, e["name"])} ({rid} block); definitions/ecuflash/Imperial/FA20DIT_BASE_EcuFlash.xml:{ef_line(e["name"])}',
                     cluster=ck, cls=C[ck]['cls'], phase=C[ck]['phase'], status=status_of.get(ck, 'OPEN')))
for j, g in enumerate(guide_only_tables, 1):
    e = eff[g['table']]; ck = cluster_of(g['table'])
    rows.append(dict(id=f'G-{j:02d}', kind='guide', table=g['table'], addr=('0x' + e['addr'].lower().replace('0x', '').zfill(6)) if e.get('addr') else '',
                     ef_addr=ef_addr.get(g['table'], ''), category=e.get('category', ''), quote=sent(g['text']), full=g['text'],
                     ref=f'{g["file"]}:{g["line"]}', cluster=ck, cls=C[ck]['cls'], phase=C[ck]['phase'], status=status_of.get(ck, 'OPEN')))
# other explicit unknowns
others = [('Pedal Limits Disable', r'not decoded', 'PEDALLIM'), ('Vehicle Speed Limit (Pedal, VDC Flag)', r'not decoded', 'VDCFLAG'),
          ('EGR Target Rate Reduction Multiplier', r'not known', 'EGRREQ'), ('Idle Air Adder (CAN 0x370 Load Value)', r'not confirmed', 'CAN370'),
          ('Idle Air Adder (CAN 0x280 Stage)', r'guess', 'CAN280')]
k = 0
for n, p, ck in others:
    e = eff[n]; k += 1
    rows.append(dict(id=f'U-{k:02d}', kind='unknown', table=n, addr=('0x' + e['addr'].lower().replace('0x', '').zfill(6)) if e.get('addr') else '', ef_addr=ef_addr.get(n, ''),
                     category=e.get('category', ''), quote=sent(e['desc'], re.compile(p, re.I)), full=e['desc'],
                     ref=f'definitions/romraider/FA20DIT_RomRaider.xml:{rr_line(e["src"], n)} ({e["src"]} block); definitions/ecuflash/Imperial/FA20DIT_BASE_EcuFlash.xml:{ef_line(n)}',
                     cluster=ck, cls=C[ck]['cls'], phase=C[ck]['phase'], status=status_of.get(ck, 'OPEN')))
readme = (SRC / 'README.md').read_text(encoding='utf-8').split('\n')
def rline(pat):
    for i, l in enumerate(readme, 1):
        if pat in l: return i, l.strip()
for pat, ck, tname in [("what that request limits isn't decoded yet", 'FAILSAFE', 'DTC [Fail-Safe] switches (all codes)'),
                       ('Nothing has been validated on a running engine', 'HW', 'Whole definition set')]:
    ln, l = rline(pat); k += 1
    if ck == 'FAILSAFE':
        two = readme[ln - 2].strip() + ' ' + l
        q = re.search(r'\*\*Fail-Safe\*\* \(1 = a failed test.*?decoded yet\)', two).group(0)
    else:
        q = re.search(r'\*\*Status:.*?yet\.\*\*', l).group(0)
    rows.append(dict(id=f'U-{k:02d}', kind='unknown', table=tname, addr='', ef_addr='', category='', quote=q, full=l, ref=f'README.md:{ln}',
                     cluster=ck, cls=C[ck]['cls'], phase=C[ck]['phase'], status=status_of.get(ck, 'OPEN')))

out_of_s1 = [(r['id'], r['addr']) for r in rows if r['addr'] and not (0x10000 <= int(r['addr'], 16) < 0x66000)]
assert not out_of_s1, out_of_s1
mism = [(r['id'], r['addr'], r['ef_addr']) for r in rows if r['addr'] and r['ef_addr'] and int(r['addr'], 16) != int(r['ef_addr'], 16)]
assert not mism, mism
# ---------- appendix: CAN, guide lines, hedges ----------
can = json.loads((SRC / 'extras/can/FA20DIT_CAN.json').read_text())
can_open = [s for s in can['signals'] if s['presence'].get('LF79103P') == 'present' and
            (s.get('confidence', '').lower() in ('inferred', 'unknown') or re.search(r'inferred|unknown|not determined', s.get('meaning', ''), re.I))]
legend = re.compile(r'\*inferred\* = |\(inferred\) = |marked "inferred"')
guide_other = [g for g in guide if not g['table'] and not legend.search(g['text'])]
HEDGE = re.compile(r'\blikely\b|\bprobabl', re.I)
hedges = [e for e in eff.values() if HEDGE.search(e.get('desc', '')) and e['name'] not in rr_set]
app = []
for s in can_open:
    app.append(dict(kind='can', ref=f'extras/can/FA20DIT_CAN.json ({s["id"]} {s["dir"]} byte {s["byte"]} bits {s["bit_start"]}+{s["bit_len"]})', item=s['name'],
                    quote=f'confidence={s.get("confidence")}; meaning: {s.get("meaning","")}', cls='DYNAMIC', method='Passive CAN capture (OBDX Pro with a verified compatible FOSS capture tool and confirmed listen-only mode) under a pre-registered stimulus; static: confirm the receive handler and RAM target named in "meaning".'))
for g in guide_other:
    f = g['file']
    if 'WRX_2022plus' in f: cls, m = 'N/A', 'RH850 (2022+) platform; not LF79103P.'
    elif f.endswith('A02.md'): cls, m = 'DYNAMIC', 'Compare the SSM/L-parameter value with an independent measurement at the same instant (an OBD-II Mode 01 PID, or an instrument).'
    elif f.endswith('A19.md') or 'can' in f.lower(): cls, m = 'DYNAMIC', 'Passive CAN capture under stimulus.'
    else: cls, m = 'STATIC', 'Re-establish from LF79103P code (the guide reference ROM is LF75404S unless noted), using the same S-procedure.'
    app.append(dict(kind='guide', ref=f'{f}:{g["line"]}', item='', quote=g['text'], cls=cls, method=m))
for e in hedges:
    app.append(dict(kind='hedge', ref=f'FA20DIT_RomRaider.xml ({e["src"]})', item=e['name'], quote=sent(e['desc'], HEDGE), cls='STATIC',
                    method='Lower-tier hedge ("likely/probably"): same S-procedure if it becomes tuning-relevant.'))

STATUS_CSV = OUT / 'data/open_questions_status.csv'
if STATUS_CSV.exists():
    overlay = {r['id']: r for r in csv.DictReader(open(STATUS_CSV, newline=''))}
    unknown = set(overlay) - {r['id'] for r in rows}
    if unknown: raise SystemExit('status overlay ids not in the plan: ' + ', '.join(sorted(unknown)))
    for r in rows:
        if r['id'] in overlay:
            o_ = overlay[r['id']]
            r['status'] = o_['status'] + (f" ({o_['campaign_ref']})" if o_.get('campaign_ref') else '')
OUT.joinpath('data').mkdir(exist_ok=True)
with open(OUT / 'data/open_questions_items.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
with open(OUT / 'data/open_questions_appendix.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(app[0]), lineterminator='\n'); w.writeheader(); w.writerows(app)

# ---------- markdown ----------
def esc(s): return s.replace('|', '\\|').replace('\n', ' ')
cnt = collections.Counter(r['cls'] for r in rows)
cnt_def = collections.Counter(r['cls'] for r in rows if r['kind'] == 'definition')
partial = [r for r in rows if r['status'] != 'OPEN' and not r['status'].startswith('NOT STARTED')]
L = []
A = L.append
A('# LF79103P: plan to resolve Jengacat\'s "inferred" items and other open unknowns')
A('')
A(f'Generated by `tools/gen_open_questions.py` from a read-only clone of [Jengacat/subaru-dit-defs](https://github.com/Jengacat/subaru-dit-defs) at commit `{SHA[:7]}` (`{SHA}`). '
  'Re-run it to refresh the plan when upstream changes. Full verbatim descriptions are in `data/open_questions_items.csv`; the appendix is in `data/open_questions_appendix.csv`.')
A('')
A('## 0. Inventory (counted programmatically)')
A('')
A(f'- **Definition chain confirmed:** RomRaider `LF79103P` → base `LF79100P` → base `FA20DIT_BASE` (the EcuFlash `FA20DIT_LF79103P_EcuFlash.xml` includes `FA20DIT_BASE` directly). The effective LF79103P definition has {n_eff} tables.')
A(f'- **Raw marker count:** "inferred" occurs {ef_occ}× in `FA20DIT_BASE_EcuFlash.xml` (73 in descriptions, 4 in scaling definitions, 17 in scaling references). In RomRaider it occurs {occ_rr["FA20DIT_BASE"]}× in the `FA20DIT_BASE` block, {occ_rr["LF79100P"]}× in `LF79100P` and {occ_rr["LF79103P"]}× in `LF79103P`. These are occurrences, not items: one table can carry several markers, and a scaling is shared by many tables.')
A(f'- **Distinct inferred definition items for LF79103P: {len(def_items)} tables** ({sum(1 for e in def_items if INF.search(e.get("desc","")))} with "inferred" in the description, plus {sum(1 for e in def_items if e.get("units") and not INF.search(e.get("desc","")))} whose units are marked inferred). RomRaider and EcuFlash give the identical set (asserted by the script). All {len(def_items)} have an LF79103P address, and the RomRaider and EcuFlash addresses agree for every itemised table (asserted). (The earlier "92–94" figure was the raw marker count, not an item count.)')
A(f'- **Guide-only table claims:** {len(guide_only_tables)} LF79103P tables are marked inferred only in the guide (`docs/guide/TABLE_REFERENCE.md`, `docs/guide/A09.md`), not in the definition text (G-items).')
A(f'- **Other explicit unknowns:** 5 in the definitions ("not known", "not decoded" ×2, "not confirmed", "guess") and 2 in the README (fail-safe limits; nothing validated on an engine) (U-items).')
A(f'- **Total itemised: {len(rows)}** → STATIC {cnt["STATIC"]}, DYNAMIC {cnt["DYNAMIC"]}, LIVE {cnt["LIVE"]}. For the {len(def_items)} definition items alone: STATIC {cnt_def["STATIC"]}, DYNAMIC {cnt_def["DYNAMIC"]}, LIVE {cnt_def["LIVE"]}.')
A(f'- **Appendix, listed but not itemised here:** {len(can_open)} LF79103P CAN-dictionary signals marked inferred or unknown; {len(guide_other)} other guide lines (SSM scale notes, CAN tables, platform text); {len(hedges)} lower-tier "likely/probably" hedges. Each has a rule-based class and method in the appendix CSV.')
A('')
A('**Scope decisions (owner, 2026-12-01), shared with `rea-headerless/VALIDATION_STATUS.md`:** (1) the calibration region (S1) is **`0x10000`–`0x66000`**, widened from `0x30000`. All four Base Timing maps (`0x1000C`–`0x1042C`), the open-loop fueling maps and most knock tables (647 tuning-relevant tables) sit below `0x30000`, and a complete self-authored tune replacing the Cobb Accessport tune needs them. Every itemised table in this plan therefore falls inside S1. (2) REA improvements T6 (function-discovery seeding) and T7 (RAM/register map loaded into REA) stay in scope, because they strengthen the open-source analysis path used here (Ghidra cross-checks in the static evidence standard, and readable RAM references for the D-tier traces).')
A('')
A('## 1. Scientific-method preamble')
A('')
A('**Framing.** Each item is a hypothesis H. H is Jengacat\'s claim restated as a predicate that is checkable against the ROM\'s code or behaviour (for example "the axis input of table T at 0xADDR is the RAM variable the SSM coolant parameter reads"). Each H is paired with a stated falsifier F, an observation that would refute it. H is never "proven" because it is plausible, because it matches the name, or because Jengacat says so. The null position is "unknown" until the evidence standard below is met.')
A('')
A('**Method.** Use the cheapest tier that can decide H, and escalate only if that tier cannot.')
A('1. **STATIC.** Use ROM bytes and disassembly only, with the S-procedure: (a) find the table descriptor whose data pointer = the item\'s address; (b) find every code site that loads that descriptor (`mov.l` literals and `MOVI20`/`MOVI20S`; `tools/track.py` handles MOVI20); (c) identify the lookup call, its input-axis RAM variables and its output variable; (d) trace inputs back to producers and outputs forward to consumers until the predicate is decided.')
A('2. **DYNAMIC.** Gather runtime evidence without flashing. (D1) Emulate the relevant functions with Ghidra\'s P-code emulator (`EmulatorHelper`, SuperH:BE:32:SH-2A; free and open source) and controlled inputs. (D2) On the car, read RAM read-only via SSM memory reads (OBDX Pro with a verified compatible FOSS SSM logger) and listen-only CAN capture.')
A('3. **LIVE.** Flash a modified calibration and datalog on the running engine. Last resort, safety-gated, never for safety monitors or fault injection.')
A('')
A('**Evidence standard (what counts as proof).**')
A('- *STATIC proof:* a byte-exact chain from descriptor to the deciding instruction. It must be reproduced independently in two disassemblers (Capstone 6 linear sweep via `tools/shdis.py`, and Ghidra 12.2 via the `mago0/rea` `sh2a-headerless` fork) and encoded as a byte-level assertion in `tools/verify_findings.py`, which must stay at 0 failures. A chain that breaks at an indirect call or a computed pointer is "PARTIAL", not proven.')
A('- *DYNAMIC proof:* **hard gate first: no emulator-derived result counts until every function it executes has passed the delay-slot screen in §1.1, or each flagged load has been manually verified.** Then the emulator must be validated as an instrument by reproducing at least 3 already-STATIC-proven behaviours (for example the four-way `FUN_000D1924` selection matrix). Then H\'s pre-registered input→output prediction must hold for every case in a matrix that includes at least one case where H and its best alternative predict different outputs. On-car reads need ≥ 3 (preferably 5) repeats per condition, with the expected signature written down before the run.')
A('- *LIVE proof:* a pre-registered A/B/A design (stock → one-variable change → stock), ≥ 3 repeats per arm, matched conditions (ECT, IAT, gear, rpm band). The effect must exceed the run-to-run spread measured in the A arms (report the effect size against the A-arm standard deviation), and it must disappear on revert. Abort limits are fixed in advance.')
A('- *Disagreement rule:* if Capstone and Ghidra, or emulator and car, disagree, the item stays OPEN, and the disagreement is recorded as a finding.')
A('')
A('### 1.1 Mandatory pre-check before any Ghidra emulation (Ghidra SuperH gaps)')
A('')
A('**Why it is needed.** Jengacat says his own disassembler and emulator are "built from Renesas\'s SH-2A software manual and the SH7254R hardware manual". They are **not public**: there is no release, no code in the repo or his forks, and no instructions. So the Dynamic tier (D0/D1) has to fall back on **Ghidra\'s built-in P-code emulator** with its SuperH/SH-2A language (`SuperH:BE:32:SH-2A`). That emulator inherits the SLEIGH spec\'s known gaps. Source: [subaru-dit-defs issue #2, comment 6846917878](https://github.com/Jengacat/subaru-dit-defs/issues/2#issuecomment-6846917878) (Jengacat, 2026-11-13). Quote: "Comparing against Ghidra\'s SuperH spec turned up three gaps: 1. It\'s missing PREF, which these ROMs never use. 2. It has no double-precision FPU mode, but these ROMs run the FPU in single precision. 3. It computes the wrong address for a PC-relative load in a branch delay slot (it uses the instruction + 4 instead of the branch target + 2)."')
A('')
A('| # | Ghidra SuperH gap | LF79103P status | Evidence |')
A('|---|---|---|---|')
A('| G3 | Wrong address for a PC-relative load (`mov.w @(disp,PC)`, `mov.l @(disp,PC)`, `mova`) in the delay slot of a delayed branch (`bra`, `bsr`, `braf`, `bsrf`, `jmp`, `jsr`, `rts`, `rte`, `bt/s`, `bf/s`) | **ISSUE: hard gate** | The ROM-wide screen (`tools/delay_slot_screen.py`, output in `data/delay_slot_screen.txt`) flags 100 of 10,528 catalogued functions. Every function in our existing traces passes: `FUN_000D1924`, `FUN_0010A4D4`, `FUN_0010A02C`, `FUN_0010922C`, `FUN_00108B98` (writer `0x109150`), `FUN_0008E7EA` (fail-safe setters `0x08F61C`/`0x08FA2E`), `FUN_00120E44` (reader `0x121304`), `FUN_00128DE4`. |')
A('| G1 | No PREF instruction | **Non-issue for LF79103P** (kept for completeness) | Jengacat: "these ROMs never use" PREF. Our sweep found 1 PREF-shaped word (`0x1F8C54`), and it lies in non-code bytes (surrounding words do not decode as a plausible instruction stream). No PREF was found in any real code path. Re-check if a screened function ever hits it. |')
A('| G2 | No double-precision FPU mode | **Non-issue for LF79103P** (kept for completeness) | Jengacat: "these ROMs run the FPU in single precision". The only FPSCR mode-toggle instructions are 2 × `fschg` in an FPSCR self-test (`FUN_000B970C`, `0x0B97D0`/`0x0B97DA`). It loads FPSCR = `0x00040001` (PR bit 19 = 0, single precision), toggles SZ (transfer size, not precision), reads it back and compares against `0x00140001`. Exclude `FUN_000B970C` from emulation, or verify it manually. |')
A('')
A('**Result (2026-12-02, harness `emu/`, `data/delay_slot_resolution.csv`):** Ghidra classification of all 134 flagged pairs')
A('(100 functions) found **no real delay-slot PC-relative load** in code (74 literal-pool words, 28 tails of 32-bit SH-2A')
A('bit-manipulation instructions, 31 pointer-table entries, 1 hand-checked constant table at `0x006278`). The two candidate')
A('address rules therefore cannot be told apart on this image; the harness keeps the gate by **halting** on any executed')
A('delay-slot PC-relative load. **Tool-pair decision:** radare2 6.2.0 cannot decode this image as an independent SH-2A decoder')
A('(native `sh` plugin rejects `mov.l @(disp,PC)` and lacks SH-2A forms; `sh.cs` is Capstone-backed), so the two-disassembler')
A('standard is met by **Ghidra SLEIGH + Capstone** (`tools/cross_decode.py`).')
A('')
A('**The gate (applies to every D0/D1 run):**')
A('1. List every function the emulation will execute: the target plus all callees reached in the run (take them from the emulator trace and re-check after the run).')
A('2. Run `ROM=<copy> python3 tools/delay_slot_screen.py 0xFUNC ...`. It linearly scans each function\'s byte range (never the 0x10000–0x6FFFF calibration region) for a delayed-branch word immediately followed by a PC-relative load word. Exit 0 = PASS.')
A('3. **PASS:** the emulation may proceed. **BLOCKED:** the item is blocked for emulation until each flagged load is manually verified. To verify one: compute both candidate literal addresses (Ghidra\'s instruction-relative one, and the SH-2A manual\'s branch-target-relative one, as Jengacat describes the correct rule). Show from the surrounding code and literal-pool layout which literal the CPU actually loads, then either patch the emulator state at that instruction (override the register after the slot) or show that the two addresses hold identical values. Record the verification in the item\'s evidence file.')
A('4. A hit can also be a false positive (linear sweep over a literal pool). Disproving that also needs manual verification; a hit is never silently ignored.')
A('5. Any emulator result obtained without a PASS or a recorded manual verification is **void** and does not count toward any item.')
A('')
A('**What falsifies a claim.** Each cluster below states its own F. In general: the deciding operand is a different variable than claimed; the claimed consumer never reads the value; the arithmetic differs from the claimed scale; or a pre-registered dynamic or live prediction fails in any repeat. A falsified claim is reported to upstream as a correction, not quietly dropped.')
A('')
A('**Controls and integrity.** Work only on copies (SHA-256 of the stock image `815a18b5…` is checked by `verify_findings.py`). Record the subaru-dit-defs commit used. Before any on-car RAM read, show that the running ECU\'s code region is byte-identical to stock LF79103P: the car currently runs a Cobb tune, and RAM addresses are only trusted if the code is unchanged.')
A('')
A('## 2. Order of operations')
A('')
A('| Phase | Tier | What | Clusters |')
A('|---|---|---|---|')
A('| S0 | STATIC (setup) | Build the descriptor resolver (data address → descriptor → loading sites → lookup → axis/output RAM). Validate it by reproducing the 54 existing `verify_findings.py` checks and the four Base Timing descriptor pointers. | — |')
A('| S1 | STATIC, cheapest | Arithmetic, scaling and single-hop axis-source claims | SCALE255, FUEL_ROLE, AXISSRC, PEDAL, EGRVSS, CRUISE_MAX, FILM, ATCVT, REVCUT, GKWH |')
A('| S2 | STATIC | Selector conditions (which bit or threshold picks which table), plus the static pre-steps for D2 clusters | BASETIMING, CAM, CRUISE_SEL, DFC_AC, VDC; pre-steps for START, AC, TGV, CRUISE_TAP, VDCFLAG |')
A('| S3 | STATIC, deep | Multi-function paths and state machines | FAILSAFE, MONITOR, EGRREQ, PEDALLIM, DAM, TIPIN, CAT, DASHPOT |')
A('| D0 | DYNAMIC (setup) | Ghidra P-code emulator harness (Jengacat\'s own emulator is not public). **Gate: §1.1 delay-slot screen must PASS (or flagged loads be manually verified) for every executed function.** Then validate the harness on S-proven functions | — |')
A('| D1 | DYNAMIC, emulator | Behaviour that cannot or must not be tested on the car | FAILSAFE, MONITOR (+ confirmations for DAM, TIPIN, DASHPOT, FILM) |')
A('| D2 | DYNAMIC, car read-only | SSM RAM reads and passive CAN under stimulus (no flash) | START, AC, TGV, IDLELEARN, CRUISE_TAP, OCV, ALT, VDCFLAG, CAN370, CAN280 |')
A('| L0 | LIVE prerequisites | Accessport back to stock, full read and checksum verify, code-identity diff | HW |')
A('| L1 | LIVE | Stock round-trip flash, then the Jengacat logging patch; this validates checksum and logpatch on hardware | HW |')
A('| L2 | LIVE | One-variable A/B/A perturbation tests (tuning-relevant first: BASETIMING with EGR Enable cleared, FUEL_ROLE, PEDAL, CAM) | HW + optional confirmations |')
A('')
A('## 3. Items our existing traces already touch')
A('')
for r in partial:
    A(f'- **{r["id"]} {esc(r["table"])}** ({r["addr"] or "—"}) — {r["status"]}: see cluster `{r["cluster"]}` below.')
A('')
A('## 4. Items by evidence type')
A('')
for tier in ['STATIC', 'DYNAMIC', 'LIVE']:
    A(f'### {tier}')
    A('')
    keys = [k for k, v in C.items() if v['cls'] == tier and any(r['cluster'] == k for r in rows)]
    keys.sort(key=lambda k: C[k]['phase'])
    for k in keys:
        c = C[k]; its = [r for r in rows if r['cluster'] == k]
        A(f'#### `{k}` — phase {c["phase"]}, {len(its)} item(s)')
        A('')
        A(f'- **Hypothesis:** {c["hyp"]}')
        A(f'- **Method:** {c["method"]}')
        A(f'- **Falsified if:** {c["falsify"]}')
        A(f'- **Depends on:** {c["deps"]}')
        if c['confirm']: A(f'- **Higher-tier confirmation:** {c["confirm"]}')
        A('')
        A('| ID | Table (LF79103P address) | Jengacat, verbatim | Source | Status |')
        A('|---|---|---|---|---|')
        for r in its:
            A(f'| {r["id"]} | {esc(r["table"])} ({r["addr"] or "—"}) | "{esc(r["quote"])}" | `{esc(r["ref"])}` | {r["status"]} |')
        A('')
A('## 5. Cross-item dependencies')
A('')
A('- Every STATIC/DYNAMIC item → **S0** descriptor resolver. Every D1 item → **D0** emulator validation → **§1.1 delay-slot gate** for each executed function.')
A(f'- `START` ({sum(r["cluster"]=="START" for r in rows)} items) share one start-type index: decide it once in the S2 pre-step, then one D2 session covers all of them.')
A(f'- `AC` ({sum(r["cluster"]=="AC" for r in rows)}) and `DFC_AC` ({sum(r["cluster"]=="DFC_AC" for r in rows)}) share the A/C bit: the AC static pre-step decides the bit for both, and the D2 observation confirms both.')
A(f'- `CAM` ({sum(r["cluster"]=="CAM" for r in rows)}) share one 1x/2x selector and one A/B baro blend.')
A('- `BASETIMING` → egr_timing_path.md. `EGRVSS` and `EGRREQ` sit on the same EGR-permitted / EGR-rate code (`FUN_0010922C`, `FUN_0010A02C`). Doing them together reuses that call graph, and it also closes the open "does EGR Enable force EGR-off timing" question.')
A('- `FAILSAFE` → can_diag.md §3; its decoded limits also explain the Fail-Safe Rev Limit tables.')
A('- `VDC` and `VDCFLAG` share the VDC CAN receive path (0x0D0/0x0D2/0x0D4). `CAN370` cross-checks against 0x362 battery current (appendix).')
A('- `HW` (LIVE) depends on L0 (Accessport state) and on whichever STATIC items a perturbation test relies on for its address and role.')
A('')
A('## 6. Appendix summary')
A('')
ac = collections.Counter((a['kind'], a['cls']) for a in app)
for (kd, cls), n in sorted(ac.items()): A(f'- {kd}: {n} × {cls}')
A('')
A('See `data/open_questions_appendix.csv` (ref, verbatim text, class, method) for every entry.')
(OUT / 'OPEN_QUESTIONS_PLAN.md').write_text('\n'.join(L) + '\n')
print(json.dumps(dict(sha=SHA, def_items=len(def_items), guide_only=len(guide_only_tables), total=len(rows), by_class=cnt, def_by_class=cnt_def,
                      partial=[(r['id'], r['table'], r['status']) for r in partial], appendix={f"{a}:{b}": n for (a, b), n in ac.items()}, ef_occ=ef_occ, occ_rr=occ_rr), default=str, indent=1))
