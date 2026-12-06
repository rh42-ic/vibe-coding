# Yosys ASIC standard-cell synthesis script (.ys)
# Standalone runnable with defaults below, or parameterized via run.py / Makefile.

# 1. Load target cell library (Liberty)
read_liberty -lib __LIB_FILE__

# 2. Read RTL sources
__READ_RTL__

# 3. Elaborate & check design hierarchy
hierarchy -check -top __TOP__
__FLATTEN_CMD__

# 4. Coarse-grain RTL lowering & optimization
proc
opt
fsm
opt
memory
opt

# Catch unintended latches before techmapping
check -nolatches

# 5. Generic technology mapping & pre-map longest topological depth
techmap
opt
ltp -noff

# 6. Flip-flop & combinational mapping to target Liberty cells
dfflibmap -liberty __LIB_FILE__
abc -liberty __LIB_FILE__ __DONT_USE_ARGS__ -D __DELAY_PS__

# 7. Optional tie-cell mapping, clean undefs & dead logic
__HILOMAP_CMD__
setundef -zero
opt_clean -purge

# 8. Post-map verification & reports
check -mapped -assert
tee -o __OUT_DIR__/stat.txt stat -liberty __LIB_FILE__
tee -o __OUT_DIR__/stat.json stat -json -liberty __LIB_FILE__

# 9. Export gate-level netlist & JSON
write_verilog -noattr -noexpr __OUT_DIR__/__TOP___synth.v
write_json __OUT_DIR__/__TOP___synth.json
