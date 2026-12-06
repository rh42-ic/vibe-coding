#!/usr/bin/env python3
"""Run Yosys ASIC Tcl synthesis and generate a summary report."""

import argparse
import os
import subprocess
import sys

DEFAULT_LIB = os.environ.get("LIB_FILE", "/path/to/NangateOpenCellLibrary_typical.lib")


def main():
    parser = argparse.ArgumentParser(description="Run Yosys ASIC synthesis (Tcl).")
    parser.add_argument("--top", default="acc_pipe")
    parser.add_argument("--rtl", nargs="+", default=["rtl/acc_pipe.v"])
    parser.add_argument("--sv", action="store_true", help="Use read_slang for SystemVerilog")
    parser.add_argument("--lib", default=DEFAULT_LIB)
    parser.add_argument("--delay-ps", type=int, default=1500)
    parser.add_argument("--out-dir", default="build")
    args = parser.parse_args()

    if not os.path.isfile(args.lib):
        print(
            f"ERROR: Liberty file not found: {args.lib}\n"
            "Pass --lib <path/to/cells.lib> or set LIB_FILE=<path/to/cells.lib>.",
            file=sys.stderr,
        )
        sys.exit(1)

    os.makedirs(args.out_dir, exist_ok=True)
    log_path = os.path.join(args.out_dir, "synth.log")

    env = os.environ.copy()
    env["TOP"] = args.top
    env["RTL_FILES"] = " ".join(args.rtl)
    env["LIB_FILE"] = args.lib
    env["DELAY_PS"] = str(args.delay_ps)
    env["OUT_DIR"] = args.out_dir
    env["USE_SLANG"] = "1" if args.sv else "0"

    r = subprocess.run(["yosys", "-l", log_path, "-c", "scripts/synth.tcl"], env=env, check=False)
    if r.returncode != 0:
        print(f"Yosys failed (exit {r.returncode}). See {log_path}", file=sys.stderr)
        sys.exit(r.returncode)

    parse_script = os.path.join("scripts", "parse_report.py")
    stat_json = os.path.join(args.out_dir, "stat.json")
    summary_md = os.path.join(args.out_dir, "summary.md")
    if os.path.exists(parse_script) and os.path.exists(stat_json):
        subprocess.run(
            [sys.executable, parse_script, "--stat-json", stat_json, "--log", log_path, "--out", summary_md],
            check=True,
        )
        with open(summary_md, encoding="utf-8") as f:
            print("\n" + f.read())


if __name__ == "__main__":
    main()
