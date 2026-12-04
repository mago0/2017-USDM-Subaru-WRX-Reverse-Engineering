# 2017 US-spec WRX 6MT ECU: bench wiring and power/CAN requirements

## Result and boundary

**The factory non-STI/FA wiring identifies a direct power-and-CAN harness for this ECU family.** The main
connections are brown connector A/B134: battery backup 23, main controller power 12/24, ignition 32,
grounds 35/47, CAN-H 10 and CAN-L 9. The full conservative harness below also preserves the documented
additional power-ground connections; an eight-wire brown-plug-only setup has not been proven sufficient.

This is a **source-checked wiring design, not an electrically tested bench pinout or permission to energize/flash**.
No hardware action, read, erase or flash was performed. Confirm the actual ECU label, connector keys, molded
cavity numbers and terminal orientation before assembly; continuity-check the completed disconnected harness.
Use only the purchased spare, never the daily-driver ECU, to qualify this setup. No immobilizer defeat is proposed.

Target: 2017 WRX, United States specification, six-speed manual transmission, FA20DIT, Hitachi/Renesas SH72543R,
2 MiB. **Not** WRX STI/EJ257, BRZ/FA20 naturally aspirated, CVT, or a later 2.5 MiB ECU. OBDX Pro VX remains
the canonical read/write interface. The vendor driver licensing/native transport and bench recovery gates in
[OBDX_PRO_QUALIFICATION.md](OBDX_PRO_QUALIFICATION.md) still apply.

## 1. Donor identity and calibration

