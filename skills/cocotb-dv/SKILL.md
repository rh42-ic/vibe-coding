---
name: cocotb-dv
description: Build, run, debug, and migrate cocotb 2.x verification testbenches. Use when creating a cocotb project, writing a test or BFM, choosing the Python runner or Makefile, integrating cocotbext-axi for AXI4/AXI-Lite/APB/AXI-Stream, fixing timing or handshake bugs, or porting 1.x tests to cocotb 2.1.
---

# cocotb DV

A working starting point for cocotb 2.1 verification: runnable templates,
protocol BFMs, and the official docs when you need to go deeper.

**Scope:** cocotb 2.1.0, Python 3.9+, Verilator/Icarus/Questa/Xcelium.
For a 1.x project, read `references/migration-2x.md` first.

## Start here

| Situation | Do this |
|---|---|
| New project, no preference | Copy `assets/runner-basic`; use the Python runner |
| Existing Makefile flow | Copy `assets/make-basic`; keep `make sim` |
| Need a valid/ready BFM | Copy `assets/bfm-valid-ready` |
| Need AXI4 / AXI-Lite / APB / AXI-Stream | Copy `assets/axil-loopback` or read `references/axi-bfm.md` |
| Test is one cycle early/late or hangs | Read `references/timing-model.md` |
| Concrete error message | Search `references/troubleshooting.md` |
| Porting 1.x code | Read `references/migration-2x.md` |
| Need an exact API signature | Read `references/api-cheatsheet.md` |

## 5-minute path

```bash
# 1. Environment (uv)
uv venv && . .venv/bin/activate
uv pip install cocotb==2.1.0
cocotb-config --version                 # must print 2.1.0

# 2. Scaffold a verified template
python <skill>/scripts/scaffold.py runner-basic my_project
cd my_project
python run.py --sim verilator           # TESTS=2 PASS=2

# 3. Edit rtl/ and tb/, rerun
python run.py --sim verilator
```

`scaffold.py --list` shows all templates. `check_env.py` diagnoses a broken
install, simulator path, or missing optional package.

## The one rule that prevents most bugs

`await RisingEdge(clk)` returns **before** the flops have evaluated. Sample
synchronous outputs after settle:

```python
await RisingEdge(dut.clk)
await ReadOnly()
assert int(dut.q.value) == expected
```

`ReadOnly` forbids writes. To drive after sampling, leave the phase first:

```python
await ReadOnly()
assert int(dut.q.value) == expected
await NextTimeStep()
dut.en.value = 0
```

For a valid/ready handshake, sample `ready` at the settled **pre-edge** point
(`FallingEdge` → `ReadOnly`) when it is combinational. A one-entry buffer can
accept a beat and drop `ready` in the same rising edge; a post-edge sample
misses the handshake and can double-load the beat. The pre-edge pattern also
works for registered ready, so prefer it.

Release reset away from the active edge too. `await RisingEdge` returns in the
values-change phase, so writing `rst=0` there can affect that same edge:

```python
for _ in range(3):
    await RisingEdge(dut.clk)
await FallingEdge(dut.clk)
dut.rst.value = 0
```

`Clock(...).start()` is self-scheduling in cocotb 2.0+; do not wrap it in
`start_soon`.

The full five-phase model, including Verilator's cycle-based behavior, is in
`references/timing-model.md`. Read it before debugging any off-by-one cycle.

## Assets

All templates are self-contained and were run on Verilator 5.054.

| Template | Contents | Run |
|---|---|---|
| `assets/runner-basic/` | `counter.sv`, two tests, `run.py` | `python run.py --sim verilator` |
| `assets/make-basic/` | Same design, Makefile flow | `make SIM=verilator` |
| `assets/bfm-valid-ready/` | Driver, monitor, random backpressure | `python run.py --sim verilator` |
| `assets/axil-loopback/` | AXI-Lite master + RAM loopback | `uv pip install -r requirements.txt && python run.py --sim verilator` |
| `assets/official-examples/` | The 7 upstream examples, unmodified | See each `Makefile` |

Do not edit the files in `assets/` in place. Copy them with `scaffold.py` and
edit the copy. The official examples are reference material, not a supported
project layout.

## Workflows

### New testbench

1. Pick `runner-basic` (Python-first) or `make-basic` (Makefile-first).
2. Keep `rtl/` and `tb/` separate; add `tb/` to `PYTHONPATH` or pass
   `test_dir=` to the runner.
3. Start the clock before reset. Drive inputs before the active edge.
4. Write one directed test and one boundary/error test.
5. Add `timeout_time`/`timeout_unit` to every test.

### Add a test

- Use `@cocotb.test()` and `async def test_x(dut)`.
- Put shared setup in a `TB` class, not in module globals.
- Use `@cocotb.parametrize` for width/delay/seed matrices.
- Assert with context: `assert got == want, f"got {got:#x}, want {want:#x}"`.
- Clean up `start_soon` tasks in `finally`.

