#!/usr/bin/env python3
"""Re-check every address claim in FINDINGS.md against the stock LF79103P image.

Usage:  python3 verify_findings.py [path/to/2017_WRX_FA20DIT_6MTread_image.bin]
Read-only: the image is never modified. Exits non-zero if any check fails.
"""
import hashlib, struct, sys

path = sys.argv[1] if len(sys.argv) > 1 else "2017_WRX_FA20DIT_6MTread_image.bin"
b = open(path, "rb").read()
fails = 0

def check(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails += 1

u16 = lambda a: struct.unpack(">H", b[a:a + 2])[0]
u32 = lambda a: struct.unpack(">I", b[a:a + 4])[0]

def movi20_sites(target):
    """SH-2A MOVI20 #imm20,Rn: 0000nnnniiii0000 iiiiiiiiiiiiiiii (sign-extended)."""
    hi, lo, out = (target >> 16) & 0xF, target & 0xFFFF, []
    for i in range(0, len(b) - 3, 2):
        w1, w2 = struct.unpack(">HH", b[i:i + 4])
        if (w1 & 0xF00F) == 0 and ((w1 >> 4) & 0xF) == hi and w2 == lo:
            out.append(i)
    return out

# 1. Identity
check(len(b) == 2097152, "image is 2 MiB (2,097,152 bytes)")
check(hashlib.sha256(b).hexdigest() == "815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab", "SHA-256 matches the stock read")
check(b[0x37C51:0x37C59] == b"LF79103P" and b.count(b"LF79103P") == 1, "CAL ID LF79103P at 0x037C51, unique")
check(b[0x37C5D:0x37C66] == b"2.0 TURBO", "'2.0 TURBO' follows the CAL ID")
check(b[0x1CE98C:].startswith(b"Copyright 1999 Hitachi,Ltd.Ho7058 Operating System"), "Hitachi Ho7058 OS banner at 0x1CE98C")

# 2. EGR DTC / switch bits
FS = 0x16880
check(b[0x4CA82] & 0x10 != 0, "P0400 Enabled bit set (0x4CA82 & 0x10)")
check(b[0x4CAC8] & 0x04 == 0, "P0403 Enabled bit clear (0x4CAC8 & 0x04)")
check(b[0x4CA82 + FS] & 0x10 != 0, "P0400 Fail-Safe bit set (0x63302 & 0x10)")
check(b[0x4CAC8 + FS] & 0x04 != 0, "P0403 Fail-Safe bit set (0x63348 & 0x04)")
check(b[0x37C0A] & 0x20 != 0, "EGR Enable switch set (0x037C0A bit 5)")
check(b[0x1071E] & 0x01 != 0, "Pedal-Released Tables Enable set (0x01071E bit 0)")
lit = struct.pack(">I", 0x4CA70)
check(sum(1 for j in range(0, len(b), 4) if b[j:j + 4] == lit) == 33, "33 aligned big-endian literals point at DTC-enable base 0x4CA70")
check(b.count(struct.pack(">I", 0x632F0)) == 1 and u32(0x8F434) == 0x632F0, "Fail-Safe mask base 0x632F0 is referenced once, from literal 0x8F434")

# 3. The 21 FA20DIT_BASE-inherited tables: table descriptors + code refs.
# Descriptor layout (big-endian): 3D = [ny<<24][Y axis][nx<<24][X axis][data]; 2D = [n<<24][axis][data]
desc3d = {  # descriptor addr: (data, xaxis, yaxis, nx, ny, MOVI20 site loading the descriptor into r4)
    0x65B78: (0x102CC, 0x105BE, 0x10592, 16, 22, 0xD19BA),  # Base Timing (EGR Active, TGV Open)
    0x65B8C: (0x1042C, 0x105BE, 0x10592, 16, 22, 0xD19AE),  # Base Timing (EGR Active, TGV Closed)
    0x65BA0: (0x1000C, 0x105BE, 0x10592, 16, 22, 0xD19D6),  # Base Timing (EGR Off, TGV Open)
    0x65BB4: (0x1016C, 0x105BE, 0x10592, 16, 22, 0xD19CA),  # Base Timing (EGR Off, TGV Closed)
    0x65A9C: (0x10EA6, 0x10DD2, 0x10DB2, 16, 16, 0xD16A6),  # Spark Comp Event Start Value (Alt)
    0x65AB0: (0x110A6, 0x10DD2, 0x10DB2, 16, 16, 0xD16B2),  # Spark Comp Event Start Value
    0x65AC4: (0x112A6, 0x10DD2, 0x10DB2, 16, 16, 0xD16D8),  # Spark Comp Event Initial Hold (Alt)
    0x65AD8: (0x114A6, 0x10DD2, 0x10DB2, 16, 16, 0xD16E4),  # Spark Comp Event Initial Hold
    0x65AEC: (0x116A6, 0x10DD2, 0x10DB2, 16, 16, 0xD1644),  # Spark Comp Event Decay Step (Alt)
    0x65B00: (0x118A6, 0x10DD2, 0x10DB2, 16, 16, 0xD1652),  # Spark Comp Event Decay Step
}
for d, (data, xa, ya, nx, ny, site) in desc3d.items():
    ok = (b[d] == ny and u32(d + 4) == ya and b[d + 8] == nx and u32(d + 12) == xa and u32(d + 16) == data)
    check(ok, f"3D descriptor {d:#x}: {nx}x{ny}, X={xa:#x}, Y={ya:#x}, data={data:#x}")
    check(site in movi20_sites(d), f"  code ref: MOVI20 #{d:#x},r4 at {site:#x}")
desc2d = {  # descriptor addr: (data, axis, n, MOVI20 site)
    0x65A6C: (0x10732, 0x10722, 16, 0xD1272),  # Full-Load Reference Torque IAT Factor
    0x65A90: (0x10E86, 0x10E66, 16, 0xD1574),  # Spark Compensation Event Hold Time
    0x65C70: (0x10E46, 0x10E26, 16, 0xD20D8),  # Torque Delay
    0x65CC0: (0x107E8, 0x107D8, 16, 0xD2440),  # Throttle Air Spark Compensation Limit
    0x65CCC: (0x107E8, 0x107D8, 16, 0xD24E0),  # (same table, second descriptor)
    0x6BA50: (0x107E8, 0x107D8, 16, 0x18B984), # (same table, third descriptor)
}
for d, (data, ax, n, site) in desc2d.items():
    ok = b[d] == n and u32(d + 4) == ax and u32(d + 8) == data
    check(ok, f"2D descriptor {d:#x}: n={n}, axis={ax:#x}, data={data:#x}")
    check(site in movi20_sites(d), f"  code ref: MOVI20 #{d:#x},r4 at {site:#x}")
scalars = {0x1076A: 0xD039E, 0x107CC: 0xD0B7C, 0x107CE: 0xD0AFA, 0x107D0: 0xD0B40,
           0x107D2: 0xD0B26, 0x107D4: 0xD0B18, 0x1071E: 0xD2A4A}
for a, site in scalars.items():
    check(site in movi20_sites(a), f"1D/switch {a:#x} loaded by MOVI20 at {site:#x}")

rpm = [u16(0x10592 + 2 * i) for i in range(22)]
load = [u16(0x105BE + 2 * i) for i in range(16)]
check([round(r * 0.1953125) for r in rpm] == list(range(400, 8801, 400)), "Base Timing RPM axis 0x10592 = 400..8800 step 400")
check(all(x < y for x, y in zip(load, load[1:])), "Base Timing load axis 0x105BE strictly increasing")

# 4. Validation assertions (CAMPAIGN.md section 4.1). Instruction bytes that the emulator evidence
#    (emu/specs/*.spec) depends on; decodes agree in Ghidra SLEIGH and Capstone (tools/cross_decode.py).
def words(a, hexstr):
    return b[a:a + len(hexstr) // 2].hex() == hexstr

# BASETIMING / D-60 (emu/specs/basetiming_d60.spec)
check(words(0x10A33C, "ee01"), "BASETIMING: 0x10A33C mov #1,r14 (permitted = 1)")
check(words(0x10A33E, "3cf140a7"), "BASETIMING: 0x10A33E mov.b @(167,r15),r12 (model arg n22 = FFF99846 bit1)")
check(words(0x10A348, "a0a8") and 0x10A348 + 4 + 2 * 0xA8 == 0x10A49C, "BASETIMING: 0x10A348 bra 0x10A49C (bypass keeps r14 = 1)")
check(words(0x10A3BE, "3cf1405b"), "BASETIMING: 0x10A3BE mov.b @(91,r15),r12 (model arg n3 = EGR Enable)")
check(words(0x10A3C4, "8d69") and 0x10A3C4 + 4 + 2 * 0x69 == 0x10A49A, "BASETIMING: 0x10A3C4 bt/s 0x10A49A (n3 == 0 -> permitted = 0)")
check(words(0x10A49A, "ee00"), "BASETIMING: 0x10A49A mov #0,r14 (permitted = 0)")
check(words(0x108F10, "3b092000"), "BASETIMING: 0x108F10 bst.b #0,@(0,r11) (permit -> FFF8ADCF bit0)")
check(words(0x109150, "3e792000"), "BASETIMING: 0x109150 bst.b #7,@(0,r14) (EGR active -> FFF8ADD1 bit7)")
check(words(0xD2A36, "0680add1"), "BASETIMING: 0xD2A36 movi20 #0xFFF8ADD1,r6 (base-timing caller reads EGR active)")
check(b[0x350C0] == 6 and b[0x350C1] == 38, "BASETIMING: EGR active hysteresis 0x350C0 = 6, threshold 0x350C1 = 38")
check(b[0x34931] == 0x80, "BASETIMING: model gate constant 0x34931 = 0x80 (compared at 0x10A3A6)")

# FAILSAFE / U-06 (emu/specs/failsafe_u06.spec)
check(words(0x8F810, "32091000"), "FAILSAFE: 0x8F810 bset.b #0,@(0,r2) (FFF892DA bit0)")
check(words(0x8F86A, "32191000"), "FAILSAFE: 0x8F86A bset.b #1,@(0,r2) (FFF892DA bit1)")
check(words(0x8F8FE, "32391000"), "FAILSAFE: 0x8F8FE bset.b #3,@(0,r2) (FFF892DA bit3; no bit2 setter)")
check(u32(0x8E914) == 0xFFF99809, "FAILSAFE: evaluator entry gate literal 0x8E914 = FFF99809 (bit3 tested at 0x8E7EE)")
check(all(u16(a) == 0x7A00 for a in (0x107D0, 0x107D2, 0x107D4)), "FAILSAFE: limits 0x107D0/0x107D2/0x107D4 = 0x7A00 (31232 = 6100 rpm)")
check(u16(0x107CC) == 0x200 and u16(0x107CE) == 0x400, "FAILSAFE: hysteresis 0x107CC = 512 (100 rpm), idle margin 0x107CE = 1024 (200 rpm)")

# CAM 1x/2x flag writer (emu/specs/cam_1x2x_flag.spec)
check(words(0x120C46, "3a792007"), "CAM: 0x120C46 bst.b #7,@(7,r10) writes FFF8AE6E bit7 (r10 = 0xFFF8AE67)")
check(words(0x120C02, "3a692007"), "CAM: 0x120C02 bst.b #6,@(7,r10) writes FFF8AE6E bit6")
check(b[0x69BD4] == 4 and u32(0x69BD8) == 0x3EFEA and u32(0x69BDC) == 0x3F00A,
      "CAM: latch lookup descriptor 0x69BD4: 4 points, axis 0x3EFEA, data 0x3F00A (undefined table)")

# FUEL_ROLE aggregator output and final hop (emu/specs/fuel_role_d34.spec)
check(words(0xD605C, "420b6711"), "FUEL_ROLE: 0xD605C jsr @r2; delay slot mov.w @r1,r7 (warm-up FFF8B69C into the aggregator)")
check(words(0xD43B2, "2251"), "FUEL_ROLE: 0xD43B2 mov.w r5,@r2 (aggregator total -> FFF8B5D0)")
check(words(0xE3C3A, "a0032562"), "FUEL_ROLE: 0xE3C3A bra; delay slot mov.l r6,@r5 (pulse -> FFF8C770, low half = logger FFF8C772)")

# SCALE255 (emu/specs/scale255_d23_d24.spec and scale255_split.spec)
check(words(0xD84DC, "2e808080"), "SCALE255: 0xD84DC = 0x2E808080, near 1/(255 * 2^26), is a composite scale, not a per-table attribution")
check(words(0xD7F6C, "2b808080"), "SCALE255: 0xD7F6C = 0x2B808080, near 1/(255 * 2^32), is a composite scale, not a per-table attribution")
check(u32(0x65F1C + 16) == 0x12A52 and u32(0x65F30 + 16) == 0x12AE2 and b[0x12A52] == 255 and b[0x12AE2] == 255,
      "SCALE255: RPM-mult blend tables 0x65F1C (data 0x12A52) / 0x65F30 (data 0x12AE2), first cell 255")

check(words(0xD8210, "6eabe6ff3e678f0421d00e00ffffa0030009051000003e5c"),
      "SCALE255: closed blend weight min(65536-w,65535) saturates at w=0; separate >>16 terms give 254 for equal 255 cells")
# CAM blends and 1x/2x flag test (emu/specs/cam_blends_d09_d16.spec)
check(words(0x16203C, "48f0"), "CAM: cam-target parent starts at 0x16203C (movmu.l r8,@-r15)")
check(0x16203C in {int(l.split(",")[0], 16) for l in open(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "data", "functions.csv")) if l[:2] == "0x"},
      "CAM: 0x16203C (cam-target parent, added from harness evidence) is catalogued in data/functions.csv")
check(words(0x1623AC, "d4c66040c8800139") and u32(0x1626C8) == 0xFFF8AE6E,
      "CAM: 0x1623AC mov.l ->FFF8AE6E; mov.b @r4,r0; tst #0x80,r0; movrt r1 (1x/2x flag as a boolean)")

# EGRREQ / U-03 multiplier consumer (emu/specs/egrreq_multiplier_u03.spec)
check(b[0x68F00] == 16 and b[0x68F08] == 16 and u32(0x68F04) == 0x35256
      and u32(0x68F0C) == 0x35276 and u32(0x68F10) == 0x35156,
      "EGRREQ: descriptor 0x68F00 is 16x16, Y 0x35256 / X 0x35276 / data 0x35156")
check(b[0x35156:0x35256].count(255) == 244 and b[0x3517C] == 114 and b[0x3518A] == 203,
      "EGRREQ: stock table has 244 cells at 255 and 12 lower cells; selected minimum 114 / maximum non-255 203")
check(words(0x109AEA, "04608f0002011b307218420b655d"),
      "EGRREQ: lookup 0x1B3018 of descriptor 0x68F00; Y unsigned r5 / X unsigned r4")
check(u16(0x35154) == 500 and b[0x352B2] == 64 and u32(0x109C24) == 0x35154 and u32(0x109C2C) == 0x352B2,
      "EGRREQ: consumer threshold 500 and downward slew step 64")
check(words(0x109B3C, "654c35278b02") and words(0x109BFA, "8412660352f72260") and words(0x109C16, "301140028014"),
      "EGRREQ: mode 0 selects max(table, previous - step), outputs FFF85212 and updates previous FFF85214")
check(words(0x108FC6, "0d80b05e") and words(0x108FCC, "c840") and words(0x108FD6, "c820")
      and words(0x109000, "0201109b72dc"),
      "EGRREQ: caller tests FFF8B05E bits 6 and 5, then calls FUN_00109ADC")
check(words(0x1092D4, "f982") and words(0x1092DC, "f982") and words(0x1092E2, "f982"),
      "EGRREQ: downstream FUN_00109298 multiplies the three byte factors")
# EGRREQ normalization and input identities (egrreq_multiplier_u03.spec)
check(words(0x109600, "020000ff000b2420"),
      "EGRREQ normalization: FUN_00109600 writes companion FFF8ADD5 = 255 through its output")
check(u32(0x1093C0) == 0x32CE68CC and u32(0x1093C4) == 0x3ECC0000 and u32(0x1093C8) == 0x44200000,
      "EGRREQ normalization: shared K 0x32CE68CC, clamp 0.3984375 and output scale 640")
check(u32(0xB0658) == 0xFFF88DEE and u32(0xB0664) == 0xFFF88FF0
      and u32(0xB066C) == 0x6FD0 and u32(0xB0670) == 0xFFF88FE8 and words(0xB0564, "3408"),
      "EGRREQ input: FFF88FE8 is signed-saturated current pedal minus history at FFF88FF2")
check(u32(0xAFD60) == 0xFFF88FF0 and u32(0xAFD64) == 0xFFF88DEE
      and words(0xAFB26, "60618161") and words(0xAFB2C, "62b12621"),
      "EGRREQ input: pedal history shifts FFF88FF2 <- FFF88FF0 <- FFF88DEE")
check(u32(0x8C808) == 0xFFF889F2 and u32(0x8C7CC) == 0xFFF88DD8
      and words(0x8C736, "05f0b000345ce0054494"),
      "EGRREQ input: temperature byte converted by (byte * 2048 - 20480) / 5 before saturation")
check(u32(0x8E018) == 0xFFF8B5CC and u32(0x8E01C) == 0xFFF88DCA
      and u32(0x8E038) == 0xFFF88DCC and words(0x8DDFA, "3ed8"),
      "EGRREQ input: FFF88DCC is a gated positive difference FFF88DCA - FFF8B5CC")
check(words(0x11EB32, "e204000b2720") and words(0x11EB38, "e200000b2720") and words(0x11EB3E, "e202000b2720"),
      "EGRREQ input: encoded FFF8AE59 producer outputs only 0, 2 or 4")
check(u32(0x8CCB4) == 0xFFF8D56C and u32(0x8CD44) == 0xFFF8CD0E and words(0x8CC28, "62612821"),
      "EGRREQ input: non-reset speed channel copies FFF8CD0E to FFF8D56C")
# EGRREQ / U-03 request flag FFF8B05E bit5 (emu/specs/egrreq_u03.spec)
check(words(0x146C04, "3c592000"), "EGRREQ: 0x146C04 bst.b #5,@(0,r12) sets FFF8B05E bit5 (FUN_001469C0, from FUN_00146F50)")
check(words(0x146880, "0680b05c") and words(0x14688C, "36590002"),
      "EGRREQ: FUN_00146880 movi20 #0xFFF8B05C,r6; 0x14688C bclr.b #5,@(2,r6) clears FFF8B05E bit5")
check(u16(0x35E40) == 0xA3D and b[0x35E60] == 217 and b[0x35E68] == 40,
      "EGRREQ: stock lookups 0x6A7C4 = 0xA3D, band 0x6A7DC..0x6A7D0 = 40..217 (first cells)")

# BASETIMING caveat 3: task gates
check(words(0x1E25A8, "3e792000"), "BASETIMING gate: 0x1E25A8 bst.b #7,@(0,r14) sets FFF8938A bit7 (FUN_001E2564)")
check(words(0x8BA20, "31691000") and words(0x8BA70, "31690000"),
      "BASETIMING gate: 0x8BA20 bset.b #6 / 0x8BA70 bclr.b #6 on FFF892DB (FUN_0008B9C4)")

# Writer audit: the fragment proves its real helper/store sequence, not whole-task reachability.
check(u32(0x1E268C) == 0xFFF8938A and u32(0x1E2690) == 0x6E04
      and u32(0x1E2694) == 0x632EE and u32(0x1E2698) == 0x632EC and u32(0x1E269C) == 0xFFF8D424
      and u32(0x1E2668) == 0xFFE7FFFF and words(0x1E259E, "410b6623026a22d987083e792000"),
      "WRITER AUDIT: task fragment reads real input/calibration, calls 6E04 and assigns FFF8938A.bit7 at 1E25A8")
check(u16(0x632EC) == 0xFFFF and u16(0x632EE) == 0x400,
      "WRITER AUDIT: 938A bit7 asserts at raw FFFF, holds at FBFF, clears below FBFF; not a physical operating-state claim")
# Integrity checks run by the firmware (emu/specs/checksum_proof.spec, emu/gen_checksum_proof.py)
check(words(0xC54, "d60d3261900005005555"), "CHECKSUM: 0xC54 boot marker check: mov.l ->0x6000; movu.w @r6,r2; movi20 #0x5555,r5")
check(u32(0xC8C) == 0x6000 and u32(0xC90) == 0x1FFFF2 and u32(0xC94) == 0x6C and u32(0xC98) == 0x6010 and u32(0xC9C) == 0xFFF99819,
      "CHECKSUM: boot check literals 0x6000 (0x5555), 0x1FFFF2 (0xAAAA), 0x006C == 0x6010, flag FFF99819")
check(words(0xC7A, "d20832190000006bd20632191000006b"), "CHECKSUM: 0xC7C bclr.b #1 (pass) / 0xC84 bset.b #1 (fail) on FFF99819")
check(u16(0x6000) == 0x5555 and u16(0x1FFFF2) == 0xAAAA and u16(0x6C) == u16(0x6010), "CHECKSUM: stock markers hold")
check(words(0x3582, "a002e6006245362c34528bfb067b"), "CHECKSUM: 0x3582 word-sum loop r6 += @r4+ while r4 < r5; rtv/n r6")
check(words(0x31D0, "0501200004006000b1d30009660d05005aa536508b0d"),
      "CHECKSUM: 0x31D0 RoutineControl: sum(0x6000, 0x200000) via bsr 0x3582; extu.w; == 0x5AA5")
check(u16(0x1FFFE0) == 0x5AA5 and u16(0x1FFFE2) == 0x5AA5 and u32(0xA4DB4) == 0x1FFFE0 and u32(0xA4DB8) == 0x1FFFE2,
      "CHECKSUM: background check FUN_000A4C0C loads expected-sum words 0x1FFFE0/0x1FFFE2 (both 0x5AA5)")

# EGR-delete protection analysis (emu/specs/egr_delete_protections.spec)
check(u32(0x8E954) == 0xFFF81360 and u32(0x8EB54) == 0x4CA70
      and u32(0x8F434) == 0x632F0 and u32(0x8F438) == 0xFFF81360,
      "EGR protections: current-status, Enabled and Fail-Safe bitmap bases are distinct")
check(words(0x8EAAE, "31493012") and words(0x8EAB4, "35790000") and words(0x8EABC, "35791000"),
      "EGR protections: P0400 current-status offset 0x12 bit4 directly drives FFF891B8 bit7")
check(words(0x8EA42, "e058067c021c2629876a"),
      "EGR protections: offset 0x58 bit2 (P0403) is Enabled AND current-status in the inhibit group")
check(words(0x8F584, "e058064c025c26288b4a"),
      "EGR protections: shared flag includes offset 0x58 through Fail-Safe AND current-status")
check(u32(0x8F6C8) == 0xFFF893A0 and words(0x8F61C, "32090000") and words(0x8F626, "32091000"),
      "EGR protections: shared mask result clears/sets FFF893A0 bit0")
check(words(0x108DD8, "6040c8800b39"),
      "EGR protections: task extracts FFF891B8 bit7 for model p22 (stack argument n17)")
# EGR gate selector 0x37C0B bit6 (emu/specs/egr_gate_selector.spec)
check(words(0x108CEA, "0e307c0a") and words(0x108D7A, "84e1c840"),
      "EGR gate selector: caller reads 0x37C0B bit6 from 0x37C0A + 1")
check(words(0x10A388, "84f3") and words(0x10A38C, "8d02"),
      "EGR gate selector: clear selector bypasses the load condition at 0x10A388")
check(b[0x3511C] == 250 and b[0x34930] == 5 and u32(0x10A328) == 0x34922 and u32(0x10A32C) == 0x3511C,
      "EGR gate selector: stock load upper bound 250; held hysteresis 5")
check(words(0x10A1E4, "01805226") and words(0x10A210, "32e18000") and words(0x10A216, "36270639"),
      "EGR gate selector: FFF85226 selects held threshold; unsigned load cmp/gt then movrt is inclusive")
check(words(0x10A4B2, "60638082"),
      "EGR gate selector: load comparator r6 stored to FFF85226")
# EGRVSS / D-17 (emu/specs/egrvss_d17.spec)
check(b[0x35286:0x35288] == bytes([2, 1]), "EGRVSS: stock minimum 0x35286 = 2, hysteresis 0x35287 = 1")
check(words(0x108E30, "02909835") and words(0x108E34, "3e218000") and words(0x108E38, "2fe6"),
      "EGRVSS: caller loads unsigned FFF99835 and pushes vehicle speed at 0x108E38")
check(words(0x10A302, "0c80522c") and words(0x10A30A, "08305286"),
      "EGRVSS: speed latch FFF8522C and calibration 0x35286 read in permit model")
check(words(0x10A314, "3e02") and words(0x10A31E, "3e08") and words(0x10A330, "32818000") and words(0x10A336, "3e23"),
      "EGRVSS: held threshold subtracts hysteresis with zero floor; fresh threshold is unsigned; speed cmp/ge")
check(words(0x10A4A2, "08805224") and words(0x10A4C8, "60238088"),
      "EGRVSS: comparator r2 stored to FFF8522C (FFF85224 + 8)")
# EGR-enable permit and FFF893A0 bit0 path (emu/specs/egr_permit.spec, emu/specs/failsafe_bit0_path.spec)
check(b[0x37C0B] & 0x40 != 0, "EGR permit: 0x37C0B bit6 set in stock (permit p3: adds FFF8ABB6 <= 0xFA; not a second enable)")
check(words(0x12133A, "38092002"), "FAILSAFE bit0: 0x12133A bst.b #0,@(2,r8) stores FUN_00128DE4 output to FFF8919E bit0")

# CVN / CRC-16 computed at start-up (CVN_NOTE.md, tools/write_pipeline/cvn.py); not stored in the image
check(u32(0x1E0920) == 0x78C0C and words(0x1E072C, "d27c424b"),
      "CVN: 0x1E072C mov.l ->0x1E0920 (=0x78C0C); jsr/n @r2 calls the CVN/CRC routine")
check(words(0x78C0C, "4ef0") and words(0x78C16, "b026") and words(0x78C20, "b055") and words(0x78C2C, "b089") and words(0x78C3C, "b081"),
      "CVN: FUN_00078C0C movmu.l; bsr 0x78C66 (CRC), bsr 0x78CCE (derived), 2x bsr 0x78D42 (CVN halves)")
check(u32(0x78E4C) == 0x64F30 and u32(0x78E50) == 0x10000 and u32(0x78E58) == 0x1FFFE0 and u32(0x78E54) == 0xFFF806D0
      and u32(0x78E5C) == 0xFFF806D2 and u32(0x78E64) == 0xFFF892E4,
      "CVN: halves 0x10000-0x64F30 -> FFF806D0 and 0x64F30-0x1FFFE0 -> FFF806D2; combined -> FFF892E4")
check(words(0x78D42, "61536245662d6263e5f1425c4620226b6623a00965436255326c662d6263e4f1424c4620226b662335128bf4067b"),
      "CVN: 0x78D42 acc = rotl1(w0); acc = rotl1(w + acc) per word while r5 < end; rtv/n")
check(u32(0x78E68) == 0x6014 and u32(0x78E6C) == 0x1FFFF2 and u32(0x78E70) == 0x6080 and u32(0x78E74) == 0xFFF8065A
      and words(0x78C7A, "0b001021") and words(0x78C82, "d27b32e68902722232e6"),
      "CRC: 0x78C66 CRC-16 poly 0x1021 over 0x6014-0x1FFFF1 skipping 0x6080-0x60A1 -> FFF8065A")
check(words(0xBDB1C, "60238806") and words(0xBDB28, "d18931093000") and u32(0xBDD50) == 0xFFF8065E
      and u32(0xBDD58) == 0xFFF806D0 and u32(0xBDD5C) == 0xFFF806D2,
      "CVN: mode 09 InfoType 06 (0xBDB1E cmp/eq #6) serves FFF806D0/FFF806D2 when FFF8065E bit0")

# FUEL_ROLE aggregator -> C720 link (emu/specs/fuel_role_link.spec)
check(words(0xE23D4, "000b2521"), "FUEL_ROLE: 0xE23D4 rts; slot mov.w r2,@r5 (FUN_000E2398: B6DE = B5D0 * C71C / 256 * 1.25)")
check(words(0xE241C, "2621000b"), "FUEL_ROLE: 0xE241C mov.w r2,@r6 (FUN_000E2408: B6E6 = B6DE * BA58 >> 8)")
check(words(0xE270A, "2562"), "FUEL_ROLE: 0xE270A mov.l r6,@r5 (FUN_000E24FC writes C720)")

# FILM / G-02 Transient Fuel Film Target 0x3D0A6 (emu/specs/film_g02.spec)
check(b[0x68D14] == 8 and u32(0x68D18) == 0x3D096 and b[0x68D1C] == 8 and u32(0x68D20) == 0x3D09E and u32(0x68D24) == 0x3D0A6
      and words(0x106942, "04608d14"), "FILM: descriptor 0x68D14 = 8x8, Y 0x3D096, X 0x3D09E, data 0x3D0A6; movi20 #0x68D14,r4 at 0x106942")
check(words(0x10627E, "b337") and 0x10627E + 4 + 2 * 0x337 == 0x1068F0, "FILM: 0x10627E bsr FUN_001068F0 (target reader, from task body FUN_001060E0)")
check(words(0x106962, "0280513e") and words(0x10696C, "3608") and u32(0x106B3C) == 0xFFF8513C and words(0x106B2E, "8141"),
      "FILM: 0x106962 movi20 #0xFFF8513E (previous target); 0x10696C sub r0,r6 (target - previous); 0x106B2E previous <- target")
check(words(0x1069D4, "01202bde") and u16(0x22BDE) == 2918 and words(0x106A00, "000004ff") and words(0x106A24, "0000199a")
      and u16(0x3D090) == 1024, "FILM: increment scale Injector Scaling 0x22BDE = 2918, /0x4FF, x 0x3D090 (undefined) = 1024, /0x199A")
check(u32(0x105C70) == 0xFFF85104 and words(0x105A90, "32519008321c") and words(0x105B66, "2b6e") and words(0x105B6E, "4229"),
      "FILM: FUN_00105A0C P[i] (FFF85114) + increment (0x105A94 add r1,r2); injected cylinders x k >> 16 (0x105B66 mulu.w, shlr16)")
check(words(0x1052FE, "000003004e80622d") and words(0x105306, "3e2c")
      and u32(0x68BBC) == 0x3CFAB and u32(0x68BC4) == 0x3CFB3 and u32(0x68BC8) == 0x3CFBB and u32(0x68BD4) == 0x3D00B and u32(0x68BE0) == 0x3CFFB,
      "FILM: decay k = coolant (0x3D00B / 0x3CFFB) * (0x300 + 3D 0x3CFBB) at 0x1052FE-0x105306 (FUN_001052B4 -> FFF8B8DA)")
check(all(x == 241 for x in b[0x3CFBB:0x3CFFB]) and all(x == 64 for x in b[0x3CFFB:0x3D01B]),
      "FILM: stock decay tables 0x3CFBB = 241 and 0x3CFFB / 0x3D00B = 64 -> k = 0xFC40 (0.9853 per injection)")
check(all(u16(0x3D070 + 2 * i) == 0x8000 for i in range(16)), "FILM: Film Term Lower Limit 0x3D070 = 0x8000 everywhere (fuel never removed)")
check(words(0x105D38, "326c"), "FILM: 0x105D38 add r6,r2 (FUN_00105D28: film + other transient term -> FFF8C8A4)")
check(words(0xD7402, "0b80c8a42fb6") and words(0xD7440, "02010e2572fc"),
      "FILM: 0xD7402 movi20 #0xFFF8C8A4,r11; mov.l r11,@-r15 -> argument of FUN_000E24FC (movi20s 0xE2500 + -4 at 0xD7440)")
check(words(0xE266A, "325190004208326c05200000"), "FILM: 0xE266A C720 = (C8A4 << 2) + base - 0x20000 (running state; bias 4 * 0x8000)")

# FUEL_ROLE / D-34 warm-up Y axis FFF8ABB6 = engine load (emu/specs/warmup_axes.spec)
check(words(0xC76C6, "b04b") and words(0xC7702, "b0276421") and u32(0xC772C) == 0xFFF8B3E6 and u32(0xC7734) == 0xFFF8ABB6,
      "D-34: FUN_000C76B8 bsr FUN_000C7760 (writes FFF8B3E6) and bsr FUN_000C7754 with r4 = B3E6, r5 = FFF8ABB6")
check(words(0xC7754, "624de6f8426c000b2520"), "D-34: FUN_000C7754 ABB6 = B3E6 >> 8 (extu.w; shad #-8; rts; mov.b r2,@r5)")
check(words(0xC7776, "02202be2") and u16(0x22BE2) == 16000 and u32(0xC77E4) == 0x3A4CCCCC and u32(0xC77E8) == 0x3E258106
      and u32(0xC77EC) == 0x48435000 and u32(0xC77F0) == 0x3E480000 and u32(0xC77F8) == 0x43800000,
      "D-34: load = C910 / 1280 / (0x22BE2 = 16000 * 0.161625) * 200000 / (rpm * 0.1953125), x 256 (100 % = 1.293 g/rev)")
check(u32(0x12C104) == 0x44A00000 and words(0x12C0F2, "000b2422"), "D-34: FUN_0012C0B0 stores FFF8C910 = float x 1280")
check(words(0x12C11E, "023033cc32218000") and b[0x333CC] == 237 and u32(0x12C180) == 0x42480000 and u32(0x12C17C) == 0x435F0000,
      "D-34: FUN_0012C10C R = byte 0x333CC (237) + 50 = 287 J/(kg K); T = IAT byte + 223 K")
check(words(0x12C19A, "023033d03221") and b[0x333D0] == 255 and u32(0x12C248) == 0x43480000 and u32(0x12C24C) == 0x3F000000,
      "D-34: FUN_0012C190 K = 200 + 0.5 * byte 0x333D0 (255 -> 327.5) in place of R (undefined calibration)")
check(words(0x12C13E, "02202be232219000") and u32(0x12C184) == 0x32D1B717 and u32(0x12C188) == 0x447A0000
      and words(0x12BB1A, "b2c9") and 0x12BB1A + 4 + 2 * 0x2C9 == 0x12C0B0,
      "D-34: FUN_0012C10C air = VE * rpm * 0x22BE2 * 2.4414062e-8 / 2 * P / (R T) * 1000 (g/min); 0x12BB1A bsr FUN_0012C0B0 -> FFF8C910")

# PEDAL / D-62 Accelerator Pedal Scaling 0x62AA6 (emu/specs/pedal_d62.spec)
check(u32(0x72EBC) == 0x62AA6 and u32(0x72EC0) == 0x62AC6 and u32(0x72EC8) == 0x62AA6 and u32(0x72ECC) == 0x62AE6
      and b[0x72EC4] == 16 and b[0x72ED0] == 16 and b[0x62AC6:0x62AE6] == b[0x62AE6:0x62B06],
      "PEDAL: descriptors 0x72EBC (data 0x62AA6, axis 0x62AC6) and 0x72EC8 (same data, axis copy 0x62AE6 with identical values)")
check(words(0xAFC08, "d465") and words(0xAFC16, "d564410b6551") and u32(0xAFDA0) == 0x72EBC and u32(0xAFDA4) == 0x7574
      and u32(0xAFDA8) == 0xFFF88FE4 and u32(0xAFDAC) == 0xFFF88FD6,
      "PEDAL: 0xAFC18 jsr FUN_00007574(0x72EBC, sensor 1 FFF88FE4) -> FFF88FD6")
check(words(0xAFD36, "d42051f1d620410b6561") and u32(0xAFDB8) == 0x72EC8 and u32(0xAFDBC) == 0xFFF88FE2 and u32(0xAFDB4) == 0xFFF88FDC,
      "PEDAL: 0xAFD3C jsr FUN_00007574(0x72EC8, sensor 2 FFF88FE2) -> FFF88FDC (second channel, same data)")
check(words(0xAFE32, "d17036119000d273302180004680000000ff4684d5712561") and u32(0xAFFF4) == 0xFFF88FD6 and u32(0xB0008) == 0xFFF88FE6
      and u32(0xB000C) == 0xFFF89276 and u32(0xB0010) == 0xFFF8C1CE and u32(0xAFD74) == 0x76F4 and words(0xAFE5A, "2b01") and u32(0xAFD64) == 0xFFF88DEE,
      "PEDAL: 0xAFE32 FFF89276 = FD6 * FE6 / 255; FFF88DEE = min(89276, C1CE) (FUN_000076F4) stored at 0xAFE5A")
check(u32(0xCE1A0) == 0xFFF88DEE and words(0xCDFB2, "d37b6531") and words(0xCDFAA, "02010ca772a4")
      and words(0xCA6B0, "665d6c63") and words(0xCA6B4, "046052d0") and u32(0xCA78C) == 0x1B3758 and u32(0x652D0 + 16) == 0x24BEC,
      "PEDAL: FUN_000CD818 passes FFF88DEE (r5) to FUN_000CA6A4, which passes it as r6 to the Requested Torque (Drive Mode 1) lookup 0x24BEC")

# AXISSRC / D-56 Post-Start Idle Air Decay Delay (TGV Closed) 0x2E4C4 (emu/specs/axissrc_d56.spec)
check(u32(0x689A0 + 16) == 0x2E4C4 and u32(0x68964 + 16) == 0x2D824 and u32(0x689A0 + 12) == 0x2C990 and u32(0x68964 + 12) == 0x2C990
      and u32(0x689A0 + 4) == 0x2DAA4 and u32(0x68964 + 4) == 0x2DAA4,
      "D-56: descriptors 0x689A0 (D-56) and 0x68964 (sibling 0x2D824) share axes X 0x2C990 (coolant) and Y 0x2DAA4 (start type)")
check(words(0x10179E, "32f15033") and words(0x1017A2, "662d") and words(0x1017B2, "046089a0d282420b") and words(0x1017C0, "04608964d27e420b6583")
      and u32(0x1019C0) == 0x1B13B4,
      "D-56: FUN_0010152C calls both lookups with the same r6 = arg n4 (@(0x66,r15)) and r5 = r8; only the descriptor differs")
check(words(0xFFB08, "05808dd6325190002f26") and words(0xFFB12, "2f16"),
      "D-56: caller 0xFFB08 pushes word FFF88DD6 as arg n4 (then the TGV flag as n3)")
check(words(0x8C830, "d57f6651d17fa00421610500b000d17d2151") and u32(0x8CA30) == 0xFFF891B0 and u32(0x8CA34) == 0xFFF88DD6,
      "D-56: FUN_0008C814 latches FFF891B0 into FFF88DD6 on a rising edge of FFF88E6A bit3, or 0xB000 (70 C) on a sensor fault")
check(words(0x78FA8, "640d4418000000a04484") and u32(0x79190) == 0xFFF891B0 and words(0x8C754, "4408440005f0b000345ce0054494"),
      "D-56: FFF891B0 = (E70 - 0xA00) * 256 / 160 and FFF88DD4 = (E78 * 8 - 0x5000) / 5: same unit (x/409.6 - 40 C)")

# GKWH / D-66 Gear Advice Consumption Map 0x3FE0A (emu/specs/gkwh_d66.spec)
check(all(u32(d) == 0x14000000 and u32(d + 8) == 0x14000000 and u32(d + 16) == 0x3FE0A and u32(d + 4) == 0x3F95A and u32(d + 12) == 0x3F982 for d in (0x6996C, 0x69998, 0x699AC))
      and words(0x125646, "0460996c") and words(0x1257E8, "04609998") and words(0x125880, "046099ac"),
      "D-66: FUN_00125288 looks the map up three times (current gear, gear above, gear below) via descriptors 0x6996C / 0x69998 / 0x699AC")
check(u32(0x125778) == 0x46153533 and u32(0x125770) == 0x3C4CCCCC and u32(0x12576C) == 0xC3480000 and u32(0x125774) == 0x3E480000
      and u32(0x1259E0) == 0x46153533 and u32(0x1259D4) == 0x467A0000 and u32(0x1259D8) == 0x42A00000,
      "D-66: power = (torque raw * 0.0125 - 200) * rpm raw * 0.1953125 / 9549.3 (kW); torque in the other gear = P * 9549.3 / rpm, raw = T * 80 + 16000")
check(words(0x12567E, "0730f9068571") and words(0x125688, "000000c8") and words(0x1256B6, "6071") and u16(0x3F906) == 0xFFE2 and u16(0x3F908) == 3,
      "D-66: margins = current consumption * (cal 0x3F908 = 3, 0x3F906 = -30) / 200, doubled when compared (undefined calibration)")
check(min(u16(0x3FE0A + 2 * i) for i in range(400)) / 32 > 240 and max(u16(0x3FE0A + 2 * i) for i in range(400)) / 32 < 830,
      "D-66: candidate map/32 range is 240.7-821.5; shape/range plausibility is not proof of g/kWh or the absolute unit")

check(u32(0x125780) == 0x420311EB,
      "D-66: near-32 constant 32.767498 encodes the power output, not consumption; it is not a C/32 unit anchor")

# CRUISE_MAX / D-67..D-72 Cruise Maximum Speed (emu/specs/cruise_max_d67_d72.spec)
check(all(u32(d + 8) == t and u32(d + 4) == 0x4BA5C and b[d] == 16 for d, t in ((0x6B5FC, 0x4BDDC), (0x6B608, 0x4BDFC),
      (0x6B5CC, 0x4BE5C), (0x6B5D8, 0x4BE7C), (0x6B5E4, 0x4BE1C), (0x6B5F0, 0x4BE3C))),
      "CRUISE_MAX: six 2D descriptors by meter code (axis 0x4BA5C) for the six tables")
check(words(0x173176, "677c2778022924488d14656c") and words(0x17318A, "0460b5e4") and words(0x17319A, "0460b5f0")
      and words(0x1731B2, "0460b5cc") and words(0x1731C2, "0460b5d8") and words(0x1731D6, "0460b5fc") and words(0x1731E6, "0460b608"),
      "CRUISE_MAX: FUN_00173170 r7 == 0 -> km/h table; r4 (option) and r5 (alternate) pick the pair")
check(words(0x16DA84, "3a49300004293b2930020529380930030729") and words(0x16DAA2, "d37f420b66307f04") and u32(0x16DCA0) == 0xFFF8AE56,
      "CRUISE_MAX: caller 0x16DAA4 passes FFF81274 bit4 (r4), FFF8B119 bit2 (r5), code FFF8AE56 (r6), FFF8AE71 bit0 (r7) (loads at 0x16DA84)")
check(words(0x173F86, "5ef85df9") and words(0x173FD0, "67ed65dd3757"),
      "CRUISE_MAX: FUN_00173F6C cmp/gt: cruise vehicle speed (FFF8C0B6) > maximum (FFF8C0B2)")
check(u16(0x4BDFC) == 0x391F and u16(0x4BDFC + 4) == 0x4868 and u16(0x4BDDC) == 0x3900 and u16(0x4BDDC + 4) == 0x4880,
      "CRUISE_MAX: km/h table holds whole km/h (114, 145); mph table holds whole mph in km/h units (71, 90 mph)")

# ATCVT / G-19 Idle Speed Target (In Drive, AT/CVT) 0x2D33B (emu/specs/atcvt_g19.spec)
check(u32(0x68B38 + 8) == 0x2D33B and words(0x10243A, "04608b38") and words(0x102432, "644c24488d0c") and words(0x10244A, "e606426ca0012e21"),
      "G-19: FUN_00102430 looks up 0x2D33B (desc 0x68B38) only when r4 != 0, output << 6; else passes r6 through")
check(words(0xFF980, "848dc8100439") and words(0xFF99C, "420b6603"),
      "G-19: FUN_000FE91C passes r4 = FFF8ADA4 bit4 (mov.b @(13,r8); tst #0x10; movrt) to it at 0xFF99C")
check(words(0x1051F4, "644c655c666c24488f05e20125588b0126688b00e200000b2720") and words(0x100000, "d6d0361930010629")
      and u32(0x100344) == 0x2ADE4 and b[0x2ADE5] == 0x07 and words(0x10001A, "3f0930703849200d"),
      "G-19: bit4 = bit0 || (!bit2 && cal 0x2ADE5 bit1) (FUN_001051F4, stored at 0x10001E); cal 0x2ADE5 = 0x07 (undefined), bit1 set")

# VDC / D-65 VDC Torque Request Correction 0x3E58C (emu/specs/vdc_d65.spec)
check(u32(0x69AC0 + 4) == 0x3E56C and u32(0x69AC0 + 8) == 0x3E58C and words(0x1260C4, "04609ac002011af97274420b6513"),
      "D-65: FUN_00125E70 looks up 0x3E58C (desc 0x69AC0) at 0x1260CE with r5 = the torque gap")
check(words(0x125EAC, "6a1ce0144a8005002710a0093a5c") and words(0x125EBA, "24488f066ad36aec4a084a08050027103a5c"),
      "D-65: request rebuilt from a byte: p10 * 20 + 10000 (p9 set) or p2 * 16 + 10000 (no hold flags); word p1 used only when held")
check(words(0x12027E, "0e80917c") and words(0x1202AE, "84e16503") and words(0x120282, "30e1800a") and words(0x12028A, "0580ba9c30519000"),
      "D-65: caller passes p2 = byte FFF8917D, p10 = byte FFF89186 and p8 = word FFF8BA9C (torque estimate)")
check(words(0x97D3C, "3241402a") and u32(0x97DB0) == 0xFFF8917D and u32(0x97DA4) == 0xFFF89167 and u32(0x97DA8) == 0xFFF89168,
      "D-65: FFF8917D = byte +0x2A of a received-frame buffer (FUN_000979E6), gated by missing-frame flags FFF89167 / FFF89168")

# DAM / D-61: cell-indexed gain and signed step update (emu/specs/dam_d61.spec).
check(b[0x68498] == 35 and u32(0x6849C) == 0x22B12 and u32(0x684A0) == 0x22B36
      and b[0x22B12:0x22B35] == bytes(range(35)) and u16(0x22B38) == 812 and u16(0x22B50) == 1966,
      "D-61: descriptor 0x68498 selects 35 u16 gains by FLKC cell 0..34 (stock gains: cell 1 = 812, cell 13 = 1966)")
check(words(0xF329A, "32ec6e230280ad4b22e0") and words(0xF845C, "0080ad4b401ec41f8808"),
      "D-61: FUN_000F3044 stores rpm-band + load-band at FFF8AD4B; DAM updater tests state FFF8AD6A == 8")
check(words(0xF846A, "c40a6e030460849802011af9729cc400420b6503600d4e80e05a4e804e29"),
      "D-61: signed byte FFF8AD55 * u16 lookup(0x68498, FFF8AD4B) * 90 >> 16 supplies the signed DAM increment")
check(words(0xF84A2, "621f320c05007fff") and words(0xF84B8, "626d0400010032478b0302000100")
      and words(0xF84CA, "46118b03626d42118d016263e200"),
      "D-61: sign-extend increment, add prior DAM FFF84CF2, clamp state-8 result to 0..0x100")
check(words(0xF8554, "6ddc2dd889028571") and words(0xF858C, "847420088f0662630680123e3261800042084208")
      and words(0xF85A0, "602381e2e0018074602381712711"),
      "D-61: r4 hold gate and first-call restore precede commit; FFF8B794 mirrors FFF84CF2, FFF8B790 mirrors the step")
check(u32(0xF3D98) == 0x22758 and b[0x22758:0x2275D] == bytes((3, 6, 14, 23, 24))
      and words(0xF3D88, "6023804bd501000b2520"),
      "D-61: FUN_000F3CFC writes signed step FFF8AD55 and latch FFF84A44 from learning-state step calibration")
check(words(0xF85BC, "0580b7943251900004000ff03247") and words(0xF85D0, "32519000e6fc426c66230280123e000b2260"),
      "D-61: FUN_000F85BC publishes DAM coarse byte FFF8123E = FFF8B794 >> 4 (internal 0x100 -> coarse 0x10)")
check(words(0xF3324, "0080ad4d401e") and words(0xF336A, "d71632718000c417660c60234680")
      and words(0xF33AA, "e6fc426c6023a002c000") and u32(0xF33C4) == 0xFFF8123E,
      "D-61: timing path FUN_000F3320 (r5 = 0) multiplies FFF8AD64 by coarse DAM / 16; internal 256 is unity")
# MONITOR / D-63, D-64, G-15..G-18 (emu/specs/monitor.spec).
check(all(b[a:a+n] == b[m:m+n] for a, m, n in ((0x23FB6, 0x4FCC2, 42), (0x2B4D4, 0x53DF0, 48),
      (0x23B6C, 0x4F878, 1056), (0x23708, 0x4F414, 1056), (0x2858E, 0x52E8A, 1056), (0x289AE, 0x532AA, 1056))),
      "MONITOR: all six stock monitor cell arrays exactly match their main-path counterparts")
check(all(u32(d + o) == t for d, o, t in ((0x6C1EC, 8, 0x4FCC2), (0x6B9B0, 8, 0x53DF0),
      (0x6C1C4, 16, 0x4F878), (0x6C14C, 16, 0x4F414), (0x6C1D8, 16, 0x52E8A), (0x6C160, 16, 0x532AA))),
      "MONITOR: six descriptors select the independent reference torque and throttle model tables")
check(u16(0x4DFA0) == 20 and all(u16(a) == 4 for a in (0x4DFA2, 0x4DFA4, 0x4DFA6, 0x4DFA8))
      and words(0x18A02C, "0640dfa230619000664d36030629") and u32(0x18A204) == 0x4DFA0
      and words(0x18A04C, "d46d604135020729"),
      "MONITOR: four absolute-difference thresholds are 4; old mismatch count >= 20 triggers a channel status")
check(words(0x18A414, "644c24480229000b2520") and b[0x4DFB2:0x4DFB4] == bytes((77, 255)),
      "MONITOR: arming helper negates FFF88F08 bit0; diagnostic readiness window is 77..255 (FFF9DD61)")
check(0x6D724 + 702 * 24 == 0x718F4 and u32(0x718F4) == 0xFFF8A6F0 and u32(0x718F8) == 0xFFF8A623
      and b[0x718FC] == 8 and u32(0x71900) == 0xFFF8A701 and u32(0x71904) == 0xFFF8A69B,
      "MONITOR: descriptor index 702 consumes FFF8A6F0 bit3 with previous source FFF8A623 and ready FFF8A701")
check(u32(0xA193C) == 0x4CA70 and u32(0xA1940) == 0x6D724 and u16(0x74480 + 2 * 702) == 0x0606
      and b[0x4CAC7] & 0x40 and b[0x63347] & 0x40,
      "MONITOR: diagnostic index 702 is enabled P0606 (0x4CAC7 bit6), with stock Fail-Safe cell 0x63347 bit6 set")
check(u32(0x1E29B4) == 0xA175C and words(0x1E288C, "0e0002be4c0b64e3"),
      "MONITOR: periodic task dispatches P0606 index 702 at 0x1E2890 (r12 = FUN_000A175C)")
check(u32(0xB189C) == 0xFFF8B288 and u32(0xB1640) == 0xFFF8A6F0,
      "MONITOR: diagnostic mirror FUN_000B13F8 reads aggregate FFF8B288 and updates FFF8A6F0 (emulator proves bit0 -> bit3)")
# CAT / D-20 readiness and its mode/delay/event consumers (emu/specs/cat_d20.spec).
check(b[0x69628] == 8 and b[0x69630] == 8 and u32(0x6962C) == 0x31CFA
      and u32(0x69634) == 0x31D0A and u32(0x69638) == 0x31D1A,
      "D-20: descriptor 0x69628 is the 8x8 readiness-time map, Y RPM change, X RPM difference")
check(u16(0x31D1A + 2 * (5 * 8 + 3)) == 150 and u16(0x31D1A) == 500
      and u16(0x31D1A + 2 * 63) == 80,
      "D-20: readiness thresholds at (change,difference) (0,0), (-256,-154), (102,205) are 150,500,80 raw calls")
check(words(0x118EDE, "656d622d352806007fff3567") and words(0x118EFE, "0460962802011b1a724c420b65df"),
      "D-20: signed/clamped current-minus-target RPM feeds r6; speed change feeds r5 in the real lookup delay slot")
check(u32(0x119074) == 0xFFF85578 and words(0x118FF2, "d220352190003563a0010129")
      and words(0x11902A, "dd1262d17201dd10a0032d21") and words(0x119036, "e200dd0e2d21"),
      "D-20: readiness compares the old FFF85578 count to the lookup, then increments or resets it")
check(words(0x11793C, "0201118e721cc4f1") and words(0x117956, "420b67d07f64") and words(0x11796A, "38592000")
      and words(0x117996, "c4ea870d0429"),
      "D-20: parent calls FUN_00118E1C from mode FFF8AE1F and publishes readiness at FFF8AE18 bit5")
check(words(0x1179CE, "a00f0939") and u32(0x1179D4) == 0xFFF8AD2E
      and words(0x1176F0, "d0b8") and words(0x11779C, "d48d"),
      "D-20: excluded 0x1179D2..0x1179EF is a skipped/referenced literal pool, not the apparent branch word at 0x1179D6")
# TIPIN / D-35: latent pulse scaling and identified stock arm invariant (emu/specs/tipin_d35.spec).
check(b[0x68BFC] == 16 and u32(0x68C00) == 0x40D34 and u32(0x68C04) == 0x3CEB6
      and words(0x105498, "04608bfc02011b037220420b65ec"),
      "D-35: FUN_00105450 calls the RPM-byte multiplier descriptor 0x68BFC at 0x1054A2")
check(words(0x105596, "665d60e34680") and words(0x1055AA, "e2f9462d")
      and b[0x3CEB6:0x3CEC6] == bytes((0,64,64,20,15,12,0,0,0,0,0,0,0,0,0,0)),
      "D-35: u8 RPM gain multiplies the candidate then shifts right 7 (x/128); raw gains 64,20,12 give 182,56,34 in the probe")
check(u32(0x7833C) == 0xFFF8D452 and words(0x78200, "2200") and words(0x7824A, "06000080"),
      "D-35: opening-change producer 0x77EDC stores D452 at 0x78200; initialization starts the offset-binary change at 128")
check(u32(0xC8214) == 0xFFF8404C and u32(0xC8218) == 0xFFF8CC14 and b[0x3D472] == 255
      and words(0xC82C2, "02010c82728c") and words(0xC82CE, "422b0009"),
      "D-35: C8248 tail-jumps to C818C for the four-sample model-airflow change and 255/256 difference filter")
check(words(0x1053D4, "6143048050e030418002625c320789006141261124116053000b8042"),
      "D-35: FUN_001053D4 captures model change only on a rising event flag, otherwise holds FFF850E0")
check(b[0x3CEE6] == 128 and u16(0x3CEE8) == 34768 and b[0x3D156] == 255
      and words(0x106DCC, "0530d156625037f1402b37268d02e40184e36403"),
      "D-35: stock arm requires positive opening/airflow changes and unsigned context > FFFFFFFF; zero latch cannot newly arm here")
check(words(0x105610, "8478620334f1402f34208b0730719003625d320789028573a0016203625329988b00e200"),
      "D-35: same event-token maximum holds the old pulse; engine/mode/RPM ineligibility still clears it")
check(u32(0x1ED814) == 0x1F09F8 and u32(0x1ED818) == 0xFFF84000 and u32(0x1ED81C) == 0xFFF88982
      and b[0x1F09F8 + 0xFFF8514B - 0xFFF84000] == 0 and words(0x8A4C8, "605646ab"),
      "D-35: actual startup data copy initializes private arm latch FFF8514B from ROM byte 0x1F1B43 = 0")
# DASHPOT / D-57,D-58: bounded feedback carry-over (emu/specs/dashpot_d57_d58.spec).
check(b[0x68570] == 10 and b[0x6857C] == 10 and u32(0x68574) == 0x2C96C and u32(0x68580) == 0x2C96C
      and u32(0x68578) == 0x2C958 and u32(0x68584) == 0x2C962,
      "DASHPOT: positive/negative carry-over fractional limits share the throttle-above-idle axis 0x2C96C")
check(words(0xFB5E4, "85794e80000000ff4e94") and words(0xFB60E, "85794580000000ff4594"),
      "DASHPOT: both signed bounds multiply the captured reference by the u8 limit and divide by 255, truncating toward zero")
check(u32(0x68560) == 0x2C910 and u32(0x6856C) == 0x2C928 and u16(0x2C910 + 10) == 7 and u16(0x2C928 + 10) == 19,
      "DASHPOT: at zero RPM change, positive carry subtracts 7 and negative carry adds 19 toward zero")
check(u32(0xFB734) == 0xFFF84E84 and u32(0xFB73C) == 0xFFF84E70
      and words(0xFB59C, "d46535418000628c325300392f00") and words(0xFB67A, "62a38578320c6aaf"),
      "DASHPOT: a falling enable flag adds prior bounded feedback to residual carry; private current/reference are FFF84E80/FFF84E82")
check(u16(0x2C90C) == 0xF6B9 and u16(0x2C90E) == 0x128F and words(0xFB6AE, "0520c90c625132678b006651855130638d02"),
      "DASHPOT: newly captured sum is clamped by undefined signed bounds -2375..4751 at 0x2C90C/0x2C90E")
check(words(0x100D62, "622d4200644f324c655f325c4211"),
      "DASHPOT: air-request sum = 2*base + signed current feedback + signed carry, before existing gain/floor/cap")
check(words(0xFB908, "e200dc112c21"),
      "DASHPOT: with calculation enabled, bounded idle feedback zeros its correction when the shared enable flag is clear")
check(words(0x100228, "02010fb672840380d5766731"),
      "DASHPOT: idle parent calls FUN_000FB584 with the actual RPM-change word FFF8D576")
# PEDALLIM / U-01: these checks pin component effects, not the definition's unnamed-limit claims.
# The byte's bit 3 readers are distinct from the documented bit 7 switch.
check(b[0x625C3] == 0 and words(0xCEFC2, "066025c36060c8800739") and words(0x115D10, "066025c36060c8800439"),
      "PEDALLIM: the documented bit-7 switch is clear stock; CEFB0 and 115BCC extract mask 80 for distinct helpers")
check(words(0x10CE70, "60c0c8080139") and words(0x10CEF4, "60c0c8080539"),
      "PEDALLIM: 10CE70/10CEF4 test mask 08, not 80; their condition flags cannot be attributed to the bit-7 switch")
check(words(0xCFC66, "32f1403322288b27") and words(0xCFC7A, "0bf0a00036b28b1d")
      and [u16(a) for a in (0x244E0,0x244E2,0x244E4,0x244E6)] == [375,875,3750,3750],
      "PEDALLIM: nonzero disable argument inhibits CF9E8 eligibility; four counters/request reset; raw word gate A000 and assertion thresholds pinned")
check(words(0xCD3BE, "2dd8890439f16019ea19a03f29a0") and words(0xC9292, "02007d00362c")
      and words(0xC9318, "88198b04656d624d352389006463"),
      "PEDALLIM: ABE1.bit0 selects mode 19; C9240 applies cap max(32000-reduction,0) before independent final overrides")
check(b[0x31452:0x31455] == bytes((0,128,128)) and u32(0x11697C) == 0xFFF854F4,
      "PEDALLIM: 116914 stock recurrence forces output/state 128 for both branches and every prior byte, without seeding live/auth state")
check(words(0x116980, "644c24488b01000b265002000080000b2620"),
      "PEDALLIM: stock-bound zero selector passes the input; nonzero component disable argument selects neutral 128")
check(words(0x116AD0, "666d60dc4680") and words(0x116AE4, "e2f9462d2c61"),
      "PEDALLIM: auxiliary factor multiplies the saturated boost factor then divides by 128; factory 128 is neutral")
check(u32(0x69388) == 0x31AC8 and u32(0x6939C) == 0x31868,
      "PEDALLIM: auxiliary factor is bound to mapped Target Boost Baro Compensation and Target Boost data, not proof of a direct pedal actuator clamp")
# Stock limp-cap identities, branch predicates and software-output stores.
check(all(b[d] == 16 and u32(d + 4) == 0x2B894 and u32(d + 8) == data
          for d, data in ((0x65D3C, 0x1078C), (0x65D48, 0x107AC),
                          (0x6BA68, 0x107AC), (0x6BA74, 0x1078C))),
      "FAILSAFE LIMP_CAPS: both main/model descriptor pairs use the two protected curves and common 16-point axis")
check(tuple(u16(a) for a in (0x2B88E, 0x2B890, 0x2B892)) == (10, 46009, 58891),
      "FAILSAFE LIMP_CAPS: shared raw-output offset 10, full span 46009 and fixed-point coefficient 58891; retain stock")
check(words(0xD3B74, "32f140532228890904605d48d20a420b65f2650d62dd35238b0065d3"),
      "FAILSAFE LIMP_CAPS: main injector predicate selects 65D48 and clips the unsigned lookup against the converted baseline")
check(words(0xD3B90, "32f1404b22288b0b32f1404f22288b07a0106653") and
      words(0xD3BB0, "04605d3cd230420b65f2660d62dd36238b0066d3"),
      "FAILSAFE LIMP_CAPS: main pressure predicates are ORed before 65D3C lookup and baseline clipping")
check(words(0x18C1C6, "32f1404f22288d0b62630460ba68d217420b55f1660d62cd36238d0162c36263"),
      "FAILSAFE LIMP_CAPS: model injector predicate selects 6BA68 with non-stubbed stock lookup and clipping")
check(words(0x18C1E6, "36f1404726688b0336f1404b266889090460ba74d20e420b55f1620d66cd32638b0062c3"),
      "FAILSAFE LIMP_CAPS: model pressure predicates select 6BA74 and clip against its converted baseline")
check(u32(0xD3BAC) == 0x1B04BC and u32(0xD3C78) == 0x1B04BC and u32(0x18C234) == 0x1B0520 and
      words(0xD3C56, "32f1601f226132f1602022b1") and words(0x18C2AE, "32f1601f2261"),
      "FAILSAFE LIMP_CAPS: real lookup targets and final component output stores are bound; no actuator-response claim")
check(b[0x1078C:0x107AC] == b[0x107AC:0x107CC] and u16(0x1078C) == 43836 and u16(0x107AA) == 2772,
      "FAILSAFE LIMP_CAPS: stock pressure/injector curves are identical; selector proof requires descriptor-call evidence")
# Rail-target selection is checked at native loads; the equal stock values do not identify a path.
check(u16(0x49DB2) == 574 and u16(0x49DB4) == 574 and words(0x16CD78, "00409c40401e"),
      "FAILSAFE RAIL_TARGETS: stock A/B words are 574 and the consumer installs GBR 49C40")
check(words(0x16CEFE, "37f140532778890c36f1405726688908c5ba6603c5b936028901a0870009a082000927788901a081000936f1405726688b79"),
      "FAILSAFE RAIL_TARGETS: individual predicates select A/B; the combined path uses unsigned minimum with B on equal values")
check(words(0x16D024, "c5b9a0026503c5ba6503"),
      "FAILSAFE RAIL_TARGETS: distinct final B/A reads are GBR+172/+174, not a patched or stubbed value")
check(words(0x16C56C, "068092da6060c80201396060c8040439") and words(0x16C60C, "b3b26420"),
      "FAILSAFE RAIL_TARGETS: the real caller extracts 892DA bits1/2 and calls 16CD74; real-caller cases check C062")
check(words(0x16D068, "32f1601b2251"),
      "FAILSAFE RAIL_TARGETS: the stock passthrough stores the selected raw word through the actual output argument")
check(b[0x4A0CE] == 0 and u16(0x4A0D0) == 0 and u16(0x4A0D2) == 65535 and
      words(0x16D032, "30119002665d30678b08601088018b058512660332f1601ba01022613011900130638908601088028b0532f1601b8511"),
      "FAILSAFE RAIL_TARGETS: post-selector override mode0 keeps its floor/ceiling paths inactive; keep mode/bound words stock")
# P0088 detector and named diagnostic paths (emu/specs/failsafe_p0088.spec).
check(u16(0x62BB8) == 24590 and u16(0x62BCA) == 9836,
      "FAILSAFE P0088: stock absolute/deviation scalars; physical units are not independently anchored")
check(tuple(u16(a) for a in range(0x62BB0, 0x62BB8, 2)) == (300, 820, 150, 492) and
      tuple(u16(a) for a in range(0x62BBA, 0x62BC8, 2)) == (4098, 1000, 200, 1000, 1000, 1000, 1000),
      "FAILSAFE P0088: coupled gate/hysteresis/counter words stay stock; no wall-clock cadence inferred")
check(u32(0x82F98) == 0x6E04 and u32(0x82FB4) == 0x62BBA and u32(0x82FB8) == 0x62BB8 and
      words(0x82E40, "d255d65c6661d45c420b6441"),
      "FAILSAFE P0088: high call supplies base, measured pressure and hysteresis; safe indirect word load in delay slot")
check(u32(0x82FD4) == 0x62BCA and u32(0x82FD8) == 0xFFF8A2B8 and words(0x82EEE, "d6396261d639a0082621"),
      "FAILSAFE P0088: native deviation word read reaches A2B8; mode3 and non-mode3 controls checked in emulator")
check(u32(0x82CC8) == 0x62BB0 and u32(0x82F5C) == 0x62BB2 and u32(0x82F64) == 0x62BB4,
      "FAILSAFE P0088: transition/stable-target qualification controls are native stock scalar reads")
check(u32(0x7223C) == 0xFFF8A17E and b[0x72244] == 0x40 and u32(0x72248) == 0xFFF8A2BB and
      u16(0x74AC2) == 0x0088 and b[0x4CAD4] & 2 == 2 and b[0x63354] & 2 == 2,
      "FAILSAFE P0088: index801 binds source A17E.6, ready A2BB, code0088 and stock enabled/fail-safe bits")
check(u32(0x8F9B8) == 0xFFF8A17E and u32(0x8F9BC) == 0xFFF8926A and
      words(0x8F916, "351930648b06d626362930008b02d22532691000350930648b03d621361930008906351930648b06d61e360930008b02d21d32791000"),
      "FAILSAFE P0088: enabled absolute-high mask04 sets 8926A.6; enabled deviation-high mask01 contributes to .7")
check(words(0x89C, "4485047b"),
      "FAILSAFE P0088: clipu.w r4 plus rtv/n r4 saturates counters rather than wrapping; MAX controls checked")
check(u32(0x82FEC) == 0xFFF8A18A and words(0x82F16, "8b6b") and words(0x82FF0, "d78f"),
      "FAILSAFE P0088: linear screen hit82FEE is a pointer halfword; real non-delayed bf82F16 targets code82FF0")
# REVCUT stock reset predicate and native caller (emu/specs/revcut_reset.spec).
check(tuple(u16(a) for a in range(0x24316, 0x2431E, 2)) == (34304, 34304, 34304, 34304) and words(0xC9ED0, "00204316401e"),
      "REVCUT: four equal stock RPM words and actual GBR24316 setup; physical RPM units not independently anchored")
check(b[0x243DA] == 255 and b[0x243DB] == 0 and words(0xC9F14, "0a8040c466a02668890cc4c56203c4c4320cc4c5660c642c34638901040000ffa0033147c4c4660c3167063926688901"),
      "REVCUT: stock speed-byte threshold255/hysteresis0 selects the full pair for representable unsigned-byte arguments")
check(words(0xC9F44, "a001c503c501") and words(0xC9F56, "a001c502c500"),
      "REVCUT: full entry/read2431C and reset/read2431A have distinct native sites; equal-word identity controls do not patch calibration")
check(words(0xC9F4A, "67ed620d3723022926688901a001c502c500610322288f02e40184a1640322288b08621d37278905c566670d62bd32738900e400"),
      "REVCUT: activation has priority; otherwise reset requires RPM<=reset and MAP<ceiling, else preserve prior latch")
check(u16(0x243E2) == 39603 and words(0xC9F72, "c566670d62bd32738900e400"),
      "REVCUT: stock MAP reset ceiling and strict native comparison; no pressure/time unit inference")
check(words(0xC9EE2, "626d622b615c05f0830032538f04e500652307007d00357c07f0830032738f04e60007007d00327c6623"),
      "REVCUT: H=max(0,32000-u16 offset) is computed without unsigned underflow")
check(words(0xC9F7E, "604380a1644c24488d0164c36453654d62dd35238d0252f8a001224122d12a604f17"),
      "REVCUT: each request replaces its own candidate before unsigned minimum; both active can replace a stricter prior")
check(words(0xCDE72, "02010c9f72c4c5a665030b80d42464b1c5ba6603d3c1420b6731") and u32(0xCE18C) == 0xFFF89384,
      "REVCUT: real caller supplies D424/B54E/B576/89384 and safely reads MAP indirectly in jsr delay slot; output B492 checked")
# START prerequisite: primary consumer selectors, not lifecycle/physical scenario assignment.
check(u32(0xD4CD8) == 0xFFF8ABC2 and words(0xD5D40, "c4d9610c2f162f66c4d8620c2f26"),
      "START_CONSUMERS: cranking caller separately supplies AC9A fuel selector and adjacent AC9B auxiliary state")
check(u32(0xD828C) == 0x1AF664 and words(0xD81D8, "04605ee0d72b470b55f2") and words(0xD81EA, "04605eecd727470b55f2") and words(0xD8200, "04605ef8d721470b55f2"),
      "START_CONSUMERS: primary crank raw1/2/3 select keyoff/stall/special-labelled descriptors, not physical scenarios")
check(words(0xD81FA, "0d0000ff8b0504605ef8d721470b55f26d03") and u32(0x65EE8) == 0x151BA and u32(0x65EF4) == 0x151CA and u32(0x65F00) == 0x167C8,
      "START_CONSUMERS: primary crank other raw values use neutral255; native lookup controls bind actual data addresses")
check(tuple(u32(a+8) for a in (0x669A4,0x669B0,0x669BC,0x669C8)) == (0x16122,0x16142,0x16162,0x16768) and
      tuple(u32(a+8) for a in (0x66A04,0x66A10,0x66A1C,0x66A28)) == (0x161E2,0x16202,0x16222,0x167A8) and
      tuple(u32(a+8) for a in (0x669D4,0x669E0,0x669EC,0x669F8)) == (0x16182,0x161A2,0x161C2,0x16788),
      "START_CONSUMERS: three ASE groups each have four descriptor targets; labels do not independently establish lifecycle meanings")
check(words(0xD67BE, "0a80ac9a") and words(0xD6976, "6ea3") and words(0xD6A04, "35e180002f56") and
      u32(0xDE528) == 0xFFF844E8 and u32(0xDE52C) == 0x1AF974 and words(0xDE468, "24488901a00160a3841c26688d0280f8a00160a3841d80f9"),
      "START_CONSUMERS: ASE uses captured selector bytes at844F4/F5 rather than blindly following every incoming selector")
check(u32(0x6892C) == 0x2D780 and u32(0x68938) == 0x2D680 and b[0x2D780:0x2D784] == bytes((0,1,2,3)) and words(0x101930, "04608928d222420b56fa"),
      "START_CONSUMERS: D55 initial-idle descriptor has raw axis0/1/2/3 and safely supplies its coolant local in the delay slot")
check(words(0xFFAF6, "0780ac9a307180012f06") and words(0xFFB20, "367180002f66"),
      "START_CONSUMERS: native idle caller pushes auxiliary AC9B separately from fuel/initial-idle selector AC9A")
check(words(0x10152C, "48f04f124f1300804fa4401e7fd4") and words(0x10179C, "1f2a") and u32(0x1019C0) == 0x1B13B4,
      "START_CONSUMERS: 84-byte frame and copied coolant local support native Y-argument identity snapshots; no key-state supply")
# CPU self-test 0xB8B94 (emu/specs/cpu_selftest.spec)
check(words(0xB8B94, "2ff6") and words(0xB9950, "6ff6000b"), "SELFTEST: 0xB8B94 mov.l r15,@-r15 ... 0xB9950 mov.l @r15+,r15; rts")
check(u32(0xB91C4) == 0x00040001 and u32(0xB91F0) == 0xBF6AAAAB and words(0xB91BE, "e066"),
      "SELFTEST: check 0x66 sets FPSCR 0x00040001 (round to zero, DN) and expects signature 0xBF6AAAAB")
check(u32(0xA4D98) == 0xB8B94 and u32(0xA4D9C) == 0xFFF89374, "SELFTEST: FUN_000A4BFE calls 0xB8B94 and stores r0 to FFF89374")

# FPSCR mode set by main (tools/cross_decode.py KNOWN-SZ class)
check(u32(0xCFC) == 0xFFE7FFFF, "FPSCR: main masks FPSCR with 0xFFE7FFFF (clears SZ and PR) at 0xCA8-0xCB0")

# S0 descriptor resolver (S0_DESCRIPTOR_RESOLVER.md): Base Timing lookup signature and endpoint chain.
# Decodes agree in Ghidra SLEIGH, Capstone and the resolver's own decoder (data/s0_crosscheck*.csv).
check(words(0x1B4094, "5dc4") and words(0x1B4096, "57c3") and words(0x1B4098, "31c18008") and words(0x1B409C, "5ec1"),
      "S0: 0x1B4088 loads descriptor +16 data, +12 X axis, movu.b +8 nx, +4 Y axis (3D layout A)")
check(words(0x1B40D2, "216e"), "S0: 0x1B40D2 mulu.w r6,r1 (row offset = Y index * nx: row-major, rows by Y)")
check(words(0x1B411A, "67d0") and words(0x1B411C, "84d1"), "S0: 0x1B411A mov.b @r13 / mov.b @(1,r13) (int8 cells)")
check(words(0xD2A8C, "0b80d424") and words(0xD2A90, "65b1"), "S0: 0xD2A8C movi20 #0xFFF8D424,r11; mov.w @r11,r5 (Y input RAM)")
check(words(0xD2A92, "c503") and u32(0xD2CE4) == 0xFFF8B3E0 and words(0xD2A96, "6403"),
      "S0: 0xD2A92 mov.w @(6,gbr),r0 with GBR = 0xFFF8B3E0 -> r4 in the slot (X input RAM 0xFFF8B3E6)")
check(words(0xD1924, "48f0") and words(0xD19FE, "52fe") and words(0xD1A00, "2260") and u32(0xD2CE8) == 0xFFF8ABE3,
      "S0: result mov.b through stack argument +24 (movmu.l r8 prologue; @(56,r15)) = 0xFFF8ABE3+9 = RAM 0xFFF8ABEC")
check(words(0x75D0, "0500f000") and words(0x75EC, "e2f4") and words(0x75EE, "452c"),
      "S0: implicit-axis curve 0x75CC clamps the input to 0xF000 and indexes by input >> 12 (16 cells)")

# START pointer-relative writers: creation predicates are static-only.
# Restricted fixtures validate copy/retention, not nonzero lifecycle creation.
check(u32(0xD4CD8) == 0xFFF8ABC2 and words(0xD507C, "62b3727f72592f262f6602010e2172fc420b6613") and words(0xD504A, "62b3727f725a2f2602010e207220420b2f16"),
      'START writer callers: r11 base ABC2 + D8/D9, argument6 to E20FC/E2020')
check(words(0xD5020, "0c8093e33c49300004293c39300005290d808db73d09300006290e8012273e39300007293e2930000129"),
      'START creation inputs: E3 bits4/3, DB7 bit0, 81227 bits3/2; physical roles unproven')
check(u32(0xE21D0) == 0xFFF845F0 and words(0xE21B8, "52f72250295060e38093"),
      'START primary saved-selector base 845F0 and native pointer-output store E21BA')
check(words(0xE2178, "2118890a2ee8891a244889060210649636218000627c32638b1121188b0f2dd889052bb889032cc88901a009e5012dd889062cc88b042bb88902a001e502e50352f7"),
      'START primary creation predicates: static0/1/2/3 and saved-byte retention; not lifecycle coverage')
check(b[0x16496] == 0 and words(0xE20A0, "2118890c2ee88908244889080210649636218000627c32638901a013e50421188901a00fe503"),
      'START auxiliary raw4 versus primary3; native comparison byte16496 kept stock')
check(words(0xE52C8, "644c666c26688f0d655c2558890a2558890524488b03e20166f2000b262066f2000b267066f2e200000b2620") and words(0xE52F4, "655c25588f07644c24488b020229000b2720000b27600229000b2720"),
      'START history helpers E52C8/E52F4: static bindings only; opaque inputs not forced')

# DFC_AC: raw selector/cache/counter contract, not physical compressor or injector action.
check(hashlib.sha256(b[0xC8948:0xC90F6]).hexdigest() == "ab868a8430c33ccbbc01c808f4949b2e5653ac1e65d5c281261ffd94fc12d73e",
      "DFC_AC: complete native C8948 selector/cache/counter body unchanged")
check(words(0xCEB16, "02010c89724864a366c367d3"),
      "DFC_AC: native CD818 target setup C8900+48 and argument transfers")
_dfc_on = [0x64FB4, 0x64FC8, 0x6502C, 0x65040, 0x65054, 0x65068]
_dfc_off = [0x65090, 0x650A4, 0x650B8, 0x64FDC, 0x64FF0, 0x65004]
check(all(b[d] == 6 and b[d+8] == 4 and u32(d+4) == 0x270FE and u32(d+12) == 0x27104
          and u32(d+16) == base+48*i for ds,base in [(_dfc_on,0x27108),(_dfc_off,0x27258)] for i,d in enumerate(ds)),
      "DFC_AC: all twelve 6x4 uint16 descriptors, axes and manual-set data identities")
check(words(0x270FE, "01020304050601020304"),
      "DFC_AC: ordinal band1..6 and column1..4 axes; not physical unit anchors")
check(words(0x270F2, "240038004c0060007400ffff"),
      "DFC_AC: five raw bin thresholds and stock FFFF alternate-set gate remain stock")
check(u16(0x273B0) == 1800 and u16(0x273B2) == 320 and u16(0x28DCE) == 65535,
      "DFC_AC: qualification controls1800/320 and bounded-counter all-stage limitFFFF remain stock")
check(hashlib.sha256(b[0x27108:0x27228]+b[0x27258:0x27378]).hexdigest() == "0fc4b5ef551d0cea79f6589da80832cf471e78f3772760f8b37edebc13f2012e"
      and all(list(struct.unpack_from(">4H",b,base+48*g+8*r)) == sorted(struct.unpack_from(">4H",b,base+48*g+8*r))
              for base in [0x27108,0x27258] for g in range(6) for r in range(6)),
      "DFC_AC: stock twelve-table banks and nondecreasing four-threshold rows including ties")

# CRUISE_SEL: literal mode and option selectors, not physical cruise/HMI naming.
check(hashlib.sha256(b[0x16FF9C:0x17017E]).hexdigest() == "323f8be050ff163acafcc2efbd5593e40555a9bed5d585fee864269486b4afea",
      "CRUISE_SEL: complete native selector, enable guard and rolling-cap body unchanged")
check(words(0x16D45A, "02011700729c0680ae8b676066d1420b"),
      "CRUISE_SEL: native caller target170000-64 and mode-byte AE8B transfer")
_cruise_maps = [(0x6B358,0x4AD1A,0x4A27A,0x4A29A),(0x6B344,0x4AB1A,0x4A23A,0x4A25A),
                (0x6B308,0x4A51A,0x4A17A,0x4A19A),(0x6B2F4,0x4A31A,0x4A13A,0x4A15A),
                (0x6B330,0x4A91A,0x4A1FA,0x4A21A),(0x6B31C,0x4A71A,0x4A1BA,0x4A1DA)]
check(all(b[d] == 16 and b[d+8] == 16 and u32(d+4) == y and u32(d+12) == x and u32(d+16) == data
          for d,data,y,x in _cruise_maps), "CRUISE_SEL: six native 16x16 uint16 map/axis identities")
_cruise_curves = [0x6B3A8,0x6B384,0x6B390,0x6B36C,0x6B39C,0x6B378]
check(all(b[d] == 8 and u32(d+4) == 0x4A2BA+16*i and u32(d+8) == 0x4AF1A+16*i
          for i,d in enumerate(_cruise_curves))
      and all(u16(a) == 65535 for a in range(0x4AF1A,0x4AF7A,2))
      and all(u16(0x4A2BA+16*i+2*j) == 5120*j for i in range(6) for j in range(8)),
      "CRUISE_SEL: six all-FFFF companion curves and raw eight-node axes; preserve stock")
check(u16(0x4A136) == 32768 and u16(0x4A138) == 26,
      "CRUISE_SEL: native cap override32768 and per-invocation step26 remain stock, no physical unit claim")
check(b[0x4AD1A:0x4AF1A] == b[0x4A91A:0x4AB1A],
      "CRUISE_SEL: default/plain and mode2/plain data equal; native descriptor assertions distinguish identities")

# RCAN mailbox-profile provenance: pure pointer writer, not live configuration or buffer identity.
check(hashlib.sha256(b[0x1D27A4:0x1D2808]).hexdigest() == "7063667099498011fae6939c27d027fd97bc0059dff5b81b66a937740a5bc9cd"
      and u32(0x1D280C) == 0xFFF9BFD4, "RCAN profiles: native byte-selector writer and typed RAM pointer pool")
check(words(0x1D2454, "d210422b644c") and u32(0x1D2498) == 0x1D27A4,
      "RCAN profiles: transparent byte-normalizing tail thunk to the pure setter")
check(hashlib.sha256(b[0x3CD0:0x3EB8]).hexdigest() == "80f324caa672fe1f09414311ecbeced9f823d279dab85e74c37fb4f91e1aaa0b",
      "RCAN profiles: static config-reader layout, type conversion and ROM/pointer selection unchanged; not executed")
_rcan_profiles = [0x1F7318,0x1F7818,0x1F7518,0x1F7618]
check(hashlib.sha256(b"".join(b[a:a+256] for a in _rcan_profiles)).hexdigest() == "3c221a6116788adb8917f1f604f6b8cb8bb5463dd4ecdce83b217be8e1f3aaf3",
      "RCAN profiles: four stock 32x8-byte ROM configurations, not calibration-edit ranges")
check([sum(b[a+8*i+5] in (1,2,3,4) for i in range(32)) for a in _rcan_profiles] == [29,32,22,31]
      and all(b[a+8*i+4] == 0 and b[a+8*i+6] <= 8 for a in _rcan_profiles for i in range(32)),
      "RCAN profiles: native active-entry counts, standard-ID selectors and raw DLC bytes")
_rcan_target_ids = [(4,0x280),(6,0xD2),(8,0xD4),(12,0x370),(17,0xD0)]
check(all(u32(a+8*i) == ident and b[a+8*i+4:a+8*i+8] == bytes([0,1,8,0])
          for a in [0x1F7818,0x1F7618] for i,ident in _rcan_target_ids)
      and all(u32(a+8*i) not in {ident for _,ident in _rcan_target_ids}
              for a in [0x1F7318,0x1F7518] for i in range(32)),
      "RCAN profiles: candidate vehicle IDs at MB4/6/8/12/17 in profiles1/3 only; no live buffer association claim")

# Profile-caller choice is ROM-derived; actual entry/activation remains a runtime boundary.
check(u32(0x1D3004) == 0x3EFAB and b[0x3EFAB] == 0x53 and u32(0x1D3008) == 0xFFF9C0E8
      and u32(0x1D300C) == 0x1D328C, "RCAN caller: stock ROM53 predicate source, RAM mode flags and config target")
check(hashlib.sha256(b[0x1D2F8C:0x1D3004]).hexdigest() == "46cf080dfe0f39b8f5f5f02db450e121d57b7343e17a0ffe81470763da45fdb8",
      "RCAN caller: bit3/bit4/bit2 priority and profile3 fallback; factory profile1, alternatives static-only")
check(hashlib.sha256(b[0x1D328C:0x1D33C6]).hexdigest() == "7a7e0c33fd72ce0b64e7bf6afb78e531001b2f3c1c6c320438e79bb17f45dd00"
      and hashlib.sha256(b[0x1EDE2C:0x1EDF30]).hexdigest() == "571e3de5440833dc2ca9ea72ac7b4f6983bf695c0a7de04953f6d8e7d5772f60",
      "RCAN caller: record installer and guarded MMIO self-test decoded only, never executed")

print("\n%d failure(s)" % fails)
sys.exit(1 if fails else 0)
