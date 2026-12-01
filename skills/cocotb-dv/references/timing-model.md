# Timing model: why one cycle goes missing

Source: official docs RST sources
https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/timing_model.rst
and .../scheduler.rst.

## The five phases of one time step

```text
1. Beginning of time step
        Timer, NextTimeStep return here
2. HDL evaluation
        always blocks, continuous assignments
3. Values change
        RisingEdge, FallingEdge, ValueChange return here
4. Values settle
        ReadWrite returns here; writes are allowed
5. End of time step
        ReadOnly returns here; writes are forbidden
```

A common mental model is "a clock edge is one event". In cocotb it is a
window with distinct phases. If you read a register right after
`await RisingEdge(clk)`, you are reading at phase 3, before the flops have
evaluated. You see the old value. This is not a race or a simulator bug; it is
the documented contract.

## What each trigger guarantees

| Trigger | When it returns | Safe to write? | Typical use |
|---|---|---|---|
| `Timer(t, unit)` | beginning of a time step | yes | delays, watchdog |
| `NextTimeStep()` | beginning of next time step | yes | leave `ReadOnly` before driving |
| `RisingEdge(sig)` | values-change | yes* | align to a clock edge |
| `FallingEdge(sig)` | values-change | yes* | drive on the opposite edge |
| `ValueChange(sig)` | values-change | yes* | react to any transition |
| `ReadWrite()` | values-settle | yes | after combinational settle |
| `ReadOnly()` | end of time step | **no** | sample settled outputs |
| `ClockCycles(sig, n)` | edge count | yes* | cycle-based waits |

\* "Yes" here means the phase does not forbid writing; the signal may still be
driven by HDL in the same time step. For synchronous logic, the stable pattern
is to drive on a falling edge or at the beginning of a time step.

`ReadOnly` is strict: after it returns, the value setter raises

```text
RuntimeError: Attempting settings a value during the ReadOnly phase.
```

That exact error is common when a test does:

```python
await RisingEdge(dut.clk)
await ReadOnly()
assert int(dut.count.value) == 3
dut.en.value = 0          # RuntimeError
```

Fix it by moving out of the read-only region:

```python
await ReadOnly()
assert int(dut.count.value) == 3
await NextTimeStep()
dut.en.value = 0
```

## Sampling synchronous outputs

Use `ReadOnly` when you want the value after all HDL in the current time step
has settled:

```python
await RisingEdge(dut.clk)
await ReadOnly()
assert int(dut.q.value) == expected
```

`await Timer(1, "ns")` is the old tutorial idiom and still works, but it is
less precise: it advances simulation time and can hide a real timing bug.
Prefer `ReadOnly` when the design is settled in the same time step.

For a combinational path that is driven by a signal you just changed, use
`ReadWrite()` (values-settle) rather than an arbitrary delay:

```python
dut.sel.value = 1
await ReadWrite()
assert int(dut.mux_out.value) == expected
```

## Driving synchronous inputs

The most robust pattern for a BFM is:

1. Wait for `FallingEdge(clk)`.
2. Drive `valid`, `data`, and other inputs.
3. `await ReadOnly()` and sample `ready` **before** the upcoming rising edge.
4. Wait for `RisingEdge(clk)`; the receiver samples `valid`/`ready` here.
5. `await ReadOnly()` and `await NextTimeStep()`, then deassert `valid` if the
   beat was accepted. If not, hold `valid` and wait for the next falling edge.

```python
async def send(self, data):
    await FallingEdge(self.clk)
    self.data.value = data
    self.valid.value = 1
    while True:
        await ReadOnly()              # settled pre-edge ready
        accepted = bool(self.ready.value)
        await RisingEdge(self.clk)    # DUT samples valid/ready here
        await ReadOnly()
        await NextTimeStep()          # leave read-only before writing
        if accepted:
            self.valid.value = 0
            return
        await FallingEdge(self.clk)   # stalled: hold valid, retry
```

Sample the **pre-edge** value when `ready` is combinational. A one-entry buffer
can accept a beat and deassert `ready` in the same rising edge, so a post-edge
sample misses the handshake and can load the same beat twice.

If `ready` is registered and only changes after the edge, `RisingEdge` followed
by `ReadOnly` is also valid, but that is the ready value for the *next* edge —
keep `valid` asserted until that edge. The pre-edge pattern works for both
cases, so prefer it.

Do not drive on `RisingEdge` and then immediately sample the same edge's
`ready`; you are at values-change, before evaluation. Do not write during
`ReadOnly`; advance with `NextTimeStep` first.

## `start_soon` is not `fork`

`cocotb.start_soon(coro())` schedules the coroutine. It does not execute the
first line before control returns to you:

```python
task = cocotb.start_soon(producer())
assert not task.done()       # true
```

If you depend on the old 1.x `fork` behavior where the child ran until its
first `await` immediately, add:

```python
cocotb.start_soon(producer())
await NullTrigger()
```

`Task.cancel()` is also cooperative: it requests cancellation, and the task
observes it at its next await point. Check `task.cancelled` after awaiting or
after a scheduling point, not on the same line as `cancel()`.

## Timeouts and hangs

A handshake BFM must never wait forever:

```python
from cocotb.triggers import with_timeout

try:
    await with_timeout(self._handshake(), 100, "us")
except TimeoutError:
    raise AssertionError("ready did not assert within 100 us")
```

Also set `@cocotb.test(timeout_time=..., timeout_unit=...)` as a backstop.
A test that hangs without a timeout is much harder to debug than one that
fails with a cycle count.

## Verilator is cycle-based

Verilator does not expose delta cycles the way event-driven simulators do.
In practice, `ValueChange` and edge triggers on Verilator behave as if they
were followed by `ReadWrite()`. Consequences:

- A test that relies on "read before the flop updates" may pass on Icarus and
  fail on Verilator, or vice versa.
- Do not write a BFM that depends on a specific number of delta cycles.
- Sample with `ReadOnly`; drive on `FallingEdge`; keep the handshake logic
  independent of simulator delta behavior.

If Icarus and Verilator disagree, first check whether the test samples at
values-change instead of after settle. The difference is usually the test,
not the RTL.

## Debug checklist for a one-cycle offset

1. Did you `await ReadOnly()` before reading a synchronous output?
2. Did you write a signal after `ReadOnly` without `NextTimeStep()`?
3. Did you drive on `RisingEdge` and expect the same edge to see it?
4. Did you assume `start_soon` runs immediately?
5. Did you use `Timer(1, "ns")` where `ReadOnly` would be exact?
6. Does the same test pass on a second simulator? If not, check delta-cycle
   assumptions first.
