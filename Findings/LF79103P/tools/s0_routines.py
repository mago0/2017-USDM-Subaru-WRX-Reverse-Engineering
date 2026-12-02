"""Lookup-routine signatures for the S0 resolver (S0_DESCRIPTOR_RESOLVER.md section 5.3).

One entry per lookup routine that takes a descriptor in r4. Fields:
  kind     '2D' (descriptor +0 n, +4 axis, +8 data) or '3D' (+0 ny, +4 Y axis, +8 nx, +12 X axis, +16 data)
  x_axis   storage type of the axis indexed by the r5 input (2D) or of the X axis at +12 (3D, r6 input)
  y_axis   3D only: storage type of the Y axis at +4 (r5 input)
  cell     storage type of the data cells; 3D data are row-major, rows indexed by Y, stride nx cells
  reviewed True only after a human read the disassembly (Capstone SH2A+FPU window); the evidence
           names the instructions that fix each type. Unreviewed routines can never give VERIFIED.
Signedness follows the compare/extend instructions on the loaded values (cmp/gt, cmp/ge on values
zero-extended by movu/extu = unsigned; exts / mov.b, mov.w used signed = signed).
"""

ROUTINES = {
    0x1B4088: dict(
        kind='3D', y_axis='uint16', x_axis='uint16', cell='int8', reviewed=True,
        evidence='1B4094-1B409C load +16 data, +12 X, +8 nx, +4 Y; Y scan movu.w @r14 vs extu.w r5 '
                 '(1B409E-1B40CE); row offset mulu.w Yidx*nx (1B40D2, stride nx bytes); X scan movu.w/extu.w '
                 '(1B40D8-1B4106); cells mov.b @r13 / @(1,r13), signed cmp/ge + exts.b (1B411A-1B4138). '
                 'Base Timing maps.'),
    0x1B3758: dict(
        kind='3D', y_axis='uint16', x_axis='uint16', cell='uint16', reviewed=True,
        evidence='1B3768-1B3770 load +16 data, +12 X, +8 nx, +4 Y; Y scan movu.w/extu.w (1B3772-1B37A2); '
                 'row offset mulu.w Yidx*nx then shll (1B37A6-1B37AA, stride 2*nx); X scan mov.w/extu.w '
                 '(1B37AE-1B37DE); cells mov.w then mulu.w/divu, unsigned (1B3802-1B3826). '
                 'Spark Comp Event tables.'),
    0x1B4460: dict(
        kind='3D', y_axis='uint16', x_axis='uint8', cell='int16', reviewed=True,
        evidence='1B446E-1B4476 load +16 data, +12 X, +8 nx, +4 Y; Y scan movu.w/extu.w (1B4478-1B44A8); '
                 'row offset mulu.w Yidx*nx then shll (1B44AC-1B44B2); X scan movu.b/extu.b on input '
                 'extu.b r1 (1B44B4-1B44E4); cells mov.w with signed cmp/ge and exts.w results (1B44FC-1B4552).'),
    0x1AF89C: dict(
        kind='2D', x_axis='uint8', cell='uint16', reviewed=True,
        evidence='1AF8A0-1AF8A2 load +4 axis, +8 data; input extu.b r5; axis movu.b / mov.b+extu.b '
                 '(1AF8A4-1AF8D8); cells mov.w then mulu.w/divu, unsigned (1AF8EC-1AF8FE); cell step 2.'),
    0x1B04BC: dict(
        kind='2D', x_axis='uint16', cell='uint16', reviewed=True,
        evidence='1B04C2-1B04C4 load +4 axis, +8 data; input extu.w r5; axis movu.w / mov.w+extu.w '
                 '(1B04C6-1B04F2); cells mov.w then mulu.w/divu, unsigned (1B0502-1B0514).'),
    0x1AFAF4: dict(
        kind='2D', x_axis='int8', cell='uint16', reviewed=True,
        evidence='1AFAF8-1AFAFA load +4 axis, +8 data; input exts.b r5; axis mov.b with signed cmp/gt, '
                 'cmp/ge (1AFAFC-1AFB2C); cells movu.w / mov.w+extu.w compared unsigned (1AFB38-1AFB4A).'),
    0x1AFB78: dict(
        kind='2D', x_axis='int8', cell='uint16', reviewed=True,
        evidence='Byte-identical copy of 0x1AFAF4 (132 bytes, 1AFB78-1AFBFB).'),
    0x1AFBFC: dict(
        kind='2D', x_axis='int16', cell='uint16', reviewed=True,
        evidence='1AFBFE-1AFC00 load +4 axis, +8 data; input exts.w r5; axis mov.w with signed cmp/gt, '
                 'cmp/ge (1AFC02-1AFC30); cells movu.w / mov.w+extu.w compared unsigned (1AFC3C-1AFC4E).'),
}
