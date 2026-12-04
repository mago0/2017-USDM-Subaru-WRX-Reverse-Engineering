# LF79103P findings

Verified reverse-engineering notes for the 2017 USDM WRX 6MT ECU, cal ID **LF79103P** (Hitachi, SH-2A).
The image is the stock read at the repo root.

- **[FINDINGS.md](FINDINGS.md)**: the writeup. It covers:
  - the CAL ID, EGR DTC and EGR switch bits;
  - verification of the 21 tables the defs inherit from `FA20DIT_BASE` (all correct for this bin);
  - how base timing is chosen;
  - what the EGR Enable switch and the DTC Fail-Safe bits actually do;
  - what is still unknown.
- **[CAMPAIGN.md](CAMPAIGN.md)**: the living status document (what landed, per-cluster validation progress, still open / next). Start here.
- **[OPEN_QUESTIONS_PLAN.md](OPEN_QUESTIONS_PLAN.md)**: the 107-item plan for the unknowns in the definitions; **[FLASH_DANGER_RANKING.md](FLASH_DANGER_RANKING.md)** ranks them by flash danger; **[LIVE_LOGGING_PROTOCOLS.md](LIVE_LOGGING_PROTOCOLS.md)** gives the safe read-only logging protocols for the three dynamic ones.
  `OPEN_QUESTIONS_PLAN.md` and `data/open_questions_*.csv` are generated; item statuses come from `data/open_questions_status.csv`. Regenerate with `devbox run -- Findings/LF79103P/tools/regen_open_questions.sh` (clones `Jengacat/subaru-dit-defs` read-only into the gitignored `build/subaru-dit-defs` and checks out the pinned commit `2d82d0f`); `--check` reports whether the committed files are current without changing them.
- **[rcan_registers.md](rcan_registers.md)**: RCAN-TL1 per-channel register offsets and how the ROM uses them (first pass); see also [can_diag.md](can_diag.md), [vector_table.md](vector_table.md), [memory_map.md](memory_map.md).
- **[LF79103P_table_map.md](LF79103P_table_map.md)** / **[.csv](LF79103P_table_map.csv)**: the full map of 1,539
  tables, merged from the RomRaider defs ([Jengacat/subaru-dit-defs](https://github.com/Jengacat/subaru-dit-defs)).
- **[tools/](tools/)**: free tooling (Capstone 6 based) to reproduce everything.
  Run `python3 tools/verify_findings.py ../../2017_WRX_FA20DIT_6MTread_image.bin` from this folder.
- **[rea-headerless/](rea-headerless/)**: REA 7.0.0 fork ([mago0/rea@sh2a-headerless](https://github.com/mago0/rea/tree/sh2a-headerless)) that ingests this headerless SH-2A ROM through Ghidra 12.2. It includes the patch, how to run it, and verified disassembly samples.
