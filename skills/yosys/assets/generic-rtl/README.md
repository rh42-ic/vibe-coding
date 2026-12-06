# Generic RTL Synthesis Template (SystemVerilog + `synth`)

Target-independent synthesis using `read_slang` (SystemVerilog) and Yosys's generic `synth` pass. No external PDK/Liberty file needed.

```bash
python3 run.py
# or directly with yosys:
mkdir -p build && yosys -l build/synth.log -s scripts/synth.ys
```
