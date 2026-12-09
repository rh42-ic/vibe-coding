---

name: nangate45
description: Nangate45 (FreePDK45) backend resource skill. Use this skill whenever the user mentions nangate45, Nangate45, NangateOpenCellLibrary, FreePDK45, 45nm open-source standard cells, needs a .lib/.lef/.gds standard cell library for yosys synthesis or OpenROAD P&R, wants to download OpenROAD-flow-scripts (ORFS) platform assets, or wants SRAM macros generated with OpenRAM (single-port, multi-port, netlist-only or full LEF/GDS macro). Trigger even when the user just says "get me a standard cell library for yosys" or "I need an SRAM for my design" without naming nangate45 — this is the recommended open-source 45nm flow companion to the yosys skill.
---

# Nangate45 Backend Resources (ORFS + OpenRAM)

Nangate45 is the de-facto open-source 45nm target for yosys synthesis and OpenROAD
place-and-route. It is **not** a real PDK: the Nangate Open Cell Library
(`PDKv1.3_v2010_12.Apache.CCL`, 135 cells, VDD = 1.1 V) is a purposely
non-manufacturable academic library built on FreePDK45. Everything you need is
free, but scattered across two GitHub projects:

- **OpenROAD-flow-scripts (ORFS)** — canonical distribution of the standard-cell
  platform: Liberty, LEF, GDS, CDL, config, plus 27 pre-generated `fakeram45_*`
  SRAM Liberty/LEF pairs.
- **OpenRAM** — SRAM macro generator. Its compatible technology is
  `technology/freepdk45/` (there is no `technology/nangate45`), which uses the
  same FreePDK45 layer stack as ORFS nangate45.

This skill is knowledge-first: read the section you need, run the bundled
scripts, and consult the references for details. Verified end-to-end on
2026-12-08 (Python 3.14, no nix/magic/ngspice installed): asset download,
OpenRAM netlist path, OpenRAM macro path (LEF+GDS), and yosys synthesis with
both libraries.

## 1. Get the platform assets

Fastest path — sparse clone, no OpenROAD install needed. Use
`scripts/get_nangate45.sh` or do it by hand:

```bash
git clone --depth 1 --filter=blob:none --sparse \
  https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts.git
cd OpenROAD-flow-scripts
git sparse-checkout set flow/platforms/nangate45/lib   # ~7 MB
# for full P&R assets (lef/gds/cdl/drc): git sparse-checkout set flow/platforms/nangate45
```

If GitHub is unreachable from the host, `export HTTPS_PROXY=http://<proxy>:<port>`
first. After checkout the key files live under `flow/platforms/nangate45/`:

| File                                              | Purpose                                                            |
| ------------------------------------------------- | ------------------------------------------------------------------ |
| `lib/NangateOpenCellLibrary_typical.lib` (6.4 MB) | **The synthesis library** — feed this to yosys                     |
| `lib/fakeram45_*.lib` ×27                         | Pre-generated SRAM Liberty (netlists only, no GDS)                 |
| `lef/NangateOpenCellLibrary.tech.lef`             | Layer/via/site definitions (FreePDK45_38x28_10R_NP_162NW_34O site) |
| `lef/NangateOpenCellLibrary.macro.mod.lef`        | Standard-cell abstracts for P&R                                    |
| `gds/NangateOpenCellLibrary.gds`                  | Cell layouts for final GDS merge                                   |
| `cdl/NangateOpenCellLibrary.cdl`                  | Connectivity source for LVS                                        |
| `config.mk`                                       | Platform config consumed by ORFS `flow/Makefile`                   |
| `fakeram.cfg`                                     | fakeram generator config (27 listed SRAM sizes)                    |

Full asset inventory, config.mk variable map, ORFS install routes
(Docker / prebuilt / Bazel / source), and example designs (gcd, aes,
swerv_wrapper with fakeram macros): read `references/orfs-platform.md`.

## 2. Synthesize with yosys

