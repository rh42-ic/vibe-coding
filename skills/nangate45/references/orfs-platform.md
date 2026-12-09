# ORFS Nangate45 Platform Reference

Source of truth: https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts
(platform `flow/platforms/nangate45`). Facts below verified against ORFS HEAD
`e11f4f1` (Dec 2026).

## Contents

### What nangate45 is

- Nangate Open Cell Library, version `PDKv1.3_v2010_12.Apache.CCL`
  (per `flow/platforms/nangate45/README.md`), 135 cell types, 45 nm.
- Original library: https://projects.si2.org/openeda.si2.org/project/showfiles.php?group_id=63#503
- ORFS modifications: abstract generation from GDS, added files required for
  the OpenROAD flow, AOI21_X1 CONTACT.5 fix.
- Purposely non-manufacturable; open-source licensed (Apache/CCL).
- Power rail: VDD = 1.1 V (`PWR_NETS_VOLTAGES=VDD 1.1`), site
  `FreePDK45_38x28_10R_NP_162NW_34O`.

### Asset inventory (`flow/platforms/nangate45/`)

| Path                                                                                                                                     | What                           | Notes                                                           |
| ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | --------------------------------------------------------------- |
| `lib/NangateOpenCellLibrary_typical.lib`                                                                                                 | Standard-cell Liberty (6.4 MB) | THE synthesis library                                           |
| `lib/fakeram45_*.lib`                                                                                                                    | 27 SRAM Liberty files             | netlist-only macros, no GDS (needs `GDS_ALLOW_EMPTY=fakeram.*`) |
| `lef/NangateOpenCellLibrary.tech.lef`                                                                                                    | tech LEF                       | layers/vias/site                                                |
| `lef/NangateOpenCellLibrary.macro.mod.lef`                                                                                               | stdcell abstract LEF           | for P&R                                                         |
| `lef/NangateOpenCellLibrary.macro.rect.lef`, `macro.mod.lef`                                                                             | variants                       | rect variant for extraction flows                               |
| `lef/fakeram45_*.lef`                                                                                                                    | 27 SRAM abstracts              | match the fakeram libs                                          |
| `gds/NangateOpenCellLibrary.gds`                                                                                                         | stdcell layouts                | final GDS merge                                                 |
| `cdl/NangateOpenCellLibrary.cdl`                                                                                                         | connectivity                   | LVS source                                                      |
| `drc/FreePDK45_drc.py`                                                                                                                   | KLayout DRC script             |                                                                 |
| `config.mk`                                                                                                                              | platform config                | consumed by `flow/Makefile`                                     |
| `FreePDK45.lyp/.lyt`                                                                                                                     | KLayout layer props/tech       | `KLAYOUT_TECH_FILE`                                             |
| `magic.tech`                                                                                                                             | magic tech file                |                                                                 |
| `fastroute.tcl`, `setRC.tcl`, `tapcell.tcl`, `make_tracks.tcl`, `global_connect.tcl`, `grid_strategy-M1-M4-M7.tcl`, `rcx_patterns.rules` | flow scripts                   | referenced from config.mk                                       |
| `cells_adders.v`, `cells_clkgate.v`, `cells_latch.v`                                                                                     | cell Verilog models            | latch/clk-gate/adder mapping                                    |
| `fakeram.cfg`, `fakeram.tcl`                                                                                                             | fakeram generator config       | 27 sizes listed                                                 |

Layer map (KLayout `FreePDK45.lyt` == OpenRAM `tech.py`, identical GDS numbers):
`metal1=(11,0) via1=(12,0) metal2=(13,0) … metal10=(29,0)`.

### config.mk variable map (key lines)

```
PROCESS = 45
TECH_LEF     = lef/NangateOpenCellLibrary.tech.lef
SC_LEF       = lef/NangateOpenCellLibrary.macro.mod.lef
LIB_FILES    = lib/NangateOpenCellLibrary_typical.lib $(ADDITIONAL_LIBS)
GDS_FILES    = $(wildcard gds/*.gds) $(ADDITIONAL_GDS)
DONT_USE_CELLS = TAPCELL_X1 FILLCELL_X1 AOI211_X1 OAI211_X1
TIEHI = LOGIC1_X1 Z ;  TIELO = LOGIC0_X1 Z
MIN_BUF_CELL_AND_PORTS = BUF_X1 A Z
LATCH_MAP_FILE / CLKGATE_MAP_FILE / ADDER_MAP_FILE   (cells_latch/clkgate/adders)
ABC_DRIVER_CELL = BUF_X1 ;  ABC_LOAD_IN_FF = 3.898
PLACE_SITE = FreePDK45_38x28_10R_NP_162NW_34O
IO_PLACER_H = metal5 ; IO_PLACER_V = metal6
PDN_TCL = grid_strategy-M1-M4-M7.tcl ; TAP_CELL_NAME = TAPCELL_X1
PLACE_DENSITY = 0.30
MIN_ROUTING_LAYER = metal2 ; MIN_CLK_ROUTING_LAYER = metal4 ; MAX_ROUTING_LAYER = metal10
KLAYOUT_TECH_FILE = FreePDK45.lyt ; KLAYOUT_DRC_FILE = drc/FreePDK45_drc.py
GDS_ALLOW_EMPTY = fakeram.*      # fakeram has no GDS
CDL_FILE = cdl/NangateOpenCellLibrary.cdl
RCX_RULES = rcx_patterns.rules
PWR_NETS_VOLTAGES = VDD 1.1 ; IR_DROP_LAYER = metal1
```

