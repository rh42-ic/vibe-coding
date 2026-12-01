# Sources and provenance

Collected 2026-11-29/30. Local corpus root:
`<local-cocotb-corpus>`.

| Material | Local path | Version / commit |
|---|---|---|
| Official docs (HTML mirror) | `01-official-docs/html/docs.cocotb.org/en/stable/` | `2.1.0.dev3+re85fae95` (stable 2.1 docs) |
| Official docs (RST) | `01-official-docs/sphinx-source-2.1.0/` | tag `v2.1.0`, commit `e85fae957d5c93894740b164ea9cc6567015b954` |
| cocotb source (stable) | `02-cocotb-source-v2.1.0/` | `v2.1.0`, commit `e85fae95` |
| cocotb source (master) | `02-cocotb-source/` | `2.2.0`, commit `326d6369f48bb6f561d3d5c7e22adc5480fc9534` |
| RTLDesignSherpa-DV | `03-RTLDesignSherpa-DV/` | commit `1b83ed11304340a7b1e1908495e6057eb37d0b90` |
| cocotbext-axi | `04-cocotbext-axi/` | commit `264319c17f0869e4d0efb15ad0e6d74e3bef453c`; `__version__=0.1.29` in source, PyPI release 0.1.28 |
| cocotb wiki | `06-cocotb-wiki/` | commit `b14613651e737394520020ad67eb3346597a0e0b` |
| Research notes | `05-notes/` | 5 notes + corpus manifest |

## What was copied into this skill

- `assets/official-examples/`: the 7 examples from
  `02-cocotb-source-v2.1.0/examples/` (`adder`, `analog_model`, `first_steps`,
  `matrix_multiplier`, `mixed_language`, `mixed_signal`, `simple_dff`).

The official docs are NOT bundled; consult the RST sources at
https://github.com/cocotb/cocotb/tree/v2.1.0/docs/source (raw text:
`https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/<file>.rst`).

## What was written from the corpus

- `references/api-cheatsheet.md`, `timing-model.md`,
  `testbench-patterns.md`, `bfm-architecture.md`, `axi-bfm.md`,
  `verification.md`, `troubleshooting.md`, `migration-2x.md`: distilled from
  the official RST, the `cocotb` source, RTLDesignSherpa-DV, and
  cocotbext-axi.
- `assets/runner-basic`, `assets/make-basic`, `assets/bfm-valid-ready`,
  `assets/axil-loopback`: new, minimal, verified templates. They are not
  copies of the upstream projects.

## Verification environment

- OS: Linux (x86_64), project path contains non-ASCII characters.
- Python 3.11.18 in `.venv` (uv-managed).
- cocotb 2.1.0, pytest 9.2.0, cocotb-bus 0.3.0.
- cocotbext-axi 0.1.28 from PyPI.
- Verilator 5.054 2026-11-01.
- All four assets and the 7 official examples were run with Verilator;
  `simple_dff` and `first_steps` were also run via pytest/Makefile.

## Upstream links

- https://docs.cocotb.org/en/stable/
- https://github.com/cocotb/cocotb
- https://github.com/sean-galloway/RTLDesignSherpa-DV
- https://github.com/alexforencich/cocotbext-axi
- https://github.com/cocotb/cocotb/wiki

## Caveats

- The skill targets cocotb 2.1.0. cocotb master (2.2.0-dev) may change APIs;
  check `release_notes.rst` before assuming a 2.2 feature exists.
- RTLDesignSherpa-DV's `tests/sim` uses `cocotb-test` (1.x era). It is a
  source of architecture and style, not a runnable 2.1 dependency.
- `cocotbext-axi` 0.1.28 emits `DeprecationWarning`s on cocotb 2.1
  (`setimmediatevalue`, `Event.data`, `Edge`). They do not fail the run.
- The corpus mirror is a point-in-time snapshot; upstream may have newer
  content than the commit hashes above.
