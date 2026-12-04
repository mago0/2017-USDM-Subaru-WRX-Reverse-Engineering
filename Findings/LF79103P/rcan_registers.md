# LF79103P — RCAN-TL1 per-channel register offsets (transcription, first pass)

Target image SHA-256 `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab` (stock, never modified;
all work read-only against it). MCU SH72543R (SH7254R group), SH-2A big-endian. This file closes the first half of
the open item in `can_diag.md` §1 ("exact per-channel RCAN register offsets — band identified, registers not
transcribed"): the **register map is now transcribed from the manual and machine-checked**, and the **ROM's use of
it is traced**. The second half (which channel is on which physical bus, bit rate, full mailbox plan) is **not**
finished; see §6.

Status of this file: **first pass, not complete.** Everything below carries a confidence label.

## 1. Source and method

- **Register map source:** *SH7254R Group User's Manual: Hardware*, Rev. 4.00 (Apr 2014), Renesas doc
  R01UH0480EJ0400, §18.3 (RCAN-TL1 programming model, Fig. 18.2 memory map, §18.3.2 mailbox table) and §31.1
  (register address list). Downloaded from renesas.com and read with `pdftotext`; the PDF is not redistributed here.
- **Machine check:** `tools/rcan_scan.py --map data/rcan_register_map.csv` generates every address for the three
  channels (1,065 rows). For channel A the generated address set equals the §31 list **exactly (355/355)**; for
  channels B and C it equals the §31 list with no missing and no extra addresses (the only extras in the raw manual
  text are the next module's registers). Confidence in the map itself: **High**.
- **ROM use:** `tools/rcan_trace.py` (linear sweep + constant propagation, Capstone 6 for instruction boundaries,
  encodings decoded from raw words) finds loads/stores/bit-ops whose effective address lands in a CAN window.
  `tools/rcan_scan.py` (no flag) is the simpler `mov.l @(disp,PC)` literal scan: it found **no** CAN literal in code
  (the one hit is a false positive), because this firmware loads the bases with **`movi20`**
  (`movi20 #1036288` = `0xFFFFD000`, `#1038336` = `0xFFFFD800`), not with literal pools. Outputs:
  `data/rcan_accesses.csv` (159 accesses, 38 catalogued functions) and `data/rcan_literal_refs.csv`.
  There is **no CFG**: constants are not merged across joins, so every row is a *candidate access with the
  instruction address given* and must be checked by hand. Rows landing in documented reserved holes, misaligned
  word/long accesses, and anything inside the calibration block (`0x10000`–`0x66FFF`) are dropped as false
  positives (data decoded as code). Confidence in individual rows: **Medium**; in the hand-verified functions
  named below: **High**.

## 2. The three controllers

| Channel | Base | Control-register block | Mailbox 0..31 | Mailbox error regs |
|---|---|---|---|---|
| RCAN_A | `0xFFFFD000` | `+0x000`–`+0x0A4` | `+0x100 + 0x20·n` | MBESR `+0x600`, MBECR `+0x602` |
| RCAN_B | `0xFFFFD800` | same offsets | same | same |
| RCAN_C | `0xFFFFE000` | same offsets | same | same |

All control registers are accessed as 16-bit words (TXPR as a 32-bit TXPR1:TXPR0 pair). Confidence: **High** (manual,
machine-checked).

### 2.1 Control registers (same offsets in every channel)

| Off | Reg | A addr | B addr | C addr | Notes |
|---|---|---|---|---|---|
| `0x000` | MCR | `FFFFD000` | `FFFFD800` | `FFFFE000` | Bit0 reset request, bit1 halt request, bit2 TX-priority, bit15 ID-reorder |
| `0x002` | GSR | `FFFFD002` | `FFFFD802` | `FFFFE002` | Bit3 reset status |
| `0x004` | BCR1 | `FFFFD004` | `FFFFD804` | `FFFFE004` | Bit timing |
| `0x006` | BCR0 | `FFFFD006` | `FFFFD806` | `FFFFE006` | Baud prescaler |
| `0x008` | IRR | `FFFFD008` | `FFFFD808` | `FFFFE008` | Interrupt request flags (write-1-to-clear for the clearable bits) |
| `0x00A` | IMR | `FFFFD00A` | `FFFFD80A` | `FFFFE00A` | 1 = masked |
| `0x00C` | TEC/REC | `FFFFD00C` | `FFFFD80C` | `FFFFE00C` | TEC high byte, REC low byte |
| `0x020`/`0x022` | TXPR1/TXPR0 | `FFFFD020` | `FFFFD820` | `FFFFE020` | TXPR1 = MB31..16, TXPR0 = MB15..0; accessible as one longword |
| `0x028`/`0x02A` | TXCR1/TXCR0 | `FFFFD028` | `FFFFD828` | `FFFFE028` | TX cancel |
| `0x030`/`0x032` | TXACK1/TXACK0 | `FFFFD030` | `FFFFD830` | `FFFFE030` | TX acknowledge |
| `0x038`/`0x03A` | ABACK1/ABACK0 | `FFFFD038` | `FFFFD838` | `FFFFE038` | Abort acknowledge |
| `0x040`/`0x042` | RXPR1/RXPR0 | `FFFFD040` | `FFFFD840` | `FFFFE040` | Data-frame receive pending |
| `0x048`/`0x04A` | RFPR1/RFPR0 | `FFFFD048` | `FFFFD848` | `FFFFE048` | Remote-frame receive pending |
| `0x050`/`0x052` | MBIMR1/MBIMR0 | `FFFFD050` | `FFFFD850` | `FFFFE050` | Mailbox interrupt mask |
| `0x058`/`0x05A` | UMSR1/UMSR0 | `FFFFD058` | `FFFFD858` | `FFFFE058` | Unread message status |
| `0x080` | TTCR0 | `FFFFD080` | `FFFFD880` | `FFFFE080` | Time-trigger control |
| `0x084` | CMAX_TEW | `FFFFD084` | `FFFFD884` | `FFFFE084` | |
| `0x086` | RFTROFF | `FFFFD086` | `FFFFD886` | `FFFFE086` | |
| `0x088`/`0x08A` | TSR / CCR | `FFFFD088`/`8A` | `FFFFD888`/`8A` | `FFFFE088`/`8A` | |
| `0x08C` | TCNTR | `FFFFD08C` | `FFFFD88C` | `FFFFE08C` | |
| `0x090` | CYCTR | `FFFFD090` | `FFFFD890` | `FFFFE090` | |
| `0x094` | RFMK | `FFFFD094` | `FFFFD894` | `FFFFE094` | |
| `0x098`/`0x09C`/`0x0A0` | TCMR0/1/2 | `FFFFD098`/`9C`/`A0` | `FFFFD898`/`9C`/`A0` | `FFFFE098`/`9C`/`A0` | |
| `0x0A4` | TTTSEL | `FFFFD0A4` | `FFFFD8A4` | `FFFFE0A4` | |
| `0x600` | MBESR | `FFFFD600` | `FFFFDE00` | `FFFFE600` | Message-buffer error status |
| `0x602` | MBECR | `FFFFD602` | `FFFFDE02` | `FFFFE602` | Message-buffer error control |

### 2.2 Mailbox layout (every mailbox `n` = 0..31, same on all channels)

Base of mailbox `n` = channel base + `0x100 + 0x20·n`.

| Field offset | Field | Present in |
|---|---|---|
| `+0x00` / `+0x02` | CONTROL0_H / CONTROL0_L (STDID, EXTID, RTR, IDE) | all |
| `+0x04` / `+0x06` | LAFM0 / LAFM1 (local acceptance filter mask) | all |
| `+0x08`, `+0x0A`, `+0x0C`, `+0x0E` | DATA_01, DATA_23, DATA_45, DATA_67 | all |
| `+0x10` | CONTROL1 (NMC bit13, ATX, DART, MBC[2:0] bits 10:8, DLC[3:0]) | all |
| `+0x12` | TIMESTAMP | MB0–15, MB30, MB31 |
| `+0x14` | TTT (trigger time) | MB24–30 |
| `+0x16` | TTCONTROL | MB24–29 |

Worked example used below: **MB20** on channel A starts at `0xFFFFD380` (`+0x380`), DATA_01 at `0xFFFFD388`;
**MB26** on channel A starts at `0xFFFFD440`, CONTROL1 at `0xFFFFD450`. MBC encoding (manual §18.3.2):
`000` TX, `001` TX/remote-RX, `010` RX data+remote, `011` RX data only, `111` inactive.

## 3. Interrupt vectors for the three channels

Manual §5 (INTC) vector numbers, six per channel: ERS, OVR, RM0, RM1, SLE, MBE. Vector numbers
**456–461 (A), 464–469 (B), 472–477 (C)**, vector-table byte offsets `0x720`/`0x740`/`0x760` + 4·k.

**Correction to `vector_table.md`:** that file says the peripheral vectors are not a second ROM table. They are.
The application switches VBR at `0x0D1C` (`ldc r2,vbr`, with `r2` = literal `0x001F0000` from `0x0DD0`; the other
branch loads VBR from ROM `0x68`, which is 0), so the **live interrupt vector table is at `0x1F0000`**
(68 of the first 512 entries differ from the `0xE8` catch-all). Entries read directly from the ROM:

| Vector | Table address | Value | Meaning |
|---|---|---|---|
| 456 ERSA | `0x1F0720` | `0x001CE544` | RCAN_A error/status stub → ISR `0x1FD3F0` |
| 457 OVRA | `0x1F0724` | `0x001CE55C` | RCAN_A overrun stub → ISR `0x1D26E0` |
| 458 RM0A | `0x1F0728` | `0x000000E8` | default (unused) |
| 459 RM1A | `0x1F072C` | `0x001CE574` | RCAN_A mailbox-receive stub → ISR `0x1FD458` |
| 460 SLEA | `0x1F0730` | `0x001CE58C` | RCAN_A sleep stub → ISR `0x1D276E` |
| 461 MBEA | `0x1F0734` | `0x000000E8` | default (unused) |
| 464–469 (RCAN_B) | `0x1F0740`–`0x1F0754` | all `0x000000E8` | **all default: no RCAN_B interrupts** |
| 472–477 (RCAN_C) | `0x1F0760`–`0x1F0774` | all `0x000000E8` | **all default: no RCAN_C interrupts** |

Each A stub (`0x1CE544`, `+0x18`, …) saves registers, calls the common entry `0x1CE7CC`, then jumps to a 6-byte
trampoline (`0x1DFED6`/`DC`/`E2`/`E8`) which `jmp`s through a literal (`0x1DFF6C`…`0x1DFF78`) to the ISR above.
The ISR addresses sit in the same functions as the traced IRR/GSR/RXPR accesses (`0x1FD3AA` ERS: IRR×8, GSR×2;
`0x1D26D8` OVR). Confidence: **High** (bytes read; chain followed to the literals), **Medium** for the ISR bodies
(not yet read line by line).

## 4. What the ROM does with channel A (hand-verified)

### 4.1 Initialisation — `FUN_00003EB8` (`0x3EB8`–`0x4000`)

Constant-propagation hits in this function were read against the disassembly, in order:

| Insn | Access | Value / meaning |
|---|---|---|
| `0x3EC4`–`0x3ED0` | `MCR` (`FFFFD000`) read-modify-write | `|= 0x8001`: **reset request (bit0) + ID-reorder (bit15)** |
| `0x3ED2`–`0x3ED6` | `GSR` (`+2`) poll | wait for **GSR bit3** (reset status) |
| `0x3EDE` | `IMR` (`+0x0A`) | `0xFFFF`: all interrupt sources masked |
| `0x3EE2` | `MBECR` (`+0x602`) | `0x0001` |
| `0x3EEE`–`0x3F02` | `TTCR0 +0x80`=0, `CMAX_TEW +0x84`=`0x0700`, `RFTROFF +0x86`=0, `CCR +0x8A`=0, `TCMR0 +0x98`=`0xFFFF`, `TCMR1 +0x9C`=`0xFFFF`, `TCMR2 +0xA0`=`0xFFFF` | time-trigger block parked |
| `0x3F0A`–`0x3F70` | loop over **32 mailboxes** at `+0x100 + 0x20·n` | zero CONTROL0/LAFM/DATA; **CONTROL1 = `0x0700` (MBC = 111, inactive)**; `+0x14` zeroed for MB24–30; `+0x16` zeroed for MB24–29 |
| `0x3F76` | `IRR` (`+8`) | `0xFDF9` (clear all clearable flags) |
| `0x3F7C`–`0x3FB0` | `TXACK1`=`FFFF`, `TXACK0`=`FFFE`, `ABACK1`=`FFFF`, `ABACK0`=`FFFE`, `RXPR1/0`=`FFFF`, `RFPR1/0`=`FFFF`, `MBIMR1/0`=`FFFF`, `UMSR1/0`=`FFFF` | clear pending/ack flags (write-1), mask all mailbox interrupts. MB0 excluded from the TX-side clears (it is RX-only) |
| `0x3FB6` | `MBESR` (`+0x600`) | `0x0001` |
| `0x3FBA` | `bsr 0x3CD0` | **mailbox configuration** (§4.2) |
| `0x3FCC`–`0x3FD0` | `MCR` | `bclr #0`: **release reset** |
| `0x3FD8`–`0x3FE2` | `GSR` poll, ≤ 18 iterations | wait for reset status to drop |
| `0x3FEE`–`0x3FF8` | `IMR` | on success `&= 0xFF9D`: **unmask IRR1 (data-frame RX), IRR5 (error-passive), IRR6 (bus-off)**; sets a RAM status bit (`0x4050` → `0xFFF9BF9C` bit7), failure clears it |

The trailing time-trigger sizes (`+0x14` for MB24–30, `+0x16` for MB24–29) match the manual's per-mailbox field
table exactly, which independently confirms both the decode and the manual transcription. Confidence: **High**.

### 4.2 Mailbox configuration — `FUN_00003CD0`

Loops mailbox 0..31, reading an **8-byte-per-mailbox config table**, then writes CONTROL0 (`+0`), clears LAFM, and
writes CONTROL1. Table entry: bytes 0–3 = CAN ID, byte 4 = ID-extension selector (`0` = standard), byte 5 = type,
byte 6 low nibble = DLC. Type → CONTROL1 MBC: **1, 2 → MBC 3 (RX data frame)**, **3, 4 → MBC 0 (TX)**, other (5) →
**MBC 7 (inactive)**. Types 2 and 4 additionally set a bit in a running enable mask. Table selection:
if byte `0xFFF82009` ≠ 0 the **ROM table at `0x426C`** is used, otherwise the table whose pointer is stored in RAM at
`0xFFF9BFD4`. The meaning of `0xFFF82009` is **not established** (Low).

**ROM default table (`0x426C`, 32 entries × 8 bytes): only three mailboxes are active.**

| Mailbox | ROM entry | CAN ID | Type | DLC | Reading |
|---|---|---|---|---|---|
| **MB20** | `0x430C` | `0x7E0` | 2 (RX) | 8 | OBD-II / ISO 15765-4 **physical request to the ECM** |
| **MB21** | `0x4314` | `0x7DF` | 2 (RX) | 8 | OBD-II **functional (broadcast) request** |
| **MB26** | `0x433C` | `0x7E8` | 4 (TX) | 8 | OBD-II **ECM response** |
| all other 29 | | `0x0` | 5 | 0 | inactive |

The IDs `0x7E0`/`0x7DF`/`0x7E8` are standard ISO 15765-4 identifiers; that the ROM's own table pairs them with
RX/RX/TX mailboxes is **High** confidence. Whether the **normal vehicle-network traffic** (VDC wheel speeds `0x0D0/
0x0D2/0x0D4`, `0x370`, `0x280`, … referenced by the plan's `VDC`/`CAN370`/`CAN280` clusters) uses the RAM-pointer
table instead is **Unknown** (Medium-Low), and is the highest-value next step (§6).

### 4.2.1 ROM profiles behind the RAM pointer - two-tool and pure-selector proof

`FUN_001D27A4` writes `FFF9BFD4` through the transparent thunk `001D2454`.
Its byte input selects the following stock ROM tables. Other byte values
leave the pointer unchanged; the return value echoes the byte. This is a
proven writer, not an exhaustive writer inventory or a live profile reading.

| Selector | ROM base | Active entries | D0 / D2 / D4 / 370 / 280 configuration |
|---|---|---|---|
| 0 | `1F7318` | 29 | Those IDs absent |
| 1 | `1F7818` | 32 | MB17 / MB6 / MB8 / MB12 / MB4 |
| 2 | `1F7518` | 22 | Those IDs absent |
| 3 | `1F7618` | 31 | MB17 / MB6 / MB8 / MB12 / MB4 |

All four use 32 entries of eight bytes as decoded in §4.2. For the five
listed entries in profiles1/3, byte4 is 0, byte5 is 1 and byte6 is 8,
corresponding to standard-ID / RX-data / DLC8 under that native reader.
These are configured ID integers, not evidence of observed bus traffic.
`data/rcan_mailbox_profiles.csv` records every byte field of the 128 entries.

`rcan_mailbox_profiles.spec` proves all 256 byte inputs, six thunk controls
and eight invalid-input/prior-pointer controls, 270 cases / 810 assertions. Only pure code and a typed pointer
output are exercised. Two independent recursive graphs (`1D27A4`, `3CD0`)
agree on 283 instructions; including the three-instruction thunk gives
286 full-instruction comparisons, zero mismatches / KNOWN-SZ exceptions.
Three catalog and three exact-fragment screens pass. Native configuration
code `3CD0` was **not** run, no CAN/MMIO initialization or traffic occurred,
and `FFF82009`, key/auth globals, ROM edits and call stubs were not supplied.
See `CAMPAIGN.md` §4.1 RCAN mailbox-pointer profiles and the permanent
`data/rcan_mailbox_profiles_*` comparisons for the bounded proof.

The initial pure-selector pass did not establish the caller argument;
§4.2.2 now derives its factory ROM choice. Actual `FFF82009` and the active
pointer remain unproven. Nor does table membership assign `FFF8917D` or
`FFF89186` to a frame, identify physical bus wiring, decode VDC/electrical
load/fan payload semantics, or authorize register reads. Those boundaries
remain open; stock tables and question statuses are unchanged.

### 4.2.2 Caller provenance and factory predicate

`FUN_001D2F8C` reads ROM byte `3EFAB` through literal `1D3004`. In priority
order, bit3 selects argument0; otherwise bit4 selects1; otherwise bit2
selects2; otherwise argument3 is passed. The fallback reads bit7 but does
not branch on it. Stock `53` hex therefore selects profile1 **if this
entry runs**. This is not a guessed vehicle-mode name or a live key state.
The unmapped byte is now keep-stock in `data/undocumented_calibration.csv`.

The target at literal `1D300C` is `1D328C`. That routine installs byte0
and longword4 of 32 eight-byte records from the selected ROM source into
`FFF9BFE8`, calls `1EDE2C`, then reaches `1D2454` / `1D27A4`. The four
record sources are `1F7A18/1F7F18/1F7C18/1F7D18` for arguments0/1/2/3.
The helper has a guarded CAN-MMIO pattern-test path, not a harmless barrier.
No initializer, table copier or CAN self-test body was executed.

The added emulator snapshot executes only five read-only predicate
instructions and stops at `1D2F9A`, before the first initialization
instruction; all branch-block entry points are stop guards. It records
zero writes, RAM inputs, I/O reads and stubs. Other ROM patterns are
STATIC ONLY; no ROM patch or `FFF82009` / key/auth forcing was used.
The combined spec now has 271 cases / 813 assertions, and five graphs
plus the thunk give 600 full-instruction comparisons with zero mismatch.
The initial §4.2.1 counts describe the earlier pure-selector packet; its
artifacts are now expanded with this caller evidence.

Actual entry/task execution, `FFF82009` and the installed pointer/mailbox
state still need independently authorized runtime evidence. Factory ROM
selection does not prove the car currently uses that branch or identify
VDC buffer/frame associations. `CAMPAIGN.md` §7.3 records the remaining
observation requirements without authorizing their collection.

### 4.3 Mailbox use in application code

| Function | Mailbox / registers | What it does | Confidence |
|---|---|---|---|
| `0x0614` (called from `0x5F6`) | `IRR +8` bit1 poll → `RXPR1 +0x40` bit4 (**MB20**) → write `0x0010` to RXPR1 to clear → copy MB20 data at `0xFFFFD388` | polled receive of the `0x7E0` request | High |
| `0x06B6` (`0x1BBE` near-copy) | `MB20.CONTROL0_H` (`0xFFFFD380`) → `(x >> 2) & 0x7FF` | extract **11-bit standard ID**; DLC = CONTROL1 low byte (`0xFFFFD391`) `& 0xF`; copy ≤ 8 data bytes from `0xFFFFD388` | High |
| `0x07C6` (`0x261E` near-copy, `0x1CF7DA`, `0x1FCFF4` copies) | `MB26.CONTROL0` (`+0x440`) ID := `0x7E8`; `CONTROL1` byte `+0x451` DLC := 8; data → `+0x448`; **`TXPR1 (+0x20) = 0x04000000` = bit 26 = MB26** | queue one 8-byte **response frame** | High |
| `0x29DA`, `0x2AFE` (+ band-B copies `0x1CFB2C`, `0x1CFC38`) | `MB20.LAFM0` (`+0x384`) := `0x0007` or `0x0002` (chosen by a RAM flag), then RXPR1 bit4 clear | adjust acceptance filter of the request mailbox (exact mask semantics under ID-reorder not decoded) | Medium |
| `0x22AE`, `0x26D8`, `0x1CF47C`, `0x1CF894`, `0x1FD0B0`… | `TXPR1`, `TXCR1 (+0x28)`, `TXACK1 (+0x30)`, `ABACK1 (+0x38)`, `IRR` | transmit queue / cancel / acknowledge handling | Medium |
| `0x1FD19C`, `0x1FCF34` | `RXPR1`, `UMSR1 (+0x58)`, `TXACK1`, `ABACK1`; `0x1FCE8C` `MBIMR1 (+0x50)` | RX bookkeeping and mailbox interrupt masks | Medium |

### 4.4 OS-library helpers (band B, `0x1D26xx`)

| Address | Register access | Meaning |
|---|---|---|
| `0x1D2620`, `0x1D2644` | `TXPR1/0` longword write `@(32,0xFFFFD000)` | OS TX-pending set / helper pair |
| `0x1D2672` | `MCR |= 0x8001`, poll `GSR` bit3 | **`CAN_A` reset-request helper** (same sequence as the init) |
| `0x1D2692` | `(MCR-block +0x0C word) >> 8` (`shad -8`) | **TEC of channel A** |
| `0x1D26A0` | `0xFFFFD800` `+0x0C` `>> 8` | **TEC of channel B** |
| `0x1D26AE` / `0x1D26B6` | `+0x0C` raw word, A / B | **TEC/REC of channel A / B** |

All high-confidence (function bodies read). These are the **only** accesses to **channel B** found anywhere in the
ROM, and **none** to channel C.

## 5. Summary table — transcribed offsets with ROM evidence (channel A)

Counts are rows in `data/rcan_accesses.csv` (trace candidates; R/W/bit-op). `Verified` = hand-read in §4.

| Register | Offset | R | W | Verified | Evidence sites (first few) |
|---|---|---|---|---|---|
| MCR | `0x000` | 3 | 3 | **yes** | `0x3EC8`, `0x3ED0`, `0x3FCC`, `0x1D267C` |
| GSR | `0x002` | 8 | 0 | **yes** | `0x3ED2`, `0x3FD8`, `0x7691E`, `0x85ADC` |
| BCR1 / BCR0 | `0x004` / `0x006` | 0 | 0 | — | **no access found** (§6) |
| IRR | `0x008` | 17 | 5 | **yes** | `0x626`, `0x678`, `0x1AE6`, `0x3F76` |
| IMR | `0x00A` | 1 | 2 | **yes** | `0x3EDE`, `0x3FEE`, `0x3FF8` |
| TEC/REC | `0x00C` | 1 (A) + 1 (B) | 0 | **yes** | `0x1D26B4`, `0x1D26BC` |
| TXPR1/0 | `0x020` | 10 | 7 | **yes** | `0x81A`, `0x22B6`, `0x22DE`, `0x2668` |
| TXCR1 | `0x028` | 2 | 4 | partly | `0x2718`, `0x271E`, `0x1CF8D4` |
| TXACK1 / TXACK0 | `0x030` / `0x032` | 7 / 0 | 8 / 1 | partly | `0x686`, `0x694`, `0x3F7C`, `0x3F82` |
| ABACK1 / ABACK0 | `0x038` / `0x03A` | 1 / 0 | 9 / 1 | partly | `0x696`, `0x3F88`, `0x3F8E` |
| RXPR1 / RXPR0 | `0x040` / `0x042` | 6 / 0 | 7 / 1 | **yes** | `0x62E`, `0x634`, `0x1AF0`, `0x3F94` |
| RFPR1/0 | `0x048` / `0x04A` | 0 | 1 / 1 | init only | `0x3F9C`, `0x3FA0` |
| MBIMR1 / MBIMR0 | `0x050` / `0x052` | 3 / 0 | 4 / 1 | **yes** | `0x3FA4`, `0x1FCE94` |
| UMSR1 / UMSR0 | `0x058` / `0x05A` | 2 / 0 | 5 / 1 | partly | `0x3FAC`, `0x1FCF48` |
| TTCR0, CMAX_TEW, RFTROFF, CCR, TCMR0/1/2 | `0x080`…`0x0A0` | 0 | 1 each | init only | `0x3EEE`…`0x3F02` |
| MB20 CONTROL0_H / LAFM0 | `0x380` / `0x384` | 3 / 0 | 0 / 7 | **yes** | `0x6BC`, `0x1BC4`; `0x29FE`, `0x2B14`, `0x2B20` |
| MB26 CONTROL0_H / CONTROL1 byte | `0x440` / `0x451` | 4 / 4 | 4 / 4 | **yes** | `0x7E0`, `0x7F2`, `0x7F6`, `0x804` |
| MBESR / MBECR | `0x600` / `0x602` | 0 | 1 / 1 | **yes** | `0x3FB6`, `0x3EE2` |
| MB2 CONTROL0_H (single hit) | `0x140` | 1 | 0 | no | `0x1D75D0` — may be a false positive |

Roughly half (84 of 159) of the candidate accesses are in the Hitachi OS-library band `0x1C0000`+; band B contains
**near-duplicate copies** of low-address CAN routines (sample comparisons: `0x1AC6`↔`0x1CEC7C` 53/64 halfwords
identical, `0x261E`↔`0x1CF7DA` 60/64, `0x26D8`↔`0x1CF894` 51/64, `0x1C02`↔`0x1CEDAC` 45/64). Observation only; the
reason for the duplication (OS/library build, bootloader copy, or later-build revision) is not established.

## 6. Not done / still open (this is a start, not a finish)

1. **BCR1/BCR0 (bit rate) never found.** No store to `+0x004`/`+0x006` of any channel was found by the trace,
   including inside the init (`0x3EB8`–`0x4000`) and mailbox config (`0x3CD0`). The bit rate is therefore **unknown**
   (500 kbit/s is only the usual powertrain value; not proven here). May be set through a pointer/struct write the
   linear sweep cannot resolve.
2. **Which channel is on which bus.** Application traffic found is channel **A** only (OBD-II IDs `0x7E0`/`0x7DF`/`0x7E8`
   in MB20/21/26). Channels **B** and **C** have default interrupt vectors and only B's TEC/REC is ever read;
   whether B/C are initialised by code reached through pointers, or unused on this part, is **open**.
3. **Runtime mailbox-profile and buffer association remain open.** A writer and four stock ROM tables behind
   `FFF9BFD4` are now proven (§4.2.1). Profiles1/3 contain the five candidate vehicle-network IDs at known
   mailboxes. The factory caller choice is derived in §4.2.2; actual entry/selector/pointer state on the car and receive-buffer association remain unproven.
4. **Meaning of `0xFFF82009`** (selects ROM vs RAM mailbox table) and of the RAM status bit `0xFFF9BF9C` bit7.
5. **LAFM0 values `0x0007`/`0x0002`** — mask semantics with MCR15 = 1 (ID reorder) not decoded.
6. **ISR bodies** `0x1FD3F0`, `0x1D26E0`, `0x1FD458`, `0x1D276E` and the RM0/MBE defaults.
7. **A-DMAC channel assignment** to the RCAN mailboxes (`ADMARVPR`/`ADMATVPR`, alias region `0xFFF88000`);
   the alias region itself was already identified in `can_diag.md`.
8. **35 `movi20 #0xFFFFD8F0` immediates** in `0x11E9B6`–`0x1AEEC4` (mixed code/data region): offset `0x0F0` of
   channel B is a reserved hole, so these are most likely not CAN accesses; unexplained.
9. Bit-field names beyond the ones checked against the manual (MCR 0/1/2/14/15, GSR3, IRR0–15, MBC) were not
   individually transcribed.

## 7. Reproduce

```
cd <repo root>              # where the stock .bin lives; never modify it
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/rcan_scan.py --csv Findings/LF79103P/data/rcan_literal_refs.csv
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/rcan_trace.py --csv Findings/LF79103P/data/rcan_accesses.csv
python3 Findings/LF79103P/tools/rcan_scan.py --map Findings/LF79103P/data/rcan_register_map.csv   # no ROM needed
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x3eb8 0x4000   # init
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x3cd0 0x3e50   # mailbox config
ROM=2017_WRX_FA20DIT_6MTread_image.bin python3 Findings/LF79103P/tools/shdis.py 0x7c6  0x830   # MB26 TX of 0x7E8
```
(The ROM mailbox table is read directly: bytes `0x426C`–`0x436B`, 8 bytes per mailbox.)
