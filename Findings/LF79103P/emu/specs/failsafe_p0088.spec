# Stock-only P0088 detector probes. No ROM overrides, call stubs, hardware or auth/key-state stimuli.
# Eligibility and near-boundary counters are component inputs, not elapsed-time or car-reachability claims.
# The dispatcher poke supplies only its index801 argument, independently bound by the stock descriptor/dictionary.
case high_edge_28688_old6
pc 0x82B9E
mem 0xfff88c14 2 28688
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 4
expectmask 0xFFF8A17E 1 4 0
expectend RETURNED
end
case high_edge_28689_old6
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 0
expectmask 0xFFF8A17E 1 4 4
expectend RETURNED
end
case high_edge_24590_old2
pc 0x82B9E
mem 0xfff88c14 2 24590
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 2
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 4
expectmask 0xFFF8A17E 1 4 0
expectend RETURNED
end
case high_edge_24591_old2
pc 0x82B9E
mem 0xfff88c14 2 24591
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 2
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 0
expectmask 0xFFF8A17E 1 4 4
expectend RETURNED
end
case high_edge_26000_old2
pc 0x82B9E
mem 0xfff88c14 2 26000
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 2
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 0
expectmask 0xFFF8A17E 1 4 4
expectend RETURNED
end
case high_edge_26000_old6
pc 0x82B9E
mem 0xfff88c14 2 26000
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 4
expectmask 0xFFF8A17E 1 4 0
expectend RETURNED
end
case high_edge_65535_old6
pc 0x82B9E
mem 0xfff88c14 2 65535
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF89017 1 4 0
expectmask 0xFFF8A17E 1 4 4
expectend RETURNED
end
case high_counter_199
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 199
expect 0xFFF8A184 2 200
expectmask 0xFFF8A17E 1 0x44 0
expectend RETURNED
end
case high_counter_200
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expect 0xFFF8A184 2 201
expectmask 0xFFF8A17E 1 0x44 68
expectend RETURNED
end
case high_counter_65535
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 65535
expect 0xFFF8A184 2 65535
expectmask 0xFFF8A17E 1 0x44 68
expectend RETURNED
end
case high_two_calls_cross_boundary
pc 0x82B9E
call 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 199
expect 0xFFF8A184 2 201
expectmask 0xFFF8A17E 1 0x44 0x44
expectend RETURNED
end
case high_recover_999
pc 0x82B9E
mem 0xfff88c14 2 24590
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 66
mem 0xfff8a184 2 200
mem 0xfff8a17e 1 68
mem 0xfff8a186 2 999
expect 0xFFF8A186 2 1000
expectmask 0xFFF8A17E 1 0x44 68
expectend RETURNED
end
case high_recover_1000
pc 0x82B9E
mem 0xfff88c14 2 24590
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 66
mem 0xfff8a184 2 200
mem 0xfff8a17e 1 68
mem 0xfff8a186 2 1000
expect 0xFFF8A186 2 1001
expectmask 0xFFF8A17E 1 0x44 0
expectend RETURNED
end
case dev_edge_9836
pc 0x82B9E
mem 0xfff88c14 2 23836
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
expectmask 0xFFF8A17E 1 0x41 0
expect 0xFFF8A2B8 2 9836
expectend RETURNED
end
case dev_edge_9837
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
expectmask 0xFFF8A17E 1 0x41 65
expect 0xFFF8A2B8 2 9836
expectend RETURNED
end
case dev_counter_999
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 999
expect 0xFFF8A18C 2 1000
expectmask 0xFFF8A17E 1 0x41 0
expectend RETURNED
end
case dev_counter_1000
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
expect 0xFFF8A18C 2 1001
expectmask 0xFFF8A17E 1 0x41 65
expectend RETURNED
end
case dev_counter_65535
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 65535
expect 0xFFF8A18C 2 65535
expectmask 0xFFF8A17E 1 0x41 65
expectend RETURNED
end
case dev_two_calls_cross_boundary
pc 0x82B9E
call 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 999
expect 0xFFF8A18C 2 1001
expectmask 0xFFF8A17E 1 0x41 0x41
expectend RETURNED
end
case dev_recover_999
pc 0x82B9E
mem 0xfff88c14 2 23836
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 22
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
mem 0xfff8a17e 1 65
mem 0xfff8a18e 2 999
expect 0xFFF8A18E 2 1000
expectmask 0xFFF8A17E 1 0x41 65
expectend RETURNED
end
case dev_recover_1000
pc 0x82B9E
mem 0xfff88c14 2 23836
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 22
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
mem 0xfff8a17e 1 65
mem 0xfff8a18e 2 1000
expect 0xFFF8A18E 2 1001
expectmask 0xFFF8A17E 1 0x41 0
expectend RETURNED
end
case dev_mode_disabled_0
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 0
mem 0xfff8a18c 2 1000
expect 0xFFF8A2B8 2 65535
expect 0xFFF8A18C 2 0
expect 0xFFF8A18E 2 1
expectmask 0xFFF8A17E 1 1 0
expectend RETURNED
end
case dev_mode_disabled_1
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 1
mem 0xfff8a18c 2 1000
expect 0xFFF8A2B8 2 65535
expect 0xFFF8A18C 2 0
expect 0xFFF8A18E 2 1
expectmask 0xFFF8A17E 1 1 0
expectend RETURNED
end
case dev_mode_disabled_2
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 2
mem 0xfff8a18c 2 1000
expect 0xFFF8A2B8 2 65535
expect 0xFFF8A18C 2 0
expect 0xFFF8A18E 2 1
expectmask 0xFFF8A17E 1 1 0
expectend RETURNED
end
case dev_mode_disabled_4
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 4
mem 0xfff8a18c 2 1000
expect 0xFFF8A2B8 2 65535
expect 0xFFF8A18C 2 0
expect 0xFFF8A18E 2 1
expectmask 0xFFF8A17E 1 1 0
expectend RETURNED
end
case dev_mode_disabled_255
pc 0x82B9E
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 255
mem 0xfff8a18c 2 1000
expect 0xFFF8A2B8 2 65535
expect 0xFFF8A18C 2 0
expect 0xFFF8A18E 2 1
expectmask 0xFFF8A17E 1 1 0
expectend RETURNED
end
case gate_permission
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 0
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_inhibit
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
mem 0xfff89566 1 1
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_transition
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
mem 0xfff9dd60 1 32
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_stability
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 149
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_delay
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
mem 0xfff8901a 2 2
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_target_step
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10821
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_run_time
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 9999
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case gate_qualified_short_time
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 999
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 17
mem 0xfff8a180 2 17
mem 0xfff8a182 2 17
mem 0xfff8a186 2 17
mem 0xfff8a188 2 17
mem 0xfff8a18a 2 17
mem 0xfff8a18c 2 17
mem 0xfff8a18e 2 17
mem 0xfff8a17e 1 69
mem 0xfff81077 1 1
expect 0xfff8a180 2 0
expect 0xfff8a182 2 0
expect 0xfff8a184 2 0
expect 0xfff8a186 2 0
expect 0xfff8a188 2 0
expect 0xfff8a18a 2 0
expect 0xfff8a18c 2 0
expect 0xfff8a18e 2 0
expectmask 0xFFF89017 1 6 6
expectmask 0xFFF8A17E 1 0x45 0x45
expectend RETURNED
end
case target_delta_allowed_10820_10000
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10820
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF8A17E 1 0x44 0x44
expectend RETURNED
end
case target_delta_allowed_10000_10820
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10820
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF8A17E 1 0x44 0x44
expectend RETURNED
end
case delay_one_decrements_to_zero
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8901a 2 1
expect 0xFFF8901A 2 0
expectmask 0xFFF8A17E 1 0x44 0x44
expectend RETURNED
end
case qualified_run_time_boundary
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 1000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff81077 1 1
expectmask 0xFFF8A17E 1 0x44 0x44
expectend RETURNED
end
case qualification_counter_99
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 1000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8a7b8 2 99
mem 0xfff8d56c 2 15360
expectmask 0xFFF81077 1 1 0
expectmask 0xFFF8A17E 1 0x44 0
expectend RETURNED
end
case qualification_counter_100
pc 0x82B9E
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 1000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8a7b8 2 100
mem 0xfff8d56c 2 15360
expectmask 0xFFF81077 1 1 1
expectmask 0xFFF8A17E 1 0x44 68
expectend RETURNED
end
case inactive_then_armed_hysteresis
pc 0x82B9E
call 0x82B9E
mem 0xfff88c14 2 26000
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 0
mem 0xfff8a184 2 200
pin 0xFFF891F6 1 0 0 1
pin 0xFFF891F6 1 2 1 2
expectmask 0xFFF89017 1 4 4
expect 0xFFF8A184 2 0
expectmask 0xFFF8A17E 1 4 0
expectend RETURNED
end
case named_high
pc 0x82B9E
call 0xA175C
call 0xA1FF0
call 0x8E7EA
poke 0xA175C reg r4 801
mem 0xFFF99809 1 8
mem 0xfff88c14 2 28689
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF8A17E 1 0x45 0x44
expectmask 0xFFF813C4 1 2 2
expectmask 0xFFF8926A 1 0xC0 64
expectend RETURNED
end
case named_high_healthy
pc 0x82B9E
call 0xA175C
call 0xA1FF0
call 0x8E7EA
poke 0xA175C reg r4 801
mem 0xFFF99809 1 8
mem 0xfff88c14 2 28688
mem 0xfff8c062 2 10000
mem 0xfff89020 2 10000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
expectmask 0xFFF8A17E 1 0x45 0
expectmask 0xFFF813C4 1 2 0
expectmask 0xFFF8926A 1 0xC0 0
expectend RETURNED
end
case named_deviation
pc 0x82B9E
call 0xA175C
call 0xA1FF0
call 0x8E7EA
poke 0xA175C reg r4 801
mem 0xFFF99809 1 8
mem 0xfff88c14 2 23837
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
expectmask 0xFFF8A17E 1 0x45 0x41
expectmask 0xFFF813C4 1 2 2
expectmask 0xFFF8926A 1 0xC0 128
expectend RETURNED
end
case named_deviation_healthy
pc 0x82B9E
call 0xA175C
call 0xA1FF0
call 0x8E7EA
poke 0xA175C reg r4 801
mem 0xFFF99809 1 8
mem 0xfff88c14 2 23836
mem 0xfff8c062 2 14000
mem 0xfff89020 2 14000
mem 0xfff8901c 2 150
mem 0xfff88e06 2 10000
mem 0xfff891f6 1 2
mem 0xfff89017 1 6
mem 0xfff8a184 2 200
mem 0xfff8b10e 1 3
mem 0xfff8a18c 2 1000
expectmask 0xFFF8A17E 1 0x45 0
expectmask 0xFFF813C4 1 2 0
expectmask 0xFFF8926A 1 0xC0 0
expectend RETURNED
end
