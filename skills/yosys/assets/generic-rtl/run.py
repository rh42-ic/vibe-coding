#!/usr/bin/env python3
"""Run target-independent RTL synthesis (no external Liberty required)."""

import argparse
import os
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="Run generic Yosys RTL synthesis.")
    parser.add_argument("--top", default="acc_pipe")
    parser.add_argument("--rtl", nargs="+", default=["rtl/acc_pipe.sv"])
    parser.add_argument("--ver", choices=["sv", "v"], default="sv", help="sv uses read_slang, v uses read_verilog")
    parser.add_argument("--out-dir", default="build")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    read_cmd = (
        f"read_slang --top {args.top} " + " ".join(args.rtl)
        if args.ver == "sv"
        else "\n".join(f"read_verilog {p}" for p in args.rtl)
    )
    ys_content = f"""{read_cmd}
synth -top {args.top}
check -nolatches -assert
ltp -noff
tee -o {args.out_dir}/stat.txt stat
tee -o {args.out_dir}/stat.json stat -json
write_verilog -noattr {args.out_dir}/{args.top}_generic.v
write_json {args.out_dir}/{args.top}_generic.json
"""
    ys_path = os.path.join(args.out_dir, "synth.ys")
    log_path = os.path.join(args.out_dir, "synth.log")
    with open(ys_path, "w", encoding="utf-8") as f:
        f.write(ys_content)

    r = subprocess.run(["yosys", "-l", log_path, "-s", ys_path], check=False)
    if r.returncode != 0:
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
