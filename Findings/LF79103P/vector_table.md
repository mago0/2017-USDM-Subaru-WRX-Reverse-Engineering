# LF79103P — Reset / exception vector table

Target: `2017_WRX_FA20DIT_6MTread_image.bin`, SHA-256
`815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`.
MCU: Renesas/Hitachi **SH72543R** (SH7254R group), SH-2A-FPU core, big-endian, load base 0.
2 MiB flash (`0x0`–`0x1FFFFF`), 128 KiB on-chip RAM, 3× RCAN-TL1. Part identity from Renesas
SH7254R datasheet (R5F72543RKBGV); everything else below is read from the image.

All claims are reproducible with the tools in `tools/` (`ROM=... python3 tools/shdis.py <start> <end>`),
and the raw disassembly of the reset path is in `disassembly/reset_startup.asm` and `disassembly/main_entry.asm`.

## The hardware vector table is at offset 0 (VBR = 0)

On SH-2A the power-on vector table sits at the start of the image and the CPU boots with VBR = 0.
The reset code confirms VBR is explicitly set to 0 (`0x158: ldc r7,vbr` with `r7 = 0`), so vector
numbers map 1:1 to `offset = vector_no * 4`.

| Vec | Offset | Value | Meaning | Confidence |
|---|---|---|---|---|
| 0 | `0x000000` | `0x000000E8` | **Power-on reset PC** → valid code at `0xE8` (decodes cleanly as the startup routine) | Confirmed |
| 1 | `0x000004` | `0xFFFA0000` | **Power-on reset SP** → top of on-chip RAM (RAM is `0xFFF80000`–`0xFFF9FFFF`, 128 KiB; SP starts one past the end) | Confirmed |
| 2 | `0x000008` | `0x000000E8` | Manual-reset PC (points at the same entry) | Confirmed |
| 3 | `0x00000C` | `0x000000E8` | Manual-reset SP slot / filler = entry | Confirmed |
| 4–23 | `0x000010`–`0x00005F` | `0x000000E8` | General-exception / CPU-exception vectors, all routed to the `0xE8` catch-all entry | Confirmed |
| 24–25 | `0x000060`–`0x000067` | `0xFFFFFFFF` | Unpopulated | Confirmed |
| 26 | `0x000068` | `0x00000000` | Unpopulated / zero | Confirmed |

From `0x74` onward the image is **code, not more vectors**: `0x74` begins a function
(`STS.L PR,@-r15` = `4F 22`, a standard SH-2A prologue). **(Superseded: see the addendum at the end — the application later switches VBR to a second table at `0x1F0000`.)** The peripheral interrupt vectors are **not**
a second big ROM table here — the INTC on this part is used with VBR = 0 and the handlers are reached
through the same low table plus the INTC priority registers; vectors 4–23 all collapse onto the single
`0xE8` entry, which is the catch-all exception path.

### Reset PC = 0xE8 — what it does (validated)

`disassembly/reset_startup.asm` is the full listing; in order the entry at `0xE8`:
1. Clears a mode bit in a control byte at `0xFFF82005` (`and #127`).
2. Writes a block of 16-bit init constants to CPG/clock and bus registers in `0xFFFE38xx` and
   `0xFFFFC8xx` (literal pool `0x1FC`–`0x228`).
3. Reads a strap/mode byte (`0xFFFFC832`), optionally loads `0xA5` (`mov #-91`) into a status byte at
   `0xFFF9984C`.
4. Sets `SR` to `0x000000F0` (interrupt mask = 15, all masked), **VBR = 0**, **GBR = 0**
   (`0x14E`–`0x15A`).
5. Calls three early init routines: `0x290`, `0x3DC`, `0x464` (peripheral register setup — see
   `memory_map.md`).
6. Loads the C stack pointer `SP = 0xFFFA0000` (literal `0x240`), then calls `0x4A4` and `0x4C0`
   (RAM/BSS clear + data copy).
7. Kicks the watchdog (`0xFFFF0800` / `0xFFFF0812`), touches a few more I/O port registers
   (`0xFFFFF000`, `0xFFFFF106`, `0xFFFFF202`), then **jumps to `main` at `0x00000CA0`**
   (`0x1DC: jmp @r8`, literal `0x268 = 0x00000CA0`).

Confidence: **Confirmed** for the table layout, reset PC/SP, VBR/GBR = 0, and the jump target
`main = 0xCA0`. The names of the three/two init routines are inferred from what they write (**High**).

## Addendum — second (live) vector table at 0x1F0000 (found during RCAN transcription)

The statement above that peripheral vectors are not a second ROM table is **incomplete**. After reset the
application switches VBR: the routine at `0xD0C` does `ldc r2,vbr` at `0xD1C` with `r2` = literal `0x001F0000`
(literal at `0xDD0`); the alternative branch (`0xD26`) loads VBR from the longword at ROM `0x68`, which is 0.
The image at `0x1F0000` is a full vector table (same reset/SP header; `0xE8` catch-all in unused slots;
68 of the first 512 entries are populated). The RCAN_A entries are at `0x1F0720`–`0x1F0734`
(`0x1CE544`, `0x1CE55C`, default, `0x1CE574`, `0x1CE58C`, default); RCAN_B/RCAN_C entries are all default.
Details and ISR targets: `rcan_registers.md` §3. Confidence: **High** (bytes read). Which runtime mode uses the
VBR = 0 branch versus the `0x1F0000` branch is **not established** (Low).
