# LF79103P write pipeline (WS1)

> **Every output of this tool is NOT VALIDATED FOR FLASHING.** It has not been checked against the
> ECU's own boot check, against the descriptor resolver (S0), or on a car. Per
> `../../FLASH_DANGER_RANKING.md` §5, use it only for stock-identical or harmless test edits until those
> gates close. Nothing here talks to a car or a flasher.

A small library and command-line tool (CLI) that applies an explicit edit list to an in-memory **copy**
of the stock LF79103P image, then guards, checksums and reports the result. Python 3 standard library only
(tested with the devbox Python 3.12 and a newer host Python).

## What it does, in order

1. **Load stock read-only** (`image.load_stock`): SHA-256 must be
   `815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`, size 2,097,152, markers valid,
   FA20Sum16 = `0x5AA5`. The table map is only valid for this exact image.
2. **Resolve each edit** in `LF79103P_table_map.csv` by name (address is an optional cross-check; an
   address alone must match exactly one table, because 58 addresses are shared by more than one table).
3. **Refuse what v1 cannot do safely:** BitwiseSwitch/bit tables, masked tables, `skipCells` layouts,
   axes (only table data is edited), ranges outside the image, ranges that overlap a protected region
   (below `0x6000`, `0x6000`-`0x6011`, the ROM ID string at `0x37C51`, and `0x1FFFE0`-`0x1FFFFF`), and two
   edits whose ranges overlap.
4. **Resolver gate (v2 hook):** each table gets a verdict (`VERIFIED / MISMATCH / UNRESOLVED / NOT_CHECKED`).
   v1 uses `NullResolver` (`NOT_CHECKED`); see "Descriptor resolver hook" below.
5. **Stock read-back and conversion:** the stock raw values are read from the image; engineering values
   are converted to raw with the definition's `scaling_expression` (see "Scaling").
6. **Write into the copy**, then hard checks: markers, then the **byte whitelist** (every byte that differs
   from stock must be inside a declared table range or the correction word `0x1FFFFE`).
7. **Recompute the FA20Sum16 correction word** at `0x1FFFFE`, then re-assert markers, sum = `0x5AA5`, and
   the whitelist again.
8. **Write** the image and two reports (only after every check passed), then re-check the stock file hash.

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

Options: `--stock PATH` and `--table-map PATH` (before the subcommand), `--force` to overwrite an output,
`--policy warn|require-verified`.

Output path rules:
- under `build/` (gitignored) or **outside the repo**; any other path inside the repo is refused;
- never the stock file; an existing file is refused unless `--force`;
- the file name always contains `NOT_VALIDATED_FOR_FLASHING` (added when missing), e.g.
  `test.bin` -> `test.NOT_VALIDATED_FOR_FLASHING.bin`.

Outputs: `<image>`, `<image>.report.json`, `<image>.report.md`. Never commit them (no `.bin` is committed).

Exit codes: `0` ok, `2` abort (`apply`/`show`), `1` failed check (`verify`).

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
- **Cell index is the flat storage order** (`address + index * width`). No row/column mapping is
  assumed in v1; use `show` to see the stock values in that order.

### Scaling

`scaling_expression` (raw -> engineering, variable `x`) is evaluated with an AST whitelist: numbers, `x`,
`+ - * /`, unary sign, parentheses. Anything else is refused. Engineering -> raw is a bisection over the
integer range of the storage type, so non-linear expressions (e.g. `3763.2/(256+x)`, `14.7*32768/x`) work.
The expression must be strictly monotonic over that range (a pole at an end, such as raw 0 for
`14.7*32768/x`, is dropped); otherwise use raw values. The nearest raw value is chosen and the rounding
error is reported. A value more than half a step outside the representable range aborts; values are
**never clamped**. The test suite checks the round-trip `raw -> eng -> raw` on cell 0 of every
v1-editable table (1,293 tables).

## Report (`lf79-write-pipeline-report/1`)

`<image>.report.json` fields: `label` (`NOT VALIDATED FOR FLASHING`), `tool`, `description`, `stock`
(file name, sha256, size), `output` (repo-relative path or bare name, sha256, size), `identical_to_stock`,
`checksum` (stock/new correction word, stock/output sum), `markers` (stock and output results), `resolver`
(name, policy), `whitelist` (declared ranges + correction word), `changed_bytes`, `changed_ranges` (start,
end, old/new hex, owning tables; overlapping tables are all listed), `edits` (per table: address, range,
storage type, scale, resolver verdict, per cell old/new raw and engineering values and rounding error),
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

## Descriptor resolver hook (v2)

`resolver.py` defines the contract: an object with `name` and `verdict(entry) -> Verdict(status, detail,
source)`, where `entry` is a `tablemap.TableEntry` (name, address, storage type, sizes, byte range, raw CSV
row). Pass it as `pipeline.run(..., resolver=obj, policy=...)`.

- `warn` (v1 default): record the verdict; abort only on `MISMATCH`.
- `require-verified` (v2 target): abort unless `VERIFIED`.

The S0 resolver (branch `ws/descriptor-resolver`) plugs in here; the CLI wiring for it is added when the
resolver lands.

## Tests

```sh
Findings/LF79103P/tools/write_pipeline/run_tests.sh
```

Plain-assert tests (`tests/test_write_pipeline.py`; pytest can also collect them) plus
`verify_findings.py` (must stay at 0 failures). Covered: stock checksum round-trip (`0xDE0B`); no-edit
output byte-identical to stock; full-table stock rewrite byte-identical; one-cell edit changes only that
cell and the correction word and sums to `0x5AA5`; out-of-whitelist and neighbor-byte changes abort;
tampering with each marker aborts; protected ranges refused; out-of-range values and bad edit lists abort;
unsafe scaling expressions refused; resolver gate; output path policy; CLI end to end (writes only under
`build/wp-test/`). The stock file hash is checked before and after the run.

## Limitations (v1)

- No axis edits, bit switches, masked tables or `skipCells` tables.
- No row/column semantics for 2D/3D cells (flat storage order only).
- Table addresses come from the definition (no descriptor verification until S0).
- CVN: upstream notes for other images say the CVN and a CRC-16 are computed by the ECU and not stored in the
  image; not yet established for LF79103P (WS1 item 6, open).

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
