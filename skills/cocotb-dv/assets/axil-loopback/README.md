# axil-loopback

AXI4-Lite master + RAM model on an empty top-level loopback. This is the
fastest way to prove that signal names, reset polarity, and the cocotbext-axi
version are all correct before wiring a real DUT.

```bash
uv pip install -r requirements.txt
python run.py --sim verilator
```

The empty `axil_loop.sv` exposes `s_axil_*` as `inout`; both the master and
the RAM connect to the same bus. Replace the empty module with your DUT and
change `AxiLiteRam` to your register model.