### Installing ORFS itself (when you need to _run_ the flow)

Documented routes (`README.md` at repo root):

1. **Docker** (recommended for new users): `docs/user/BuildWithDocker.md`.
2. **Prebuilt binaries** (Precision Innovations OpenROAD + ORFS scripts): `docs/user/BuildWithPrebuilt.md`.
3. **Bazel**: `bazel-orfs`, installs nothing (see repo README).
4. **Source build**: `./setup.sh` (needs root/sudo on Linux, runs
   `DependencyInstaller.sh`, inits submodules incl. `tools/OpenROAD` and
   `tools/yosys`), then `./build_openroad.sh`; see `docs/user/BuildLocally.md`.
   `env.sh` sets up the environment afterwards.

For synthesis-only use you do **not** need to install ORFS — the platform
assets alone suffice for yosys (see SKILL.md §2). Default design:
`flow/Makefile` line 91: `DESIGN_CONFIG ?= ./designs/nangate45/gcd/config.mk`.

### Makefile integration points for extra macros

`flow/Makefile` (HEAD e11f4f1):

- Lines 107–119: `BLOCK_LEFS`/`BLOCK_LIBS`/`BLOCK_GDS` are evaluated into
  `ADDITIONAL_LEFS`/`ADDITIONAL_LIBS`/`ADDITIONAL_GDS`.
- Lines 477–506: synth/floorplan targets depend on `$(ADDITIONAL_LEFS) $(LIB_FILES)` etc.
- Line 206: KLayout LEF assembly includes `$(SC_LEF) $(ADDITIONAL_LEFS)`.
- `flow/scripts/variables.yaml`: `SYNTH_BLACKBOXES` (:368, "List of cells treated
  as a black box by Yosys"), `SYNTH_BLACKBOXES_FILE` (:377),
  `ADDITIONAL_LEFS` (:1209, hardened macro LEFs, immutable, stored in .odb),
  `ADDITIONAL_LIBS` (:1215, not stored in .odb), `DFF_LIB_FILE` (:1291, single
  Liberty for dfflibmap, takes precedence over DFF_MAP_FILE).
- `flow/scripts/synth.tcl`: reads `SYNTH_BLACKBOXES` and applies `blackbox` per
  module (:65–77) before `synth`; `dfflibmap -liberty $::env(DFF_LIB_FILE)` (:302).

Hardened-macro integration recipe (used by `designs/nangate45/swerv_wrapper/config.mk`
with fakeram macros — the same pattern works for OpenRAM macros):

```make
export ADDITIONAL_LEFS = $(PLATFORM_DIR)/lef/fakeram45_2048x39.lef \
                         $(PLATFORM_DIR)/lef/fakeram45_256x34.lef
export ADDITIONAL_LIBS = $(PLATFORM_DIR)/lib/fakeram45_2048x39.lib \
                         $(PLATFORM_DIR)/lib/fakeram45_256x34.lib
export VERILOG_FILES = ./designs/$(PLATFORM)/src/swerv/swerv_wrapper.sv2v.v \
                       ./designs/$(PLATFORM)/swerv/macros.v
```

OpenRAM macros add `ADDITIONAL_GDS = <path>/sram_X.gds` (fakeram cannot, hence
`GDS_ALLOW_EMPTY=fakeram.*` in the platform config).

### Example designs (`flow/designs/nangate45/`)

- `gcd/config.mk`: `ABC_AREA=1`, `ADDER_MAP_FILE` deliberately empty (adders
  degrade GCD), `CORE_UTILIZATION=55`, `PLACE_DENSITY_LB_ADDON=0.20`,
  `SYNTH_REPEATABLE_BUILD=1`.
- `aes/config.mk`: `DESIGN_NICKNAME=aes`, pre-placed floorplan
  `FLOORPLAN_DEF=aes_ng45_fp.def`, `SETUP_REPAIR_PHASES=PARALLEL_EVAL`,
  `SKIP_INCREMENTAL_REPAIR=1`.
- `swerv_wrapper/config.mk`: hierarchical flow (`OPENROAD_HIERARCHICAL=1`),
  three fakeram macros (2048x39, 256x34, 64x21), `DIE_AREA 0 0 1100 1000`.

### fakeram (pre-generated SRAMs)

- Generator: bsg_fakeram / AcKoucher nangate45 branch; config in
  `flow/platforms/nangate45/fakeram.cfg` (tech 45 nm, VDD 1.1, units ns/ff/nw,
  27 sizes from `fakeram45_64x32` (64-bit words, depth 32) up to
  `fakeram45_2048x39`).
- Ships `.lib` + `.lef` only — no GDS, no behavioral guarantees beyond timing.
- `fakeram.tcl` maps known designs (swerv, bp_*, tinyRocket, cva6…) to sizes and
  copies outputs into the platform dirs.
- Prefer OpenRAM when you need: a size not in the list, GDS, multi-port, or a
  datasheet.
