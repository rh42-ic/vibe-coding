# cocotb 2.1 API cheat sheet

Target: **cocotb 2.1.0** (stable), Python 3.9+, `cocotb_tools.runner`.
For the full generated API, see
https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/library_reference.rst.
For narrative rules, see the other RST sources under
https://github.com/cocotb/cocotb/tree/v2.1.0/docs/source.

## Install and verify

```bash
uv venv
uv pip install cocotb==2.1.0
cocotb-config --version          # must print 2.1.0
```

Optional protocol models:

```bash
uv pip install cocotb-bus==0.3.0          # BusDriver/BusMonitor; 2.x needs >=0.3.0
uv pip install cocotbext-axi==0.1.28      # AXI4 / AXI-Lite / APB / AXI-Stream
```

## Test declaration

```python
import cocotb

@cocotb.test(
    timeout_time=10,
    timeout_unit="us",
    expect_fail=False,
    expect_error=None,
    skip=False,
    stage=0,
    name=None,
)
async def my_test(dut):
    ...
```

- `@cocotb.test` and `@cocotb.test()` both work.
- The test function must be `async def` and takes the DUT handle as its first
  argument. Extra arguments come from `@cocotb.parametrize`.
- `timeout_time`/`timeout_unit` is the cheapest way to stop a hung handshake.
- A normal return passes. `assert` failure fails. `cocotb.pass_test()` and
  `cocotb.end_test()` end early. `pytest.skip`/`pytest.xfail` also work.
- At test end, cocotb cancels every Task started with `start_soon`. Put cleanup
  in `try/finally`; do not swallow `CancelledError`.

Parameterization:

```python
@cocotb.test()
@cocotb.parametrize(
    ("data", [0, 1, 0xFF]),
    ("delay", [0, 2]),
)
async def test_packet(dut, data, delay):
    ...
```

`cocotb.Param`, `cocotb.skipif`, and `cocotb.xfail` are also available in 2.1.

## Clock and reset

```python
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge

clock = Clock(dut.clk, 10, "ns")       # 100 MHz
clock.start(start_high=False)          # self-scheduling since cocotb 2.0

async def reset_dut(dut, cycles=3):
    dut.rst.value = 1
    for _ in range(cycles):
        await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)         # release off the active edge
    dut.rst.value = 0
```

- `Clock(signal, period, unit="step", *, period_high=None, set_action=None)`.
- A `period` measured in steps must be even unless `period_high` is given.
- `Clock.start()` is self-scheduling in 2.0+ and returns a `Task`;
  `Clock.stop()` stops it; `Clock.cycles(n)` waits for a number of cycles.

## Triggers and the time step

| Trigger | Returns at | Use for |
|---|---|---|
| `Timer(t, unit)` | beginning of a time step | delays, watchdog ticks |
| `NextTimeStep()` | beginning of next time step | move out of `ReadOnly` before writing |
| `RisingEdge(sig)` / `FallingEdge(sig)` | values-change | edge-aligned drive/sample start |
| `ValueChange(sig)` | values-change | any transition |
| `ReadWrite()` | values-settle | after combinational settle, writes allowed |
| `ReadOnly()` | end of time step | sample settled values; **no writes** |
| `ClockCycles(sig, n)` | edge count | cycle-based waits |

Rules that prevent most "it works in Icarus but not Verilator" bugs:

1. `RisingEdge` returns **before** downstream HDL has evaluated. Read the
   post-edge value with `await ReadOnly()` or after `Timer(1, "ns")`.
   Exception for valid/ready: sample **combinational ready** at the preceding
   falling-edge `ReadOnly` (the settled pre-edge value). A one-entry buffer can
   accept and drop ready in the same edge; a post-edge sample misses it.
2. `ReadOnly` is read-only. A write there raises
   `RuntimeError: Attempting settings a value during the ReadOnly phase.`
   Use `await NextTimeStep()` first.
3. Drive stimulus on `FallingEdge` (or at the beginning of a time step), not
   in the middle of a `ReadOnly` region.
4. Verilator is cycle-based: `ValueChange`/edge triggers behave as if followed
   by `ReadWrite()`. Do not encode simulator-specific delta-cycle assumptions.

## Handles and values

```python
dut.clk.value = 1
value = dut.data.value
raw = int(dut.data.value)          # 2.1: int(handle) is deprecated
text = str(dut.state.value)        # 2.1: str(handle) is deprecated
dut["_escaped_name"].value = 0     # names with leading underscore/keywords
cocotb.packages.my_pkg.sig.value   # package-scoped signal
```

Value types:

| HDL object | Python value |
|---|---|
| 1-bit logic | `Logic` |
| logic vector | `LogicArray` |
| integer | `int` |
| real | `float` |
| boolean | `bool` |
| string | `bytes` |

- Integer assignment range: `-2**(N-1) .. 2**N - 1`; out of range raises
  `ValueError`.
- Default assignment is an inertial deposit.
- Special actions from `cocotb.handle`:

```python
sig.value = Force(1)
sig.value = Freeze()
sig.value = Release()
sig.value = Deposit(1)
sig.value = Immediate(1)       # no delta delay
```

Force/freeze support depends on the simulator.

