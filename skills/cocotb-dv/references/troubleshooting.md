# Troubleshooting

Errors below are from real runs on this machine (cocotb 2.1.0, Verilator
5.054, Python 3.11) plus the official troubleshooting guide. Always capture
the first error, not the last line of the log.

## Environment

### `cocotb-config: command not found`

The virtual environment is not active, or cocotb is installed for another
Python.

```bash
which python
python -c "import cocotb; print(cocotb.__version__)"
cocotb-config --version
```

Install into the same interpreter used to run the test:

```bash
uv pip install cocotb==2.1.0
```

### `AssertionError: SRE module mismatch`

Seen when the test ran **without activating the venv**, while Verilator's
`verilator_includer` picked the system `python3` (3.14) instead of the venv
Python (3.11). cocotb puts the 3.11 standard library on `PYTHONPATH`; the
mismatch aborts initialization.

Fix: activate the venv (or call `.venv/bin/python` explicitly) and make sure
the simulator's `python3` resolves to the same interpreter. Do not mix a
system cocotb with a venv runner.

```bash
source .venv/bin/activate
python -c "import sys; print(sys.executable)"
SIM=verilator python run.py
```

### `UnicodeEncodeError: ... surrogates not allowed`

A non-ASCII project path (for example a Chinese directory name) can break
cocotb's initialization logging. The test may still pass, but the log is
corrupted. Use an ASCII path for the project or set a UTF-8 locale:

```bash
export PYTHONUTF8=1
export LC_ALL=C.UTF-8
```

The verified corpus lives under a Chinese path; tests passed, but the startup
log contained the error. Prefer `/home/user/projects/...` for reproducible CI.

## Build and simulator selection

### `make` uses the wrong simulator

`SIM ?= verilator` in a Makefile does **not** let `make SIM=verilator`
override a hard assignment `SIM = icarus`. Check the Makefile:

```make
SIM ?= verilator      # overridable
SIM = icarus          # hard-coded, command-line SIM=... loses
```

Either change it to `?=` or pass the simulator through the environment in a
way the Makefile respects. The same applies to `TOPLEVEL_LANG`.

### Verilator: `%Error: ... Unsupported`

- Check the Verilator version (`verilator --version`). cocotb 2.1 expects a
  recent 5.x; very old 4.x builds lack SystemVerilog features.
- `--timing` is required for some constructs; add it via `COMPILE_ARGS` or
  `build_args`.
- `--trace` vs `--trace-fst`: use one, and set `VERILATOR_TRACE=1` when the
  Makefile expects it.

### Waveforms are empty or missing

- Python runner: pass `waves=True` to `build()` and `test()`, or set
  `WAVES=1`. The file is written relative to the test working directory; in
  the `runner-basic` template it is `tb/dump.vcd`, while a default runner
  flow often writes `sim_build/dump.vcd`. Check the runner log for the path.
- Makefile + Verilator: tracing must be enabled at **build** time. If the
  executable was built without `--trace`, setting `WAVES=1` only for the run
  cannot enable it. Remove the old build and rebuild with the Makefile's
  waveform switch: `rm -rf sim_build && make SIM=verilator WAVES=1` (or pass
  `VERILATOR_TRACE=1` if your Makefile keys off that variable).
- `make clean` can leave `sim_build/Vtop.mk`, so a compile-flag change is not
  picked up. Remove `sim_build` entirely between waveform experiments.
- If the simulator writes `dump.fst`, open it with Surfer/GTKWave; VCD and FST
  are not interchangeable by extension alone.

## Test discovery

### `No tests found` / zero tests

- Makefile: the module name must match the file (`COCOTB_TEST_MODULES =
  test_dut` → `test_dut.py`), and the file must be on `PYTHONPATH`.
- Runner: pass `test_module="test_dut"` and `test_dir=...` (or ensure the
  directory is importable).
- The test function must be decorated with `@cocotb.test` (or
  `@cocotb.test()`), be `async def`, and take `dut` as its first argument.
- A syntax error in the module often appears as "no tests found" after the
  traceback; read the first exception.

### pytest collects nothing

The pytest plugin discovers tests by pytest's normal rules, then cocotb runs
them. A file named `test_foo.py` with `async def test_bar(dut)` is not a
pytest test unless the plugin is active and the cocotb runner is involved.
For the stable flow, write a normal pytest function that calls
`runner.test(...)`, or use `pytest` with the cocotb plugin as documented in
`official-docs/pytest_plugin.rst` → now at
https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/pytest_plugin.rst.

## Runtime errors

### `RuntimeError: Attempting settings a value during the ReadOnly phase.`

