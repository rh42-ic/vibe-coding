# Sources and Provenance

Collected & verified 2026-12-06.

## Official Documentation Corpus

- **Source PDF**: `yosyshq-readthedocs-io-yosys-en-latest.pdf`
  - Title: *YosysHQ Yosys, Version 0.71-dev* (Dec 05, 2026, 710 pages)
- **Transcribed Knowledge Base**: `references/docs/`
  - Tier 1 Master Index: `references/docs/INDEX.md`
  - Tier 2 Indexes: `guide/INDEX.md`, `commands/INDEX.md` (310 CLI commands), `cells/INDEX.md` (254 internal cells)
  - Tier 3 Content: 19 Markdown chapter/category files covering Chapters 1–10 (guide, internals, synthesis primer, RTLIL, auxiliary programs, internal cell library, and full command reference).

## Verification & Test Environment

- **Yosys**: `Yosys 0.71+140 (git sha1 0aea618d4)` at `/usr/bin/yosys`
  - Auxiliary tools verified: `yosys-abc`, `yosys-smtbmc`, `yosys-filterlib`, `dot`
  - Built-in frontends verified: `read_verilog`, `read_slang`, `read_liberty`, `tcl`
- **Reference Test Library**: Nangate45 (`PDKv1.3_v2010_12.Apache.CCL`, open-source standard-cell library used for verification)
  - Liberty: `lib/NangateOpenCellLibrary_typical.lib` (135 cell types)
  - Helper map files: `cells_adders.v`, `cells_clkgate.v`, `cells_latch.v`, `config.mk`

## Verified Templates (`assets/`)

- `assets/asic-ys`: Ran against Nangate45 (`acc_pipe`, 257 cells, 434.378 area, `0 problems`, `PASS`). Sample reports saved in `assets/asic-ys/sample_report/`.
- `assets/asic-tcl`: Ran against Nangate45 with `encoding system utf-8` + `yosys proc` (`257 cells`, `434.378 area`, `0 problems`, `PASS`).
- `assets/generic-rtl`: Ran with `read_slang` + `synth` (`acc_pipe.sv`, `0 problems`, `PASS`).
- `assets/equiv-check`: Ran with `async2sync` + `equiv_make` + `equiv_simple` + `equiv_status -assert` (8/8 `$equiv` cells proven, `PASS`).
