# Yosys Equivalence Checking Template

Compares two designs (`rtl/alu_gold.v` vs `rtl/alu_rev.v`) with `equiv_make`, `equiv_simple`, `equiv_induct`, and `equiv_status -assert`.

```bash
python3 run.py
# or:
mkdir -p build && yosys -l build/equiv.log -s scripts/equiv.ys
```
