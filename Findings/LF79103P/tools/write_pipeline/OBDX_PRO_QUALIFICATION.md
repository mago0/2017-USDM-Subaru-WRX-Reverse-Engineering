# OBDX Pro read/write qualification for LF79103P

## Status and scope

2026-12-02. Source review and a proposed bench qualification procedure only. **No hardware action has been
performed or authorized by this document. No write path is declared safe.** The target is the 2017 WRX,
Renesas SH72543R, big-endian 2 MiB LF79103P. OBDX Pro is the canonical cable for reads AND writes.
Tactrix OpenPort is discontinued and unavailable, not a fallback.

The owner performs every hardware step. Do not qualify an unproven writer on the daily-driver ECU.
A matching spare bench ECU and an independently qualified recovery route are prerequisites for any destructive
qualification. If they are unavailable, stop at offline review and non-destructive read qualification.
Stock ROM files remain read-only. Nothing here changes the keep-stock or no-EGR-work rules.

## Transport implementation location

Native OBDX Pro VX implementation work belongs to the [owned FastECU fork](https://github.com/mago0/FastECU),
branch `transport/obdx-dvi`, under `serial_port/obdx_dvi/`, not this image-preparation package. The owner
permits fast-forward-only pushes to that fork; no force-push, upstream PR or contacting upstream is authorized.
Preserve FastECU's GPL-3.0 license and the dependency's MIT/Apache-2.0 notices.

[Implementation revision `5e84e9f`](https://github.com/mago0/FastECU/tree/5e84e9f8d0b35e05fa0af90dd70903637c9ffb5d/serial_port/obdx_dvi)
contains the pinned Rust codec/C ABI, mocked native byte-stream core, model-independent classical-CAN
ISO-TP layer and guarded Qt transport selection/serial plumbing. Tests pass: 6 Rust cases, 18 native-adapter,
32 ISO-TP and 22 real-Qt mocked scenarios, plus all 11 existing offline regression scripts. The complete Linux
Qt application compiles/links; it was not run or installed. Windows/native packaging remain unverified.
Production native open is refused before serial I/O, all ECU-operation dispatch is refused before module
initialization, and test-only memory/raw-CAN injection APIs are absent from the shipping facade. Mocked
positive routes permit only addressed mode 09 CID/CVN reads. No live raw-CAN backend is bound; native DVI
payloads above seven bytes remain refused and flash capability is false. Adapter queue admission must not
be mistaken for completed CAN transmission when binding a qualified backend.

No diagnostic session/polling engine is started. Offline mocks do not qualify real VX transmit behavior or
authorize a connection. Image verification, stock SHA-256, FA20Sum16/markers, code-region checks and the
canonical/no-brick/round-trip gates remain here, unchanged. The
[transport README](https://github.com/mago0/FastECU/blob/5e84e9f8d0b35e05fa0af90dd70903637c9ffb5d/serial_port/obdx_dvi/README.md)
records implementation scope and remaining blockers; no hardware write is cleared by its existence.

## Public-source findings

### Transport: J2534 is present; native OBDX DVI is not

Review baseline: [FastECU 4f360935b19f68cdb905c311e6d5535785f42cdf](https://github.com/miikasyvanen/FastECU/tree/4f360935b19f68cdb905c311e6d5535785f42cdf).

- [Adapter discovery and connection](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/serial_port/serial_port_actions_direct.cpp#L418-L590)
  enumerate registered Windows J2534 04.04 driver DLLs and call the selected driver. The internal variable
  `use_openport2_adapter` also selects this generic J2534 path; its name is not a requirement to use that cable.
- Native serial enumeration also exists, but opening a virtual serial port is not an OBDX protocol adapter.
  No OBDX DVI framing/initialization implementation was found in the reviewed FastECU transport tree.
  Selecting the OBDX COM port is therefore not an established replacement for its J2534 DLL.
- The candidate existing route is FastECU -> OBDX J2534 DLL -> OBDX Pro -> ISO 15765 CAN.
  The SH72543R module selects 500 kbit/s, 11-bit CAN identifiers `0x7E0` / `0x7E8`.
  Generic driver discovery does not establish that this combination works on LF79103P.
- A separate public native implementation exists:
  [obd_session_rs ea5ef56c9e8ea623478d54d670688cb3249251c9](https://github.com/greyhorsesoftware/obd_session_rs/tree/ea5ef56c9e8ea623478d54d670688cb3249251c9),
  with an [OBDX DVI handler](https://github.com/greyhorsesoftware/obd_session_rs/blob/ea5ef56c9e8ea623478d54d670688cb3249251c9/src/link/dvi/handler.rs)
  and [binary codec](https://github.com/greyhorsesoftware/obd_session_rs/blob/ea5ef56c9e8ea623478d54d670688cb3249251c9/src/link/dvi/codec.rs).
  This is not part of FastECU, not a drop-in J2534 driver, and not evidence of an LF79103P flasher.
  A new native transport integration would be separate implementation work, not completed by this review.

### Licensing and host requirements

- FastECU includes a [GNU General Public License version 3 license](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/LICENSE).
- The vendor distributes J2534 drivers through [OBDX Pro Manager for Windows 10/11](https://obdxpro.com/introducing-the-obdx-pro-manager/).
  That public page does not provide a source-code license establishing the driver as free/open-source software.
  Its FOSS status is **unverified**, not proven proprietary and not proven FOSS. Free download is not a license.
  No driver was installed or executed for this review. The vendor's
  [J2534 application directory](https://obdxpro.com/j2534-software/) does not substitute for qualification.
- The independent DVI library declares [MIT OR Apache-2.0](https://github.com/greyhorsesoftware/obd_session_rs/blob/ea5ef56c9e8ea623478d54d670688cb3249251c9/Cargo.toml),
  with both license files present. That licenses its implementation, not vendor drivers or device firmware.
  Availability of a FOSS native codec does not close the missing FastECU native transport.
- Under the FOSS-only rule, that vendor J2534 alternative stays blocked until its source/license is verified.
  The owner instead selected the licensed native DVI library path above; it does not require that vendor DLL.
  The selected cable is VX, but device firmware, native serial/backend behavior and host build still require
  qualification. No Linux OBDX J2534 support is established by the reviewed FastECU Windows DLL path.

### Write configuration versus the known image

| Property | FastECU source | LF79103P comparison / limit |
|---|---|---|
| Selected protocol | `sub_ecu_hitachi_sh72543r_can`, read=yes, write=yes, test_write=no | Correct MCU-size family; not the similarly named Denso diesel protocol. The configuration's Forester description is not evidence of WRX calibration-specific testing. |
| File size | Exactly `0x200000` bytes required before erase | Matches 2,097,152-byte stock image. Do not select the SH72544R 2.5 MiB model. |
| Logical flash map | Block 0: start `0`, length `0x6000`; block 1: start `0x6000`, length `0x1FA000` | Covers `[0, 0x200000)` without a gap. Writer selects block 1, excluding the boot block from payload transfer. This alone does not prove the ECU erase routine preserves boot flash. |
| Download window | Start `0x6000`, length `0x1FA000`, derived from block 1 | Ends at `0x200000`; includes the application, calibration, markers and correction word. This is not a calibration-only write. |
| Kernel | Module uses ECU onboard kernel/session handling; no external kernel upload call is present in this module | A configured `Kernel` string is logged, not proof of a compatible uploaded kernel. Recovery comments cite LF79100P and other ROMs, not validated LF79103P behavior. |
| Checksum dispatch | SH72543R method selects `ChecksumEcuSubaruHitachiSh72543r` | Sums big-endian 16-bit words over `[0x6000, 0x200000)` modulo 65536 to `0x5AA5`; adjusts only `0x1FFFFE`. Matches our FA20Sum16 rule and stock correction `0xDE0B`. |
| Marker handling | Checksum routine leaves markers/reference words untouched | Does not itself prove or enforce our marker checks: `0x6000=0x5555`, `0x1FFFF2=0xAAAA`, `word(0x006C)=word(0x6010)` (both `0x0504` in stock), and expected-sum words at `0x1FFFE0` / `0x1FFFE2`. Keep pipeline validation. |
| Post-write result | Transfer acknowledgements, transfer exit and checksum routine request | Not a full byte-for-byte readback. Independent full readback/hash comparison remains mandatory. |

Source locations: [protocol](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/config/protocols.cfg#L805-L819),
[memory map](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/kernelmemorymodels.h#L244-L247),
[writer, kernel probe and download window](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/modules/ecu/flash_ecu_subaru_hitachi_sh72543r_can.cpp),
[checksum implementation](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/modules/checksum/checksum_ecu_subaru_hitachi_sh72543r.cpp),
[checksum dispatch](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/file_actions.cpp#L2742-L2753).
Local reference: `image.py` and the firmware checksum proof documented in `../../CAMPAIGN.md` §7.2.

### Read and recovery limitations

The shared connection routine sends a RequestDownload probe even for a read. Source comments describe different
application, onboard-kernel and boot-loop responses. Therefore a GUI button labelled Read is not proof of a
passive/read-only command sequence. Review its exact traffic and LF79103P state transitions before using it.
This is not a passive CAN capture tool.

The reader explicitly refuses an ECU already running its onboard kernel after an interrupted write. Its error
message suggesting another write is not a qualified recovery procedure. The 2 MiB write path also retains
lenient session-response handling where the newer 2.5 MiB path has stricter checks. Neither successful compilation
nor the logical block map proves recovery or erase safety for this calibration.

## Bench qualification plan: ordered gates

All steps below are owner-operated, conditional, and unperformed. Record evidence without personal, vehicle or
machine identifiers in committed files. Raw ECU/application logs can contain identifiers; keep them private and
publish only reviewed, redacted evidence. Do not invent wiring, voltage or timing requirements.

**Current scope:** [LIVE_MEASUREMENT_PLAN.md](../../LIVE_MEASUREMENT_PLAN.md#1-permitted-acquisition-and-stop-boundary)
limits future bench approval to the read-only VX phases A-C below. Its G0 may check existing dump files offline;
it does not authorize a new full image read, unmarry/stock restoration, simulator experiment, write/readback or
recovery trial. The full qualification gates below remain parked outside that plan until Matt separately approves
the particular hardware step. Neither a CID/CVN match nor a file-verification PASS advances those gates automatically.

### 1. Offline prerequisites: no ECU connection

1. Pin the exact application source/build, driver architecture/version/license and OBDX model/firmware. Resolve
   the FOSS gate first. Build dependencies only through devbox/nix. Do not install an unverified driver to test it.
2. Review the complete initialization/read/write command paths against LF79103P, including RequestDownload,
   session transitions, erase scope, negative responses, timeouts and kernel state. Capture/validate adapter traffic
   against an offline mock or simulator before any ECU connection; a simulator is not hardware qualification.
3. Independently establish that the ECU's erase operation preserves the boot/recovery code. Establish a recovery
   route on a matching spare, with compatible FOSS tools and a stock backup. The FastECU comments alone are insufficient.
4. Obtain the exact ECU and adapter pinout and bench supply requirements from verified documentation. Use protected,
   current-limited, stable bench power and correct termination. Set permitted supply/current limits from those sources
   before connecting; there are no guessed numeric limits in this procedure. Do not use the daily-driver ECU as a test fixture.
5. Verify the immutable reference image and run the pipeline suite with S0 freshness. Compare any image reopened by
   FastECU with the pipeline artifact; its checksum correction must not silently change a prevalidated artifact.

**Stop:** unresolved licensing, wiring/power specification, side-effect audit, erase boundary or recovery route.
No write qualification starts with any prerequisite missing.

### 2. Canonical stock baseline and read qualification

**Future phase, outside the current live-measurement plan; separate Matt approval required.**

1. Complete the separately approved read-only VX bench checks and audit/qualify the exact full-read command path
   before any full image acquisition. Mode 09 CID/CVN exchanges do not qualify that full-read path. Do not remove
   native-device guards or use the generic FastECU Read initialization, which sends RequestDownload.
2. Resolve the applicable owner-operated stock-restoration setup with Matt. The canonical sequence requires
   unmarrying the Cobb Accessport to restore stock before its stock read; this is a state-changing operation,
   not part of the live-measurement plan. Do not infer that a spare already has the expected stock image or that
   an Accessport can be unmarried on an arbitrary bench ECU. No restoration or full read proceeds on this document alone.
3. Only after the VX/read-path qualification and Matt's separate acquisition approval, take two independent full
   reads with write actions disabled. Run the [strict stock-read verifier](README.md#strict-stock-read-verification-canonical-step-3)
   on each untouched dump and require exit 0 / `RESULT: PASS`. Both must be exactly 2,097,152 bytes, identical to
   each other and to stock SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`;
   require all ID/marker/FA20Sum16 checks and expected-stock code-region identity. The permissive edited-image
   verifier is not a substitute. Any unexpected byte anywhere fails this stock-baseline gate.
4. Preserve the stock reads and verification reports read-only outside tracked source. Confirm that no erase,
   transfer-data write, unexpected security/programming transition or kernel state occurred during the audited read.
   **After PASS, stop for Matt.** Nothing proceeds to stock write/readback, modified-image writing or recovery
   qualification without a new, explicit approval for that step and its unchanged safety prerequisites.

This implements steps 1-3 of the
[canonical flash-validation sequence](../../FLASH_DANGER_RANKING.md#5-how-to-read-this-against-the-99-flash-safety-bar).
The same no-brick and stock verification requirements apply before ANY later modified write.

**Abort before write:** incomplete read, different hashes, wrong calibration/size, failed markers/checksum/code diff,
wrong bus/adapter, unexpected commands, negative responses, disconnects or supply outside its established limits.
Do not compensate by editing the reference image or relaxing a check.

### 3. Unmodified stock write/readback: separate owner approval

1. Only after steps 1-2 pass, and after the owner explicitly authorizes this bench write, stage an unmodified copy
   of verified stock. No tune edits, logging patch, EGR changes or other modified payload in this qualification.
2. Reconfirm exact protocol, size, artifact hash, protected boot transfer boundary, supply limits, recovery readiness
   and stable adapter connection immediately before erase. The application must not transform the artifact unexpectedly.
3. Perform the approved stock write on the matching spare bench ECU. Record protocol/driver outcomes privately;
   no other client may own the interface. Observe against the established timing and supply limits.
4. Acknowledgements and the ECU checksum response are necessary but not sufficient. Use only the independently
   reviewed return-to-application procedure, then perform independent full reads. Require full hash equality with
   the staged stock image, plus size, markers, FA20Sum16 and code-region identity, including the excluded boot block.
5. Report the tested hardware/software matrix and results. A successful stock write/readback qualifies only that
   tested configuration. Modified-image writes, daily-driver use and any deployment remain separate owner decisions
   subject to the flash-safety standard; this procedure does not authorize them.

**Before erase:** any anomaly means cancel without writing.
**After erase starts:** a timeout, negative response, supply fault or lost link is a failed qualification. Do not
issue blind retries, disconnect, key off or power-cycle as a generic abort action. Maintain safe stable power if
possible and follow only the prequalified recovery procedure. Electrical/thermal hazards take priority over
preserving power. Do not experiment with intentional interruptions on the daily-driver ECU.

### 4. Recovery decision path

- If erase has not begun: stop, retain logs/artifacts, correct the cause offline and repeat the prerequisite gates.
- If erase may have begun: treat ECU state as unknown; preserve power where safe and retain evidence. The source's
  onboard-kernel resume and boot-loop paths are candidates to validate on a spare, not instructions to trust on LF79103P.
- Continue only through a recovery route already proven for the exact bench setup. Do not rely on FastECU Read while
  the onboard kernel is active: the reviewed reader refuses that state. Do not substitute an unavailable cable.
- With no prequalified recovery route, there is no safe authorization for the first erase. Stop before step 3;
  the unresolved recovery requirement cannot be fixed by declaring the checksum correct.

## VX transmit-semantics checks: bench-only, NOT RUN

These are **proposed owner-operated checks**, not results or authorization to connect anything. All are
unperformed. Only phases A-C are candidates under the current live-measurement plan; phase D is a separate,
parked simulator qualification, not an automatic next step after C. The shipping native selection refuses a
real device open and all ECU-operation dispatch; there is no runtime override. These checks require separate
owner approval and a separately reviewed,
instrumented read-only bench driver. Do not remove guards, use the generic serial alias, or start the
existing flash module to perform them. Its Read initialization is not passive.

### A. Prerequisites and observation points

1. Use only the matching spare ECU, with the exact donor identity and power/ground/CAN wiring checked against
   the factory sources in the [bench wiring guide](https://github.com/mago0/2017-USDM-Subaru-WRX-Reverse-Engineering/blob/919b34e/Findings/LF79103P/tools/write_pipeline/ECU_BENCH_WIRING.md).
   Resolve supply limits, fusing, termination and recovery prerequisites from the ordered plan above first.
   A donor AK38x label is not proof of LF79103P software. No daily-driver ECU or vehicle network may be attached.
2. Record the VX firmware, host/build revision and native serial framing settings from verified documentation.
   Capture raw host-to-adapter and adapter-to-host bytes with monotonic timestamps. Keep raw logs private;
   redact identifiers before committing evidence. No VIN or adapter serial-number query is needed here.
3. Add an independent, listen-only CAN observer with adequate timing resolution. This is an observation tool,
   not a fallback programming cable or a second active tester. USB logs alone cannot prove what appeared on CAN.
   Identify the observer's timing uncertainty before using its data to judge separation times.
4. Log three distinct events: host serial write acceptance, DVI transmit acknowledgement, and physical CAN
   frame completion. `CanLink::send(Ok)` requires the last event, not merely admission to an adapter queue.
   If frame completion cannot be observed/correlated, this part stays unqualified.

### B. Adapter-only checks, with ECU CAN physically disconnected

Power/configuration operations in this phase are future bench actions by the owner, not steps performed here.
Keep the ECU CAN pair disconnected while establishing adapter mode and stopping any persisted periodic traffic.

1. Establish the native byte-stream mode using the VX-applicable developer specification and compare it with
   the pinned library's initialization. Do not assume the device starts in ELM text mode or already in DVI.
   Do not guess baud, mode-change strings, hardware model codes or CAN autoformatting controls.
2. Inspect the non-ECU information requests generated by the pinned codec:

   | Information request | Library DVI bytes, including checksum | Required evidence |
   |---|---|---|
   | Hardware version | `22 01 00 DC` | One correctly framed information reply; retain raw bytes and decoded version |
   | Firmware version | `22 01 01 DB` | Firmware revision tied to this qualification record |
   | Model | `22 01 02 DA` | Returned model code reconciled with VX documentation and the physical label |

   These are encodings to verify, not proof that this firmware accepts them. Validate declared length,
   checksum and reply command/subcommand. Unknown model codes, malformed/duplicate replies or stale echoes
   are a stop, not a reason to infer success from a printable string.
3. Review and explicitly establish timestamp-disabled receive mode, classical 500 kbit/s high-speed CAN,
   11-bit identifiers, no periodic slots and no automatic ECU-identification/polling/reconnect traffic.
   Use only documented settings and verify acknowledgements/readback where supported. A mock ACK schema
   is not evidence of the VX firmware's schema. Our current decoder does not support timestamp-enabled RX.
4. Establish whether the firmware provides raw CAN, automatic protocol-control-information (PCI) insertion,
   automatic ISO 15765-2 transport (ISO-TP), receive reassembly or automatic flow control. Record the exact
   controls and raw reply schemas; leave communication disabled until this is understood. Do not infer any
   of these from a DVI large serial envelope or a successful adapter-information request.

**Pass condition:** byte framing, model/firmware, mode/settings and absence of unsolicited traffic are evidenced.
This does not qualify ECU communication, outgoing ISO-TP or a write. Any ambiguity remains a blocker.

### C. Read-only first on the spare ECU

Only after phase B and the wiring/power review pass may the owner separately authorize this phase. No engine,
key registration, programming-session change, security access, clear/reset or flash routine is part of it.

1. Connect the spare's verified CAN network with the passive observer. Issue only the addressed application
   queries `09 04` (calibration ID) and `09 06` (calibration verification number), one at a time, to `0x7E0`;
   expect ECU replies on `0x7E8`. No other ECU service is allowed. Start with a single query; then repeat each
   at least three times, one completed exchange at a time and at most one query per second, matching the
   live-measurement plan's B09 capture schedule. This is not a firmware timing specification. Do not treat
   repetition as a statistical no-brick proof.
2. Correlate each application request with both byte-stream and physical CAN captures. For a single-frame
   request, confirm one correct ISO-TP PCI: CAN data begin `02 09 04` or `02 09 06`, not an extra inserted
   length byte. Record the actual data length and padding. Do not send guessed raw/autoformatted variants
   to the ECU to see which one works; resolve uncertain formatting on the isolated simulator in phase D.
3. Decode complete response payloads: expected positive prefixes are `49 04` / `49 06`. Preserve the item count,
   length and padding. For verified stock LF79103P, compare the returned calibration ID with `LF79103P` and
   the source-derived CVN expectation `AD4918CF`. A different donor ROM or response is an unresolved finding,
   not authority to edit it or waive verification. The mock's short CID fixture is not a hardware length specification.
4. For a multi-frame response, verify its First Frame (FF) declared length and every Consecutive Frame (CF)
   sequence/count against the complete payload. Confirm exactly the intended tester Flow Control (FC) frames
   on `0x7E0`, without duplicate adapter-generated flow control. Record whether DVI delivers raw CAN frames,
   already-reassembled data, or PCI-stripped data. A raw `CanLink` must receive the unmodified CAN data with PCI.
5. Compare adapter ACK timing with observed CAN completion for every query. Confirm no background requests,
   hidden retransmission, device reset or session keep-alive. If the VX ACK only confirms queue acceptance,
   do not map it to successful bus transmission. Establish a documented completion mechanism first.
6. Stop for malformed data, unexpected identifiers/services, negative response, missing/duplicate packets,
   uncertain framing/timing, supply/current anomaly or link loss. Preserve logs; do not enter a programming
   session, try seed/key access, clear faults, issue TesterPresent or run a write as a diagnostic workaround.

**Pass condition:** reproducible read-only CID/CVN exchanges, exact native/CAN framing and observable ACK semantics.
Mode 09 reads are **not** a full stock image read, checksum/code-region proof, stock write/readback round-trip
or proof of recovery. They do not close the canonical stock gate or authorize a modified flash.

### D. Outgoing multi-frame semantics: isolated simulator, not ECU services

Do not pad a nominally read-only ECU request into a long message to test segmentation. Before this phase,
physically disconnect the ECU; use an isolated CAN peer/simulator with FOSS tooling and controlled responses.
No erase/download/transfer/reset/security service may be sent to the ECU. No intentional power cut or USB
interruption is proposed on the spare ECU, and none on the daily driver.

| Simulator check | Required physical-bus and native-byte evidence |
|---|---|
| Raw versus autoformatted transmit | The selected backend emits exactly the supplied PCI/CAN data; no extra length insertion, stripping, undocumented splitting or additional FC. Otherwise it does not satisfy the raw-CAN interface. |
| 260-byte synthetic PDU | FF length `0x104`, six initial payload bytes, then 37 CFs with sequence wrap and correct final payload/padding. Compare all 260 bytes end-to-end, not only an adapter ACK. |
| FC block sizes zero, one and two | Zero permits the remaining CFs without another FC; nonzero sizes stop at the requested boundary until the next ContinueToSend. No extra CF leaks past a blocked boundary. |
| Separation time | Test 0 ms, 5 ms and encoding `F3` (300 microseconds). Verify actual CF timing with measurement uncertainty sufficient to judge the bound; USB callback spacing is not CAN timing. |
| Wait and Overflow | Wait does not extend the total deadline; the local eight-Wait limit is enforced. Overflow sends no further CFs. |
| Missing/bad FC, wrong sequence/ID, truncated data | Bounded timeout or explicit protocol error, unchanged caller output, poisoned context and no automatic request retry/reset/fallback. |
| Queue backpressure/arbitration delay | Confirm whether the DVI ACK precedes actual bus completion under controlled simulator load. A fixed sleep or a quiet-bus-only success is not a replacement for completion evidence. |
| Disconnect/partial serial output | Simulator-only fault handling preserves error/ownership state and stops; no blind replay of a partial DVI packet or partially sent ISO-TP message. |

A protocol data unit (PDU) larger than seven bytes passing a serial API is not proof that the corresponding
CAN message was transmitted correctly. Do not remove the current native DVI seven-byte guard or enable flash
capability based on simulator results alone. Driver/session integration, exact ECU erase boundaries, stock
read/write/readback, no-brick/recovery requirements and separate owner authorization remain mandatory.

### E. Qualification record and release boundary

For each row/phase, record **NOT RUN / PASS / FAIL**, the exact software/firmware matrix, redacted capture
references, expected versus observed bytes, timing uncertainty and the reason for each result. Do not infer
unrun phases from unit tests, a compiled application, a cable's advertised J2534 support or a successful read.
Keep all phases **NOT RUN** until the owner actually performs them. Any failure leaves the native path disabled.

Protocol reference: The Linux Kernel Organization. (n.d.). *ISO 15765-2 (ISO-TP)*.
https://docs.kernel.org/networking/iso15765-2.html

## Current blockers and completion boundary

Offline review establishes matching logical image/checksum geometry and the licensed native codec/ISO-TP core
above. It does not establish a live DVI backend satisfying the raw-CAN contract, LF79103P erase/kernel
compatibility or real hardware recovery. The owner must supply/approve the actual hardware setup and authorize
any hardware work. Until the live backend and all bench/recovery prerequisites are independently qualified,
the bench write phase is blocked.
