# LF79103P write pipeline (WS1)

> **Every output of this tool is NOT VALIDATED FOR FLASHING.** It has not been checked against the
> ECU's own boot check, against the descriptor resolver (S0), or on a car. Per
> `../../FLASH_DANGER_RANKING.md` §5, use it only for stock-identical or harmless test edits until those
> gates close. Nothing here talks to a car or a flasher.

A small library and command-line tool (CLI) that applies an explicit edit list to an in-memory **copy**
of the stock LF79103P image, then guards, checksums and reports the result. Python 3 standard library only
(tested with the devbox Python 3.12 and a newer host Python).

## Strict stock-read verification (canonical step 3)

After the owner-operated ECU read, run this **separate, read-only** gate from the repository root:

```sh
devbox run -- python3 -B Findings/LF79103P/tools/write_pipeline/verify_read.py /path/to/read.bin
```

It prints PASS/FAIL for each applicable field and the five core checks, followed by `RESULT: PASS`
or `RESULT: FAIL`. Exit codes: **0** all checks passed, **1** verification failed, **2** input/usage error.
Any nonzero status stops the canonical sequence. This is the local analysis step after a read in
[FLASH_DANGER_RANKING.md](../../FLASH_DANGER_RANKING.md#flash-validation-sequence-canonical-defined-by-matt-2026-12-02)
and [LIVE_LOGGING_PROTOCOLS.md](../../LIVE_LOGGING_PROTOCOLS.md#flash-validation-sequence-canonical-defined-by-matt-2026-12-02).
It does not perform the unmarry/read steps or authorize a flash. **After PASS, stop for Matt.**

Under [LIVE_MEASUREMENT_PLAN.md](../../LIVE_MEASUREMENT_PLAN.md#2-g0-readiness-and-evidence-acceptance),
G0 checks already available files offline; it does not authorize their acquisition. Future bench approval is
limited to the qualification guide's read-only VX phases A-C. A full image read is a separate future task:
qualify the VX bench/read path first -> obtain Matt's acquisition approval -> read -> run this strict verifier
on the untouched dump -> require PASS -> stop. No stock restoration, write/readback, modified flash or recovery
trial follows automatically; each needs Matt's separate approval and all existing prerequisites. CID/CVN
agreement alone does not qualify a full read or satisfy this file gate.

Checks are fixed to this one stock profile; there is no alternate-hash or repair option:

- Exact size **2,097,152 bytes** and SHA-256
  `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`.
- Exact calibration ID `LF79103P` at `0x37C51`.
- Stock marker words `0x6000=0x5555`, `0x1FFFF2=0xAAAA`; application expected-sum words
  `0x1FFFE0/0x1FFFE2=0x5AA5`; matching `0x006C/0x6010=0x0504`; stock correction `0x1FFFFE=0xDE0B`.
- FA20Sum16: big-endian 16-bit word sum over `[0x6000,0x200000)`, modulo `0x10000`, must equal `0x5AA5`.
  These are the established LF79103P checksum profile/stock markers, not proof of all OEM boot-time checks.
  A modified dump with a repaired checksum **still fails the stock SHA-256 gate**.

The stdlib-only verifier and its tests carry the full [0BSD license](https://spdx.org/licenses/0BSD.html)
notice in their source. They do not relicense the rest of this repository. The verifier accepts only regular
dump files, refuses symlinks/directories/special files, opens read-only and bounds the read. Wrong-size inputs
fail before field parsing; dependent checks explicitly fail as not evaluated. No image/output file, checksum
repair, device/transport, diagnostic or flashing API exists. `-B` also suppresses Python bytecode-cache writes.
Keep the exact dump unchanged after verification. All no-brick, stock-round-trip, recovery and separate
hardware-authorization requirements remain in force.

Do not substitute the existing `write_pipeline verify` command: it intentionally accepts non-stock edited
images whose markers/checksum are valid. The strict post-read gate requires the exact stock hash.

## What it does, in order

1. **Load stock read-only** (`image.load_stock`): SHA-256 must be
   `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`, size 2,097,152, markers valid,
   FA20Sum16 = `0x5AA5`. The table map is only valid for this exact image.
2. **Resolve each edit** in `LF79103P_table_map.csv` by name (address is an optional cross-check; an
   address alone must match exactly one table, because 58 addresses are shared by more than one table).
3. **Work out the cell layout** (see "Table layouts") and refuse what cannot be done safely: axes (only
   table data is edited), shapes outside the supported layouts, regions outside the image, regions that
   overlap a protected region (below `0x6000`, `0x6000`-`0x6011`, the ROM ID string at `0x37C51`, and
   `0x1FFFE0`-`0x1FFFFF`), and two edits that declare the same bit.
4. **Resolver gate:** each table gets a WS2 / S0 verdict (`VERIFIED / MISMATCH / UNRESOLVED`, or
   `NOT_CHECKED` without a resolver); see "Descriptor resolver (S0)" below.
5. **Stock read-back and conversion:** the stock raw values are read from the image; engineering values
   are converted to raw with the definition's `scaling_expression` (see "Scaling").
6. **Write into the copy**, then hard checks: markers, then the **bit-level whitelist** (every bit that
   differs from stock must be a bit a declared table owns, or part of the correction word `0x1FFFFE`).
   Bit-level matters: for example EGR Enable (`0x37C0A` bit 5) shares its byte with "Transmission Coding:
   From Input Port" (bit 6).
7. **Recompute the FA20Sum16 correction word** at `0x1FFFFE`, then re-assert markers, sum = `0x5AA5`, and
   the whitelist again.
8. **Report the CVN and flash CRC** the ECU will compute from the output (CLI; never edited, see
   `../../CVN_NOTE.md`).
9. **Write** the image and two reports (only after every check passed), then re-check the stock file hash.

Any failure raises `PipelineAbort`; nothing is written. Markers are never edited to make a check pass.

### Checks

| Check | Rule | Source |
|---|---|---|
| Size | 2,097,152 bytes | image |
| FA20Sum16 | big-endian u16 sum over `0x6000`-`0x1FFFFF` == `0x5AA5`; correction word `0x1FFFFE` (stock `0xDE0B`) | Jengacat `FA20Sum16`, re-implemented |
| Marker | word `0x6000` == `0x5555` | boot check `0x000C54` per upstream `checksum.py` |
| Marker | word `0x1FFFF2` == `0xAAAA` | same |
| Marker | word `0x006C` == word `0x6010` | same |
| Marker | words `0x1FFFE0`, `0x1FFFE2` == `0x5AA5` (expected-sum words of the application background check) | upstream `checksum.py` for LF75404S/LF75300H; values match in LF79103P; LF79103P check site not located |
| ID | `LF79103P` at `0x37C51` | image |

The checksum rule is Jengacat's, re-implemented here, and confirmed only as **arithmetic** on this image.
That the LF79103P firmware's own boot check uses the same rule is a dependency on the harness workstream
(see "Interface for the in-emulation proof").

## Usage

From `Findings/LF79103P/tools/`:

```sh
python3 -m write_pipeline show "Catalyst Heating Maximum Time"
python3 -m write_pipeline apply write_pipeline/examples/one_cell_test_edit.json -o ../../../build/wp/test.bin
python3 -m write_pipeline verify ../../../build/wp/test.NOT_VALIDATED_FOR_FLASHING.bin
```

Options: `--stock PATH` and `--table-map PATH` (before the subcommand); for `apply`: `--force` to overwrite
an output, `--resolver s0|none` (default `s0`), `--s0-verdicts PATH` (default `data/s0_verdicts.csv`),
`--policy require-verified|require-verified-ghidra|warn` (default `require-verified`), `--danger-tiers PATH`
(default `data/danger_tiers.csv`; Tier 1/2 tables always get `require-verified-ghidra`),
`--allow-keep-stock 0xADDR` (repeatable, one byte address each; see "Keep-stock cells").

Output path rules:
- under `build/` (gitignored) or **outside the repo**; any other path inside the repo is refused;
- never the stock file; an existing file is refused unless `--force`;
- the file name always contains `NOT_VALIDATED_FOR_FLASHING` (added when missing), e.g.
  `test.bin` -> `test.NOT_VALIDATED_FOR_FLASHING.bin`.

Outputs: `<image>`, `<image>.report.json`, `<image>.report.md`. Never commit them (no `.bin` is committed).

Exit codes: `0` ok, `2` abort (`apply`/`show`), `1` failed check (`verify`).

## Table layouts

| Layout | Tables | Cells | Whitelist per cell |
|---|---|---|---|
| plain | 1D / 2D / 3D, `uint8`-`int32`, no mask | contiguous, `address + i * width` | whole bytes |
| bitwise | `BitwiseSwitch` (18) | 1 cell, value 0/1 | one bit; position from the CSV `axis_y_label` "bit N: ..." (the def's `<bit position="N">`) |
| dtcpair | 3D `uint8`, `sizex=2`, `sizey=1`, `mask`, `skipCells` (228 DTC switches) | cell 0 = DTC enable at `address`; cell 1 = fail-safe at `address + 1 + skipCells` | the mask bits only |

The dtcpair layout relies on `swapxy="true"`, which the CSV does not carry. Basis: in the upstream defs
(subaru-dit-defs @ `09b6260`) all 4,210 `skipCells` tables are `swapxy="true"` with `sizex=2 sizey=1`, and
RomRaider's `Table3D.populateTable` (Jengacat/RomRaider @ `9ee89f8`) then places cell 1 at
`address + (1 + skipCells)`. That matches `can_diag.md`: fail-safe bitmap `0x632F0` = enable bitmap
`0x4CA70` + `0x16880`. The tests assert this for every dtcpair table. Any other masked or `skipCells`
shape is refused.

## Edit list (`lf79-write-pipeline-edits/1`)

```json
{
  "schema": "lf79-write-pipeline-edits/1",
  "description": "free text, copied into the report",
  "edits": [
    {"table": "Catalyst Heating Maximum Time", "address": "0x31DD4", "units": "eng", "value": 10.01},
    {"table": "Some 3D Table", "units": "raw", "cells": {"5": 8, "6": 9}},
    {"table": "Some 2D Table", "values": [1.0, 2.0, 3.0]}
  ]
}
```

- `table` (name, preferred) and/or `address` (must agree with the map).
- `units`: `eng` (default; definition engineering units, e.g. psi, degF, s) or `raw` (integer).
- exactly one of: `value` (1-cell tables only), `values` (every cell, storage order), `cells`
  (`{"index": value}`, storage order).
- **Cell index is the flat storage order** (plain: `address + index * width`; dtcpair: 0 = enable,
  1 = fail-safe). No row/column mapping is assumed; use `show` to see the stock values and regions.
- Bit switches and DTC switches take `units: "raw"` values 0/1 (their scale is `x`).
- `axis: "x"` or `"y"` edits that table's axis instead of its data (see "Axis edits").

### Axis edits

`{"table": "<name>", "axis": "x", "units": "raw", "cells": {"3": 1234}}` (or `values`). Guards, all hard:

- raw units only (the table map carries no axis scaling);
- plain tables only, and the S0 resolver must be in use with the table **VERIFIED** (under any policy);
- the axis address comes from the table map (`axis_x_address` / `axis_y_address`, size `sizex` / `sizey`);
  its storage type comes from the S0 descriptors, which must all agree on type and length;
- the edited axis must stay strictly monotonic in the stock direction (the lookup routines bisect it);
- the report lists every table that uses the same axis address (axes can be shared), so one axis edit is
  visible as a change to all of them;
- **refused when S0 notes `ALSO_READ_WITH_AXIS:<addr>`** for the table (today: Accelerator Pedal Scaling
  `0x62AA6`, second copy `0x62AE6`, identical values). The firmware also reads the table with a second axis
  copy the definition does not name, so editing the definition's axis would leave that copy unchanged and
  the two readers would disagree. The abort message names the copy; data edits of such a table still
  proceed, with a `shared_axis_note` in the report (JSON, Markdown, CLI `NOTE`).

### Scaling

`scaling_expression` (raw -> engineering, variable `x`; empty means `x`) is evaluated with an AST whitelist: numbers, `x`,
`+ - * /`, unary sign, parentheses. Anything else is refused. Engineering -> raw is a bisection over the
integer range of the storage type, so non-linear expressions (e.g. `3763.2/(256+x)`, `14.7*32768/x`) work.
The expression must be strictly monotonic over that range (a pole at an end, such as raw 0 for
`14.7*32768/x`, is dropped); otherwise use raw values. The nearest raw value is chosen and the rounding
error is reported. A value more than half a step outside the representable range aborts; values are
**never clamped**. The test suite checks the round-trip `raw -> eng -> raw` on cell 0 of every
table in the map (1,539 tables).

## Report (`lf79-write-pipeline-report/1`)

`<image>.report.json` fields: `label` (`NOT VALIDATED FOR FLASHING`), `tool`, `description`, `stock`
(file name, sha256, size), `output` (repo-relative path or bare name, sha256, size), `identical_to_stock`,
`checksum` (stock/new correction word, stock/output sum), `markers` (stock and output results), `resolver`
(name, policy, verdict per edited table), `cvn` (CLI: stock and output CVN, halves, CRC-16, `cvn_changed`), `whitelist` (declared `[start, end, byte mask]` runs + correction word), `changed_bytes`, `changed_ranges` (start,
end, old/new hex, owning tables; overlapping tables are all listed), `edits` (per table: address, range,
layout, regions with masks, storage type, scale, resolver verdict, per cell old/new raw and engineering values and rounding error),
`validation` (status of the external gates; all `NOT RUN` in v1). Paths in reports are repo-relative or
bare file names, never machine-local paths.

## Interface for the in-emulation proof (harness workstream)

The harness proof that an output passes the ROM's own checks (boot check at `0x000C54`, and the
application sum check once located) can consume:

- the output image (`*.NOT_VALIDATED_FOR_FLASHING.bin`, 2 MiB, flash base 0), and
- its `report.json`: `output.sha256` identifies the image; `stock.sha256` the baseline;
  `changed_ranges` lists every byte that differs from stock; `checksum.new_word` is the value at
  `0x1FFFFE`.

Suggested proof: run the boot check on stock and on the output and compare `FFF99819` (bit 1 markers,
bit 6 application sum per upstream notes for other images). The harness may fill
`validation.firmware_boot_check_0x000C54` in its own copy of the report; this tool always writes `NOT RUN`.
`examples/no_edit.json` (byte-identical to stock) and `examples/one_cell_test_edit.json` (2 changed
bytes: `0x031DD5` and `0x1FFFFF`) are the intended first inputs.

## Descriptor resolver (S0)

`resolver.py` defines the contract: an object with `name` and `verdict(entry) -> Verdict(status, detail,
source)`, where `entry` is a `tablemap.TableEntry`. Pass it as `pipeline.run(..., resolver=obj, policy=...)`.

- `S0CsvResolver` (CLI default, `--resolver s0`) reads the WS2 verdicts from `data/s0_verdicts.csv`
  (written by `tools/s0_resolver.py report`), keyed by (address, name). It refuses a file whose
  `rom_sha256` is not the stock image; a table with no row is UNRESOLVED. It also reads
  `data/s0_descriptors.csv` for axis types (axis edits only).
- `NullResolver` (`--resolver none`, and the library default) returns `NOT_CHECKED`.
Policies (`--policy`):

| Policy | Edit proceeds when | Use |
|---|---|---|
| `require-verified` (**CLI default**) | the table is S0 `VERIFIED` | every edit |
| `require-verified-ghidra` | `VERIFIED` **and** `ghidra` is in the S0 `decoders` column | Tier 1/2 tables of `FLASH_DANGER_RANKING.md` (WS2 recommendation) |
| `warn` | anything but `MISMATCH` (verdict recorded) | inspection only |

**Evidence note.** WS2's `evidence` column (s0-m8 and later: `static+ghidra` or `emulator-only`) decides
what counts as Ghidra-checked; only `static+ghidra` satisfies `require-verified-ghidra`, and any other or
unknown value does not. Older verdict files without the column fall back to `ghidra` in `decoders`. A
VERIFIED table that is not Ghidra-checked (s0-m10: 6 emulator-only Vehicle Speed Limit tables, `0x62B06`-`0x62B42`)
passes `require-verified` with an `evidence_note` in the report (JSON, Markdown, and a `NOTE` line from the
CLI) and is refused by `require-verified-ghidra`.

**Tier 1/2 tables** (`data/danger_tiers.csv`, see below) always get `require-verified-ghidra` in the CLI,
whatever `--policy` says; the report records `policy_applied` and `danger_tier` for each edit.

`MISMATCH` aborts under every policy. With `--resolver none` every table is `NOT_CHECKED`, so only `warn`
lets an edit through. The library function `pipeline.run()` keeps `NullResolver` + `warn` as its default so
in-process callers (the harness proof generator) are unaffected; pass `resolver=` and `policy=` to gate.
None of these policies replaces the cluster-CONFIRMED rule of `FLASH_DANGER_RANKING.md` §5.

WS2 status (s0-m5, `data/s0_verdicts.csv`): 1,201 VERIFIED, 0 MISMATCH, 338 UNRESOLVED; the example
edit (`Catalyst Heating Maximum Time`) is VERIFIED with Ghidra. WS2's own test T12 checks this contract
(verdicts, axis types, `pipeline.run` under `require-verified`).

The verdict file is read as data, not by importing the resolver code, so the pipeline does not re-run the
resolver. WS2 adopted this reader as the interface (M5); it ships no adapter of its own.

## Tier 1/2 tables (`data/danger_tiers.csv`)

`FLASH_DANGER_RANKING.md` stays the human source of truth. `danger_tiers.py` derives the machine-readable
list from it (columns `storageaddress, name, tier, refs`; `refs` names the ranking-doc row, e.g.
`s1 #2 BASETIMING`, `s2.1 row 7`):

- §1 / §2 rows: plan item IDs resolved through `data/open_questions_items.csv`; flash addresses and ranges in
  the "Cluster" cell select every table owning a byte there; U-06 ("all codes") selects all 228 DTC
  enable/fail-safe tables.
- §2.1 protected cells: the addresses in the "Cells" column and in `data/failsafe_protected_cells.csv`.
- Byte-level and conservative: a table that shares a byte with a listed cell is included (for example
  "Transmission Coding: From Input Port" shares `0x37C0A` with EGR Enable). RAM addresses are ignored.
- A ranking row that yields no table is an error.

Current result: 256 tables (8 Tier 1, 248 Tier 2). After editing the ranking doc, regenerate with
`python3 -m write_pipeline.danger_tiers --write` (from `tools/`); `python3 -m write_pipeline.danger_tiers`
alone checks it. The test suite fails while the committed file differs from a fresh derivation.

This is a policy input only. It does not replace the cluster-CONFIRMED rule of §5.

## Keep-stock cells (`data/keep_stock_cells.csv`)

The cells of `FLASH_DANGER_RANKING.md` §2.1 ("a tune from this project leaves them at stock") are
**refused by the CLI whatever the policy**. The span list (`start, end, mask, ref, label`) is derived by
`danger_tiers.py` with the same drift test: bit precision from `data/failsafe_protected_cells.csv` (the full
list §2.1 points to; a single address that starts a table covers the whole table), plus §2.1 rows without a
mask or bit as whole bytes; every flash address §2.1 names must be covered, else the derivation fails.
Enforcement is bit-level: an edit is refused only when it changes a listed bit (for example the P0400
Enabled bit `0x4CA82` mask `0x10`, but not another DTC's bit in the same byte; every Fail-Safe cell
`0x632F0`-`0x63356`; EGR Enable `0x37C0A` bit 5). Writing the stock value back is not a change.

Override: `--allow-keep-stock 0xADDR`, one **byte address** per flag, repeated for each changed byte.

- Ranges, lists and wildcards are refused (no blanket override).
- An override that matches no changed keep-stock byte aborts the run (no stale or spare overrides).
- A table edited under an override must pass `require-verified-ghidra`.
- The report records every override (`keep_stock.overrides_used`: address, table, old/new byte, cells),
  per edit and in the Markdown report.

Protections with no calibration cell cannot be listed or selected here: §2.1 notes the key-authentication
(immobilizer-like) fuel cut (`FFF8ABFD` bit3, logic in `FUN_000E4EA8` / `FUN_0009D418`) as keep-stock code.
The tool is not extended for code-only protections; code bytes are never in an edit whitelist, so no edit
can change them.

An override is a recorded owner decision, not a safety proof: the cell still needs its own CONFIRMED
cluster per §5. The library function `pipeline.run()` does not enforce keep-stock cells unless given
`keep_stock=` (in-process callers such as the harness proof generator are unaffected).

## Tests

```sh
Findings/LF79103P/tools/write_pipeline/run_tests.sh
```

Plain-assert tests (`tests/test_write_pipeline.py`; pytest can also collect them), the S0 freshness stage
(`tests/test_s0_freshness.py`) and `verify_findings.py` (must stay at 0 failures). Run under devbox.

**S0 freshness stage.** WS1 does not re-implement the resolver. `test_s0_freshness.py` runs WS2's own
`tools/s0_ci.sh` (fast mode, about 5 minutes), which regenerates the S0 outputs under `build/s0_ci` and
compares them with the committed files; WS1 fails if `data/s0_verdicts.csv` or `data/s0_descriptors.csv`
(the two files it consumes) is reported stale or not reported. Other `s0_ci.sh` failures are printed as
`INFO` (WS2's to fix). It skips with a message when `s0_ci.sh` is absent, when Capstone is not importable
(outside devbox), or with `WP_SKIP_S0_CI=1`. The run leaves no bytecode in `Findings/`
(`PYTHONDONTWRITEBYTECODE=1`), which `s0_ci.sh` checks. Covered: stock checksum round-trip (`0xDE0B`); no-edit
output byte-identical to stock; full-table stock rewrite byte-identical; one-cell edit changes only that
cell and the correction word and sums to `0x5AA5`; out-of-whitelist and neighbor-byte changes abort;
bit switch changes one bit, a neighbor-bit change in the same byte aborts, two tables sharing a byte
with disjoint bits are allowed and the same bit twice is refused; dtcpair layout checked for all 228
DTC tables and an edit changes only the mask bit of both cells;
tampering with each marker aborts; protected ranges refused; out-of-range values and bad edit lists abort;
unsafe scaling expressions refused; resolver gate; output path policy; CLI end to end (writes only under
`build/wp-test/`); CVN/CRC model (pinned stock values, table CRC equals the firmware's bit loop, an edit
changes only the expected CVN half); S0 plug-in (warn records, require-verified gates, wrong-image and
missing files refused; CLI default is require-verified; the Ghidra policy); guarded axis edits; Tier 1/2
list in sync with the ranking doc, drift detected, tier policy raises `warn` to `require-verified-ghidra`;
keep-stock list in sync and covering §2.1, refused by default (bit-level), per-byte override with the Ghidra
policy and recorded, unused or blanket overrides refused. The stock file hash is checked before and after the run.

## Undocumented calibration (`data/undocumented_calibration.csv`)

The harness thread lists calibration the code reads that no definition names (12 entries today, e.g. the
film tables `0x3CFBB`, `0x3D00B`, `0x3CFFB` and scalars `0x22BE2`, `0x333CC`, `0x3F906`). `undocumented.py`
loads it (`end` is inclusive; a `reader` of "see 0x..." inherits that entry's reader).

- **Refused, no override:** any edit (data or axis) whose bytes overlap an entry aborts under every policy;
  the message names the entry, its role, its evidence and commit. `pipeline.run()` loads the list by
  default (`undocumented=` replaces it); no defined table overlaps an entry today, so this guards future
  definitions and axis/region mistakes.
- **Shared-reader note:** when a function that reads an edited defined table also reads an undocumented
  entry, the report says so (`undocumented_reader_note`; JSON, Markdown, CLI `NOTE`), because the reader
  then combines the edit with undocumented stock values. Derivation: S0 `call_sites` of the table ->
  nearest preceding entry in `data/functions.csv` -> compared with the `FUN_` names in the entry's
  `reader` column. Needs the S0 resolver; 12 defined tables get the note today (transient-film family,
  Injector Scaling). Approximate where `functions.csv` misses an entry.

## OBDX Pro read-and-write path

**Owner decision, 2026-12-02:** OBDX Pro is the canonical cable for both ECU reads and writes.
Tactrix OpenPort is discontinued and unavailable, not a fallback. This library prepares and verifies images;
it does not communicate with the cable or flash the ECU.

### Source-verified write capability

[FastECU revision `4f360935b19f68cdb905c311e6d5535785f42cdf`](https://github.com/miikasyvanen/FastECU/tree/4f360935b19f68cdb905c311e6d5535785f42cdf)
contains an actual write path, not just a read path:

- [Protocol configuration](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/config/protocols.cfg#L805-L819):
  `sub_ecu_hitachi_sh72543r_can`, SH72543R, OBD2, ISO 15765 transport, read=yes,
  write=yes, test_write=no. Do not confuse this with the Denso SH72543 diesel protocol.
- [Write implementation](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/modules/ecu/flash_ecu_subaru_hitachi_sh72543r_can.cpp#L656-L758):
  exact memory-model size check before erase, payload encryption, erase and block transfer.
  The connection uses 500 kbit/s CAN, 11-bit identifiers `0x7E0` / `0x7E8`.
  The [memory model](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/kernelmemorymodels.h#L244-L247)
  is 2 MiB. Source implementation is not proof of a successful LF79103P write.
- [J2534 transport](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/serial_port/serial_port_actions_direct.cpp):
  Windows driver discovery and PassThruOpen support. A compatible registered J2534 driver is still required.
  No OBDX-specific integration or LF79103P + OBDX Pro validation was found in this revision.
- [License](https://github.com/miikasyvanen/FastECU/blob/4f360935b19f68cdb905c311e6d5535785f42cdf/LICENSE):
  GNU General Public License version 3; this does not license the cable driver.

### Handoff and safety boundary

The owner-selected write route to qualify is pipeline output plus its diff reports -> FastECU SH72543R write
implementation -> the FOSS native DVI/ISO-TP backend -> OBDX Pro VX -> ECU. The codec and model-independent
ISO-TP layer and guarded Qt selection/serial plumbing exist, but production native open is refused and the
live backend and flash-module hookup remain incomplete. The source-reviewed vendor
J2534 route above is an alternative, not the selected dependency. Neither route is cleared for flashing.
No automatic flash invocation is provided, and FastECU's disabled test-write mode is not a safe dry-run option.

Before any modified write, follow the
[canonical unmarry/read/verify/write sequence](../../FLASH_DANGER_RANKING.md#5-how-to-read-this-against-the-99-flash-safety-bar).
Verify the ECU read locally against expected stock: exactly 2,097,152 bytes, SHA-256
`815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`,
markers, FA20Sum16 and code-region identity. The separate L1 unmodified write/readback round-trip
must also pass before an edited-image write. Keep all other flash-safety and no-brick gates.
Preparation of an image does not authorize a write; the stock ROM stays read-only.

### Detailed source review and bench qualification

[ECU_BENCH_WIRING.md](ECU_BENCH_WIRING.md) gives the 2017 FA20DIT donor connector orientation,
power/ground/CAN pinout, proposed no-actuator harness, termination and source-backed limits.
It is a wiring design, not an electrically tested harness or hardware authorization.

[OBDX_PRO_QUALIFICATION.md](OBDX_PRO_QUALIFICATION.md) compares the exact transport, driver licensing,
flash blocks, onboard kernel and checksum implementation with LF79103P, and defines owner-operated bench
future read qualification and separately approved unmodified stock write/readback. Neither is authorized by
the live-measurement plan or by a strict file-verification PASS. No hardware steps have been performed.
Native OBDX DVI support is absent from the pinned upstream revision reviewed above; its candidate is the
Windows J2534 DLL path. The owned fork adds guarded Linux Qt plumbing with memory-only tests, not a live
native flashing transport. A separately licensed FOSS DVI library does not qualify hardware transmission.

The shared read connection sends a RequestDownload probe, and the reader refuses onboard-kernel recovery state.
Do not assume the Read button is passive or use its error message as recovery instructions. Before any erase,
require an independently qualified recovery route on a matching spare; the daily-driver ECU is not a test fixture.

### Unclosed write-path blockers

- The owner selected **OBDX Pro VX** and the licensed native DVI library route documented in
  [OBDX_PRO_QUALIFICATION.md](OBDX_PRO_QUALIFICATION.md#transport-implementation-location).
  The codec, model-independent ISO-TP core and guarded Qt routing are tested offline. The full Linux Qt
  application builds/links but was not run or installed. The live VX backend, device firmware behavior,
  Windows builds and packaging remain unqualified. The vendor J2534 DLL is not required by the chosen route.
  [OBDX Pro Manager](https://obdxpro.com/introducing-the-obdx-pro-manager/) distributes a separate vendor
  J2534 alternative whose public page does not establish a FOSS license; do not silently substitute it.
- The [vendor J2534 directory](https://obdxpro.com/j2534-software/) lists FastECU but does not establish
  tested OBDX Pro compatibility. Driver enumeration is not proof of read, erase, transfer or recovery behavior.
- No LF79103P + OBDX Pro stock read, write/readback or interrupted-write recovery evidence was obtained.
  The live stock round-trip remains owner-operated and unperformed here. No-brick safety is not established
  by a compiled write function or a checksum proof alone.

## Open items

- **EGR permit gate selector `0x37C0B` bit 6** (listed in §2.1 and `failsafe_protected_cells.csv`) has no
  table in the definitions, so the pipeline cannot address it; no definition is invented for it here. It is
  in `keep_stock_cells.csv`, so a future table that covers it is refused by default.
- Code-only keep-stock protections (key-authentication fuel cut `FFF8ABFD` bit3) are not expressible as cells;
  documented under the §2.1 table in `FLASH_DANGER_RANKING.md`, not enforced by this tool.
- Live check of the CVN model (stock mode 09 read, `CVN_NOTE.md`), parked for Matt (L0).

## Limitations (v1.9)

- Axis edits only in raw units and only for S0 VERIFIED tables. Masked / `skipCells` tables only in the
  dtcpair shape.
- No row/column semantics for 2D/3D cells (flat storage order only).
- Table addresses come from the definition (no descriptor verification until S0).
- CVN: established statically (`../../CVN_NOTE.md`): computed at start-up, not stored, not compared; the
  pipeline reports it. Not yet checked against a live mode 09 read.

## Discrepancy note (flagged, not fixed)

Upstream text quotes addresses that belong to other images, not LF79103P:

- `FA20Sum16.java` header (Jengacat/subaru-dit-defs @ `09b6260`) gives boot `0x31CC` and application
  `0x095A3A` — these are LF75404S / LF75300H code addresses. The LF79103P locations of the RoutineControl
  sum and the application background sum are not established.
- `tools/checksum.py` (same commit) states the boot `0x000C54` marker as `0x27FFF2` = `0xAAAA` in its 2.5 MB
  (SH72544R) section. For this 2 MiB LF79103P image the marker is `0x1FFFF2` (stock `0xAAAA`), which is what
  this tool checks.

These upstream files were read only; they are not vendored or changed here.

Sources:
- https://github.com/Jengacat/subaru-dit-defs/blob/09b62601c9a21efc9d39a3a7c8ae876dbaab868e/definitions/romraider/checksum/FA20Sum16.java
- https://github.com/Jengacat/subaru-dit-defs/blob/09b62601c9a21efc9d39a3a7c8ae876dbaab868e/tools/checksum.py
