# LF79103P reverse-engineering campaign — index

New in this pass (building on `FINDINGS.md`, which covers the EGR DTCs, the 1,539-table map, and the
21 BASE-inherited tables):

| Document | Covers |
|---|---|
| `vector_table.md` | Reset/exception vector table, reset PC `0xE8`, SP `0xFFFA0000`, `main` at `0xCA0` |
| `memory_map.md` | Flash code bands, calibration block, 128 KiB RAM map, peripheral regions (empirical) |
| `functions.md` | 10,528 functions (`data/functions.csv`); the core, library, and EGR/DTC functions documented |
| `strings.md` | The only 3 real strings (CAL ID, `2.0 TURBO`, Hitachi OS banner); the rest is map-data noise |
| `egr_timing_path.md` | The EGR-Enable → EGR-active-flag → base-timing-map path; PROVEN/UNPROVEN verdict |
| `can_diag.md` | RCAN-TL1 CAN band, A-DMAC alias region, DTC/fail-safe bitmaps, the shared flag `0xFFF893A0` (bit0/bit1 setters + readers incl. `0x121304`), and the EGR-timing question |
| `disassembly/` | Capstone SH-2A listings for every region cited above |
| `data/functions.csv` | All 10,528 function addresses + reference counts |
| `data/strings.csv` | Full ASCII string dump with offsets |
| `tools/memmap.py` | Regenerates the empirical memory map |

MCU confirmed: Renesas/Hitachi **SH72543R** (SH7254R group), SH-2A-FPU, big-endian, 2 MiB flash @ base 0,
128 KiB RAM (`0xFFF80000`–`0xFFF9FFFF`), 3× RCAN-TL1. The original bin was never modified; all work was on
copies. REA 7.0.0 could not ingest this headerless SuperH image, so disassembly was done with Capstone 6.

## Still open
- Exact per-channel RCAN register offsets (band identified, registers not transcribed).
- (RESOLVED, see `egr_timing_path.md`) The base-timing selector keys off `0xFFF8ADD1` bit7; EGR Enable
  (0x037C0A bit5) is a traced input to that flag, but "clearing EGR Enable *forces* the EGR-off maps"
  is **UNPROVEN** (it feeds a model+hysteresis, not a hard gate).
- Physical meaning of each limp-home consumer of `0xFFF893A0`.
- Peripheral module names beyond the CAN/A-DMAC/port blocks are inferred, not register-verified.
