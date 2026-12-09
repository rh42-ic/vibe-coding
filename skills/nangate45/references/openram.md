# OpenRAM Cookbook (freepdk45 = nangate45 SRAM macros)

Source of truth: https://github.com/VLSIDA/OpenRAM (VERSION 1.2.50 at HEAD
`2f7b386`, Dec 2026). All facts verified by actually compiling 8x32 SRAMs on
2026-12-08 with Python 3.14 — no nix, no magic, no ngspice installed.

## Naming: why "freepdk45"?

There is **no** `technology/nangate45` in OpenRAM. The nangate45-compatible
technology directory is `technology/freepdk45/`: same FreePDK45 layer stack and
identical GDS layer numbers as ORFS nangate45 (`metal1=(11,0) … metal10=(29,0)`,
`text/boundary=(239,0)`). OpenRAM's bitcells are its own custom cells (not
Nangate standard cells), which is expected and fine.

## Environment

```bash
git clone https://github.com/VLSIDA/OpenRAM.git
export OPENRAM_HOME=$PWD/OpenRAM/compiler    # must point at compiler/
export OPENRAM_TECH=$PWD/OpenRAM/technology
```

Dependencies (requirements.txt lists more than you need for the no-toolchain
path): **numpy + scikit-learn are sufficient** for netlist and pure-Python macro
output (scipy arrives with scikit-learn). A startup warning about `coverage` is
harmless. Full `python3 -m pip install -e .` inside a venv also works
(`docs/source/basic_setup.md`), as does nix (`nix develop`) — but nix is NOT
required when configs set `use_nix = False`.

Docker is deprecated upstream (`cd docker && make build` still exists).

## Running

```bash
python3 $OPENRAM_HOME/../sram_compiler.py <config.py>   # config is a positional arg
```

or the bundled wrapper `scripts/gen_sram.sh <config.py>` (this skill), which
locates the repo, exports env vars, and bootstraps the venv.

CLI flags (`sram_compiler.py -h`), also settable via `OPENRAM_OPTS`:

| Flag                  | Meaning                                                        |
| --------------------- | -------------------------------------------------------------- |
| `-t TECH`             | override tech name                                             |
| `-v`                  | verbose                                                        |
| `-n / --nocheck`      | disable DRC/LVS (`check_lvsdrc=False`)                         |
| `-c / --characterize` | full ngspice characterization (`analytical_delay=False`); slow |
| `-k`                  | keep temp dir                                                  |
| `-d`                  | interactive debugger                                           |
| `-o NAME` / `-p PATH` | override output name / path                                    |
| `-j N` / `-m N`       | threads / sim threads                                          |
| `-s EXE`              | spice executable                                               |
| `-b`                  | back-annotated (parasitics)                                    |

