# Provenance: whose work this builds on (checked 2026-12-01)

## Upstream authors
| Who | What | Link |
|---|---|---|
| **jrcrispy2** (GitHub id 76240842, empty profile, no real name/forum handle found) | Fork parent of this repo. 3 commits, all 2023-10-24. Uploaded the stock 2017 USDM WRX 6MT read (`2017_WRX_FA20DIT_6MTread_image.bin`, = LF79103P), a 2016 WRX read, a Ghidra listing zip (`2017_WRX_ROM_DUMP_DISASSEMBLED.zip`, `Resources/For GPT/`), and saved RomRaider-forum reference pages. No README, no stated findings or open questions. Also `jrcrispy2/2017-USDM-WRX-ROM` (empty). | https://github.com/jrcrispy2/2017-USDM-Subaru-WRX-Reverse-Engineering |
| **Jengacat** (bio "Not a Mechanic"; RomRaider forum user Jengacat) | Author of the definitions we use (`FA20DIT_RomRaider.xml`, `FA20DIT_BASE` → `LF79100P` → `LF79103P`). GPL-3.0, beta, ~1,311 entries + 228 DTCs for LF79103P, logging patch, logger, tuning guide, FastECU read protocols (FastECU PRs #159, #165). Says the defs were built from scratch from the code, with AI help. | https://github.com/Jengacat/subaru-dit-defs · https://www.romraider.com/forum/viewtopic.php?f=8&t=22818 |
| Credited by Jengacat | reokov (ROM reads, testing), Gekido & RayTheSavage (RH850 ROMs/FastECU), the RomRaider forum | `definitions/README.md#credits` |
| **dschultz** (Dale Schultz, RomRaider developer) | 2014 first SH72543 (LV9N001D, 2015 CDN WRX) dump + integer-unit `rom_def-v0.xml`, which jrcrispy2 mirrored in `Resources/` | https://www.romraider.com/forum/viewtopic.php?f=34&t=10538 |
| ilarson007 | 2017 USDM WRX 6MT LF79100P read posted to RomRaider (2017) | https://www.romraider.com/forum/viewtopic.php?f=8&t=13605 |

## Gaps the authors stated → what our work covers
| Jengacat's stated gap | Our evidence | Fit |
|---|---|---|
| DTC Fail-Safe bit: "what that request limits isn't decoded yet" (README) | `can_diag.md` §3: fail-safe masks collapse into RAM `0xFFF893A0` bit0/bit1 (setters `0x08F61C`/`0x08FA2E`), ~14 readers in limp-home/rev-limit block `0x0D45B6`–`0x0D4D7A`, + `0x121304` → `0x128DE4` | **Direct, partial**: where it goes is traced; what each consumer limits is still Medium confidence |
| Base Timing (EGR Active, TGV Closed): "that the switching module is EGR is inferred"; README says the four maps are blended by EGR rate | `egr_timing_path.md`: selector `FUN_000D1924` keyed on `0xFFF8ADD1` bit7 from EGR-rate model `FUN_0010A02C`; EGR Enable `0x037C0A` b5 is an input there | **Direct**: confirms the EGR model drives selection for LF79103P (and points to a possible flag-select vs blend detail to check) |
| "EGR active request … when the request is active is not known" (BASE def) | Same trace: EGR-active = threshold AND `0xFFF8ADCF` b0; EGR-permitted `0xFFF8ADD2` b6 is gated by EGR Enable | Partial |
| 94 "inferred" items in `FA20DIT_BASE`; "nothing validated on a running engine" | Not addressed (static analysis only). Matt's datalogs could later help | Gap remains |
| jrcrispy2 | Stated no gaps; the repo is a raw starting kit | Our Findings are the first real write-up in that tree |

Lower value to Jengacat (who already places every table from code and runs ROMs in an emulator): the memory map,
the 10,528-function catalog, and REA headerless SuperH support (`mago0/rea` `sh2a-headerless`). They are a free,
reproducible tool chain for others, not new facts for the defs. The table map (`LF79103P_table_map.*`) is derived
from Jengacat's defs, so it gives nothing back to them.
