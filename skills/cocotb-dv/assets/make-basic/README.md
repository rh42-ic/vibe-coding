# make-basic

Same DUT and test as `runner-basic`, driven by the traditional Makefile flow.

```bash
make SIM=verilator
rm -rf sim_build && make SIM=verilator WAVES=1   # dump.vcd
make clean
```

`SIM` must be passed on the command line (or changed in the Makefile);
environment variables do not override a hard-coded `SIM = icarus`.
