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

[Implementation revision `4b96c68`](https://github.com/mago0/FastECU/tree/4b96c6827053680c2e0c7600bb29314f9fbeb8be/serial_port/obdx_dvi)
contains the pinned Rust codec/C ABI, a mocked native byte-stream core and a model-independent classical-CAN
ISO-TP segmentation/reassembly layer. Tests pass: 6 Rust cases, 18 native-adapter scenarios, 32 ISO-TP scenarios
and all 11 existing offline regression scripts. The raw-CAN interface is not bound to a live VX backend;
Qt serial/GUI wiring is absent, native DVI payloads above seven bytes are still refused, and flash capability
remains false. Adapter queue admission must not be mistaken for completed CAN transmission when binding it.

No diagnostic session/polling engine is started. Offline mocks do not qualify real VX transmit behavior or
authorize a connection. Image verification, stock SHA-256, FA20Sum16/markers, code-region checks and the
canonical/no-brick/round-trip gates remain here, unchanged. The
[transport README](https://github.com/mago0/FastECU/blob/4b96c6827053680c2e0c7600bb29314f9fbeb8be/serial_port/obdx_dvi/README.md)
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

1. The owner first performs the canonical stock restoration: unmarry the Cobb Accessport to restore stock, then
   read the ECU. Do not infer that a spare ECU already has the expected stock image or that an Accessport can be
   unmarried on an arbitrary bench ECU. Resolve the applicable owner-operated stock-restoration setup before proceeding.
2. With write actions disabled, qualify the OBDX read path on the matching stock bench target using only the audited
   read sequence. If the initial read must precede transport qualification, it remains part of this gate, not a
   prerequisite that can be waived. Do not progress to writing until read qualification and stock verification pass.
3. Take two independent full reads. Each must be exactly 2,097,152 bytes, identical to the other and to the expected
   stock SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`. Run marker and FA20Sum16 checks;
   compare the code region with expected stock. Any unexpected byte anywhere fails this stock-baseline gate.
4. Preserve the stock reads and verification reports read-only outside tracked source. Confirm that no erase,
   transfer-data write, unexpected security/programming transition or kernel state occurred during the audited read.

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

## Current blockers and completion boundary

Offline review establishes matching logical image/checksum geometry and the licensed native codec/ISO-TP core
above. It does not establish a live DVI backend satisfying the raw-CAN contract, LF79103P erase/kernel
compatibility or real hardware recovery. The owner must supply/approve the actual hardware setup and authorize
any hardware work. Until the live backend and all bench/recovery prerequisites are independently qualified,
the bench write phase is blocked.
