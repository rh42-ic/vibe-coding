# OpenRAM SRAM config — verified working example (2026-12-08, OpenRAM 1.2.50, Python 3.14).
# Run:  python3 $OPENRAM_HOME/../sram_compiler.py sram_config_example.py
# with  OPENRAM_HOME=<OpenRAM repo>/compiler  OPENRAM_TECH=<OpenRAM repo>/technology
# or:   gen_sram.sh sram_config_example.py

# --- Geometry: 8-bit words x 32 words = 256 bits ---
word_size = 8
num_words = 32
num_banks = 1  # default 1

# --- Ports ---
num_rw_ports = 1  # read-write port -> clk0,csb0,web0,addr0,din0,dout0
num_r_ports = 0  # read-only  -> clkN,csbN,addrN,doutN
num_w_ports = 0  # write-only -> clkN,csbN,addrN,dinN

# --- Technology ---
tech_name = "freepdk45"  # the nangate45-compatible OpenRAM technology

# --- Toolchain toggles: no nix / magic / netgen / ngspice needed ---
use_nix = False  # REQUIRED on machines without nix
netlist_only = False  # True  -> .lib/.v only (fast path, ~0.5 s)
# False -> also .lef + .gds (macro path, still no magic)
check_lvsdrc = False  # magic/netgen DRC/LVS; keep False without the toolchain
analytical_delay = True  # analytical Liberty timing; False needs ngspice (slow)
route_supplies = False

# --- Output ---
output_path = "out"
output_name = "sram_8x32"

# --- Optional knobs (defaults shown) ---
# nominal_corner_only = False  # True -> single TT_1p0V_25C lib instead of 7 corners
# process_corners = ["TT"]     # with supply/temperature cross product
# supply_voltages = [0.9, 1.0, 1.1]
# temperatures = [0, 25, 100]
# words_per_row = None         # derive from word_size; force e.g. 4 to mux cells
# wmask_groups = None          # write mask support (omitted by default)
