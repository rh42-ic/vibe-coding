# Yosys Official Documentation Knowledge Base (Tier 1 Master Index)

Transcribed from official manual: **YosysHQ Yosys, Version 0.71-dev (Dec 05, 2026)**, 710 pages.
Use progressive disclosure: start here (Tier 1) -> open the relevant Tier 2 index -> read only the target section/command in Tier 3.

## Tier 2 Indexes

| Area | Index File | What's Inside |
|---|---|---|
| User & Internals Guide | [guide/INDEX.md](guide/INDEX.md) | Getting started, synthesis flow, FSM/memory/opt/ABC, selections, formal, Pyosys, RTLIL internals (Ch. 1–8) |
| Command Line Reference | [commands/INDEX.md](commands/INDEX.md) | All Yosys commands & passes alphabetically + by category (Ch. 10) |
| Internal Cell Library | [cells/INDEX.md](cells/INDEX.md) | RTLIL word-level (`$*`) and gate-level (`$_*`) cells & properties (Ch. 9) |

## Quick Task-to-Doc Routing

| Looking for... | Go directly to |
|---|---|
| Reading Verilog / SystemVerilog (`read_verilog`, `read_slang`) | [commands/01-io-and-kernel.md](commands/01-io-and-kernel.md) |
| Reading Liberty & mapping DFFs / logic (`read_liberty`, `dfflibmap`, `abc`, `hilomap`) | [commands/05-passes-techmap.md](commands/05-passes-techmap.md) |
| Synthesis reports & checks (`stat`, `check`, `ltp`, `sta`, `show`, `tee`) | [commands/06-passes-design-equiv-sim-status.md](commands/06-passes-design-equiv-sim-status.md) |
| Equivalence checking (`equiv_make`, `equiv_opt`, `equiv_simple`, `equiv_induct`) | [commands/06-passes-design-equiv-sim-status.md](commands/06-passes-design-equiv-sim-status.md) |
| Generic `synth` / `prep` / FPGA `synth_*` | [commands/07-techlibs-generic-and-fpga.md](commands/07-techlibs-generic-and-fpga.md) |
| Optimization passes (`opt`, `opt_expr`, `opt_dff`, `wreduce`, `share`) | [commands/04-passes-opt.md](commands/04-passes-opt.md) |
| Memory & FSM synthesis details & inference patterns | [guide/03a-synthesis-in-detail.md](guide/03a-synthesis-in-detail.md) |
| Selection syntax (`select`, `@name`, `t:$dff`, `%ci`, `%co`) | [guide/03b-scripting-and-debug.md](guide/03b-scripting-and-debug.md) |
| Verilog-2005 / SystemVerilog caveats & attributes (`keep`, `full_case`, `fsm_encoding`) | [guide/03b-scripting-and-debug.md](guide/03b-scripting-and-debug.md) |
| Writing custom `techmap` Verilog rules | [guide/04-yosys-internals.md](guide/04-yosys-internals.md) |

## Transcription Stats

- Indexed guide & reference headings: 740
- Indexed CLI commands: 310
- Indexed internal `$*` cell descriptions: 254