With the Tier-0 assets above, synthesis needs exactly one file:

```tcl
# synth.ys
read_liberty -lib flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
read_verilog design.v
synth -top design
dfflibmap -liberty flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
abc -liberty flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
setundef -zero
clean
stat -liberty flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
```

Platform conventions that matter for mapping quality (from ORFS
`flow/platforms/nangate45/config.mk`):

- **DONT_USE_CELLS**: `TAPCELL_X1 FILLCELL_X1 AOI211_X1 OAI211_X1` — the first two
  are physical-only cells, the two complex AOI/OAI gates break ABC mapping.
- **Tie cells**: `LOGIC1_X1/Z` (TIEHI), `LOGIC0_X1/Z` (TIELO); ABC driver cell
  `BUF_X1`, load `ABC_LOAD_IN_FF=3.898`.
- yosys support details, `dont_use` handling, and the full yosys flow live in the
  **yosys skill** — read it for the synthesis mechanics themselves.

## 3. Generate SRAM macros with OpenRAM

OpenRAM's `freepdk45` technology is the nangate45-compatible SRAM source. Its
bitcells are OpenRAM's own custom cells (not Nangate standard cells), but the
layer stack and layer names match ORFS exactly (`metal1=11/0 … metal10=29/0` in
both), so generated macros drop into the ORFS nangate45 flow.

### 3.1 Install (verified, ~1 min)

```bash
git clone https://github.com/VLSIDA/OpenRAM.git
export OPENRAM_HOME=$PWD/OpenRAM/compiler
export OPENRAM_TECH=$PWD/OpenRAM/technology
# minimal deps — this is all you need for the no-tools path:
python3 -m venv /tmp/orvenv && source /tmp/orvenv/bin/activate
pip install numpy scikit-learn
```

`scipy` comes with scikit-learn. The `coverage` warning at startup is harmless.
No nix: OpenRAM wants nix by default — **always set `use_nix = False` in the
config** or it aborts with "Nix is required for automatic tool setup".

### 3.2 Config + run

Write a config file (plain Python; a commented, verified template is in
`assets/sram_config_example.py`):

```python
tech_name = "freepdk45"
word_size = 8
num_words = 32
num_rw_ports = 1          # + num_r_ports / num_w_ports for multi-port
use_nix = False
netlist_only = True       # fast path; False also emits .lef/.gds
check_lvsdrc = False      # no magic/netgen needed
analytical_delay = True   # no ngspice needed
route_supplies = False
output_path = "out"
output_name = "sram_8x32"
```

```bash
python3 $OPENRAM_HOME/../sram_compiler.py config.py
```

Or use the wrapper: `scripts/gen_sram.sh <config.py>` (locates the repo, sets
env, creates the venv with minimal deps on first use).

### 3.3 Two paths, verified locally

|                | Netlist path (`netlist_only=True`)                                   | Macro path (`netlist_only=False`, `check_lvsdrc=False`) |
| -------------- | -------------------------------------------------------------------- | ------------------------------------------------------- |
| Extra deps     | none                                                                 | none (layout is pure Python)                            |
| Outputs        | `.lib` per corner ×7, `.v`, `.sp`, `.lvs.sp`, `.py`, `.html`, `.log` | same **plus `.lef` + `.gds`**                           |
| Runtime (8×32) | 0.5 s                                                                | 5.9 s                                                   |
| Good for       | yosys-only synthesis                                                 | yosys + OpenROAD P&R                                    |

Liberty files are emitted **per corner**, e.g. `sram_8x32_TT_1p1V_25C.lib`
(corners: FF/SS at nominal 1.0 V/25 °C, TT across 0.9–1.1 V and 0–100 °C).
For ORFS nangate45 integration pick `TT_1p1V_25C` to match the platform's
1.1 V rail (`PWR_NETS_VOLTAGES=VDD 1.1`).

