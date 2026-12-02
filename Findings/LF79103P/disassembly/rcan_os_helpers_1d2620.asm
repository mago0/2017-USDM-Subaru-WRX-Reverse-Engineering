1d2620: sts.l      pr,@-r15
1d2622: mov.l      0x1d26cc,r5
1d2624: jsr        @r5
1d2626: mov        #112,r4
1d2628: mov        r0,r4
1d262a: mov.l      0x1d26d0,r6
1d262c: mov.l      @r6,r6
1d262e: movi20     #1036288,r5
1d2632: mov.l      r6,@(32,r5)
1d2634: .word 026a
1d2636: mov.l      0x1d26d4,r6
1d2638: and        r6,r2
1d263a: .word 426a
1d263c: mov.l      0x1d26cc,r5
1d263e: jmp        @r5
1d2640: lds.l      @r15+,pr
1d2642: rts/n      
1d2644: movmu.l    r13,@-r15
1d2646: mov.l      0x1d26cc,r5
1d2648: jsr        @r5
1d264a: mov        #112,r4
1d264c: extu.w     r0,r13
1d264e: mov.l      0x1d26d8,r6
1d2650: .word 026a
1d2652: mov.l      0x1d26d4,r14
1d2654: and        r14,r2
1d2656: jsr        @r6
1d2658: .word 426a
1d265a: .word 026a
1d265c: and        r14,r2
1d265e: .word 426a
1d2660: mov.l      0x1d26cc,r5
1d2662: jsr        @r5
1d2664: mov        r13,r4
1d2666: mov        #0,r2
1d2668: mov.l      0x1d26d0,r6
1d266a: mov.l      r2,@r6
1d266c: movmu.l    @r15+,r13
1d266e: rts/n      
1d2670: rts/n      
1d2672: sts.l      pr,@-r15
1d2674: bsr        0x1d2644
1d2676: nop        
1d2678: movi20     #1036288,r6
1d267c: mov.w      @r6,r2
1d267e: movi20     #32769,r5
1d2682: or         r5,r2
1d2684: mov.w      r2,@r6
1d2686: mov.w      @(2,r6),r0
1d2688: bld        #3,r0
1d268a: bf         0x1d2686
1d268c: lds.l      @r15+,pr
1d268e: rts/n      
1d2690: rts/n      
1d2692: movi20     #1036288,r6
1d2696: movu.w     @(12,r6),r0
1d269a: mov        #-8,r6
1d269c: rts        
1d269e: shad       r6,r0
1d26a0: movi20     #1038336,r6
1d26a4: movu.w     @(12,r6),r0
1d26a8: mov        #-8,r6
1d26aa: rts        
1d26ac: shad       r6,r0
1d26ae: movi20     #1036288,r6
1d26b2: rts        
1d26b4: mov.w      @(12,r6),r0
1d26b6: movi20     #1038336,r6
1d26ba: rts        
1d26bc: mov.w      @(12,r6),r0