You wrote a signal after `await ReadOnly()`. This is the most common BFM bug.

```python
await ReadOnly()
assert int(dut.q.value) == expected
await NextTimeStep()       # leave the read-only region
dut.en.value = 0
```

Do not "fix" it by replacing `ReadOnly` with `Timer(1, "ns")` unless you have
a reason; the phase error is telling you the drive order is wrong.

### A register reads one cycle late/early

See `timing-model.md`. Checklist:

- `RisingEdge` returns before HDL evaluation; add `await ReadOnly()`.
- Driving on `RisingEdge` and sampling the same edge cannot see the new value.
- `start_soon` does not run the child immediately; add `await NullTrigger()` if
  you need fork-like behavior.
- Verilator's cycle-based scheduling differs from event-driven simulators.

### Deadlock / test hangs

- Every handshake loop needs a cycle budget or `with_timeout`.
- `@cocotb.test(timeout_time=...)` is a backstop, not a substitute for a BFM
  timeout.
- Check that `valid` is actually deasserted after the handshake; a stale
  `valid=1` can make the DUT wait forever.
- Check reset polarity and duration. An active-low reset driven with `1` keeps
  the DUT in reset.

### `Task was destroyed but it is pending`

A `start_soon` task is still running when the test ends. Cancel it in
`finally`, or await it. cocotb cancels tasks at test end, but explicit cleanup
makes the failure deterministic and avoids noisy warnings.

### `CancelledError` appears in the log

At test end, cocotb cancels remaining tasks. `CancelledError` is treated as a
pass for the test, not a failure. Do not catch it and re-raise as
`AssertionError` in cleanup code.

## Value and handle errors

### `ValueError: Value ... is out of range`

For an N-bit signal, legal integer values are `-2**(N-1) .. 2**N - 1`.
Mask before assigning, or use a `LogicArray` with the right width.

### Comparing `LogicArray` to `int` fails

`dut.data.value` is a `LogicArray`, not an `int`. Use `int(dut.data.value)` or
compare `dut.data.value == LogicArray(0xAB, len(dut.data))`. In 2.1,
`int(handle)` and `str(handle)` are deprecated; convert `.value` instead.

### `AttributeError: signal ... not found`

- Check the hierarchy: `dut.submodule.signal`, not `dut.signal`.
- Escaped identifiers: `dut["_signal"]` or `dut["\\foo[0]"]`.
- Parameters/generates may rename signals. Use `dut._id("name", recursive=True)`
  only for debugging; prefer an explicit path.
- Package signals: `cocotb.packages.pkg.sig.value`.

## cocotbext-axi

### Many `DeprecationWarning`s on cocotb 2.1

`cocotbext-axi 0.1.28` still uses `setimmediatevalue`, `Event.data`, and
`Edge` in places. They are warnings, not failures. Pin the version, run with
`-W ignore::DeprecationWarning` only if the noise hides a real error, and
check the library's release notes before upgrading.

### AXI write/read never completes

- Check `reset` polarity and that the model's `reset` argument is connected.
- `AxiMaster.write` expects `bytes`; an `int` raises `ValueError` immediately.
- `read` length is bytes, not beats.
- The DUT must drive `bvalid`/`rvalid`; a monitor-only connection will hang.
- For a loopback test, ensure the slave/RAM is on the **opposite** side of the
  DUT, not the same prefix.
- Use `master.wait()` after `init_*` operations; without it, the test may end
  before responses arrive.

### `AxiSlave` behavior

`AxiSlaveWrite` consumes `awlen+1` W beats, checks `wlast` on the final beat,
and applies `wstrb`. `AxiSlaveRead` generates `rlast` after the requested
burst. If a burst hangs, check that the DUT drives exactly `awlen+1` W beats
and asserts `wlast` only on the last one. Do not assume a single-beat slave.

## Performance

- A per-cycle `getattr(dut, name)` is slow; resolve handles once.
- Logging every transaction at `INFO` can dominate runtime; use `DEBUG` for
  payload dumps.
- `Timer(1, "ns")` wakes the simulator every nanosecond; prefer
  `ClockCycles`/`RisingEdge`/`ReadOnly`.
- Verilator is much faster than interpreted simulators; use it for the long
  random regression and an event-driven simulator for delta-cycle checks.

## Getting more help

- https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/troubleshooting.rst: official list.
- https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/glossary.rst: terms (DUT, GPI, VPI, FLI, etc.).
- https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/simulator_support.rst: feature matrix per simulator.
- https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/library_reference.rst: generated API with signatures.
- Include in a bug report: cocotb version, simulator + version, Python
  version, OS, the smallest test, the full first traceback, and the seed.