## Concurrency

```python
from cocotb.triggers import First, Combine, with_timeout, NullTrigger

task = cocotb.start_soon(coro())   # schedules; does not run immediately
await task                          # wait for completion
task.cancel()

await First(a(), b())
await Combine(a(), b())
await with_timeout(coro(), 10, "us")
```

- `start_soon` is not `fork`: the child starts at the next scheduling point.
  If you need the old fork behavior, `await NullTrigger()` after `start_soon`.
- `Task` API: `cancel()`, `cancelled`, `done()`, `result()`, `exception()`,
  `cocotb.task.current_task()`.
- `cocotb.triggers.Event`, `Queue`, `Lock` are the usual synchronization
  primitives. `Queue.get()`/`put()` are awaitable.
- `TaskManager`, `gather`, `select`, and `wait` exist in 2.1; use them instead
  of hand-rolled task lists.

## Python runner

```python
from pathlib import Path
from cocotb_tools.runner import get_runner

root = Path(__file__).resolve().parent
runner = get_runner("verilator")          # or icarus, questa, xcelium, ghdl, ...

runner.build(
    sources=[root / "rtl" / "dut.sv"],
    hdl_toplevel="dut",
    build_dir=root / "sim_build",
    always=True,
    waves=False,
)
runner.test(
    hdl_toplevel="dut",
    test_module="test_dut",
    build_dir=root / "sim_build",
    test_dir=root / "tb",
    waves=False,
    gui=False,
)
```

`Runner.build` commonly used arguments: `sources`, `verilog_sources`,
`vhdl_sources`, `includes`, `defines`, `parameters`, `build_args`,
`hdl_toplevel`, `always`, `build_dir`, `clean`, `timescale`, `waves`.

`Runner.test` commonly used arguments: `test_module`, `hdl_toplevel`,
`testcase`, `seed`, `test_args`, `plusargs`, `extra_env`, `waves`, `gui`,
`parameters`, `build_dir`, `test_dir`, `results_xml`, `test_filter`.

- `sources=` is the mixed-language entry point; it is processed before the
  separate VHDL/Verilog lists.
- `waves`/`gui` are overridden by the `WAVES`/`GUI` environment variables.
- `cocotb_tools.runner` is the 2.x location. `cocotb.runner` does not exist.
- The pytest plugin is experimental; the stable pytest pattern is a normal
  pytest test that calls `runner.build` and `runner.test`.

## Makefile flow

```make
SIM ?= verilator
TOPLEVEL_LANG = verilog
VERILOG_SOURCES = $(CURDIR)/rtl/dut.sv
COCOTB_TOPLEVEL = dut
COCOTB_TEST_MODULES = test_dut
PYTHONPATH := $(CURDIR)/tb:$(PYTHONPATH)
export PYTHONPATH
include $(shell cocotb-config --makefiles)/Makefile.sim
```

Useful variables: `SIM`, `TOPLEVEL_LANG`, `VERILOG_SOURCES`, `VHDL_SOURCES`,
`VERILOG_INCLUDE_DIRS`, `COMPILE_ARGS`, `EXTRA_ARGS`, `PLUSARGS`, `MODULE`
(legacy), `COCOTB_TEST_MODULES`, `COCOTB_TOPLEVEL`, `WAVES`, `GUI`,
`COCOTB_RESULTS_FILE`.

Targets: `sim` (always runs), `regression` (rebuild only if needed), `clean`.

## Logging, results, coverage

```python
import logging
log = logging.getLogger(__name__)
log.info("packet %s", packet)
```

- `cocotb.log` is a normal logger in the `"test"` namespace since 2.0.
- `"cocotb"` and `"gpi"` are reserved namespaces; do not create loggers there.
- Prefer `logging.getLogger(__name__)` in reusable BFMs; accept a `log`
  argument in library code.
- JUnit XML: set `COCOTB_RESULTS_FILE` (or `results_xml=` in the runner).
- Python coverage: `COCOTB_USER_COVERAGE=1`, `COVERAGE_RCFILE=...`.
- Regression controls: `COCOTB_MAX_FAILURES`, `COCOTB_LIST_TESTS`,
  `COCOTB_RANDOM_SEED`, `COCOTB_RANDOM_TEST_ORDER`.

## Removed or deprecated in 2.x

| Old (1.x) | 2.x |
|---|---|
| `cocotb.fork` | `cocotb.start_soon` |
| `@cocotb.coroutine` | plain `async def` |
| `BinaryValue` | `LogicArray` |
| `yield [a, b]` | `await First(a, b)` |
| `Join` / `Task.join()` | `Task.cancel()` |
| `Task.kill()` | `Task.cancel()` |
| `TestFailure` | `assert` |
| `TestSuccess` | `cocotb.pass_test()` / `cocotb.end_test()` |
| `cocotb.runner` | `cocotb_tools.runner` |
| `int(handle)` / `str(handle)` | `int(handle.value)` / `str(handle.value)` |
| `setimmediatevalue(v)` | `handle.set(Immediate(v))` |
| `MODULE` / `TESTCASE` env | `COCOTB_TEST_MODULES` / `COCOTB_TESTCASE` |
