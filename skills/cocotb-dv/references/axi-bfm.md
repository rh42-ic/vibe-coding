# AXI BFMs with cocotbext-axi

Use `cocotbext-axi` instead of writing an AXI4/AXI-Lite/APB/AXI-Stream BFM
from scratch. It is mature, handles bursts and IDs, and is testbench-only.
Package version in the verified environment: **0.1.28**, cocotb 2.1.0.

```bash
uv pip install cocotb==2.1.0 cocotbext-axi==0.1.28
```

Source: `https://github.com/alexforencich/cocotbext-axi`
API reference: https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/library_reference.rst plus the package docstrings.

## Bus objects

`AxiBus.from_prefix(dut, "s_axi")` builds a bus by finding `s_axi_awaddr`,
`s_axi_awvalid`, `s_axi_wdata`, `s_axi_rready`, etc. Optional sidebands
(`awuser`, `wuser`, `buser`, `ruser`, `awlock`, `awcache`, `awqos`, `awregion`)
are detected only if present on the DUT.

```python
from cocotbext.axi import AxiBus, AxiMaster, AxiRam

axi = AxiBus.from_prefix(dut, "s_axi")
master = AxiMaster(axi, dut.clk, dut.rst)
ram = AxiRam(AxiBus.from_prefix(dut, "s_axi"), dut.clk, dut.rst, size=2**16)
```

When the DUT uses unusual names, build channels explicitly:

```python
from cocotbext.axi import AxiBus

bus = AxiBus.from_channels(
    aw=AxiBus.from_prefix(dut, "m_aw"),
    w=AxiBus.from_prefix(dut, "m_w"),
    b=AxiBus.from_prefix(dut, "m_b"),
    ar=AxiBus.from_prefix(dut, "m_ar"),
    r=AxiBus.from_prefix(dut, "m_r"),
)
```

`from_prefix` and `from_channels` are the supported ways to bind; do not
construct channel classes by hand unless you are extending the library.

## AxiMaster: blocking API

```python
# Write bytes; address, data, optional ID/burst/size/attributes
resp = await master.write(0x1000, b"\x01\x02\x03\x04", awid=0)
# AxiWriteResp(address, length, resp, user)
assert resp.resp == AxiResp.OKAY

# Read bytes; returns AxiReadResp(address, data, resp, user)
resp = await master.read(0x1000, 4)
assert bytes(resp.data) == b"\x01\x02\x03\x04"
```

Signatures (0.1.28):

```python
async def write(self, address, data, awid=None,
                burst=AxiBurstType.INCR, size=None,
                lock=AxiLockType.NORMAL, cache=0b0011,
                prot=AxiProt.NONSECURE, qos=0, region=0,
                user=0, wuser=0)

async def read(self, address, length, arid=None,
               burst=AxiBurstType.INCR, size=None,
               lock=AxiLockType.NORMAL, cache=0b0011,
               prot=AxiProt.NONSECURE, qos=0, region=0, user=0)
```

- `data` must be `bytes`/`bytearray`, not `int`.
- `length` is in **bytes**.
- `size` is the AXI `awsize`/`arsize` in bytes as a power of two (0 → 1 byte,
  2 → 4 bytes). If omitted, the widest supported size is used.
- `awid`/`arid` must fit the ID signal width. `None` lets the model choose.
- The model splits a request at `max_burst_len` (default 256 beats) and at the
  4 KB boundary. You do not need to split manually.
- Unaligned addresses and narrow transfers are handled with `awsize` and
  `wstrb`; still verify the DUT's byte-lane behavior explicitly.

## AxiMaster: non-blocking API

```python
op = master.init_write(0x2000, b"abc", awid=1)
# ... do other work, optionally issue more operations ...
await op.wait()
resp = op.data
```

`init_write`/`init_read` return an object with `.wait()`, `.data`, and the
usual `Event` behavior. The model tracks in-flight operations and reorders
B/R responses by `bid`/`rid`. Use this for outstanding-transaction tests:

```python
ops = [master.init_write(0x1000 + 4*i, bytes([i])) for i in range(8)]
await master.wait()            # all writes complete
```

`master.idle()` is true when no operation is in flight. `master.wait_read()` and
`master.wait_write()` wait for one direction only.

## AxiSlave and memories

`AxiSlave` is a protocol responder; it calls a `target` object's
`read`/`write` methods. `AxiRam` is the ready-made target backed by a sparse
memory:

```python
from cocotbext.axi import AxiRam

ram = AxiRam(axi, dut.clk, dut.rst, size=2**16)
await master.write(0x40, b"hello")
assert await master.read(0x40, 5) == b"hello"
ram.hexdump()                 # debug helper
```

