# LF79103P — Strings

This is raw automotive firmware: almost no human-readable text. An ASCII scan (printable runs ≥ 5 bytes)
returns 18,829 hits, but the overwhelming majority are coincidental byte runs inside 3D map / axis data,
not real strings. The full dump is in `data/strings.csv` (offset, string). The only meaningful strings:

| Offset | String | Meaning | Confidence |
|---|---|---|---|
| `0x037C51` | `LF79103P` | **Calibration ID** (preceded by `U@`, followed by `80 00 00 00`) — occurs once in the image | Confirmed |
| `0x037C5D` | `2.0 TURBO` (space-padded) | Engine/model tag immediately after the CAL ID | Confirmed |
| `0x1CE98C` | `Copyright 1999 Hitachi,Ltd.Ho7058 Operating System, Version 1.0.00.000` | **OS banner** — proves a Hitachi ECU running the Ho7058 OS (not Denso) | Confirmed |

## Not strings (documented so they aren't mistaken for findings)

| Offset | Bytes | Reality |
|---|---|---|
| `0x013ECD`, `0x0194C8` | `;;@Can` | Coincidental printable bytes inside calibration map data — **not** a CAN string or label. Surrounding bytes (`__Y[iu`, `3JVl`, etc.) are the same map-data noise |

There are **no** VIN, part-number, UDS service, ASCII DTC, or build-path strings in the clear. DTC
identity (P0400, P0403, …) lives as numeric codes in the DTC-enable bitmap at `0x4CA70`, not as text —
see `FINDINGS.md` §2 and `can_diag.md`.
