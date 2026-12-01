# Reference map

Read only what the task needs. `SKILL.md` is the fast path; these files are
the deeper material when the fast path is not enough.

| File | Read when |
|---|---|
| `api-cheatsheet.md` | You need an exact API name, signature, or 2.x migration row |
| `timing-model.md` | A test is one cycle early/late, a handshake hangs, or sampling is ambiguous |
| `testbench-patterns.md` | Starting a testbench: layout, reset, scoreboard, randomization, CI |
| `bfm-architecture.md` | Writing a reusable driver/monitor, or reviewing an existing BFM |
| `axi-bfm.md` | Using `cocotbext-axi` for AXI4, AXI-Lite, APB, or AXI-Stream |
| `verification.md` | Adding a scoreboard, reference model, coverage, or regression strategy |
| `troubleshooting.md` | A concrete error: install, build, discovery, runtime, waves, AXI |
| `migration-2x.md` | Porting a 1.x testbench or an old extension to cocotb 2.1 |
| `sources.md` | Checking provenance, versions, and which upstream file backs a claim |

## Official docs

Not bundled in this skill. Official RST sources on GitHub (tag `v2.1.0`):
https://github.com/cocotb/cocotb/tree/v2.1.0/docs/source
Fetch raw text as
`https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/<file>.rst`.
Rendered HTML: https://docs.cocotb.org/en/stable/

## Assets

The `assets/` directory contains runnable templates. Copy one with
`scripts/scaffold.py`; do not edit the copies in place.

| Asset | What it demonstrates |
|---|---|
| `official-examples/` | The 7 upstream examples, unmodified |
| `runner-basic/` | Python runner, clock/reset, two self-checking tests |
| `make-basic/` | Same design with the Makefile flow |
| `bfm-valid-ready/` | Driver + monitor + random backpressure |
| `axil-loopback/` | `cocotbext-axi` AXI-Lite master/RAM |

## Version scope

- cocotb **2.1.0** (stable at the time of writing; master is 2.2.0-dev)
- `cocotb-bus` **0.3.0**
- `cocotbext-axi` **0.1.28** on PyPI (the source clone reports 0.1.29-dev)
- Verilator **5.054** for the verified runs; Icarus works for most examples.

If the installed versions differ, treat the API cheat sheet as a starting
point and confirm against `cocotb-config --version` and the package docstrings.
