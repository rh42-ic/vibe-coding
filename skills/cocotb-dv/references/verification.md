# Verification patterns

A cocotb testbench is software, but its job is to find hardware bugs. These
patterns keep the checking independent from the stimulus.

## The minimum credible test

1. Reset the DUT.
2. Drive one legal transaction.
3. Check the response **and** the internal state that should have changed.
4. Drive one illegal or boundary transaction.
5. Check that the DUT rejects or handles it as specified.

If a test only checks "no exception was raised", it is a smoke test, not a
verification test.

## Scoreboard

Use a queue when the DUT can reorder, pipeline, or backpressure:

```python
from cocotb.queue import Queue

class Scoreboard:
    def __init__(self, log):
        self.expected = Queue()
        self.log = log
        self.errors = 0

    async def expect(self, item):
        await self.expected.put(item)

    async def observe(self, item):
        want = await self.expected.get()
        if want != item:
            self.errors += 1
            self.log.error("mismatch: want %r, got %r", want, item)

    def finish(self):
        assert self.expected.empty(), f"{self.expected.qsize()} missing responses"
        assert self.errors == 0, f"{self.errors} mismatches"
```

Guidelines:

- Put the expected transaction in the scoreboard **before** driving it. If the
  DUT responds immediately, a monitor can observe before the expectation is
  queued.
- Compare a normalized transaction, not raw bus wires. Mask don't-care bits
  once, in the adapter.
- For out-of-order protocols, key by ID and compare per-ID order.
- A scoreboard failure should include the transaction index and cycle.

## Reference model

For a block with meaningful behavior (ALU, arbiter, CRC, packet parser), write
a plain Python function and compare:

```python
def model(a, b, op):
    if op == 0: return (a + b) & 0xFF
    if op == 1: return (a - b) & 0xFF
    raise ValueError(op)

assert int(dut.result.value) == model(a, b, op)
```

Keep the model independent from the RTL implementation. If you translate the
RTL line by line, you reproduce its bugs.

## Protocol checks

A monitor should check invariants that are easy to violate and hard to see:

- `valid` must remain asserted until `ready` (AXI-Stream, valid/ready).
- Payload must remain stable while `valid && !ready`.
- `last` must be asserted exactly on the final beat.
- A response must not appear without a request.
- `bresp`/`rresp` must be a legal enum value.
- A burst must not cross a 4 KB boundary (AXI4).
- `awlen`/`arlen` must not exceed the configured maximum.
- Reset must return the bus to idle within the specified cycles.

Use `assert` with a message that includes the cycle and signal values. Fail
fast; do not collect a thousand copies of the same violation.

## Functional coverage

cocotb-coverage is optional. A lightweight alternative is a set of counters:

```python
class Coverage:
    def __init__(self):
        self.seen = set()

    def hit(self, **kwargs):
        self.seen.add(tuple(sorted(kwargs.items())))

    def report(self):
        for item in sorted(self.seen):
            cocotb.log.info("covered: %s", item)
```

Track the dimensions that matter: burst length, response type, address
region, backpressure duration, reset during traffic, error injection. Do not
chase 100% coverage of irrelevant combinations.

## Randomization

- Seed every random source and log the seed.
- Generate legal transactions by construction; use a separate error-injection
  path for illegal ones.
- Keep a fixed regression corpus (directed tests) and a random stream. When a
  random test fails, minimize the sequence before filing a bug.
- Run more iterations in CI than locally, but keep a fast smoke subset for
  every commit.

## Regression and CI

```bash
# one simulator, all tests
python run.py --sim verilator

# multiple seeds
for seed in 1 2 3 4 5; do
  COCOTB_RANDOM_SEED=$seed python run.py --sim verilator || exit 1
done
```

- Publish JUnit XML (`COCOTB_RESULTS_FILE`) so CI can show per-test failures.
- Archive waveforms only on failure; VCD/FST files grow quickly.
- Run at least one event-driven simulator if the design has delta-cycle
  sensitive logic. Verilator alone can hide or create timing assumptions.
- Keep the simulator version in the log. "Passes on Verilator 5.054" is more
  useful than "passes locally".

## Debugging a failure

1. Reproduce with a fixed seed and the same simulator version.
2. Reduce the test to the smallest transaction sequence.
3. Dump the waveform and look at the cycle around the first mismatch.
4. Check the testbench's sampling phase before blaming the RTL:
   `ReadOnly`? edge? `Timer(1 ns)`?
5. Add a protocol assertion at the monitor, not a print in the driver.
6. If the failure is a hang, add a cycle budget and print the last handshake
   state.

## What not to do

- Do not put `assert` in a driver's hot loop without a useful message; the
  traceback will point at the driver, not the test.
- Do not make the scoreboard depend on the DUT's internal signals unless the
  specification requires it. Prefer protocol-visible behavior.
- Do not compare full packets with uninitialized bytes; mask them explicitly.
- Do not run a random test without a seed log. It is not reproducible.
