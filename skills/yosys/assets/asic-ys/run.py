#!/usr/bin/env python3
"""Run Yosys ASIC (.ys) synthesis and generate a summary report."""

import argparse
import os
import subprocess
import sys

DEFAULT_LIB = os.environ.get("LIB_FILE", "/path/to/NangateOpenCellLibrary_typical.lib")


def main():
    parser = argparse.ArgumentParser(description="Run Yosys ASIC synthesis (.ys).")
    parser.add_argument("--top", default="acc_pipe", help="Top module name")
    parser.add_argument("--rtl", nargs="+", default=["rtl/acc_pipe.v"], help="RTL source files")
    parser.add_argument("--sv", action="store_true", help="Use read_slang for SystemVerilog")
    parser.add_argument("--lib", default=DEFAULT_LIB, help="Liberty (.lib) path")
    parser.add_argument("--delay-ps", type=int, default=1500, help="ABC target delay in ps")
    parser.add_argument("--hicell", default="", help="Optional tie-high cell and pin, e.g. 'LOGIC1_X1 Z'")
    parser.add_argument("--locell", default="", help="Optional tie-low cell and pin, e.g. 'LOGIC0_X1 Z'")
    parser.add_argument(
        "--dont-use",
        nargs="*",
        default=[],
        help="Optional cells to exclude in ABC",
    )
    parser.add_argument("--no-flatten", action="store_true", help="Keep module hierarchy instead of flattening")
    parser.add_argument("--out-dir", default="build", help="Output directory")
    args = parser.parse_args()

    if not os.path.isfile(args.lib):
        print(
            f"ERROR: Liberty file not found: {args.lib}\n"
            "Pass --lib <path/to/cells.lib> or set LIB_FILE=<path/to/cells.lib>.",
            file=sys.stderr,
        )
        sys.exit(1)

    os.makedirs(args.out_dir, exist_ok=True)
    with open("scripts/synth.ys.tpl", encoding="utf-8") as f:
        tpl = f.read()

    if args.sv:
        read_cmds = f"read_slang --top {args.top} " + " ".join(args.rtl)
    else:
        read_cmds = "\n".join(f"read_verilog {p}" for p in args.rtl)

    dont_use_args = " ".join(f"-dont_use {c}" for c in args.dont_use)
    hilomap_cmd = ""
    if args.hicell.strip() and args.locell.strip():
        hi_cell, hi_pin = args.hicell.split()
        lo_cell, lo_pin = args.locell.split()
        hilomap_cmd = f"hilomap -hicell {hi_cell} {hi_pin} -locell {lo_cell} {lo_pin}"
    flatten_cmd = "" if args.no_flatten else "flatten"

    rendered = (
        tpl.replace("__LIB_FILE__", args.lib)
        .replace("__READ_RTL__", read_cmds)
        .replace("__TOP__", args.top)
        .replace("__FLATTEN_CMD__", flatten_cmd)
        .replace("__DONT_USE_ARGS__", dont_use_args)
        .replace("__DELAY_PS__", str(args.delay_ps))
        .replace("__HILOMAP_CMD__", hilomap_cmd)
        .replace("__OUT_DIR__", args.out_dir)
    )

    ys_path = os.path.join(args.out_dir, "synth.ys")
    log_path = os.path.join(args.out_dir, "synth.log")
    with open(ys_path, "w", encoding="utf-8") as f:
        f.write(rendered)

    r = subprocess.run(["yosys", "-l", log_path, "-s", ys_path], check=False)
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
