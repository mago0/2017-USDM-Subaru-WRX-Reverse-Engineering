# LF79103P (2017 USDM WRX 6MT): verified ECU findings

This covers the stock 2 MiB read in this repo, `2017_WRX_FA20DIT_6MTread_image.bin`.
`/workspace` copies were byte-for-byte identical, SHA-256
`815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`. The original image was never modified.

Everything below comes from the raw image. We read bytes and followed pointers by hand, and disassembled
SuperH SH-2A code (big-endian, load base 0) with the free [Capstone 6](https://www.capstone-engine.org/) engine.
No commercial disassembler was used. You can re-run every address claim with:

```
python3 Findings/LF79103P/tools/verify_findings.py 2017_WRX_FA20DIT_6MTread_image.bin   # expects "0 failure(s)"
```

Contents:
1. [Identity](#1-identity)
2. [EGR DTCs and the EGR master switch](#2-egr-dtcs-and-the-egr-master-switch)
3. [The 21 FA20DIT_BASE-inherited tables](#3-the-21-fa20dit_base-inherited-tables)
4. [How base timing is chosen (EGR, TGV, pedal-released)](#4-how-base-timing-is-chosen)
5. [What the EGR Enable switch actually gates](#5-what-the-egr-enable-switch-actually-gates)
6. [What the DTC "Fail-Safe" bit does](#6-what-the-dtc-fail-safe-bit-does)
7. [Still unknown](#7-still-unknown)
8. [Files and tools](#8-files-and-tools)

Confidence labels: **Confirmed** means direct binary evidence (bytes, plus a code reference where one is given).
**High** means code was traced end to end but a name or meaning comes from the defs. **Medium** means an
inference. **Unknown** means not established.

---

## 1. Identity

| Claim | Evidence | Confidence |
|---|---|---|
| CAL ID `LF79103P` at `0x037C51` | ASCII `LF79103P`, then `80 00 00 00`, then `2.0 TURBO` at `0x037C5D`; the string occurs only once in the image | Confirmed |
| Hitachi ECU, not Denso | `Copyright 1999 Hitachi,Ltd.Ho7058 Operating System` banner at `0x1CE98C` | Confirmed |
| SH-2A code, big-endian, load base 0 | Code uses SH-2A-only `MOVI20`, `MOVI20S`, `MOVMU.L`, `BLD.B`, `BST.B`, `JSR/N` and decodes cleanly with absolute ROM addresses (e.g. `MOVI20 #0x65BA0,r4` is the Base Timing descriptor in section 3). The MCU part (SH72543R) comes from public sources and was not re-derived here | Confirmed (ISA, endianness, base); part number from outside sources |
| Pointers are 32-bit big-endian absolute | 33 aligned literals `00 04 CA 70` point at the DTC-enable block | Confirmed |

## 2. EGR DTCs and the EGR master switch

The DTC enable bitmap starts at **`0x4CA70`** and is 103 bytes (`0x4CA70`–`0x4CAD6`). It is a real table base
in code: **33** aligned big-endian pointer literals reference it. The matching **Fail-Safe** bitmap is at
`Enabled + 0x16880` = **`0x632F0`** (section 6).

| Item | Address / bit | Stock value | Meaning | Confidence |
|---|---|---|---|---|
| P0400 EGR Flow, Enabled | `0x4CA82` mask `0x10` (block `+0x12`) | byte `0xD9`, **bit set** | P0400 monitor armed | Confirmed |
| P0400 EGR Flow, Fail-Safe | `0x632F2` mask `0x10` | byte `0xD0`, **bit set** | — | Confirmed |
| P0403 EGR Control Circuit, Enabled | `0x4CAC8` mask `0x04` (block `+0x58`) | byte `0xF8`, **bit clear** | P0403 already disabled in stock | Confirmed |
| P0403 EGR Control Circuit, Fail-Safe | `0x63338` mask `0x04` | byte `0x84`, **bit set** | — | Confirmed |
| EGR Enable (calibration switch) | `0x037C0A` bit 5 | byte `0x20`, **set** | see section 5 | Confirmed (value); meaning section 5 |

The DTC names come from the RomRaider defs. The byte positions, masks and the 0x16880 stride were checked directly.
P0401 and P0402 do not exist in this 2 MiB calibration. They only appear on the 2019+ 2.5 MiB images.

## 3. The 21 FA20DIT_BASE-inherited tables

In the defs, 21 LF79103P tables get their address from `FA20DIT_BASE` because `LF79100P` never overrides it.
That made those addresses suspect for this bin. **Result: all 21 addresses are correct for LF79103P. Nothing
needed correcting.**

### How it was verified

This ROM reaches each map through a **table descriptor** in ROM. The descriptor is loaded into `r4` with an
SH-2A `MOVI20 #imm20,r4` and passed to a lookup routine. The layout, inferred from many descriptors and
checked against all of the ones below, is big-endian:

```
3D: [ny:u8 00 00 00][Y-axis ptr:u32][nx:u8 00 00 00][X-axis ptr:u32][data ptr:u32]   (0x14 bytes)
2D: [n:u8  00 00 00][axis ptr:u32][data ptr:u32]
```

Because code uses `MOVI20` (a 20-bit immediate), a plain 32-bit literal search does **not** find these
references. That is probably why they looked "unreferenced" before.

### 3D tables

| Table (def name) | Data addr | Descriptor | Dims (from descriptor) | X / Y axis | Code ref (`MOVI20 …,r4`) | Status |
|---|---|---|---|---|---|---|
| Base Timing (EGR Active, TGV Open) | `0x102CC` | `0x65B78` | 16 × 22 | `0x105BE` / `0x10592` | `0xD19BA` | **Confirmed** |
| Base Timing (EGR Active, TGV Closed) | `0x1042C` | `0x65B8C` | 16 × 22 | `0x105BE` / `0x10592` | `0xD19AE` | **Confirmed** |
| Base Timing (EGR Off, TGV Open) | `0x1000C` | `0x65BA0` | 16 × 22 | `0x105BE` / `0x10592` | `0xD19D6` | **Confirmed** |
| Base Timing (EGR Off, TGV Closed) | `0x1016C` | `0x65BB4` | 16 × 22 | `0x105BE` / `0x10592` | `0xD19CA` | **Confirmed** |
| Spark Compensation Event Start Value (Alt) | `0x10EA6` | `0x65A9C` | 16 × 16 | `0x10DD2` / `0x10DB2` | `0xD16A6` | Confirmed |
| Spark Compensation Event Start Value | `0x110A6` | `0x65AB0` | 16 × 16 | `0x10DD2` / `0x10DB2` | `0xD16B2` | Confirmed |
| Spark Compensation Event Initial Hold (Alt) | `0x112A6` | `0x65AC4` | 16 × 16 | `0x10DD2` / `0x10DB2` | `0xD16D8` | Confirmed |
| Spark Compensation Event Initial Hold | `0x114A6` | `0x65AD8` | 16 × 16 | `0x10DD2` / `0x10DB2` | `0xD16E4` | Confirmed |
| Spark Compensation Event Decay Step (Alt) | `0x116A6` | `0x65AEC` | 16 × 16 | `0x10DD2` / `0x10DB2` | `0xD1644` | Confirmed |
| Spark Compensation Event Decay Step | `0x118A6` | `0x65B00` | 16 × 16 | `0x10DD2` / `0x10DB2` | `0xD1652` | Confirmed |

The dimensions, both axis pointers and the data pointer in each descriptor match the def exactly.
The four Base Timing maps sit back to back at a `0x160` (= 16 × 22) stride.
Their shared axes read as expected:
- RPM axis `0x10592` (uint16 × 0.1953125): `400, 800, …, 8800` in exact 400 rpm steps (22 points).
- Load axis `0x105BE` (uint16 / 256 × 0.012929 g/rev): `0.13 … 3.10`, strictly increasing (16 points).
- Cell values (int8 / 2) range from 7° to 48° BTDC. The low-rpm, high-load corner is lowest, and the EGR-Active maps
  run more advance at light load. That is physically sensible for these maps.

### 2D tables

| Table | Data addr | Descriptor(s) | n | Axis | Code ref(s) | Status |
|---|---|---|---|---|---|---|
| Full-Load Reference Torque IAT Factor | `0x10732` | `0x65A6C` | 16 | `0x10722` | `0xD1272` | Confirmed |
| Spark Compensation Event Hold Time | `0x10E86` | `0x65A90` | 16 | `0x10E66` | `0xD1574` | Confirmed |
| Torque Delay | `0x10E46` | `0x65C70` | 16 | `0x10E26` | `0xD20D8` | Confirmed |
| Throttle Air Spark Compensation Limit | `0x107E8` | `0x65CC0`, `0x65CCC`, `0x6BA50` | 16 | `0x107D8` | `0xD2440`, `0xD24E0`, `0x18B984` | Confirmed (used by 3 call sites) |

### 1D constants and the switch

Each one is loaded by absolute address with `MOVI20`:

| Table | Addr | Stock raw | Code ref(s) | Status |
|---|---|---|---|---|
| Throttle Torque Request Cap | `0x1076A` | 56000 | `0xD039E`, `0xD03E0`, `0x18ADC8` | Confirmed address |
| Fail-Safe Rev Limit Hysteresis | `0x107CC` | 512 (100 rpm) | `0xD0B7C` | Confirmed address |
| Fail-Safe Rev Limit Minimum Above Idle Target | `0x107CE` | 1024 (200 rpm) | `0xD0AFA` | Confirmed address |
| Fail-Safe Rev Limit (Rail Pressure Fault) | `0x107D0` | 31232 (6100 rpm) | `0xD0B40` | Confirmed address |
| Fail-Safe Rev Limit (Injector Driver Fault) | `0x107D2` | 31232 (6100 rpm) | `0xD0B26` | Confirmed address |
| Fail-Safe Rev Limit (Unused Fault Flag) | `0x107D4` | 31232 (6100 rpm) | `0xD0B18` | Confirmed address |
| Base Timing: Pedal-Released Tables Enable | `0x1071E` bit 0 | `0x01` (set) | `0xD2A4A` (`tst #1`) | Confirmed address and bit |

The code around `0xD0AFA`–`0xD0B8E` is a fault rev-limit selector, and it confirms the five rev-limit constants:
- Each of `0x107D4`, `0x107D2` and `0x107D0` is used only when its own fault flag is set, and is `0xFFFF` otherwise.
- The limit is the minimum of the three.
- `0x107CE` is added to the idle target as a floor, and `0x107CC` is subtracted as hysteresis.

The code does not confirm *which* fault drives each limit (rail pressure, injector driver, unused). Those names
come from the defs.

## 4. How base timing is chosen

Base-timing selector: function **`0xD1924`**. It is called from `0xD2A94`, in the routine at `0xD29F0`. That routine's address is stored
as a pointer at `0x8A0EC`, probably a task table. Its inputs are set up at `0xD2A36`–`0xD2A82`:

| Input | Source | Read at |
|---|---|---|
| EGR-active flag | RAM `0xFFF8ADD1` bit 7 | `0xD2A36` |
| TGV-closed flag | RAM `0xFFF8AE44` bit 4 | `0xD2A40` |
| Pedal-Released Tables Enable | ROM `0x1071E` bit 0 | `0xD2A4A` |
| Pedal-released state (name inferred) | RAM `0xFFF8AD2D` bit 0 | `0xD2A54` |

Decision tree, disassembled at `0xD198C`–`0xD19FC`:

```
if (PedalReleasedEnable && PedalReleasedState):
    TGV closed ? desc 0x65BDC (data 0x11C98, "Pedal Released, TGV Closed")
               : desc 0x65BC8 (data 0x1061E, "Pedal Released, TGV Open")      16x16
elif EGR-active:
    TGV closed ? desc 0x65B8C (0x1042C, EGR Active/TGV Closed)
               : desc 0x65B78 (0x102CC, EGR Active/TGV Open)                 16x22
else:
    TGV closed ? desc 0x65BB4 (0x1016C, EGR Off/TGV Closed)
               : desc 0x65BA0 (0x1000C, EGR Off/TGV Open)                    16x22
```

All six are looked up through the same routine, `0x1B4088`. Confidence: **High**. The control flow is
traced; the "EGR" and "TGV" labels come from the defs, and the code is consistent with them.

**Where the EGR-active flag comes from.** RAM `0xFFF8ADD1` bit 7 is written at **`0x109150`**
(`bst.b #7` through a pointer the same function sets to `GBR + 163`, with GBR `0xFFF8AD2E`). The value comes from
function **`0x10A4D4`**:

```
active = gate(RAM 0xFFF8ADCF bit 0)  AND  target_EGR(RAM byte 0xFFF8ADD9) >= threshold
threshold = ROM[0x350C1] >> 1                         when previously inactive
          = (ROM[0x350C1] - ROM[0x350C0]) >> 1        when previously active (hysteresis)
state kept in RAM 0xFFF85230
```

In stock, `0x350C1` = `0x26` and `0x350C0` = `0x06`. That agrees with the def entries "EGR Active Threshold" (`0x350C1`) and
"EGR Active Threshold Hysteresis" (`0x350C0`). **Note:** the code halves both before comparing (`shar`).
Whether the def's scaling already accounts for that was not checked. Confidence: **High**.

## 5. What the EGR Enable switch actually gates

The defs say that clearing EGR Enable (`0x037C0A` bit 5) is expected to make "the EGR-off variants of base
timing, closed loop target and throttle tables become the live ones (likely)". Here is what the code shows:

- The switch is read at **`0x109244`** (`bld.b #5,@(0,r6)` with `r6 = 0x37C0A`). It is passed as an argument to
  function **`0x10A52C`**, which returns 1 only if all of these hold:
  - RAM `0xFFF8A830` bit 1 is set;
  - RAM byte `0xFFF8ADCD` ≥ ROM `0x350BF` (stock `0x14`);
  - RAM byte `0xFFF9DD61` ≥ ROM `0x350BE` (stock `0x4D`);
  - RAM `0xFFF88E6A` bit 3 is set;
  - **EGR Enable** is set;
  - RAM `0xFFF892DB` bit 7 is clear.

  The result is stored to RAM **`0xFFF8ADD2` bit 6** (`0x109282`).
- `0xFFF8ADD2` bit 6 is read at `0x1E5840` and forwarded through a thunk (`0x1DD284` → `0x1DD526`) into bit 5 of
  RAM `0xFFF8D208`. That is a flag byte in a separate actuator-driver module (`0x1DD4xx`), where it gates a
  state-machine step (`0x1DD480`–`0x1DD4A0`). We believe this is the EGR valve driver: **Medium** confidence.
- The base-timing selector's EGR-active flag (`0xFFF8ADD1` bit 7, section 4) is computed from the target EGR rate
  and a separate gate, `0xFFF8ADCF` bit 0. That gate is written at `0x108F10` from a large function (`0x10A02C`,
  about 20 arguments) that was **not** decoded. In the paths traced, **EGR Enable does not feed `0xFFF8ADD1`
  directly**.

**Bottom line:** EGR Enable is confirmed to gate an "EGR permitted" flag that goes to an actuator driver. It is
**not shown** to switch base timing, closed-loop target or throttle tables to their EGR-off variants. That
could still happen indirectly, if the target EGR rate or the `0xFFF8ADCF` gate depends on it, but that was not
established. **Treat the def's "(likely)" as unproven.** If you clear this switch, datalog (or trace
`0x10A02C` and the writer of RAM `0xFFF8ADD9`) before you rely on EGR-off timing being selected.

## 6. What the DTC "Fail-Safe" bit does

- The Fail-Safe bitmap at `0x632F0` (103 bytes, `= 0x4CA70 + 0x16880`) is referenced **once**, by the literal at `0x8F434`.
- The code at `0x8F0C8`–`0x8F618` ANDs it byte by byte (offsets 0..102) with a RAM DTC-status array at
  `0xFFF81360`. If any byte overlaps, it sets **RAM `0xFFF893A0` bit 0** (`bset` at `0x8F626`); otherwise it
  clears that bit (`0x8F61C`).
- So a set Fail-Safe bit (like P0400's) does **not** trigger any EGR-specific action by itself. It adds that DTC to
  a single shared "a fail-safe DTC is active" flag. **Confidence: High.**
- The only reader of that flag found is at **`0x121304`** (`tst #1` on `0xFFF893A0`). What that function limits
  (timing, boost, throttle, …) is **not yet decoded**.

## 7. Still unknown

- What the global fail-safe flag (`0xFFF893A0` bit 0) actually limits. Next step: decode the function around `0x121304`.
- The `0x10A02C` function that makes the EGR gate (`0xFFF8ADCF` bit 0), and the writer of the target EGR rate
  (RAM `0xFFF8ADD9`). Together they decide whether EGR Enable indirectly forces the EGR-off timing maps.
- The meanings of RAM `0xFFF8AD2D` bit 0 (assumed "pedal released") and `0xFFF8AE44` bit 4 (assumed "TGV closed").
  Both names come from the defs and fit the code, but the sensors behind them were not traced.
- The fault-flag sources for the three fail-safe rev limits.
- The "closed loop target" and "throttle" EGR-off table claims in the defs were not examined.
- REA (`rea-agents` 7.0.0) could not load this image. Its raw-binary mode does not accept SuperH, so all of this
  was done with Capstone 6 plus the small scripts in `tools/`.

## 8. Files and tools

- `LF79103P_table_map.md` / `.csv`: the full merged map of 1,539 tables (743 3D, 588 2D, 190 1D, 18 BitwiseSwitch),
  built from the RomRaider inheritance chain `LF79103P → LF79100P → FA20DIT_BASE` from
  [Jengacat/subaru-dit-defs](https://github.com/Jengacat/subaru-dit-defs). The CSV column `address_from` shows which
  `<rom>` block supplied each address. The 21 rows with `FA20DIT_BASE` are the ones verified in section 3.
- `tools/verify_findings.py`: re-checks every address claim here (read-only).
- `tools/shdis.py <start> <end>`: SH-2A big-endian disassembly of a range (Capstone ≥ 6).
- `tools/xref.py <addr>…`: finds 32-bit literals, `MOVI20`, `MOVI20S`+`ADD` and `BSR` references to an address.
- `tools/near.py <addr> [window]`: finds `MOVI20` and literal bases that land within `window` bytes below an address.
- `tools/track.py <addr>…`: a rough linear constant-propagation pass that finds loads and stores to RAM addresses.
  It is heuristic and can miss pointer-passed accesses.

The tools read the image path from `$ROM`. It defaults to `2017_WRX_FA20DIT_6MTread_image.bin` in the
current directory. Install with `pip install "capstone>=6"`.
