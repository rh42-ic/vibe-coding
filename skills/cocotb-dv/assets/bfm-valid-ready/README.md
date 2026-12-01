# bfm-valid-ready

A runnable valid/ready BFM skeleton:

- `ValidReadyDriver.send(value)` drives on `FallingEdge`, samples the settled
  pre-edge `ready` with `ReadOnly`, holds through `RisingEdge`, then deasserts
  at `NextTimeStep`. Pre-edge sampling is required for combinational ready.
- `ValidReadyMonitor.run()` samples the pre-edge `valid && ready` at the
  falling-edge `ReadOnly`.
- `random_ready()` toggles `out_ready` to exercise backpressure.

Run:

```bash
python run.py --sim verilator
```

This is deliberately one-channel and one-outstanding. Extend it with a
`Packet` object, queue, and callbacks when the protocol gets more complex.