The Verilog model ports are `clk0, csb0, web0, addr0, din0, dout0` (RW port;
multi-port configs append `1`, `2`… and W/R-only ports drop `web0`/`dout0`
respectively; `vdd/gnd` only behind `ifdef USE_POWER_PINS`).

### 3.4 Consume in yosys (verified end-to-end)

```tcl
read_liberty -lib flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
read_liberty -lib out/sram_8x32_TT_1p1V_25C.lib   ;# declares SRAM as blackbox
read_verilog design.v                             ;# instantiates sram_8x32
hierarchy -check -top design                      ;# passes with lib-only blackbox
synth -top design -flatten                        ;# SRAM survives as an instance
dfflibmap -liberty ... ; abc -liberty <stdcell.lib ONLY>
```

- Do **not** pass the SRAM Liberty to `abc`/`dfflibmap` — map logic to stdcells
  only. (The SRAM cell carries `dont_use : true` in its Liberty, so yosys would
  exclude it anyway, but explicit is better.)
- Do **not** also read the SRAM `.v` model in synthesis — it is a behavioral
  simulation model; reading it alongside the Liberty creates a duplicate module.
  Use it for testbenches only.
- A complete verified example: `assets/sram_top_example.v` +
  `assets/yosys_sram_example.ys`.

### 3.5 Consume in ORFS P&R

In the design's `config.mk` (pattern proven by ORFS `designs/nangate45/swerv_wrapper`,
which hooks fakeram macros the same way):

```make
export ADDITIONAL_LEFS  = /path/to/sram_8x32.lef
export ADDITIONAL_LIBS  = /path/to/sram_8x32_TT_1p1V_25C.lib
export ADDITIONAL_GDS   = /path/to/sram_8x32.gds
```

ORFS reads the Liberty at synthesis (macro becomes a blackbox automatically; no
need to list the behavioral `.v` in `VERILOG_FILES`), and OpenROAD uses the LEF
for placement and the GDS for the final merge. Generated OpenRAM macros have
real GDS, so unlike fakeram they need no `GDS_ALLOW_EMPTY`. Pin layer is
`metal4` (routable; ORFS `MIN_ROUTING_LAYER=metal2`).

### 3.6 fakeram alternative

For common sizes ORFS already ships ready-made `fakeram45_*.lib/lef` (27 sizes
in `flow/platforms/nangate45/lib/`, e.g. `fakeram45_64x32`, `fakeram45_2048x39`).
Use those when the size matches and you don't need GDS; use OpenRAM when you
need a custom size, GDS, or real characterization.

## 4. Caveats

- OpenRAM freepdk45 nominal corner is **1.0 V**; ORFS nangate45 runs at **1.1 V**.
  Select the `TT_1p1V_25C` Liberty for platform-consistent timing; the `.html`
  datasheet lists all corners.
- The OpenRAM bitcell is OpenRAM's own (with a warning
  "Didn't find 1rw 0w 0r port bitcell. Using the parameterized bitcell" —
  expected, density-optimal cells are not in the open repo).
- nangate45 is non-manufacturable by design — never present its GDS as
  tape-out-ready.
- DRC/LVS/PEX and ngspice characterization need the full toolchain (nix or
  docker; see `references/openram.md`). Without them the flow still produces
  valid Liberty/LEF/GDS via analytical models.

## 5. File map

- `scripts/get_nangate45.sh` — sparse-clone helper (`lib` only by default, `--full` for all platform assets)
- `scripts/gen_sram.sh` — OpenRAM wrapper (env + venv + sram_compiler)
- `assets/sram_config_example.py` — commented, verified config template
- `assets/sram_top_example.v` + `assets/yosys_sram_example.ys` — verified yosys integration example
- `references/orfs-platform.md` — ORFS asset inventory, config.mk map, install routes, fakeram, design examples
- `references/openram.md` — full OpenRAM cookbook: CLI flags, config options, output anatomy, corners, ports, toolchain tiers, troubleshooting, verified run log
