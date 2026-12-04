0000e8: mov.l      0x1fc,r14
0000ea: mov.b      @r14,r0
0000ec: mov        #127,r1
0000ee: and        r1,r0
0000f0: mov.b      r0,@r14
0000f2: mov.l      0x200,r14
0000f4: mov.w      0x1e0,r0
0000f6: mov.w      r0,@r14
0000f8: mov.l      0x204,r14
0000fa: mov.w      0x1e2,r0
0000fc: mov.w      r0,@r14
0000fe: mov.l      0x208,r14
000100: mov.w      0x1e4,r0
000102: mov.w      r0,@r14
000104: mov.l      0x20c,r14
000106: mov.w      0x1e6,r0
000108: mov.w      r0,@r14
00010a: mov.l      0x210,r14
00010c: mov.w      0x1e6,r0
00010e: mov.w      r0,@r14
000110: mov.l      0x214,r14
000112: mov.w      0x1e8,r0
000114: mov.w      r0,@r14
000116: mov.l      0x218,r14
000118: mov.w      0x1ea,r0
00011a: mov.w      r0,@r14
00011c: mov.l      0x21c,r14
00011e: mov.w      0x1ec,r0
000120: mov.w      r0,@r14
000122: mov.l      0x220,r14
000124: mov.w      0x1ee,r0
000126: mov.w      r0,@r14
000128: mov.l      0x224,r14
00012a: mov.w      0x1f0,r0
00012c: mov.w      r0,@r14
00012e: mov.l      0x228,r14
000130: mov.w      0x1e6,r0
000132: mov.w      r0,@r14
000134: mov        #0,r1
000136: mov.l      0x22c,r14
000138: mov.w      @r14,r0
00013a: tst        #32,r0
00013c: bf         0x14a
00013e: mov.l      0x200,r14
000140: mov.w      @r14,r0
000142: shlr8      r0
000144: tst        #8,r0
000146: bf         0x14a
000148: mov        #-91,r1
00014a: mov.l      0x230,r14
00014c: mov.b      r1,@r14
00014e: mov        #15,r4
000150: shll2      r4
000152: shll2      r4
000154: ldc        r4,sr
000156: mov        #0,r7
000158: ldc        r7,vbr
00015a: ldc        r7,gbr
00015c: mov.l      0x234,r8
00015e: jsr        @r8
000160: nop        
000162: mov.l      0x238,r8
000164: jsr        @r8
000166: nop        
000168: mov.l      0x23c,r8
00016a: jsr        @r8
00016c: nop        
00016e: mov.l      0x240,r15
000170: mov.l      0x244,r8
000172: jsr        @r8
000174: nop        
000176: mov.l      0x248,r8
000178: jsr        @r8
00017a: nop        
00017c: mov.l      0x24c,r8
00017e: mov.w      0x1f2,r0
000180: mov.w      r0,@r8
000182: mov.l      0x24c,r8
000184: mov.w      @r8,r0
000186: nop        
000188: nop        
00018a: nop        
00018c: nop        
00018e: nop        
000190: mov.l      0x250,r8
000192: mov.w      0x1f4,r0
000194: mov.w      r0,@r8
000196: mov.l      0x250,r8
000198: mov.w      @r8,r0
00019a: nop        
00019c: nop        
00019e: nop        
0001a0: nop        
0001a2: nop        
0001a4: mov.l      0x24c,r8
0001a6: mov.w      0x1f6,r0
0001a8: mov.w      r0,@r8
0001aa: mov.l      0x24c,r8
0001ac: mov.w      @r8,r0
0001ae: nop        
0001b0: nop        
0001b2: nop        
0001b4: nop        
0001b6: nop        
0001b8: mov.l      0x254,r14
0001ba: mov.w      @r14,r1
0001bc: mov.l      0x258,r0
0001be: and        r1,r0
0001c0: mov.w      r0,@r14
0001c2: mov.l      0x25c,r14
0001c4: mov.w      0x1f8,r0
0001c6: mov.w      r0,@r14
0001c8: mov.l      0x260,r14
0001ca: mov        #3,r0
0001cc: mov.b      r0,@r14
0001ce: mov.l      0x254,r14
0001d0: mov.w      @r14,r1
0001d2: mov.l      0x264,r0
0001d4: or         r1,r0
0001d6: mov.w      r0,@r14
0001d8: mov.l      r8,@-r15
0001da: mov.l      0x268,r8
0001dc: jmp        @r8
0001de: mov.l      @r15+,r8
0001e0: div1       r0,r6
0001e2: div1       r13,r7
0001e4: cmp/eq     r0,r3
0001e6: movi20     #51,r0
0001ea: mac.l      @r5+,@r0+
0001ec: mac.w      @r13+,@r7+
0001ee: xor        r10,r2
0001f0: mov.b      r0,@r0
0001f2: mov.w      0x1f6,r6
0001f4: add        #16,r8
0001f6: mov.w      0x3f8,r6
0001f8: bsrf       r0
0001fa: movi20     #65528,r0
0001fe: mov.w      r0,@-r0
000200: .word fffe
000202: cmp/hs     r8,r8
000204: .word fffe
000206: cmp/hi     r8,r8
000208: .word fffe
00020a: cmp/hi     r9,r8
00020c: .word fffe
00020e: div1       r9,r8
000210: .word fffe
000212: cmp/hs     r9,r8
000214: .word fffe
000216: cmp/eq     r9,r8
000218: .word ffff
00021a: tst        #48,r0
00021c: .word ffff
00021e: tst        #60,r0
000220: .word ffff
000222: tst        #66,r0
000224: .word ffff
000226: tst        #64,r0
000228: .word ffff
00022a: tst        #52,r0
00022c: .word ffff
00022e: tst        #50,r0
000230: .word fff9
000232: mov.w      0x2ce,r8
000234: movi20     #656,r0
000238: movi20     #988,r0
00023c: movi20     #1124,r0
000240: .word fffa
000242: movi20     #0,r0
000246: mov.b      r10,@(r0,r4)
000248: movi20     #1216,r0
00024c: .word ffff
00024e: movi20     #65535,r8
000252: stc        gbr,r8
000254: .word ffff
000256: .word f000
000258: .word ffff
00025a: .word fffc
00025c: .word ffff
00025e: .word f106
000260: .word ffff
000262: .word f202
000264: movi20     #3,r0
000268: movi20     #3232,r0
00026c: sts.l      pr,@-r15
00026e: mov.l      r14,@-r15
000270: mov.l      r9,@-r15
000272: mov.l      r8,@-r15
000274: mov.l      r0,@-r15
000276: mov        #1,r0
000278: mov.l      0x28c,r14
00027a: mov.b      r0,@r14
00027c: mov.l      @r15+,r0
00027e: mov.l      @r15+,r8
000280: mov.l      @r15+,r9
000282: mov.l      @r15+,r14
000284: lds.l      @r15+,pr
000286: rts        
000288: nop        
00028a: movi20     #65529,r0
00028e: mov.w      0x31a,r8
