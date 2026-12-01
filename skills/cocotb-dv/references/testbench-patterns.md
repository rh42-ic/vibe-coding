# Testbench patterns

Practical patterns for a small, debuggable cocotb testbench. They work with
both the Python runner and the Makefile flow.

## Layout

```text
my_project/
├── rtl/
│   └── dut.sv
├── tb/
│   ├── test_dut.py
│   └── models.py
├── run.py                 # optional Python runner
├── Makefile               # optional Makefile runner
└── sim_build/             # generated, git-ignored
```

Keep `rtl/` and `tb/` separate. Add `tb/` to `PYTHONPATH` (or pass
`test_dir=` to the runner) so imports work without installing the project.

## Skeleton

```python
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge, ReadOnly, NextTimeStep, Timer

class TB:
    def __init__(self, dut):
        self.dut = dut
        self.log = cocotb.log
        self.clock = Clock(dut.clk, 10, "ns")
        self.clock.start(start_high=False)

    async def reset(self, cycles=3):
        self.dut.rst.value = 1
        self.dut.en.value = 0
        for _ in range(cycles):
            await RisingEdge(self.dut.clk)
        # Release away from the active edge; the next rising edge sees a
        # stable reset and updates the flops exactly once.
        await FallingEdge(self.dut.clk)
        self.dut.rst.value = 0

@cocotb.test(timeout_time=10, timeout_unit="us")
async def test_smoke(dut):
    tb = TB(dut)
    await tb.reset()
    dut.en.value = 1
    for _ in range(5):
        await RisingEdge(dut.clk)
    await ReadOnly()
    assert int(dut.count.value) == 5
```

Rules:

- Start the clock before reset. A reset that is never clocked does nothing.
- Drive inputs before the active edge; sample outputs after settle.
- Put shared helpers in a class or module, not in global state. Tests must be
  independently runnable in any order.

## Reset

Synchronous reset:

```python
async def reset(self, cycles=3):
    self.dut.rst.value = 1
    for _ in range(cycles):
        await RisingEdge(self.dut.clk)
    await FallingEdge(self.dut.clk)   # leave the active edge before changing rst
    self.dut.rst.value = 0
```

Asynchronous, active-low reset:

```python
async def reset(self):
    self.dut.rst_n.value = 0
    await Timer(10, "ns")
    await FallingEdge(self.dut.clk)   # release away from the active edge
    self.dut.rst_n.value = 1
```

Do not assume reset takes one cycle. Check the RTL, then wait enough cycles
for every internal state machine to reach idle. If the DUT has a reset
synchronizer, wait for its documented latency.

Do not deassert reset at `RisingEdge`: that trigger returns in the
values-change phase, so the write can affect the same active edge. Release on
`FallingEdge`, or after `ReadOnly()` + `NextTimeStep()`. Never write in
`ReadOnly`.

## Self-checking tests

Prefer assertions with context:

```python
expected = 0xA5
await send(expected)
got = await recv()
assert got == expected, f"payload mismatch: got 0x{got:02x}, want 0x{expected:02x}"
```

- A test that only prints is not a test.
- Check both data and control (`resp`, `last`, `valid`, `ready`).
- Check that an invalid transaction is rejected, not only that a valid one
  succeeds.
- Keep expected values in a model or a small list; do not duplicate the RTL
  implementation in the test unless that is the point.

## Scoreboard

For a stream or a bus with out-of-order responses, decouple producer,
consumer, and checker:

```python
import cocotb
from cocotb.queue import Queue

class Scoreboard:
    def __init__(self):
        self.expected = Queue()
        self.errors = []

    async def add(self, item):
        await self.expected.put(item)

    async def check(self, item):
        want = await self.expected.get()
        if item != want:
            self.errors.append((want, item))
            self.log.error("mismatch: want %r got %r", want, item)

    def finish(self):
        assert self.expected.empty(), f"{self.expected.qsize()} items missing"
        assert not self.errors, f"{len(self.errors)} mismatches"
```

Run the checker as a `start_soon` task, then `await` it after the traffic
generator finishes. Cancel it in `finally` so a failing test does not leave a
task waiting forever.

## Randomization and reproducibility

- cocotb seeds Python's `random` per test; use `cocotb.RANDOM_SEED` to
  reproduce a run.
- In reusable code, accept a `random.Random` instance instead of using the
  global module. This makes unit tests deterministic.
- Log the seed and the generated transaction at `INFO`, not `DEBUG`, when a
  failure would be hard to reproduce.
- For constrained-random traffic, start with a small fixed corpus plus a
  random stream. A purely random test is hard to debug on day one.

## Timeouts

Three layers:

1. `@cocotb.test(timeout_time=...)` for the whole test.
2. `with_timeout(coro, cycles, "us")` around every handshake.
3. A cycle counter in the BFM for "ready never asserted" diagnostics.

Do not use `Timer` as a substitute for a handshake. If the protocol says
"wait for ready", wait for `ready`, not 100 ns.

## Cleanup

```python
@cocotb.test()
async def test_thing(dut):
    tb = TB(dut)
    checker = cocotb.start_soon(tb.checker())
    try:
        await tb.reset()
        await tb.run_traffic()
        await checker
    finally:
        checker.cancel()
```

- Stop free-running generators in `finally`; otherwise a failed assertion can
  leave them driving the bus during teardown.
- Do not catch broad `Exception` in library code. Let assertion failures
  propagate with their original traceback.
- `CancelledError` is a normal end-of-test signal. Never convert it into a
  failure.

## Logging

```python
import logging
log = logging.getLogger(__name__)
```

- Use `%s` formatting, not f-strings, so disabled log levels cost nothing.
- Do not create loggers under the reserved `cocotb` or `gpi` namespaces.
- Put the DUT prefix in the logger name for multi-instance tests:
  `logging.getLogger(f"tb.{dut._name}")`.
- For a reusable BFM, accept `log=None` and default to a child logger; do not
  hard-code `cocotb.log`.

## Parameterization

```python
@cocotb.test()
@cocotb.parametrize(("width", [8, 16, 32]), ("delay", [0, 2]))
async def test_width(dut, width, delay):
    ...
```

`parametrize` creates one test per combination. It is the 2.x replacement for
`TestFactory`. Keep the parameter list small; a combinatorial explosion makes
regressions slow and failures harder to attribute.

## Makefile vs runner

Use the Python runner when:

- the project is Python-first;
- you want one command that also works on Windows;
- you need to compute source lists or parameters dynamically.

Use the Makefile when:

- the project already has a Makefile-based flow;
- you need the standard `make sim` / `make clean` interface;
- other engineers expect cocotb's classic variables.

Both can coexist: `run.py` for local development, Makefile for CI or legacy
integration. Keep the source list in one place if possible.

## A minimal CI check

```bash
uv pip install cocotb==2.1.0
python run.py --sim verilator
```

For a multi-simulator matrix, run the same test module with `SIM=icarus`,
`SIM=verilator`, and one event-driven simulator. A test that passes on only
one simulator is a timing-model suspect, not necessarily an RTL bug.
