# LF79103P findings

Verified reverse-engineering notes for the 2017 USDM WRX 6MT ECU, cal ID **LF79103P** (Hitachi, SH-2A).
The image is the stock read at the repo root.

- **[FINDINGS.md](FINDINGS.md)**: the writeup. It covers:
  - the CAL ID, EGR DTC and EGR switch bits;
  - verification of the 21 tables the defs inherit from `FA20DIT_BASE` (all correct for this bin);
  - how base timing is chosen;
  - what the EGR Enable switch and the DTC Fail-Safe bits actually do;
  - what is still unknown.
- **[LF79103P_table_map.md](LF79103P_table_map.md)** / **[.csv](LF79103P_table_map.csv)**: the full map of 1,539
  tables, merged from the RomRaider defs ([Jengacat/subaru-dit-defs](https://github.com/Jengacat/subaru-dit-defs)).
- **[tools/](tools/)**: free tooling (Capstone 6 based) to reproduce everything.
  Run `python3 tools/verify_findings.py ../../2017_WRX_FA20DIT_6MTread_image.bin` from this folder.
- **[rea-headerless/](rea-headerless/)**: REA 7.0.0 fork ([mago0/rea@sh2a-headerless](https://github.com/mago0/rea/tree/sh2a-headerless)) that ingests this headerless SH-2A ROM through Ghidra 12.2. It includes the patch, how to run it, and verified disassembly samples.
