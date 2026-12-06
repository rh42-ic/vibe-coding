# ASIC Standard-Cell Synthesis Template (Tcl / `yosys -c`)

Uses Tcl (`yosys -import` + `$::env(...)`) for parameterized standard-cell synthesis.

```bash
python3 run.py
# Or invoke yosys -c directly with env vars:
TOP=acc_pipe RTL_FILES="rtl/acc_pipe.v" yosys -l build/synth.log -c scripts/synth.tcl
```