Key `compiler/options.py` defaults (override in config): `netlist_only=False`,
`check_lvsdrc=False`, `analytical_delay=True`, `use_nix=True` (**must override to
False without nix** — otherwise `globals.py` aborts with "Nix is required for
automatic tool setup, but 'nix' was not found in PATH."),
`route_supplies=True`, `output_path="."`, `num_rw_ports=1`, `num_banks=1`,
`words_per_row=None`, `model_name="elmore"`, `num_threads=1`.

`netlist_only=True` forces `check_lvsdrc=False`.

## Config knobs (verified template in assets/sram_config_example.py)

```python
tech_name = "freepdk45"
word_size = 8 ; num_words = 32 ; num_banks = 1
num_rw_ports = 1 ; num_r_ports = 0 ; num_w_ports = 0
use_nix = False
netlist_only = False     # True = .lib/.v only ; False = + .lef/.gds
check_lvsdrc = False     # magic/netgen DRC/LVS
analytical_delay = True  # ngspice characterization if False (slow)
route_supplies = False
output_path = "out" ; output_name = "sram_8x32"
# nominal_corner_only = False ; process_corners = ["TT"]
# supply_voltages = [0.9, 1.0, 1.1] ; temperatures = [0, 25, 100]
# words_per_row = None ; wmask_groups = None
```

Port naming (compiler/base/verilog.py:50-76): RW port →
`clk0,csb0,web0,addr0,din0,dout0`; W port → `clk0,csb0,addr0,din0`;
R port → `clk0,csb0,addr0,dout0`. Multi-port configs get indices `0,1,2…`;
`vdd/gnd` exist only behind `` `ifdef USE_POWER_PINS ``. Data is separate
`din0`/`dout0` (not inout).

## Outputs (verified, 8x32 example)

Always written: `.sp` (netlist), `.lvs.sp`, `.v` (behavioral model,
`parameter DELAY=3`), `.lib` per corner, `.py` (resolved config), `.html`
(datasheet), `.log`; plus stim files (`functional_stim.sp`, `delay_stim.sp`,
`delay_meas.sp`, `functional_meas.sp`, `trimmed.sp`, `sram.sp`) in the output
dir. With `netlist_only=False` also: **`.lef`** (abstract, UNITS DATABASE
MICRONS 2000, `CLASS BLOCK`, `SYMMETRY X Y R90`) and **`.gds`** (pure-Python
layout; 8x32 macro: SIZE 46.855 BY 53.445 µm, 524 KB GDS, pins on `metal4`).

Corners: Liberty is emitted per corner as
`{output_name}_{CORNER}_{V}_{T}.lib` — FF/SS at nominal 1.0 V/25 °C plus TT
across all configured voltages/temperatures (7 files for the default
FF/SS/TT × 0.9/1.0/1.1 V × 0/25/100 °C grid). Set `nominal_corner_only=True`
for a single `TT_1p0V_25C.lib`.

Liberty anatomy (compiler/characterizer/lib.py): `cell (sram_8x32)` with
`memory() { type: ram; address_width: 5; word_width: 8 }`, **`dont_use : true`**,
`bus(din0)`/`bus(dout0)` each with `pin(din0[7:0])` timing groups,
`memory_write()/memory_read()` attributes, `pg_pin(vdd/gnd)`, analytical
setup/hold/constraint tables. Because of `dont_use`, yosys/ABC will never map
gates into the SRAM cell even if the lib is present.

## Toolchain tiers

| Tier            | Config                                                      | Needs                                   | Produces                 |
| --------------- | ----------------------------------------------------------- | --------------------------------------- | ------------------------ |
| Netlist         | `netlist_only=True`, `use_nix=False`                        | numpy, scikit-learn                     | `.lib` ×7, `.v`, `.sp`   |
| Macro           | `netlist_only=False`, `check_lvsdrc=False`, `use_nix=False` | same                                    | + `.lef`, `.gds`         |
| Characterized   | `-c` (or `analytical_delay=False`)                          | ngspice (via nix/docker)                | simulated timing         |
| Verified layout | `check_lvsdrc=True`                                         | magic, netgen, klayout (via nix/docker) | DRC/LVS-clean macro, PEX |

## Yosys integration (verified end-to-end, exit 0)

```tcl
read_liberty -lib <nangate45>/lib/NangateOpenCellLibrary_typical.lib
read_liberty -lib out/sram_8x32_TT_1p1V_25C.lib
read_verilog design.v            ;# instantiates sram_8x32
hierarchy -check -top design     ;# passes: lib-only blackbox declaration suffices
synth -top design -flatten       ;# SRAM survives as a blackbox instance
dfflibmap -liberty <stdcell.lib> ;# stdcell lib ONLY
abc -liberty <stdcell.lib>       ;# stdcell lib ONLY
```

- The SRAM Liberty alone satisfies `hierarchy -check` — no stub Verilog needed.
- Do not read the SRAM `.v` behavioral model in the same yosys run as its
  Liberty (duplicate module definition); the `.v` is for simulation.
- Passing the SRAM lib to `abc` is unnecessary; `dont_use` would exclude it, but
  map logic only against the stdcell lib.

## ORFS integration

Pattern from `designs/nangate45/swerv_wrapper/config.mk` (fakeram macros) —
for OpenRAM macros add a GDS line:

```make
export ADDITIONAL_LEFS = /path/to/sram_8x32.lef
export ADDITIONAL_LIBS = /path/to/sram_8x32_TT_1p1V_25C.lib
export ADDITIONAL_GDS  = /path/to/sram_8x32.gds
```

ORFS reads ADDITIONAL_LIBS at synthesis (macro auto-blackboxed from Liberty;
`SYNTH_BLACKBOXES` only needed for cells with no Liberty), OpenROAD places via
LEF, final GDS merge uses ADDITIONAL_GDS. No `GDS_ALLOW_EMPTY` needed (that is
a fakerom-only workaround). Pins on `metal4` are routable (platform
`MIN_ROUTING_LAYER=metal2`).

## Troubleshooting / gotchas (all observed)

- `ModuleNotFoundError: No module named 'numpy'` / `'sklearn'` → install those
  two; nothing else needed for tiers 1–2.
- "Nix is required for automatic tool setup" → set `use_nix = False` in config.
- `coverage` pip warning at startup → harmless.
- "Didn't find 1rw 0w 0r port bitcell. Using the parameterized bitcell" →
  expected; open repo ships parameterized cells, density-optimal cells absent.
- Corner naming looks odd (FF_1p0V) → by design: FF/SS only at nominal PVT,
  TT swept. Check the `.html` datasheet for the full grid.
- Python 3.14 works (numpy + scikit-learn wheels install fine).
- Voltage mismatch: freepdk45 nominal 1.0 V vs ORFS nangate45 1.1 V rail → use
  `TT_1p1V_25C.lib` for ORFS-consistent timing.
