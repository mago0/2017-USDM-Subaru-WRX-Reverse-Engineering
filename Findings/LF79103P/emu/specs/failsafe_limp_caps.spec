# Stock-only FAILSAFE limp-cap probes. No ROM overrides, call stubs or auth/key-state inputs.
# Components use explicit SH ABI arguments; real-caller cases prove their flag bindings.
# Identical stock curves are distinguished by logged descriptor calls, not patched cells.
case main_injector_node_0
pc 0xd3920
reg r4 32000
reg r5 2048
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case main_pressure_node_0
pc 0xd3920
reg r4 32000
reg r5 2048
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case main_injector_node_1
pc 0xd3920
reg r4 32000
reg r5 4096
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 26863
expectend RETURNED
end
case main_pressure_node_1
pc 0xd3920
reg r4 32000
reg r5 4096
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 26863
expectend RETURNED
end
case main_injector_node_2
pc 0xd3920
reg r4 32000
reg r5 6144
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 17001
expectend RETURNED
end
case main_pressure_node_2
pc 0xd3920
reg r4 32000
reg r5 6144
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 17001
expectend RETURNED
end
case main_injector_node_3
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_pressure_node_3
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_injector_node_4
pc 0xd3920
reg r4 32000
reg r5 10240
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 9690
expectend RETURNED
end
case main_pressure_node_4
pc 0xd3920
reg r4 32000
reg r5 10240
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 9690
expectend RETURNED
end
case main_injector_node_5
pc 0xd3920
reg r4 32000
reg r5 12288
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 8930
expectend RETURNED
end
case main_pressure_node_5
pc 0xd3920
reg r4 32000
reg r5 12288
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 8930
expectend RETURNED
end
case main_injector_node_6
pc 0xd3920
reg r4 32000
reg r5 14336
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 8653
expectend RETURNED
end
case main_pressure_node_6
pc 0xd3920
reg r4 32000
reg r5 14336
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 8653
expectend RETURNED
end
case main_injector_node_7
pc 0xd3920
reg r4 32000
reg r5 16384
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 8365
expectend RETURNED
end
case main_pressure_node_7
pc 0xd3920
reg r4 32000
reg r5 16384
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 8365
expectend RETURNED
end
case main_injector_node_8
pc 0xd3920
reg r4 32000
reg r5 18432
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 8032
expectend RETURNED
end
case main_pressure_node_8
pc 0xd3920
reg r4 32000
reg r5 18432
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 8032
expectend RETURNED
end
case main_injector_node_9
pc 0xd3920
reg r4 32000
reg r5 20480
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 8065
expectend RETURNED
end
case main_pressure_node_9
pc 0xd3920
reg r4 32000
reg r5 20480
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 8065
expectend RETURNED
end
case main_injector_node_10
pc 0xd3920
reg r4 32000
reg r5 22528
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_node_10
pc 0xd3920
reg r4 32000
reg r5 22528
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_injector_node_11
pc 0xd3920
reg r4 32000
reg r5 24576
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_node_11
pc 0xd3920
reg r4 32000
reg r5 24576
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_injector_node_12
pc 0xd3920
reg r4 32000
reg r5 28672
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_node_12
pc 0xd3920
reg r4 32000
reg r5 28672
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_injector_node_13
pc 0xd3920
reg r4 32000
reg r5 32768
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_node_13
pc 0xd3920
reg r4 32000
reg r5 32768
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_injector_node_14
pc 0xd3920
reg r4 32000
reg r5 36864
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_node_14
pc 0xd3920
reg r4 32000
reg r5 36864
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_injector_node_15
pc 0xd3920
reg r4 32000
reg r5 40960
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_node_15
pc 0xd3920
reg r4 32000
reg r5 40960
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_injector_boundary_0
pc 0xd3920
reg r4 32000
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case main_pressure_boundary_0
pc 0xd3920
reg r4 32000
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case main_injector_boundary_2047
pc 0xd3920
reg r4 32000
reg r5 2047
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case main_pressure_boundary_2047
pc 0xd3920
reg r4 32000
reg r5 2047
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case main_injector_boundary_3072
pc 0xd3920
reg r4 32000
reg r5 3072
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 35349
expectend RETURNED
end
case main_pressure_boundary_3072
pc 0xd3920
reg r4 32000
reg r5 3072
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 35349
expectend RETURNED
end
case main_injector_boundary_5120
pc 0xd3920
reg r4 32000
reg r5 5120
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 21932
expectend RETURNED
end
case main_pressure_boundary_5120
pc 0xd3920
reg r4 32000
reg r5 5120
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 21932
expectend RETURNED
end
case main_injector_boundary_19456
pc 0xd3920
reg r4 32000
reg r5 19456
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 8048
expectend RETURNED
end
case main_pressure_boundary_19456
pc 0xd3920
reg r4 32000
reg r5 19456
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 8048
expectend RETURNED
end
case main_injector_boundary_65535
pc 0xd3920
reg r4 32000
reg r5 65535
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_pressure_boundary_65535
pc 0xd3920
reg r4 32000
reg r5 65535
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case main_baseline_0
pc 0xd3920
reg r4 0
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 10
expectend RETURNED
end
case main_bounded_by_request_0
pc 0xd3920
reg r4 0
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 10
expectend RETURNED
end
case main_baseline_1000
pc 0xd3920
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 1807
expectend RETURNED
end
case main_bounded_by_request_1000
pc 0xd3920
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 1807
expectend RETURNED
end
case main_baseline_10000
pc 0xd3920
reg r4 10000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 17982
expectend RETURNED
end
case main_bounded_by_request_10000
pc 0xd3920
reg r4 10000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_baseline_25600
pc 0xd3920
reg r4 25600
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 46018
expectend RETURNED
end
case main_bounded_by_request_25600
pc 0xd3920
reg r4 25600
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_baseline_32000
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case main_bounded_by_request_32000
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_baseline_65535
pc 0xd3920
reg r4 65535
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case main_bounded_by_request_65535
pc 0xd3920
reg r4 65535
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_pressure_or_0_0
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case main_pressure_or_1_0
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_pressure_or_0_1
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_pressure_or_1_1
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_both_faults
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expectcall 0x1b04bc 0xd3bba 0x65d3c
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_extra_term_without_fault
pc 0xd3920
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 60000
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 63437
expectend RETURNED
end
case main_fault_replaces_extra_term
pc 0xd3920
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 60000
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 1807
expectend RETURNED
end
case main_alternate_mode_zero_without_fault
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expect 0xFFF9D000 2 0
expectend RETURNED
end
case main_fault_replaces_alternate_zero
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 1
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case main_no_injector_lookup
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
stopat 0xd3b82
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case main_no_pressure_lookup
pc 0xd3920
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 4294561792
stackarg 20 4294561794
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b04bc
stopat 0xd3bb6
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case model_injector_node_0
pc 0x18bf70
reg r4 32000
reg r5 2048
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case model_pressure_node_0
pc 0x18bf70
reg r4 32000
reg r5 2048
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case model_injector_node_1
pc 0x18bf70
reg r4 32000
reg r5 4096
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 26863
expectend RETURNED
end
case model_pressure_node_1
pc 0x18bf70
reg r4 32000
reg r5 4096
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 26863
expectend RETURNED
end
case model_injector_node_2
pc 0x18bf70
reg r4 32000
reg r5 6144
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 17001
expectend RETURNED
end
case model_pressure_node_2
pc 0x18bf70
reg r4 32000
reg r5 6144
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 17001
expectend RETURNED
end
case model_injector_node_3
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_pressure_node_3
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_injector_node_4
pc 0x18bf70
reg r4 32000
reg r5 10240
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 9690
expectend RETURNED
end
case model_pressure_node_4
pc 0x18bf70
reg r4 32000
reg r5 10240
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 9690
expectend RETURNED
end
case model_injector_node_5
pc 0x18bf70
reg r4 32000
reg r5 12288
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 8930
expectend RETURNED
end
case model_pressure_node_5
pc 0x18bf70
reg r4 32000
reg r5 12288
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 8930
expectend RETURNED
end
case model_injector_node_6
pc 0x18bf70
reg r4 32000
reg r5 14336
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 8653
expectend RETURNED
end
case model_pressure_node_6
pc 0x18bf70
reg r4 32000
reg r5 14336
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 8653
expectend RETURNED
end
case model_injector_node_7
pc 0x18bf70
reg r4 32000
reg r5 16384
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 8365
expectend RETURNED
end
case model_pressure_node_7
pc 0x18bf70
reg r4 32000
reg r5 16384
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 8365
expectend RETURNED
end
case model_injector_node_8
pc 0x18bf70
reg r4 32000
reg r5 18432
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 8032
expectend RETURNED
end
case model_pressure_node_8
pc 0x18bf70
reg r4 32000
reg r5 18432
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 8032
expectend RETURNED
end
case model_injector_node_9
pc 0x18bf70
reg r4 32000
reg r5 20480
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 8065
expectend RETURNED
end
case model_pressure_node_9
pc 0x18bf70
reg r4 32000
reg r5 20480
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 8065
expectend RETURNED
end
case model_injector_node_10
pc 0x18bf70
reg r4 32000
reg r5 22528
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_node_10
pc 0x18bf70
reg r4 32000
reg r5 22528
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_injector_node_11
pc 0x18bf70
reg r4 32000
reg r5 24576
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_node_11
pc 0x18bf70
reg r4 32000
reg r5 24576
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_injector_node_12
pc 0x18bf70
reg r4 32000
reg r5 28672
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_node_12
pc 0x18bf70
reg r4 32000
reg r5 28672
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_injector_node_13
pc 0x18bf70
reg r4 32000
reg r5 32768
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_node_13
pc 0x18bf70
reg r4 32000
reg r5 32768
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_injector_node_14
pc 0x18bf70
reg r4 32000
reg r5 36864
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_node_14
pc 0x18bf70
reg r4 32000
reg r5 36864
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_injector_node_15
pc 0x18bf70
reg r4 32000
reg r5 40960
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_node_15
pc 0x18bf70
reg r4 32000
reg r5 40960
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_injector_boundary_0
pc 0x18bf70
reg r4 32000
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case model_pressure_boundary_0
pc 0x18bf70
reg r4 32000
reg r5 0
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case model_injector_boundary_2047
pc 0x18bf70
reg r4 32000
reg r5 2047
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case model_pressure_boundary_2047
pc 0x18bf70
reg r4 32000
reg r5 2047
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 43836
expectend RETURNED
end
case model_injector_boundary_3072
pc 0x18bf70
reg r4 32000
reg r5 3072
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 35349
expectend RETURNED
end
case model_pressure_boundary_3072
pc 0x18bf70
reg r4 32000
reg r5 3072
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 35349
expectend RETURNED
end
case model_injector_boundary_5120
pc 0x18bf70
reg r4 32000
reg r5 5120
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 21932
expectend RETURNED
end
case model_pressure_boundary_5120
pc 0x18bf70
reg r4 32000
reg r5 5120
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 21932
expectend RETURNED
end
case model_injector_boundary_19456
pc 0x18bf70
reg r4 32000
reg r5 19456
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 8048
expectend RETURNED
end
case model_pressure_boundary_19456
pc 0x18bf70
reg r4 32000
reg r5 19456
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 8048
expectend RETURNED
end
case model_injector_boundary_65535
pc 0x18bf70
reg r4 32000
reg r5 65535
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_pressure_boundary_65535
pc 0x18bf70
reg r4 32000
reg r5 65535
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 2772
expectend RETURNED
end
case model_baseline_0
pc 0x18bf70
reg r4 0
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 10
expectend RETURNED
end
case model_bounded_by_request_0
pc 0x18bf70
reg r4 0
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 10
expectend RETURNED
end
case model_baseline_1000
pc 0x18bf70
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 1807
expectend RETURNED
end
case model_bounded_by_request_1000
pc 0x18bf70
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 1807
expectend RETURNED
end
case model_baseline_10000
pc 0x18bf70
reg r4 10000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 17982
expectend RETURNED
end
case model_bounded_by_request_10000
pc 0x18bf70
reg r4 10000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_baseline_25600
pc 0x18bf70
reg r4 25600
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 46018
expectend RETURNED
end
case model_bounded_by_request_25600
pc 0x18bf70
reg r4 25600
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_baseline_32000
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case model_bounded_by_request_32000
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_baseline_65535
pc 0x18bf70
reg r4 65535
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case model_bounded_by_request_65535
pc 0x18bf70
reg r4 65535
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_pressure_or_0_0
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case model_pressure_or_1_0
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_pressure_or_0_1
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_pressure_or_1_1
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 1
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_both_faults
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 1
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expectcall 0x1b0520 0x18c200 0x6ba74
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_extra_term_without_fault
pc 0x18bf70
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 60000
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 63437
expectend RETURNED
end
case model_fault_replaces_extra_term
pc 0x18bf70
reg r4 1000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 60000
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 1807
expectend RETURNED
end
case model_alternate_mode_zero_without_fault
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 1
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expect 0xFFF9D000 2 0
expectend RETURNED
end
case model_fault_replaces_alternate_zero
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 1
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 1
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expect 0xFFF9D000 2 11907
expectend RETURNED
end
case model_no_injector_lookup
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
stopat 0x18c1d6
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case model_no_pressure_lookup
pc 0x18bf70
reg r4 32000
reg r5 8192
reg r6 0
reg r7 0
stackarg 0 0
stackarg 1 0
stackarg 2 0
stackarg 3 0
stackarg 4 0
stackarg 5 0
stackarg 6 0
stackarg 7 0
stackarg 8 0
stackarg 9 0
stackarg 10 0
stackarg 11 0
stackarg 12 0
stackarg 13 0
stackarg 14 0
stackarg 15 0
stackarg 16 0
stackarg 17 0
stackarg 18 0
stackarg 19 0
stackarg 20 4294561792
watch 0xFFF9D000 0xFFF9D004
logcall 0x1b0520
stopat 0x18c1fc
expect 0xFFF9D000 2 46019
expectend RETURNED
end
case real_caller_main_injector
pc 0xd29f0
mem 0xFFF8D424 2 8192
mem 0xfff892da 1 8
watch 0xfff8b5ce 0xfff8b5d0
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case real_caller_main_pressure2
pc 0xd29f0
mem 0xFFF8D424 2 8192
mem 0xfff891bc 1 4
watch 0xfff8b5ce 0xfff8b5d0
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case real_caller_main_pressure4
pc 0xd29f0
mem 0xFFF8D424 2 8192
mem 0xfff891bc 1 16
watch 0xfff8b5ce 0xfff8b5d0
logcall 0x1b04bc
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case real_caller_main_no_injector
pc 0xd29f0
mem 0xFFF8D424 2 8192
stopat 0xd3b82
expectend RETURNED
end
case real_caller_main_no_pressure
pc 0xd29f0
mem 0xFFF8D424 2 8192
stopat 0xd3bb6
expectend RETURNED
end
case real_caller_model_injector
pc 0x18bb80
mem 0xFFF8D424 2 8192
mem 0xfff892da 1 8
watch 0xfff8c230 0xfff8c232
logcall 0x1b0520
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case real_caller_model_pressure2
pc 0x18bb80
mem 0xFFF8D424 2 8192
mem 0xfff891bc 1 4
watch 0xfff8c230 0xfff8c232
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case real_caller_model_pressure4
pc 0x18bb80
mem 0xFFF8D424 2 8192
mem 0xfff891bc 1 16
watch 0xfff8c230 0xfff8c232
logcall 0x1b0520
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case real_caller_model_no_injector
pc 0x18bb80
mem 0xFFF8D424 2 8192
stopat 0x18c1d6
expectend RETURNED
end
case real_caller_model_no_pressure
pc 0x18bb80
mem 0xFFF8D424 2 8192
stopat 0x18c1fc
expectend RETURNED
end
case eval_pressure_main_fff8b248_1
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b248 1 1
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b248_2
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b248 1 2
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_1
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 1
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_2
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 2
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_4
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 4
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_8
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 8
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_16
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 16
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_32
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 32
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_pressure_main_fff8b247_64
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 64
logcall 0x1b04bc
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b04bc 0xd3bba 0x65d3c
expectend RETURNED
end
case eval_injector_main_fff8a271_2
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 2
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a271_4
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 4
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a271_8
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 8
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a271_16
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 16
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a292_64
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a292 1 64
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a292_128
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a292 1 128
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a107_1
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 1
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a107_2
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 2
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a107_4
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 4
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_fff8a107_8
pc 0x8E7EA
call 0xd29f0
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 8
logcall 0x1b04bc
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_pressure_model_fff8b248_1
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b248 1 1
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b248_2
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b248 1 2
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_1
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 1
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_2
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 2
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_4
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 4
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_8
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 8
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_16
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 16
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_32
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 32
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_pressure_model_fff8b247_64
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8b247 1 64
logcall 0x1b0520
expectmask 0xFFF891BC 1 0x10 0x10
expectcall 0x1b0520 0x18c200 0x6ba74
expectend RETURNED
end
case eval_injector_model_fff8a271_2
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 2
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a271_4
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 4
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a271_8
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 8
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a271_16
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a271 1 16
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a292_64
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a292 1 64
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a292_128
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a292 1 128
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a107_1
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 1
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a107_2
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 2
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a107_4
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 4
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_fff8a107_8
pc 0x8E7EA
call 0x18bb80
mem 0xFFF99809 1 8
mem 0xFFF8D424 2 8192
mem 0xfff8a107 1 8
logcall 0x1b0520
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_main_active_retention
pc 0x8E7EA
call 0x8E7EA
call 0xd29f0
mem 0xFFF8D424 2 8192
logcall 0x1b04bc
pin 0xFFF99809 1 8
pin 0xFFF8A271 1 2 0 1
pin 0xFFF8A271 1 0 1 3
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b04bc 0xd3b86 0x65d48
expectend RETURNED
end
case eval_injector_main_inactive_clear
pc 0x8E7EA
call 0x8E7EA
call 0xd29f0
mem 0xFFF8D424 2 8192
logcall 0x1b04bc
pin 0xFFF99809 1 8 0 1
pin 0xFFF99809 1 0 1 3
pin 0xFFF8A271 1 2
stopat 0xd3b82
expectmask 0xFFF892DA 1 8 0
expectend RETURNED
end
case eval_pressure_main_active_clear
pc 0x8E7EA
call 0x8E7EA
call 0xd29f0
mem 0xFFF8D424 2 8192
logcall 0x1b04bc
pin 0xFFF99809 1 8
pin 0xFFF8B248 1 1 0 1
pin 0xFFF8B248 1 0 1 3
stopat 0xd3bb6
expectmask 0xFFF891BC 1 0x14 0
expectend RETURNED
end
case eval_injector_model_active_retention
pc 0x8E7EA
call 0x8E7EA
call 0x18bb80
mem 0xFFF8D424 2 8192
logcall 0x1b0520
pin 0xFFF99809 1 8
pin 0xFFF8A271 1 2 0 1
pin 0xFFF8A271 1 0 1 3
expectmask 0xFFF892DA 1 8 8
expectcall 0x1b0520 0x18c1da 0x6ba68
expectend RETURNED
end
case eval_injector_model_inactive_clear
pc 0x8E7EA
call 0x8E7EA
call 0x18bb80
mem 0xFFF8D424 2 8192
logcall 0x1b0520
pin 0xFFF99809 1 8 0 1
pin 0xFFF99809 1 0 1 3
pin 0xFFF8A271 1 2
stopat 0x18c1d6
expectmask 0xFFF892DA 1 8 0
expectend RETURNED
end
case eval_pressure_model_active_clear
pc 0x8E7EA
call 0x8E7EA
call 0x18bb80
mem 0xFFF8D424 2 8192
logcall 0x1b0520
pin 0xFFF99809 1 8
pin 0xFFF8B248 1 1 0 1
pin 0xFFF8B248 1 0 1 3
stopat 0x18c1fc
expectmask 0xFFF891BC 1 0x14 0
expectend RETURNED
end
