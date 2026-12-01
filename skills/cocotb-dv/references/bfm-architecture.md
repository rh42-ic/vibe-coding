# BFM architecture

A BFM is a reusable, testable model of one side of a protocol. It is not a
test. Keep the protocol mechanics in the BFM and the scenario in the test.

## When to write one

Write a BFM when at least two of these are true:

- More than one test drives the same interface.
- The protocol has handshakes, bursts, or backpressure.
- You need a monitor/scoreboard that observes the same transactions.
- You want to inject errors, delays, or protocol violations deliberately.
- The same interface appears in multiple DUTs or projects.

For a one-off smoke test, a few lines of `dut.sig.value = ...` are fine.
Do not build a framework before the second use case exists.

## Layers

```text
test / sequence
      │  transactions, not wires
      ▼
driver  ──────────────►  DUT
      ▲                  │
      │                  ▼
monitor  ◄────────────  DUT
      │  transactions
      ▼
scoreboard / coverage
```

Optional pieces:

- **bus abstraction**: maps logical signals (`valid`, `ready`, `data`) to
  `dut` handles, including prefixes and optional sidebands.
- **packet / field config**: a transaction object with named fields and
  packing rules.
- **sequencer**: generates or schedules transactions; can be a simple loop.
- **adapter**: converts between protocol packets and the scoreboard's model.

Keep these separable. A driver should not know about the scoreboard. A
monitor should not drive signals. A packet should not know about cocotb.

## The canonical valid/ready driver

```python
class ValidReadyDriver:
    def __init__(self, dut, clock, prefix=""):
        self.clk = clock
        self.valid = getattr(dut, f"{prefix}valid")
        self.ready = getattr(dut, f"{prefix}ready")
        self.data = getattr(dut, f"{prefix}data")

    async def send(self, data):
        await FallingEdge(self.clk)
        self.data.value = data
        self.valid.value = 1
        while True:
            await ReadOnly()              # settled pre-edge ready
            accepted = bool(self.ready.value)
            await RisingEdge(self.clk)    # DUT samples valid/ready
            await ReadOnly()
            await NextTimeStep()
            if accepted:
                self.valid.value = 0
                return
            await FallingEdge(self.clk)

```

Why this order:

1. `FallingEdge`: drive away from the sampling edge, so setup/hold is not a
   simulator-specific race.
2. `ReadOnly` at the end of that time step: sample the settled `ready` the
   DUT will see at the upcoming rising edge.
3. `RisingEdge`: the receiver samples here.
4. `ReadOnly` + `NextTimeStep`: leave the read-only phase before deasserting
   `valid`.

The pre-edge sample matters for **combinational ready**. A skid buffer or
one-entry elastic buffer can accept a beat and drop `ready` in the same edge;
sampling after that edge misses the handshake and can double-load the beat.
If `ready` is registered, post-edge `ReadOnly` is also usable, but it describes
the *next* edge, so hold `valid` through that edge. The pre-edge pattern is
safe for both.

If the protocol allows back-to-back transfers, keep `valid` asserted and
update `data` on the next falling edge. Do not deassert for one cycle between
transfers unless the protocol requires a gap.

## The canonical monitor

```python
class ValidReadyMonitor:
    def __init__(self, dut, clock, prefix="", callback=None):
        self.clk = clock
        self.valid = getattr(dut, f"{prefix}valid")
        self.ready = getattr(dut, f"{prefix}ready")
        self.data = getattr(dut, f"{prefix}data")
        self.callback = callback

    async def run(self):
        while True:
            await FallingEdge(self.clk)
            await ReadOnly()
            if self.valid.value and self.ready.value:
                packet = int(self.data.value)
                if self.callback:
                    self.callback(packet)
```

- Sample the pre-edge pair presented to the upcoming rising edge. A post-edge
  sample can belong to the next beat when enqueue and dequeue happen together.
- Sample at `ReadOnly`, never at the edge itself.
- A monitor must be passive: no writes, no force, no deposit.
- If the monitor can fall behind, enqueue packets; do not `await` a slow
  scoreboard inside the sampling loop.
- Catch protocol errors (e.g. `valid` deasserted without `ready`) and report
  them with the cycle number.

## Ready policy and backpressure

Make the ready behavior a policy object or a callback, not an `if` buried in
the driver:

```python
class ReadyPolicy:
    def __init__(self, mode="always", random=None, stall_prob=0.2):
        self.mode = mode
        self.random = random
        self.stall_prob = stall_prob

    def sample(self):
        if self.mode == "always":
            return 1
        if self.mode == "never":
            return 0
        if self.mode == "random":
            return 0 if self.random.random() < self.stall_prob else 1
        raise ValueError(self.mode)
```

