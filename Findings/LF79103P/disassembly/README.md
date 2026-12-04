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

## EGR-timing-path pass (egr_timing_path.md)
| File | Range | What |
|---|---|---|
| `egr_timing_selection_tree.asm` | `0xD198C`–`0xD1A02` | Selector's EGR-active/off + TGV descriptor-choice tree |
| `egr_state_enable_read.asm` | `0x108D8A`–`0x108F24` | EGR Enable (0x37C0A bit5) captured as input; `0xFFF8ADCF` bit0 set |
| `egr_active_hysteresis_10a4d4.asm` | `0x10A4D4`–`0x10A52A` | Hysteresis gate: EGR-active = threshold AND `0xFFF8ADCF` bit0 |
| `egr_state_reset_block.asm` | `0x109C50`–`0x109CD4` | Mass-clear of EGR runtime state (incl. EGR-active bit7) |
| `egr_permitted_10922c.asm` | `0x10922C`–`0x109290` | EGR-permitted (0xFFF8ADD2 bit6) from EGR Enable bit5 |

## RCAN-TL1 pass (rcan_registers.md)
| File | Range | What |
|---|---|---|
| `rcan_a_init_3eb8.asm` | `0x3EB8`–`0x4004` | RCAN_A init: MCR reset request, mailbox clear loop, flag clears, release reset, IMR unmask |
| `rcan_mailbox_config_3cd0.asm` | `0x3CD0`–`0x3EBE` | Mailbox configuration from the 8-byte-per-mailbox table (ROM default `0x426C`) |
| `rcan_tx_7e8_response_7c6.asm` | `0x7C6`–`0x830` | Queue an 8-byte response in MB26 (ID `0x7E8`), TXPR1 = bit 26 |
| `rcan_rx_poll_614.asm` | `0x614`–`0x6FC` | Polled receive: IRR1, RXPR1 bit4 (MB20), copy data |
| `rcan_os_helpers_1d2620.asm` | `0x1D2620`–`0x1D26BE` | Band-B OS helpers: channel-A reset request, TEC/REC of channel A and B |

The tail of a range may decode as garbage where it runs into a literal pool (see note above).
