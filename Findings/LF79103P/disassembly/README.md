# Disassembly listings (Capstone 6, SH-2A big-endian)

Independently produced with `tools/shdis.py` from the stock image (SHA-256
`815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab`). No commercial disassembler used.
Each file covers one region of interest; regenerate any of them with
`ROM=<bin> python3 ../tools/shdis.py <start> <end>`.

| File | Range | What |
|---|---|---|
| `reset_startup.asm` | `0xE8`–`0x290` | Power-on reset entry: clock/bus init, SR/VBR/GBR, calls, jump to main |
| `main_entry.asm` | `0xCA0`–`0xF00` | Start of `main` |
| `base_timing_selector.asm` | `0xD1924`–`0xD1B60` | Base-timing map selector (EGR/TGV/pedal) |
| `egr_gate_10a02c.asm` | `0x10A02C`–`0x10A260` | EGR rate / gate computation |
| `failsafe_bit0_setter.asm` | `0x8F560`–`0x8F6D0` | Sets `0xFFF893A0` bit0 from DTC status×mask |
| `failsafe_bit1_setter.asm` | `0x8F9C0`–`0x8FAE4` | Sets `0xFFF893A0` bit1 |
| `failsafe_reader_121304.asm` | `0x121304`–`0x121400` | Reads the shared fail-safe flag |

Note: `shdis.py` is a linear sweep; where a range runs past a function into its constant/literal pool the
tail decodes as `.word`/garbage, which is expected. Trust the code up to the first such pool.
