# LF79103P - CVN and flash CRC (WS1 item 6, static note)

**Bottom line.** LF79103P computes a 32-bit Calibration Verification Number (CVN) and a CRC-16 over its own
flash **once at start-up**, holds them in RAM, and serves the CVN to OBD mode 09 InfoType 06. Neither value
is stored in the image, and no code found compares them with a stored value, so **the write pipeline has
nothing to fix up for them**. Any edit in `0x10000`-`0x1FFFDF` changes the CVN that a scan tool or an
inspection station reads. The pipeline reports the predicted CVN and CRC before and after each edit.

Evidence level: STATIC, two tools. Byte-level reading in Capstone, Ghidra SLEIGH cross-decode of the same
ranges with 0 mismatches (219 instructions), and 6 `verify_findings.py` assertions (all pass). Not yet run in
the emulator, not yet compared with a live mode 09 read.

## Call chain

| Step | Address | What it does |
|---|---|---|
| Caller | `0x1E072C` | `mov.l @(pool),r2` (pool `0x1E0920` = `0x00078C0C`); `jsr/n @r2` |
| Routine | `FUN_00078C0C` | Runs once: skips if `FFF88B7D` bit7 is set, sets it after. Calls the four helpers below |
| CRC-16 | `0x78C66` (bsr at `0x78C16`) | Result -> `FFF8065A` (u16) |
| Derived | `0x78CCE` (bsr at `0x78C20`) | From `FFF8065A`: `FFF8065C` (u16) and `FFF80280` (u32); sets `FFF8027D` bit7 |
| CVN high | `0x78D42` (bsr at `0x78C2C`), `r4 = 0x10000`, `r5 = 0x64F30` | Result -> `FFF806D0` (u16) |
| CVN low | `0x78D42` (bsr at `0x78C3C`), `r4 = 0x64F30`, `r5 = 0x1FFFE0` | Result -> `FFF806D2` (u16) |
| Publish | `0x78C44`-`0x78C60` | `FFF8065E` bit0 = valid; `FFF892E4` (u32) = `FFF806D0 << 16` + `FFF806D2` |
| OBD | `0xBDB1C` | Mode 09 handler: InfoType `6` and `FFF8065E` bit0 -> response bytes `06 01 <D0 hi> <D0 lo> <D2 hi> <D2 lo>` |

The FPU control register is saved and masked with `0xFFE7FFFF` around each call (`sts/lds FPSCR`); that
does not affect the integer arithmetic.

## Algorithms (as implemented in `tools/write_pipeline/cvn.py`)

- **CVN half (`0x78D42`)**: over big-endian 16-bit words `w[start..end)`:
  `acc = rotl1(w[start])`, then for each later word `acc = rotl1((w + acc) & 0xFFFF)`; result is the low
  16 bits. `rotl1` is a 16-bit rotate left by one (`shad #-15` + `shal` + `or`). There is no seed or
  initial value other than the first word.
- **CVN** = `half(0x10000, 0x64F30) << 16 | half(0x64F30, 0x1FFFE0)`. The split `0x64F30` is a literal
  (`0x78E4C`; also loaded by `movi20` at `0xC783C`). `0x0000`-`0xFFFF` and `0x1FFFE0`-`0x1FFFFF` (the
  expected-sum words, the `0xAAAA` marker and the correction word) are outside the CVN.
- **CRC-16 (`0x78C66`)**: poly `0x1021` (`movi20 #4129` at `0x78C7A`), init `0`, MSB first, no reflection,
  no final XOR; over bytes `0x6014`-`0x1FFFF1`, skipping `0x6080`-`0x60A1` (literal `0x6080`, `add #34`).
- **Derived (`0x78CCE`)**: `d = rotl1(crc) ^ crc` -> `FFF8065C`; a 32-bit word that interleaves the bits of
  `crc` and `d`, MSB first, `crc` bit first -> `FFF80280`. Purpose unknown.

## Stock values (computed from the image by `cvn.py`)

| Value | Stock LF79103P |
|---|---|
| CVN (mode 09 InfoType 06) | `0xAD4918CF` (response data `06 01 AD 49 18 CF`) |
| CVN high / low halves | `0xAD49` / `0x18CF` |
| CRC-16 `FFF8065A` | `0x978E` |
| Derived `FFF8065C` / `FFF80280` | `0xB893` / `0xC76AC1AD` |

**Live cross-check (L0, read-only):** with the car back on the stock image, a generic OBD scan tool's
mode 09 CVN should read `AD4918CF`. A match proves the CVN model and the image identity together; this
needs Matt's hands and is not done.

## Who reads the results

Literal search (every 32-bit pool constant equal to the RAM address):

- `FFF806D0` / `FFF806D2` / `FFF8065E`: the mode 09 handler (`0xBDD50`-`0xBDD5C` pool) and a byte-address
  table at `0x1ECC84`-`0x1ECC90` (one entry per byte `FFF806D0`-`FFF806D3`, among other RAM bytes;
  looks like a read-out/parameter list).
- `FFF892E4`: an identifier table at `0x73390` (`0x102104F1`, `0xFFF892E4`; neighbor entry `0x102004F1`,
  `0x37CB0`), i.e. a diagnostic read-out.
- `FFF8065A`, `FFF8065C`, `FFF80280`, `FFF8027D`: only the routine itself.

No compare against a stored CVN or CRC was found, and no code path from these values to a fault flag.
**Limit:** a literal search does not see pointer-relative or computed accesses; the harness workstream can
confirm with a RAM-read watch on `FFF806D0`-`FFF806D3`, `FFF892E4` and `FFF8065A`-`FFF8065C`.
Checks run only by the bootloader during reflash are also not covered here.

## What this means for the write pipeline and the tune

- Nothing to recompute or protect for the CVN or CRC: the ECU recomputes them from the flash.
- Any calibration edit changes the CVN (edits in `0x10000`-`0x64F2F` change the high half, edits in
  `0x64F30`-`0x1FFFDF` the low half). An inspection that compares the CVN with a database will see a
  non-stock value; this is a property of any tune, not something the pipeline can avoid.
- The pipeline reports `cvn` (stock and output CVN, halves, CRC and derived values, `cvn_changed`) in
  `report.json` and the Markdown report for every `apply`.

## Note on the existing CAMPAIGN.md pointer

`CAMPAIGN.md` (§1, firmware integrity checks) names "`FUN_00078C04` ... seed `0xE6F8456C`" as the likely
CVN. In this reading, `0x78C04`-`0x78C0B` is literal-pool data (`0x00006FB8`, `0xFFF8D46E`); the routine
entry is `0x78C0C`, the target of the pointer at `0x1E0920`, and the CVN helper uses no seed. Left for the
harness thread to reconcile; their text is not changed here.

## Evidence

- `tools/verify_findings.py`, section "CVN / CRC-16": caller and pointer, the four `bsr` calls, the CVN
  literals and RAM targets, the `0x78D42` loop bytes, the CRC literals and polynomial, the mode 09
  InfoType 06 branch.
- `tools/write_pipeline/tests/test_write_pipeline.py`: table-driven CRC equals the bit-by-bit firmware
  form on the stock image; stock CVN and CRC pinned; a hand-computed CVN vector; an edit changes only
  the expected CVN half.
- Ghidra cross-decode: `emu/run_headless.sh script LF79Listing.java <tsv> 78c0c-78d70 bdb1c-bdb94
  1e072c-1e0730`, then `tools/cross_decode.py <tsv>` over the same ranges: `compared=219 mismatches=0
  known_sz=0` (routine, CRC, derived and CVN helpers; mode 09 InfoType 06 branch; caller).
