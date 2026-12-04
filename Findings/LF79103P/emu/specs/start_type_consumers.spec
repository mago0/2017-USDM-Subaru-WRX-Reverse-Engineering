# START static prerequisite: PRIMARY CONSUMERS ONLY, not lifecycle-producer or physical scenario proof.
# Isolated ABI raw selectors and component capture edges, not simulated key-off/stall/first-start events.
# AC9A bindings are separate from AC9B delay/substate bindings; caller bindings are static evidence.
# No ROM overrides, call stubs, global RAM fills, authentication/key-state stimuli, hardware or live starts.
case crank_selector_0
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
expectend RETURNED
expect 0xFFF84339 1 255
end
case crank_selector_1
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
expectend RETURNED
expectcall 0x1AF664 0xD81E2 0x65EE0
end
case crank_selector_2
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 2
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
expectend RETURNED
expectcall 0x1AF664 0xD81F4 0x65EEC
end
case crank_selector_3
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 3
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
expectend RETURNED
expectcall 0x1AF664 0xD820A 0x65EF8
end
case crank_selector_4
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 4
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
expectend RETURNED
expect 0xFFF84339 1 255
end
case crank_selector_255
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 255
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
expectend RETURNED
expect 0xFFF84339 1 255
end
case crank_zero_unvisited_D81DE
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stopat 0xD81DE
expect 0xFFF84339 1 255
expectend RETURNED
end
case crank_zero_unvisited_D81F0
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stopat 0xD81F0
expect 0xFFF84339 1 255
expectend RETURNED
end
case crank_zero_unvisited_D8206
pc 0xD8054
reg r4 0
reg r5 3
reg r6 128
reg r7 80
stackarg 0 4096
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 24576
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 24576
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stopat 0xD8206
expect 0xFFF84339 1 255
expectend RETURNED
end
case ase_capture_selector_0
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
expectend RETURNED
expect 0xFFF844F4 1 0
expect 0xFFF844F5 1 0
expectcall 0x1AF974 0xDE4B4 0x669A4
expectcall 0x1AF974 0xDE4FE 0x66A04
expectcall 0x1AF974 0xDE550 0x669D4
end
case ase_capture_selector_1
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 1
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
expectend RETURNED
expect 0xFFF844F4 1 1
expect 0xFFF844F5 1 1
expectcall 0x1AF974 0xDE4C6 0x669B0
expectcall 0x1AF974 0xDE50E 0x66A10
expectcall 0x1AF974 0xDE560 0x669E0
end
case ase_capture_selector_2
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 2
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
expectend RETURNED
expect 0xFFF844F4 1 2
expect 0xFFF844F5 1 2
expectcall 0x1AF974 0xDE4D8 0x669BC
expectcall 0x1AF974 0xDE51E 0x66A1C
expectcall 0x1AF974 0xDE570 0x669EC
end
case ase_capture_selector_3
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 3
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
expectend RETURNED
expect 0xFFF844F4 1 3
expect 0xFFF844F5 1 3
expectcall 0x1AF974 0xDE4E6 0x669C8
expectcall 0x1AF974 0xDE538 0x66A28
expectcall 0x1AF974 0xDE57C 0x669F8
end
case ase_capture_selector_4
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 4
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
expectend RETURNED
expect 0xFFF844F4 1 4
expect 0xFFF844F5 1 4
expectcall 0x1AF974 0xDE4E6 0x669C8
expectcall 0x1AF974 0xDE538 0x66A28
expectcall 0x1AF974 0xDE57C 0x669F8
end
case ase_capture_selector_255
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 255
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
expectend RETURNED
expect 0xFFF844F4 1 255
expect 0xFFF844F5 1 255
expectcall 0x1AF974 0xDE4E6 0x669C8
expectcall 0x1AF974 0xDE538 0x66A28
expectcall 0x1AF974 0xDE57C 0x669F8
end
case ase_retains_1_despite_input2
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 1
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
call 0xDE2D8
poke 0xDE2D8 reg r4 3
poke 0xDE2D8 reg r5 80
poke 0xDE2D8 reg r6 0
poke 0xDE2D8 reg r7 0
pin 0xFFF9F00C 4 1 0 1
pin 0xFFF9F00C 4 2 1 2
expect 0xFFF844F4 1 1
expect 0xFFF844F5 1 1
expectend RETURNED
expectcall 0x1AF974 0xDE4C6 0x669B0
expectcall 0x1AF974 0xDE50E 0x66A10
expectcall 0x1AF974 0xDE560 0x669E0
end
case ase_retains_2_despite_input1
pc 0xDE2D8
reg r4 3
reg r5 80
reg r6 0
reg r7 0
stackarg 0 4096
stackarg 1 0
stackarg 2 24576
stackarg 3 2
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 4294565888
stackarg 8 4294565890
stackarg 9 4294565892
stackarg 10 4294565894
stackarg 11 4294565896
stackarg 12 4294565898
stackarg 13 4294565900
stackarg 14 4294565902
stackarg 15 4294565904
stackarg 16 4294565906
call 0xDE2D8
poke 0xDE2D8 reg r4 3
poke 0xDE2D8 reg r5 80
poke 0xDE2D8 reg r6 0
poke 0xDE2D8 reg r7 0
pin 0xFFF9F00C 4 2 0 1
pin 0xFFF9F00C 4 1 1 2
expect 0xFFF844F4 1 2
expect 0xFFF844F5 1 2
expectend RETURNED
expectcall 0x1AF974 0xDE4D8 0x669BC
expectcall 0x1AF974 0xDE51E 0x66A1C
expectcall 0x1AF974 0xDE570 0x669EC
end
case idle_initial_type0_aux0
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 0
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type0_aux2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 0
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type1_aux0
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 1
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type1_aux2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 1
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type2_aux0
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 2
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type2_aux2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 2
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type3_aux0
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 3
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type3_aux2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 3
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type4_aux0
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 4
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type4_aux2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 4
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type255_aux0
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 255
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_type255_aux2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 255
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
expectcall 0x1B13B4 0x10193A 0x68928
expectcall 0x1B13B4 0x1017CA 0x68964
expectend RETURNED
end
case idle_initial_Yidentity_A1_B2
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 1
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 2
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
stopat 0x101936
expectreg r4 0x68928
expectreg r5 1
expectreg r15 0xFFF9EFAC
expect 0xFFF9EFD4 4 0x6000
expect 0xFFF9F004 4 0x6000
expectend STOPAT
end
case idle_initial_Yidentity_A2_B1
pc 0x10152C
reg r4 1
reg r5 0
reg r6 0
reg r7 65535
stackarg 0 2
stackarg 1 24576
stackarg 2 0
stackarg 3 0
stackarg 4 32768
stackarg 5 0
stackarg 6 1
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 4294565888
stackarg 11 4294565890
stackarg 12 4294565892
stackarg 13 4294565894
stackarg 14 4294565896
stackarg 15 4294565898
stackarg 16 4294565900
stopat 0x101936
expectreg r4 0x68928
expectreg r5 2
expectreg r15 0xFFF9EFAC
expect 0xFFF9EFD4 4 0x6000
expect 0xFFF9F004 4 0x6000
expectend STOPAT
end