Useful modes: `always`, `never`, `random`, `periodic`, `after_n`. A `never`
mode is valuable for timeout tests. A `random` mode should be seeded and
logged.

## Packet and field configuration

For protocols with named fields, separate the field layout from the driver:

```python
@dataclass
class Field:
    name: str
    width: int
    lsb: int

class Packet:
    fields: list[Field] = []

    def __init__(self, **kwargs):
        self.values = {f.name: 0 for f in self.fields}
        self.values.update(kwargs)

    def pack(self) -> int:
        word = 0
        for f in self.fields:
            mask = (1 << f.width) - 1
            word |= (self.values[f.name] & mask) << f.lsb
        return word

    @classmethod
    def unpack(cls, word):
        pkt = cls()
        for f in cls.fields:
            pkt.values[f.name] = (word >> f.lsb) & ((1 << f.width) - 1)
        return pkt
```

- Validate overlapping fields at construction time, not at pack time.
- Decide bit order once: RTL `[msb:lsb]` vs Python integer LSB-first. Document
  it. Most bugs here are bit-reversal bugs.
- Keep optional sidebands optional; do not require every test to supply `id`,
  `user`, or `strb`.
- For multi-signal interfaces, a field can span several handles. Model that
  explicitly rather than concatenating strings.

## Signal discovery

A good BFM can find signals by convention but must allow overrides:

```python
def resolve(dut, prefix, name):
    for candidate in (f"{prefix}{name}", f"{prefix}_{name}", name):
        if hasattr(dut, candidate):
            return getattr(dut, candidate)
    raise AttributeError(f"signal {prefix}{name!r} not found")
```

- Resolve once in `__init__`, cache the handles. Repeated `getattr` in a
  per-cycle loop is unnecessary overhead.
- Support an explicit `signal_map: dict[str, str]` for DUTs that do not follow
  the convention. Explicit mappings win; discovery only fills gaps.
- Fail loudly at construction if a required signal is missing. A `None` handle
  that fails 10 cycles later is much harder to diagnose.
- Do not silently treat a missing optional signal as zero unless the protocol
  says so; log the decision once.

## Reset

- A BFM should expose `reset()` and put the bus in a known idle state:
  `valid=0`, `ready` according to policy, data don't-care.
- Stop or drain in-flight transactions on reset. Decide whether reset aborts
  them or completes them; document the choice.
- A monitor should ignore or flag transactions that cross a reset boundary.
- Do not drive `valid=1` during reset unless the protocol explicitly allows it.

## Errors and timeouts

Distinguish three cases:

1. **Protocol violation** (e.g. `valid` dropped before `ready`): raise
   `AssertionError` with a cycle count and the offending signal values.
2. **Timeout** (no handshake within N cycles): raise `TimeoutError` or a
   domain-specific exception; include the last observed state.
3. **DUT returned an error response** (e.g. AXI `SLVERR`): this is data, not a
   Python exception. Return it in the transaction and let the test decide.

Never let a BFM loop forever. A `while True` around a handshake must have a
cycle budget or a `with_timeout` wrapper.

## Statistics and coverage

Useful counters, cheap to maintain:

- transactions sent/received;
- cycles with `valid=1` but `ready=0` (backpressure);
- maximum wait cycles;
- protocol errors by type;
- bytes transferred.

Expose `get_stats()` returning a plain dict. Do not make coverage a hard
dependency of the driver; put it in an optional callback or a separate monitor.

## API design checklist

- Constructor takes `dut`, `clock`, and a prefix; everything else optional.
- `send`/`recv` are `async`; `init_send`/`init_recv` return a Task or Event
  when concurrency is needed.
- Transactions are immutable or copied at the boundary; do not hand the same
  mutable object to a queue and mutate it later.
- Errors include context: transaction, cycle, expected vs actual.
- The BFM works with both the Python runner and the Makefile flow; it must not
  depend on a specific simulator.
- Unit-test the BFM against a tiny RTL model before using it on the real DUT.

## Anti-patterns

- **Driver that also checks.** It hides bugs in the checker and makes failures
  ambiguous.
- **Monitor that drives.** Even a "fix-up" write makes the monitor part of the
  stimulus.
- **Global state.** Two instances of the same BFM must not share queues or
  counters.
- **Sleep-based handshakes.** `await Timer(10, "ns")` is not a handshake.
- **Bit-order guessing.** Write down the mapping and test one known pattern
  (`0x1`, `0x80000000`, alternating bits).
- **Unbounded queues.** A fast monitor and slow checker can exhaust memory;
  bound the queue and fail with a useful message.
