# runner-basic

Minimal cocotb 2.1 project using the Python runner.

```bash
uv venv && . .venv/bin/activate
uv pip install cocotb==2.1.0
python run.py --sim verilator
python run.py --sim verilator --waves    # tb/dump.vcd
```

Files: `rtl/counter.sv`, `tb/test_counter.py`, `run.py`.
The test demonstrates clock/reset, `ReadOnly` sampling, and a timeout.
