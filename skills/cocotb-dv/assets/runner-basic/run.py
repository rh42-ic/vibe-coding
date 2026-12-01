#!/usr/bin/env python3
"""Build and run the counter testbench with cocotb's Python runner."""
import argparse
import os
import sys
from pathlib import Path

from cocotb_tools.runner import get_runner

# Make the simulator's `python3` resolve to this interpreter. cocotb puts the
# venv standard library on PYTHONPATH; a system python3 with a different ABI
# would otherwise fail with "SRE module mismatch".
os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ.get("PATH", "")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sim", default="verilator", help="verilator, icarus, questa, ...")
    parser.add_argument("--waves", action="store_true")
    parser.add_argument("--gui", action="store_true")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    build_dir = root / "sim_build"
    runner = get_runner(args.sim)

    runner.build(
        sources=[root / "rtl" / "counter.sv"],
        hdl_toplevel="counter",
        build_dir=build_dir,
        always=True,
        waves=args.waves,
    )
    runner.test(
        hdl_toplevel="counter",
        test_module="test_counter",
        build_dir=build_dir,
        test_dir=root / "tb",
        waves=args.waves,
        gui=args.gui,
    )


if __name__ == "__main__":
    main()