### Write a BFM

Read `references/bfm-architecture.md`. The short version:

- Driver: drive on `FallingEdge`, sample the settled pre-edge `ready` with
  `ReadOnly`, hold through `RisingEdge`, deassert at `NextTimeStep`.
- Monitor: passive, sample the pre-edge `valid && ready` at the falling-edge
  `ReadOnly`, never write.
- Packet: plain data object; no cocotb imports.
- Ready policy: injectable (`always`, `never`, `random`, `periodic`), not an
  `if` buried in the driver.
- Every handshake loop has a cycle budget or `with_timeout`.

### AXI / AXI-Lite / APB / AXI-Stream

Use `cocotbext-axi`; do not hand-roll AXI. Read `references/axi-bfm.md` for
the exact 0.1.28 API, burst/4 KB rules, ID reordering, and the
`AxiStreamSource`/`Sink` split. The verified loopback is
`assets/axil-loopback/`.

Key gotchas:

- `AxiMaster.write(address, bytes)` wants `bytes`, not `int`.
- `read(address, length)` length is in **bytes**.
- `init_write`/`init_read` return an operation; `await op.wait()` before
  reading `op.data`.
- `AxiStreamSource` does not drive `tready`; `AxiStreamSink` does not drive
  `tvalid`.
- Use `AxiRam` for memory; `AxiSlave` is a protocol responder.

### Debug a failure

1. Reproduce with a fixed seed and the same simulator version.
2. If it is a hang, add a cycle budget and print the last handshake state.
3. If it is off by one cycle, check `ReadOnly`, `NextTimeStep`, and drive
   phase before touching the RTL.
4. If it only fails on one simulator, suspect delta-cycle assumptions; see
   `references/timing-model.md`.
5. Search `references/troubleshooting.md` for the exact error text.

### Migrate 1.x → 2.1

Read `references/migration-2x.md`. Mechanical order:

1. `cocotb.fork` → `cocotb.start_soon`.
2. `@cocotb.coroutine`/`yield` → `async`/`await`.
3. `BinaryValue` → `LogicArray`.
4. `TestFactory` → `@cocotb.parametrize`.
5. `cocotb.runner` → `cocotb_tools.runner`.
6. `MODULE`/`TOPLEVEL`/`TESTCASE` → `COCOTB_*`.
7. `cocotb-bus` → 0.3.0; re-check every extension.

## Scripts

| Script | Purpose |
|---|---|
| `scripts/check_env.py` | Print Python/cocotb/simulator versions; `--sim`, `--json`, `--strict` |
| `scripts/scaffold.py` | Copy a template into a new directory; `--list`, `--force` |

Both are dependency-free and safe to run before installing anything.

## References

Read only what the task needs.

| File | Read when |
|---|---|
| `references/api-cheatsheet.md` | Exact API names/signatures, 2.x migration table |
| `references/timing-model.md` | Off-by-one cycle, sampling phase, hangs |
| `references/testbench-patterns.md` | Project layout, reset, scoreboard, CI |
| `references/bfm-architecture.md` | Designing or reviewing a BFM |
| `references/axi-bfm.md` | AXI4/AXI-Lite/APB/AXI-Stream with cocotbext-axi |
| `references/verification.md` | Scoreboard, reference model, coverage, regression |
| `references/troubleshooting.md` | Concrete install/build/runtime error |
| `references/migration-2x.md` | Porting 1.x code or extensions |
| `references/sources.md` | Provenance and version caveats |
| [cocotb RST 源码 (GitHub, v2.1.0)](https://github.com/cocotb/cocotb/tree/v2.1.0/docs/source) | The official cocotb docs as plain RST source (not bundled; raw text is agent-friendly: prepend `https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/` to a filename) |

## Non-negotiable rules

- Pin `cocotb==2.1.0`; do not mix a system cocotb with a venv runner.
- Activate the venv (or use `.venv/bin/python`) before running. A mismatched
  `python3` causes `AssertionError: SRE module mismatch`.
- `ReadOnly` is read-only; use `NextTimeStep()` before writing.
- Release reset off the active edge (`FallingEdge`), not at `RisingEdge`.
- Every handshake has a timeout; every test has `timeout_time`.
- Do not use `Timer(1, "ns")` as a substitute for `ReadOnly` or a handshake.
- Do not let a monitor drive signals.
- Do not report a pass without the `TESTS=N PASS=N` line or exit status.

## Verified baseline

The four assets were run on this machine:

- `runner-basic`: `TESTS=2 PASS=2`
- `make-basic`: `TESTS=2 PASS=2`
- `bfm-valid-ready`: `TESTS=1 PASS=1`
- `axil-loopback`: `TESTS=1 PASS=1` (cocotbext-axi 0.1.28)

See `references/sources.md` for the exact versions and upstream commits.
