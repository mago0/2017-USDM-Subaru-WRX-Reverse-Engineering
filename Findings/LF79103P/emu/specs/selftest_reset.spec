# Self-test: power-on path from the reset vector (PC 0xE8, SP 0xFFFA0000) reaches main at 0xCA0
# with all RAM and IO reading as zero and no stubs. Stock image: 117,119 instructions.
case reset_to_main
pc 0xE8
reg r15 0xFFFA0000
stopat 0xCA0
maxsteps 3000000
watch 0xFFFE0000 0xFFFFFFFF
expectend STOPAT
end
