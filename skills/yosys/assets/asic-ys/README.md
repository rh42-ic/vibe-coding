# ASIC Standard-Cell Synthesis Template (`.ys`)

## Quick Start

```bash
python3 run.py
# or with Make:
make synth
# Custom top / RTL / Liberty / clock target (ps):
python3 run.py --top my_top --rtl rtl/a.v rtl/b.v --lib /path/to/cells.lib --delay-ps 2000
```

## Outputs in `build/`

- `build/synth.ys`: Resolved Yosys script executed
- `build/synth.log`: Full Yosys synthesis log
- `build/stat.txt` & `build/stat.json`: Cell counts, ports, wires, and Liberty area
- `build/summary.md`: Parsed human-readable diagnostic report
- `build/<top>_synth.v` & `build/<top>_synth.json`: Mapped gate-level netlist