Subaru bulletin 11-199-20R maps the 2017 federal-spec 6MT WRX to replacement/update part **22765AK385** and
calibration **LF79103P**, listing **22765AK380, AK381, AK382, AK383 and AK384** as old part numbers (Subaru of
America, 2021, p. 2; [S2](#sources)). This supports the selected donor family, but an AK38x label does not prove
what software is now installed. Obtain the complete part number and connector photographs before buying;
prefer intact connector pigtails with the ECU. Do not buy an AK39x CVT module as an equivalent.

A donor with an earlier or modified ROM can fail our expected-stock hash gate without having a wiring fault.
Establish identity only through the separately approved read-only VX checks; CID/CVN is not a full backup.
A future full image capture needs Matt's separate approval and an already qualified read path. Preserve that
untouched dump, require the [strict stock-read verifier](README.md#strict-stock-read-verification-canonical-step-3)
to pass, then stop for Matt. Do not overwrite it, correct its checksum to force a match, or normalize it to
LF79103P to avoid that gate. Any calibration reconciliation requires a separate decision.
An already-unmarried stock donor is not an instruction to attach/unmarry the daily-driver's Accessport to it.

## 2. Connector identification and orientation

The 2017 factory manual's **EN(w/o STI)(diag)-21**, drawing EN-20202, shows three ECU sockets:

- **B / E158: black, 48 terminals**, at left in the ECU connector-face drawing.
- **A / B134: brown, 48 terminals**, in the center.
- **C / E159: gray, 32 terminals**, at right.

The EN-20202 illustration actually prints **E134** under the brown socket; the electrical terminal tables and
FA wiring diagrams identify it as **B134**. Use the wiring connector identification and cavity numbers, not
that inconsistent letter prefix. See **WI-113, WI-156, WI-161 and WI-169** ([S1](#sources)).

**Do not mirror the pinout accidentally.** The factory wiring sketches are disconnected connectors viewed
from the **terminal/mating side**, usually the female harness connector; opposing disconnected mating halves
are mirrored (**WI-11/12**). These are not views looking at the wires entering the back of a plug.

Logical cavity numbering, in the orientation of the cited factory drawings (not physical pitch/terminal size):

```text
Brown A/B134 HARNESS mating face        Brown ECU socket face, EN-20202
 1  2  3  4  5  6  7  8  9 10 11 12   12 11 10  9  8  7  6  5  4  3  2  1
13 14 15 16 17 18 19 20 21 22 23 24   24 23 22 21 20 19 18 17 16 15 14 13
25 26 27 28 29 30 31 32 33 34 35 36   36 35 34 33 32 31 30 29 28 27 26 25
37 38 39 40 41 42 43 44 45 46 47 48   48 47 46 45 44 43 42 41 40 39 38 37

Gray C/E159 HARNESS mating face         Gray ECU socket face, EN-20202
 1  2  3  4  5  6  7  8                 8  7  6  5  4  3  2  1
 9 10 11 12 13 14 15 16                16 15 14 13 12 11 10  9
17 18 19 20 21 22 23 24                24 23 22 21 20 19 18 17
25 26 27 28 29 30 31 32                32 31 30 29 28 27 26 25
```

Confirm the latch/keying against the actual factory sketch and molded numbers. Do not count equal-width holes
from this text: some terminal cavities are wider. Do not use a generic STI B134 diagram; it is a different ECU.

## 3. Bench-relevant ECU pinout

The terminal functions below are confirmed by the non-STI I/O tables and FA wiring diagrams, not by bench
measurement. Factory wire colors help identify an original pigtail; they are not a substitute for cavity numbers.
`B` = black, `L` = blue, `R` = red, `W` = white, `Y` = yellow, `G` = green; suffix = stripe.

| ECU terminal | Factory function / color | Proposed bench connection | Factory evidence |
|---|---|---|---|
| A/B134-23 | Back-up battery supply; W | Fused constant battery-positive rail | EN(w/o STI)(diag)-25; WI-162 |
| A/B134-12 and -24 | Control module power supply; Y/L | Fused main-power rail, maintained independently of IGN sense | EN(w/o STI)(diag)-25; WI-161 |
| A/B134-32 | Ignition switch input; G/R | Fused switched positive, separate IGN switch | EN(w/o STI)(diag)-24; WI-156 |
| A/B134-35 | Engine ground 1; B/L | Common supply-negative/star ground | EN(w/o STI)(diag)-25; WI-169 |
| A/B134-47 | Engine ground 2; B/R | Common supply-negative/star ground | EN(w/o STI)(diag)-25; WI-169 |
| C/E159-10, -18, -26, -17, -25 | Engine grounds 3 through 7; B | Connect all five to the common ground | EN(w/o STI)(diag)-25; WI-169 |
| A/B134-10 | CAN high; R | OBD socket pin 6 | EN(w/o STI)(diag)-25; WI-113, WI-160 |
| A/B134-9 | CAN low; L | OBD socket pin 14 | EN(w/o STI)(diag)-25; WI-113, WI-160 |
| A/B134-36 and -48 | Injector driver power supplies 1 and 2; W/R | Separate fused battery-positive branch in the conservative harness; no injectors attached | EN(w/o STI)(diag)-23; WI-161 |
| A/B134-11 | Electronic throttle motor power input; G | Leave isolated for the no-actuator communications harness; required if reproducing that separate power circuit later | EN(w/o STI)(diag)-23; WI-161 |
| A/B134-38 | Self-shutoff relay control output; Lg | Insulate and leave unconnected with manually maintained main supply | EN(w/o STI)(diag)-24; WI-161 |
| B/E158-43 | Immobilizer communications; G/B | Leave isolated; do not jumper to power, ground or CAN | EN(w/o STI)(diag)-25; WI-156 |

**Do not use sensor grounds as the ECU power return.** A/B134-19, A/B134-28 and C/E159-27 are sensor-related
grounds, not substitutes for the listed engine grounds. A/B134-18 and -30 are sensor supplies, not 12 V inputs.
A/B134-34 is a clutch input on the 6MT, not another ignition supply. Starter/relay controls and actuator outputs
must remain isolated. No throttle, injectors, pump, sensors, starter, coils or dummy loads are proposed.

The schematic identifies the powers, but does **not** prove which can be omitted on an unloaded bench.
Preserving both main inputs, backup, injector supply inputs and all seven engine grounds is the conservative
proposal. Whether injector feeds, throttle supply or additional conditions are required for a particular
read/programming state remains an explicit bench qualification question. Do not experiment by powering outputs.

## 4. OBDX Pro VX connection and CAN termination

Use a female 16-pin OBD diagnostic socket/breakout with molded cavity numbers, not loose wires pushed into
ECU pins. Wire the socket as follows, consistent with **WI-115/162** ([S1](#sources)):

| OBD socket terminal | Harness connection |
|---|---|
| 16 | Separately fused battery positive; the cable's vehicle-side supply, not assumed supplied by USB |
| 4 | Common power/chassis ground |
| 5 | Common signal ground, bonded to the same bench supply negative |
| 6 | A/B134-10, CAN high |
| 14 | A/B134-9, CAN low |
| All others, including 7/15 | Isolated; no K-line connection is specified for this CAN flash path |

Use a short twisted CAN pair and short stubs. The existing FastECU SH72543R module selects 500 kbit/s,
11-bit addressing, tester `0x7E0`, ECU response `0x7E8` ([S3](#sources)); these are transport settings,
not an invitation to run its connection/erase sequence. VX supports high-speed CAN and VPW; VPW is not
this ECU's programming transport ([S4](#sources)). USB to the host does not replace shared bench ground.

**The ECU already contains a 120-ohm CAN termination.** Factory LAN diagnostics identify one terminator
in the ECM and the other in the VDC controller (**LAN(diag)-38/54/58**). With the ECU isolated and all power
and USB disconnected, measure between CAN-H and CAN-L before adding anything. For the proposed two-ended
bench bus, provide the missing far-end 120-ohm termination at the adapter/breakout end **only if it is not
already supplied there**. Account for the actual adapter's termination; do not add two extra resistors blindly.
Two 120-ohm ends give a nominal 60-ohm network. The vehicle's factory 53-61-ohm specification includes its
stabilizing circuit; do not misapply that exact band to an unqualified simplified bench network.
Never measure resistance on an energized network. Unexpected near-short/open resistance is a stop condition.

## 5. Minimal no-actuator harness build

### Parts and circuit

- Matching brown A/B134 and gray C/E159 donor connectors/pigtails with sound terminals and locks. Obtain
  all three plugs if available; black B/E158 is not needed for any proposed connection here.
- Regulated automotive bench supply with adjustable current limiting, overvoltage/reverse-polarity protection,
  voltage/current indication and safe covered distribution. Use properly crimped, insulated and strain-relieved wiring.
- Independently fused constant/adapter, main-controller, ignition and injector-power branches. Select fuse
  ratings against the actual wire gauge and measured unloaded ECU demand; the sources do not specify a safe
  unloaded bench current limit. Do not copy the car's 15/20/30 A load-circuit fuses onto small bench wires.
- Main disconnect, maintained MAIN switch and separate IGN switch. Keep main-controller power independent
  of ignition sense so a key-off request cannot inadvertently cut power mid-operation.
- Common negative distribution, five-wire OBD socket connection, twisted CAN pair, and provision for one
  removable far-end 120-ohm resistor after the unpowered termination check.

```text
Supply + ---- fused constant -------------------- A23 (backup)
         +--- fused adapter --------------------- OBD 16
         +--- fused MAIN switch ---------------- A12 + A24
         +--- fused injector-power branch ------- A36 + A48
         +--- fused IGN switch ----------------- A32

Supply - ---- common ground -------------------- A35 + A47
         +-------------------------------------- C10 + C17 + C18 + C25 + C26
         +-------------------------------------- OBD 4 + OBD 5

OBD 6  ========================================= A10 (CAN-H)
OBD 14 ========================================= A9  (CAN-L)
             twisted pair; account for ECU and adapter-end termination
```

This substitutes a maintained, fused supply for the **output contacts** of the vehicle's main relay; it does
not apply power to the ECU relay-control output A38 or claim to reproduce every OEM relay/shutdown behavior.
Do not connect engine outputs. The alternative of driving the original relay from A38 needs separate review.
The minimum electrically sufficient subset has not been proven; this is a small, conservative harness, not a
claim that every power/ground terminal can be reduced to one wire.

### Voltage, assembly and future first-power checks

The circuitry is a nominal 12 V automotive system. Subaru's programming bulletin specifies a **steady 13.5 V**
for its approved DCA-8000 vehicle power-supply setup and warns that its instructions are not approval for generic
chargers ([S2](#sources), pp. 2-3). A regulated 13.5 V bench setting is a design proposal grounded in that reference,
**not a published unloaded-ECU bench specification**. Do not use an unregulated charger, desulfation/boost mode,
or an unprotected battery. Exact bench current limit/fuse values and normal idle current still need qualification.

Before any separately authorized energization:

1. Photograph/record the exact donor label and keyed socket faces. Reconcile each cavity with the factory
   connector views; identify terminal-side versus wire-side before crimping. Do not rely on colors alone.
2. With ECU, adapter and supply disconnected, continuity-map every harness wire to its intended numbered cavity;
   verify isolation between every positive branch, ground and CAN. Check polarity at the empty socket/connector.
3. Independently inspect all crimps/fusing/strain relief and main/IGN switch logic. Set the protected supply's
   voltage/current limit with the ECU disconnected. Unknown current limits remain a hold, not a guessed value.
4. Check termination unpowered, then confirm the prospective power sequence preserves backup and main supply.
   There is no validated generic shutdown delay here. No ignition/main cycling during erase/programming.
5. Only the owner may authorize and perform first power on the spare. Observe voltage/current before connecting
   diagnostic software; stop for current limiting, unexpected heating, unstable rails, odor or wrong voltage.
   Prior to any erase, electrical faults mean isolate power safely. After any future erase begins, follow the
   prequalified recovery procedure rather than treating key-off as the generic abort action.

This document authorizes none of those hardware actions now. Follow the ordered bench qualification plan,
including the canonical stock verification gate, before considering a write.

The [live-measurement plan](../../LIVE_MEASUREMENT_PLAN.md#1-permitted-acquisition-and-stop-boundary) narrows
current bench scope to separately approved read-only VX phases A-C; it adds no full read, stock restoration,
write/readback or recovery trial. For any later, separately approved full-read task, the order is: qualified
VX bench/read path -> approved full read -> strict `verify_read` PASS -> **stop for Matt**. Existing dump files
may be checked offline for G0 without connecting anything. File PASS does not prove acquisition, recovery or
permission for any further hardware action. The pinout cannot waive any of these gates.

## 6. Does it need a key, another module, an engine or keep-alives?

- **Running an engine is different from reading/programming an ECU.** The factory immobilizer diagnostics
  describe body-unit/ECM reference-code incompatibility and registration requirements (**IM(diag)-15/18/19/25**).
  A used ECU is not automatically paired to the car, and this guide is not a swap/start procedure.
- A standalone bench ECU can have missing-module/sensor/immobilizer faults. Do not clear them, alter immobilizer
  data, or attach unmatched keys/modules as a speculative fix. No factory source found guarantees that this exact
  donor accepts all read/programming sessions with every other module absent.
- The reviewed FastECU write module performs its own diagnostic/programming session and seed/key exchange,
  then uses the ECU's onboard kernel. That protocol security access is distinct from vehicle immobilizer pairing.
  No requirement for an external key/BIU appears in the reviewed module, but that is **not hardware proof** of
  standalone read, erase or recovery. Its Read path itself includes a RequestDownload probe; it is not passive.
- No external engine simulator, crank/cam signals, gateway or CAN traffic generator is justified by the sources
  reviewed for an initial stationary read. Whether this exact ECU needs additional wake/keep-alive/session timing
  remains unproven. No keep-alive, TesterPresent workaround, programming/security session or automatic retry
  is permitted by the current live-measurement plan. Any future programming plan must separately audit and
  approve its exact session traffic; do not add a second tester or periodic broadcast sender.
- Power/CAN continuity is necessary, not sufficient: OBDX native DVI/ISO-TP implementation, licensing and host
  build, ECU programming-session response handling, erase boundaries and recovery still require qualification.
  Wiring cannot establish the no-brick gate or repair an unfinished flash transport.

## 7. Open items before use

1. Inspect the purchased ECU's exact part number, ROM identity, connector keys and pigtails. The family mapping
   does not certify the physical specimen or its software state.
2. Confirm the proposed unpowered continuity/termination measurements on the actual harness and adapter.
3. Establish bench current limits/fuses, normal unloaded current, whether the full conservative feed set suffices,
   and the main/IGN shutdown behavior before any programming test. These are not supplied as invented specifications.
4. Qualify read/session behavior with the actual immobilizer state and absent vehicle network. No immobilizer
   bypass, programming unlock patch or fabricated CAN keep-alive is part of this guide.
5. Complete the approved FOSS OBDX Pro VX transport and independently proven recovery route before an erase.
   Preserve a full untouched donor backup. Apply the
   [canonical stock gate](../../FLASH_DANGER_RANKING.md#5-how-to-read-this-against-the-99-flash-safety-bar)
   without weakening hash, size, markers, FA20Sum16, code identity or stock write/readback requirements.

## Sources

**S1.** Subaru of America. (2016). *2017 WRX/WRX STI service manual* (US edition; factory text dated November 14,
2016). [Factory manual index](https://www.wrxinfo.com/service_manuals/);
[2017 manual ZIP mirror](https://www.wrxinfo.com/service_manuals/2017%20Service%20Manual.zip).
Use the **non-STI / engine type FA** sections: EN(w/o STI)(diag)-21, 23-25; WI-11/12, 113/115, 156, 160-162, 169;
LAN(diag)-38/54/58; IM(diag)-15/18/19/25. In the mirrored merged PDF those are pages 2171, 2173-2175;
6703-6704, 6805/6807, 6848, 6852-6854, 6861; 6002/6018/6022; 5947/5950/5951/5957, respectively.
PDF SHA-256: `86aa2cf9ec32f29df80a019dc268b8aeb8a66c7a2e5b4ef9b7023515cc4c89a0`.
The original full manual and rendered page images are not redistributed with this guide.

**S2.** Subaru of America. (2021, February 4). *Reprogramming file availability for startability and idle stability
at low temperatures* (Service Bulletin 11-199-20R, pp. 2-3).
https://static.nhtsa.gov/odi/tsbs/2021/MC-10188164-0001.pdf

**S3.** FastECU contributors. (n.d.). *SH72543R CAN flash module* (revision
`4f360935b19f68cdb905c311e6d5535785f42cdf`).
https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/modules/ecu/flash_ecu_subaru_hitachi_sh72543r_can.cpp

**S4.** OBDX Pro. (n.d.). *OBDX Pro VX: OBD2 diagnostics and tuning*.
https://obdxpro.com/product/obdx-pro-vx-obd2-diagnostics-and-tuning/