`AxiSlaveWrite` accepts a burst (`awlen`), receives the corresponding `W`
beats, checks `wlast` on the final beat, applies `wstrb`, and returns one `B`
response. `AxiSlaveRead` generates the burst response with `rlast` and the
requested `arsize`. Use `AxiRam` for a memory model; subclass `AxiSlave` only
when you need protocol-level behavior (error injection, delayed response,
custom address map).

For a shared memory visible to several ports, pass the same memory object or
use the `Memory`/`SparseMemory` API rather than duplicating a dict. Access the
backing store directly only in the testbench, never as a substitute for a
protocol check.

## AXI-Lite

```python
from cocotbext.axi import AxiLiteBus, AxiLiteMaster, AxiLiteRam

bus = AxiLiteBus.from_prefix(dut, "s_axil")
master = AxiLiteMaster(bus, dut.clk, dut.rst)
ram = AxiLiteRam(bus, dut.clk, dut.rst, size=2**16)
```

- No ID, no burst: each `write`/`read` is one beat.
- `write(address, data, prot=...)`, `read(address, length, prot=...)`.
- Long buffers are split into single-beat operations internally; `cycles`
  records the number of bus cycles used.
- `AxiLiteRam` is the memory-backed slave.

## APB

```python
from cocotbext.axi import ApbBus, ApbMaster, ApbRam

apb = ApbBus.from_prefix(dut, "s_apb")
master = ApbMaster(apb, dut.clk, dut.rst)
ram = ApbRam(apb, dut.clk, dut.rst, size=2**12)
```

APB has no channels and no burst: setup → access, with `pready`, `pslverr`,
`pstrb`, `pprot`. The model handles the setup phase and waits for `pready`.
APB is a good first protocol for a register block; it is much simpler than AXI.

## AXI-Stream

```python
from cocotbext.axi import AxiStreamBus, AxiStreamSource, AxiStreamSink, AxiStreamFrame

src = AxiStreamSource(AxiStreamBus.from_prefix(dut, "s_axis"), dut.clk, dut.rst)
sink = AxiStreamSink(AxiStreamBus.from_prefix(dut, "m_axis"), dut.clk, dut.rst)

await src.send(AxiStreamFrame(b"payload", tid=1, tdest=2))
frame = await sink.recv()
assert frame.tdata == b"payload"
```

- `AxiStreamSource` drives `tdata/tvalid/tlast/tkeep/tid/tdest/tuser`; it does
  **not** drive `tready`.
- `AxiStreamSink` drives `tready` and can apply backpressure; it does not drive
  the source-side signals.
- `AxiStreamMonitor` is passive and observes both directions.
- `AxiStreamFrame` fields: `tdata`, `tkeep`, `tid`, `tdest`, `tuser`,
  `sim_time_start`, `sim_time_end`, `tx_complete`.
- `send`/`recv` are blocking; `send_nowait`/`recv_nowait` are available for
  queue-style use. `normalize()` and `compact()` adjust `tkeep` for partial
  frames.

## Reset and idle injection

- Pass `reset=` and `reset_active_level=` to the model constructor. On reset,
  in-flight operations are flushed; do not reuse their events as if they
  completed successfully.
- `set_idle_generator(gen)` inserts idle cycles between channel operations.
- `set_backpressure_generator(gen)` drives `ready` from a generator; use it to
  test backpressure without writing a custom slave.

```python
import itertools
master.write_if.set_idle_generator(itertools.cycle([None, None, 0]))
master.read_if.set_backpressure_generator(itertools.cycle([1, 1, 1, 0]))
```

The exact generator API differs between channel classes; check the object's
docstring. The pattern is: `None` means "no inserted delay", an integer is a
number of cycles.

## What to verify on the DUT, not the model

The BFM proves that the bus protocol is legal; it does not prove the DUT is
correct. Add checks for:

- address decode: every region, boundary, and unmapped address;
- byte strobes: write `0xFF`, `0x00`, alternating, one byte at a time;
- burst types: FIXED, INCR, WRAP; 4 KB boundary; `awlen` 0 and max;
- response codes: OKAY, SLVERR, DECERR; `bresp`/`rresp` propagation;
- ordering: same-ID responses in order, different IDs may interleave;
- backpressure: `ready` low for long periods, `valid` must remain stable;
- reset during a burst: no hang, no partial write to memory.

## Common mistakes

- Passing an `int` as `data` to `AxiMaster.write`; it wants `bytes`.
- Treating `length` as beats instead of bytes.
- Forgetting `await` on `write`/`read`; the coroutine never runs.
- Using `init_write` and then reading `op.data` before `await op.wait()`.
- Assuming `AxiSlave` is a memory model; it is a protocol responder. Use
  `AxiRam` for storage.
- Forgetting that `AxiStreamSource` does not drive `tready` (and a sink does not
  drive `tvalid`).
- Ignoring deprecation warnings from 0.1.28 on cocotb 2.1; they are noisy but
  not fatal. Pin versions and read the warnings once.
