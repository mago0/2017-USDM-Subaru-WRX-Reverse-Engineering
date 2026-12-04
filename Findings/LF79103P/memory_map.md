# LF79103P — Memory map

Derived empirically: every 4-byte aligned word in the image was classified by the address range it
points into, and the counts below are how many literals in the firmware reference each region. This
shows what the code actually treats as code, constants, RAM and peripherals. Regenerate with
`tools/memmap.py`.

MCU = SH72543R (SH7254R group): 2 MiB flash at base 0, 128 KiB on-chip RAM, peripherals in
`0xFFFE0000`–`0xFFFFFFFF`. Big-endian, 32-bit flat.

## Top-level map

| Region | Range | Contents | Confidence |
|---|---|---|---|
| Vector table (power-on) | `0x000000`–`0x000073` | Reset/exception vectors (see `vector_table.md`) | Confirmed |
| **Live interrupt vector table** | `0x1F0000`– (first 512 entries read; RCAN_A entries at `0x1F0720`–`0x1F0734`) | VBR is switched from 0 to `0x001F0000` by the routine at `0xD0C` (`ldc r2,vbr` at `0xD1C`; the other branch loads VBR from ROM `0x68` = 0). Same reset/SP header as the power-on table, `0xE8` catch-all in unused slots. See `vector_table.md` addendum and `rcan_registers.md` §3 | High (bytes read); which runtime mode uses VBR = 0 vs `0x1F0000` not established |
| Boot / C runtime startup | `0x000074`–`0x000C9F` | Reset entry `0xE8`, init routines `0x290/0x3DC/0x464/0x4A4/0x4C0`, jump to `main` at `0xCA0` | Confirmed |
| **Application code (band A)** | `~0x000CA0`–`~0x02FFFF` (see note below) and `~0x067000`–`~0x0BFFFF` | Engine-management code: main loop, sensor/actuator, fuel/ign/boost, DTC logic. Densest `0x70000`–`0xBFFFF` | Confirmed (code), High (purpose) |
| **Calibration block** | `~0x010000`–`~0x066000` (S1 scope, widened from `0x30000` on 2026-12-01; see note below) | The tuning maps. CAL ID `LF79103P` at `0x037C51`; calibration switches near `0x034900`; DTC-enable bitmap `0x4CA70`; DTC fail-safe bitmap `0x632F0`; MOVI20 descriptor/pointer tables `~0x65Bxx`. 1,539 tables mapped in `LF79103P_table_map.csv` | Confirmed |
| Mixed code + constant pools | `~0x0C0000`–`~0x1BFFFF` | Sparser application code (EGR gate `0x10A02C`, base-timing selector `0xD1924`, fail-safe reader `0x121304`) interleaved with large constant/axis-data regions | Confirmed (code sites), Medium (region split) |
| **Hitachi runtime / OS library (band B)** | `~0x1C0000`–`0x1FFFFF` | Dense library code. `Copyright 1999 Hitachi,Ltd.Ho7058 Operating System, Version 1.0.00.000` banner at `0x1CE98C`. Most-called high-address helpers live here | Confirmed |

**Note — calibration scope.** The calibration region used for the open-questions plan (S1) is `0x10000`–`0x66000`,
widened from `0x30000` because all four Base Timing maps (`0x1000C`–`0x1042C`), the open-loop fueling maps and most
knock tables (647 tuning-relevant tables) sit below `0x30000` (owner decision, `44cd7e4`; `OPEN_QUESTIONS_PLAN.md` §0).
The band-A range above that overlaps `0x10000`–`0x2FFFF` comes from the earlier prologue-density sweep and is
superseded there by the table map: treat `0x10000`–`0x66000` as calibration/constant data; any code in that range
is to be confirmed individually.

Two clear code bands by `STS.L PR,@-r15` prologue density: band A `0x70000`–`0xBFFFF`
(~310 prologues) and band B `0x1C0000`–`0x1FFFFF` (~290 prologues). Ghidra's own pass over this image
(the upstream `2017_WRX_ROM_DUMP_DISASSEMBLED.txt`) identifies **10,528 functions** spanning
`0x000074`–`0x1FF028`, consistent with both bands.

## RAM (on-chip, 128 KiB) — `0xFFF80000`–`0xFFF9FFFF`

Confirmed by: reset SP = `0xFFFA0000` (one past the top), and 19,831 literal references all falling
inside `0xFFF80000`–`0xFFF9FFFF`. Hot pages (reference count):

| Page | Refs | Likely use | Confidence |
|---|---|---|---|
| `0xFFF8A000` | 3722 | Main live engine variables | High |
| `0xFFF89000` | 3480 | Live variables / flags (fail-safe flag `0xFFF893A0` is here) | Confirmed (flag), High (rest) |
| `0xFFF88000` | 2373 | **A-DMAC alias region** — the SH7254R A-DMAC default alias base is `0xFFF88000`; ADC results and RCAN mailbox data are auto-copied here. Matches the Renesas app-note exactly | High |
| `0xFFF8D000` | 1602 | Variables / tables mirror | Medium |
| `0xFFF81000` | 1296 | Variables (fail-safe reader uses `0xFFF81360`) | High |
| `0xFFF80000` | 1036 | Variables / mode bytes (`0xFFF82005` mode, `0xFFF84288` base-timing input sensor) | High |
| `0xFFF99000`–`0xFFF9D000` | ~1700 | Secondary RAM block (buffers, dataflash shadow) | Medium |

## Peripheral registers — `0xFFFE0000`–`0xFFFFFFFF`

Referenced regions (4 KiB buckets, ref count). Module names are inferred from the SH7254R register map
and from what the init code writes; treat specific names as **Medium** unless noted.

| Region | Refs | Likely module | Confidence |
|---|---|---|---|
| `0xFFFFF000` | 867 | I/O ports / pin function (heavily poked at startup and runtime) | High |
| `0xFFFF8000` | 513 | ATU-III advanced timer unit (engine timing/capture) | Medium |
| `0xFFFF3000` | 405 | ATU-III / timer channel registers | Medium |
| `0xFFFF0000` | 342 | WDT + low I/O (startup writes `0xFFFF0800/0812`) | Medium |
| `0xFFFFA000` | 326 | ADC result / timer | Medium |
| `0xFFFF6000` | 162 | Timer / SCI | Low |
| `0xFFFFC000`–`0xFFFFCFFF` | 133 | Bus state controller / CPG (`0xFFFFC8xx` written at startup) | Medium |
| `0xFFFFD000`–`0xFFFFDFFF` | 123 | **RCAN-TL1 CAN controller region** (3 channels, mailbox registers spread `0xFFFFD100`–`0xFFFFDF00`) — see `can_diag.md` | Medium |
| `0xFFFFE800` | 31 | CAN / INTC-adjacent | Low |
| `0xFFFE3200`, `0xFFFE38xx` | 168 + | CPG/clock + module config written by reset init routines | Medium |

Confidence: the RAM extent and the peripheral/RAM/ROM split are **Confirmed** (from SP and from the
reference histogram). Individual peripheral module names are **Medium/Low** — the SH7254R register
address table was not transcribed register-by-register against this image for every block.
