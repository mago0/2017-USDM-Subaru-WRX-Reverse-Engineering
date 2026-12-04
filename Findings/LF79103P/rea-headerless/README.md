# REA fork: headerless SuperH/SH-2A ingestion (LF79103P)

REA 7.0.0 (`rea-agents`, [morluto/rea](https://github.com/morluto/rea)) refused this ROM.
The fork at **[mago0/rea, branch `sh2a-headerless`](https://github.com/mago0/rea/tree/sh2a-headerless)**
(commit `e46d509`, based on tag `rea-agents-7.0.0`) adds headerless SuperH/SH-2A support.
With it, REA + Ghidra 12.2 now **disassembles and decompiles** the 2 MiB LF79103P image.
The full diff is in [`rea-7.0.0-superh-headerless.patch`](rea-7.0.0-superh-headerless.patch);
apply it with `git am` on top of `rea-agents-7.0.0`.

Only free tooling is used: Ghidra 12.2 and Temurin JDK 25. The IDA, Hopper and JEB providers are not used or enabled.

## Why 7.0.0 refused the ROM

1. **The format sniffer.** Header detection (`analyze` with no `--target-format`) finds no ELF, PE or other container,
   so it fails with `target_unavailable / unsupported binary format`. That is by design for any headerless
   image, and it's unchanged. You select a headerless image with `--target-format raw-binary`.
2. **The raw-binary architecture allowlist.** `BINARY_ARCHITECTURES` in `src/domain/rawBinary.ts`
   (backed by `zod.enum`, so the CLI and MCP schemas inherit it) admitted only
   `x86 | x86_64 | arm | arm64 | 6502 | m68k | 8051`. The language map in
   `src/ghidra/GhidraRawBinaryLanguage.ts` had no SuperH case. So `--architecture superh` failed at argument
   validation, before any provider saw the file.
3. **No vector-table entry for non-ARM.** `--base-address` and entry-from-vector-table were tied to an
   ARM M-profile `--architecture-variant`, which reads little-endian `[SP, Reset|1]`. Without them, the legacy
   lane maps file offset 0 *at the entry point*. For a ROM whose reset PC is `0xe8`, that would mislocate the whole image.

## What changed (fork commit `e46d509`)

| File | Change |
|---|---|
| `src/domain/binaryTargetTypes.ts` | `superh` added to `BINARY_ARCHITECTURES` and `RAW_ONLY_ARCHITECTURES`; header detection never yields it |
| `src/domain/rawBinary.ts` | `superh` added to the raw-binary allowlist; 32-bit address width; 2-byte entry alignment; `base_address` allowed with `superh`; `entry_point` may be omitted with `superh` + `base_address`; new `admitSuperHVectorTable()` |
| `src/ghidra/GhidraRawBinaryLanguage.ts` | `superh` → **`SuperH:BE:32:SH-2A`** (checked against `Ghidra/Processors/SuperH/data/languages/superh.ldefs` in 12.2), cspec `default`, space `ram`; SuperH limitation text |
| `src/ghidra/GhidraProvider.ts` | Ghidra admits `superh` |
| `src/ida/IdaProvider.ts`, `src/kuna/KunaProvider.ts`, `src/hopper/HopperAnalysisProfile.ts` | `superh` marked unsupported or raw-only, so commercial providers are never selected |
| `src/cli/nativeTargetOption.ts`, `src/contracts/sessionLifecycleInputs.ts` | CLI/MCP help text |
| `src/domain/rawBinarySuperH.test.ts` (new), `src/domain/rawBinary.test.ts`, `tests/fixtures/cli-parity/*` | tests; the admission-grid digest was re-recorded (only the refusal's family list changed: substituting the pre-superh list reproduces the old digest `d29b0575…`) |

**Vector-table auto-detection (`admitSuperHVectorTable`).** When `--entry-point` is omitted, REA reads the SuperH
exception vector table at `--base-address`, or at `--vector-table-address` if you give one (that address must be 4-byte aligned):
- vector 0 is the **power-on reset PC**, a big-endian longword, and becomes the entry, with role `reset` and basis `vector-table`;
- vector 1 is the **power-on reset SP**. It is recorded but not validated.

The PC must be even, inside the mapped image, and not inside the 8 bytes just read. Otherwise the load is refused, and the refusal reports the observed words.
You can also pass an explicit `--entry-point` together with `--base-address`.

Tests: `rawBinary`, `rawBinarySuperH`, `TargetFormatVocabularies`, `rawBinaryCli`, `rawBinaryMcp`, the Ghidra
raw load-image, profile-digest and behavior tests, `liveBinaryTargetSummary` and `cliParityGoldens` all pass (≈770 tests). `tsc --noEmit` is clean.

## How to run

```bash
git clone -b sh2a-headerless https://github.com/mago0/rea.git && cd rea
npm ci --ignore-scripts && npm run compile
export JAVA_HOME=/path/to/jdk-25 GHIDRA_INSTALL_DIR=/path/to/ghidra_12.2_PUBLIC
A="--target-format raw-binary --architecture superh --base-address 0x0 --provider ghidra"
node scripts/rea.mjs analyze   rom.bin $A --json           # overview; reset PC read from vector 0
node scripts/rea.mjs function  rom.bin 0xe8 $A --json      # one function: asm + pseudocode + xrefs
node scripts/rea.mjs search    rom.bin Hitachi --kind strings $A --json
node scripts/rea.mjs list-procedures rom.bin $A --detail summary --evidence_output procs.bundle
```

Work on a copy of the ROM. Each one-shot command re-imports and re-analyzes the image, which takes about 2–2.5 minutes on 8 vCPU.
For many queries, use one MCP session (`rea mcp`) so the analysis stays loaded between calls.

## Verified result on LF79103P (SHA-256 `815a18b5…9dab`, original file not modified)

- **Load:** base `0x0`, 2,097,152 bytes, language `SuperH:BE:32:SH-2A`, loader `BinaryLoader`.
- **Vector table:** vector 0 is `0x000000e8`, which becomes the entry. Vector 1 is `0xfffa0000`, the SP at the top of on-chip RAM. Vectors 2–15 (manual reset and the exception slots) also hold `0xe8`. See [`vector_table_0x0-0x3f.txt`](sample-output/vector_table_0x0-0x3f.txt).
- **Load-image check:** `inspect-native-load-image` reports **`status: verified`**. All its checks match: language, base, the mapping SHA-256 equal to the file's, and entry `0xe8` with role `reset`. See [`native_load_image.json`](sample-output/native_load_image.json).
- **Ghidra auto-analysis:** **7,224 procedures** and 77 strings ([`analyze_overview.json`](sample-output/analyze_overview.json)).
- **Reset handler `0xe8`:** 51 instructions and 4 basic blocks. It does peripheral/bus-controller register init through PC-relative literals, then calls into the init chain. It has 4 callers, which are software-reset paths such as `0xb4bce`. See [asm](sample-output/reset_handler_0xe8.asm.txt) and [decompiled](sample-output/reset_handler_0xe8.decompiled.c).
- **Base-timing selection `0xd1924`** (found earlier with Capstone): REA/Ghidra recovers it as a 570-byte function with 258 instructions and 64 blocks. Its decompilation shows the flag-driven selection between the table descriptors at `0x65b78`, `0x65ba0`, `0x65bb4`, …, through a common lookup routine. That matches FINDINGS.md. See [asm](sample-output/base_timing_select_0xd1924.asm.txt) and [decompiled](sample-output/base_timing_select_0xd1924.decompiled.c).
- **Strings:** `Copyright 1999 Hitachi,Ltd.Ho7058 Operating System, Version 1.0.00.000` at `0x1ce98c` ([search output](sample-output/search_strings_Hitachi.json)).

Reset-handler disassembly excerpt:

```
0xe8: mov.l @(0x1fc,pc), r14
0xea: mov.b r14, r0
0xec: mov #0x7f, r1
0xee: and r1, r0
0xf0: mov.b r0, r14
0xf2: mov.l @(0x200,pc), r14
0xf4: mov.w @(0x1e0,pc), r0
0xf6: mov.w r0, r14
```

## Known limitations / next steps

- Only the file is mapped. On-chip RAM (`0xfff8xxxx`–`0xfffbxxxx`) and the peripheral I/O blocks are not created, so
  RAM and peripheral references show as unresolved `DAT_`/pointer literals. A follow-up could add SH7254x/SH7058 memory
  blocks and register labels.
- Only vector 0 is seeded. The other exception vectors are not added as entries or labels (in the first 16 slots of this ROM they all hold `0xe8`).
- Ghidra prints SH-2A `MOVI20`/displacement forms in its own syntax.
- A headerless image is never auto-detected. You must pass `--target-format raw-binary --architecture superh`.
- Without `--entry-point` and `--base-address`, the boundary error still says "requires architecture and entry_point".
  Passing `--base-address` is what enables the vector-table read.
