# Migrating to cocotb 2.x

Most 1.x testbenches fail in three places: task creation, value objects, and
the runner import. Fix those first, then handle the long tail.

Official source: https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/upgrade-2.0.rst and
https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/release_notes.rst.

## Quick compatibility table

| 1.x | 2.x |
|---|---|
| `cocotb.fork(coro())` | `cocotb.start_soon(coro())` |
| `@cocotb.coroutine` | `async def` (decorator removed) |
| `yield coro` | `await coro` |
| `yield [a, b]` | `await First(a, b)` |
| `BinaryValue(...)` | `LogicArray(...)` |
| `ConstrainedRandom` | removed; use `random` or a constraint library |
| `TestFactory` | `@cocotb.parametrize` |
| `Task.kill()` | `Task.cancel()` |
| `Join(task)` | `await task` / `Task.cancel()` |
| `TestSuccess` | `cocotb.pass_test()` or return |
| `TestFailure` | `assert` |
| `cocotb.runner` | `cocotb_tools.runner` |
| `int(handle)` | `int(handle.value)` |
| `str(handle)` | `str(handle.value)` |
| `handle.setimmediatevalue(v)` | `handle.set(Immediate(v))` |
| `MODULE=...` | `COCOTB_TEST_MODULES=...` |
| `TESTCASE=...` | `COCOTB_TESTCASE=...` |
| `TOPLEVEL=...` | `COCOTB_TOPLEVEL=...` |

## 1. Task creation and cancellation

```python
# 1.x
task = cocotb.fork(run_clock())

# 2.x
task = cocotb.start_soon(run_clock())
```

`start_soon` schedules the coroutine but does not execute its first line
before returning. If a test depended on `fork` running immediately, add:

```python
cocotb.start_soon(child())
await NullTrigger()
```

Cancellation is cooperative:

```python
task.cancel()
await NullTrigger()
assert task.cancelled
```

Do not call `kill()`. Do not assume the task stops on the same line as
`cancel()`.

## 2. Value objects

`BinaryValue` is gone. Use `LogicArray`:

```python
from cocotb.types import LogicArray

value = LogicArray(0xAB, 8)
assert value == LogicArray("10101011")
assert int(value) == 0xAB
```

Common conversions:

```python
int(dut.sig.value)          # integer
str(dut.sig.value)          # binary string
dut.sig.value.to_unsigned() # explicit
LogicArray.from_unsigned(3, 8)
```

Assignment:

```python
dut.sig.value = 0xAB
dut.sig.value = LogicArray(0xAB, len(dut.sig))
dut.sig.value = Immediate(0xAB)   # replaces setimmediatevalue
```

`Force`, `Freeze`, `Release`, and `Deposit` live in `cocotb.handle`; support
varies by simulator. Prefer `Deposit` over `Force` for testbench-driven values.

## 3. Runner

```python
# 1.x
from cocotb.runner import get_runner

# 2.x
from cocotb_tools.runner import get_runner
```

`runner.build`/`runner.test` keep the same shape, but check argument names:
`sources` (mixed language), `verilog_sources`, `vhdl_sources`, `hdl_toplevel`,
`test_module`, `test_dir`, `build_dir`, `waves`, `gui`, `parameters`,
`always`, `clean`, `timescale`.

The pytest plugin remains experimental. For a stable CI, use a plain pytest
function that calls the runner, or the Makefile flow.

## 4. cocotb-bus

`cocotb-bus` 0.3.0 is the 2.x-compatible release. It uses `LogicArray` and
modern triggers. If you stay on 0.2.x, expect `BinaryValue` imports and
`yield`-era code to fail.

```bash
uv pip install cocotb-bus==0.3.0
```

The `BusDriver`/`BusMonitor` API is otherwise similar:

```python
from cocotb_bus.driven import BusDriver
from cocotb_bus.monitors import BusMonitor
```

For new code, consider a small protocol-specific BFM instead; `cocotb-bus` is
convenient for simple ready/valid and register buses, not for full AXI.

## 5. Third-party extensions

Check the extension's supported cocotb range before upgrading. In particular:

- `cocotbext-axi 0.1.28` works with cocotb 2.1 but emits deprecation warnings
  (`setimmediatevalue`, `Event.data`, `Edge`). It is usable; pin it.
- Extensions that still import `BinaryValue` or `cocotb.runner` need a new
  release. Do not patch site-packages in CI; pin cocotb or the extension.

## 6. Makefile variables

| Old | New |
|---|---|
| `MODULE` | `COCOTB_TEST_MODULES` |
| `TOPLEVEL` | `COCOTB_TOPLEVEL` |
| `TESTCASE` | `COCOTB_TESTCASE` |
| `COCOTB_ANSI_OUTPUT` | removed; output is colorized by default |

`SIM`, `TOPLEVEL_LANG`, `VERILOG_SOURCES`, `VHDL_SOURCES`, `WAVES`, and
`include $(shell cocotb-config --makefiles)/Makefile.sim` are unchanged.

## 7. Deprecated APIs that now warn

- `int(handle)` / `str(handle)`: use `.value`.
- `handle.setimmediatevalue(v)`: use `handle.set(Immediate(v))`.
- `Event.data` naming: use the event's documented result attribute.
- `cocotb.log` is a normal logger now; `cocotb.logging` is not the place to
  configure the root logger.

Run with `-W error::DeprecationWarning` once to find them, then fix the ones
in your code. Third-party warnings can be filtered until the library updates.

## Migration checklist

1. Search for `fork`, `@cocotb.coroutine`, `yield`, `BinaryValue`, `TestFactory`,
   `TestSuccess`, `TestFailure`, `cocotb.runner`, `setimmediatevalue`.
2. Replace task creation and add `await NullTrigger()` only where immediate
   execution is required.
3. Replace `BinaryValue` with `LogicArray`; fix comparisons and conversions.
4. Move runner imports to `cocotb_tools.runner`.
5. Update Makefile variables to `COCOTB_*`.
6. Upgrade `cocotb-bus` to 0.3.0; check every other extension.
7. Run one directed test per interface on two simulators.
8. Run with warnings-as-errors, then with normal warnings.
9. Update CI pins: `cocotb==2.1.0`, `cocotb-bus==0.3.0`, simulator version.

## What not to change

- Do not rewrite working RTL-facing logic just because the API changed. A
  mechanical migration is easier to review than a redesign.
- Do not replace `ReadOnly` with sleeps to "make it work". Fix the phase.
- Do not upgrade every dependency in the same commit. Pin cocotb first, then
  extensions one at a time.
