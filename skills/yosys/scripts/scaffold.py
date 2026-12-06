#!/usr/bin/env python3
"""Scaffold a runnable Yosys synthesis or equivalence-checking project from assets/."""

import argparse
import os
import shutil
import sys

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(SKILL_ROOT, "assets")
TEMPLATES = {
    "asic-ys": "ASIC standard-cell synthesis with native .ys script + Makefile/run.py (Nangate45 default)",
    "asic-tcl": "ASIC standard-cell synthesis with Tcl (yosys -c) + Makefile/run.py",
    "generic-rtl": "Target-independent SystemVerilog/Verilog RTL synthesis (synth + read_slang)",
    "equiv-check": "Equivalence checking (equiv_make / equiv_simple / equiv_induct / equiv_opt)",
}


def main():
    parser = argparse.ArgumentParser(description="Scaffold a Yosys synthesis template.")
    parser.add_argument("template", nargs="?", help="Template name")
    parser.add_argument("dest", nargs="?", help="Destination directory")
    parser.add_argument("--list", action="store_true", help="List available templates")
    parser.add_argument("--force", action="store_true", help="Overwrite destination if it exists")
    parser.add_argument("--lib", help="Optional Liberty (.lib) path to pre-configure in run.py/Makefile")
    args = parser.parse_args()

    if args.list or not args.template or not args.dest:
        print("Available templates:")
        for name, desc in TEMPLATES.items():
            print(f"  {name:<14} - {desc}")
        if not args.list:
            sys.exit(1)
        return

    if args.template not in TEMPLATES:
        print(f"Unknown template '{args.template}'. Use --list to see valid templates.", file=sys.stderr)
        sys.exit(1)

    src = os.path.join(ASSETS_DIR, args.template)
    if not os.path.isdir(src):
        print(f"Template directory missing: {src}", file=sys.stderr)
        sys.exit(1)

    dest = os.path.abspath(args.dest)
    if os.path.exists(dest):
        if not args.force:
            print(f"Destination exists: {dest} (use --force to overwrite)", file=sys.stderr)
            sys.exit(1)
        shutil.rmtree(dest)

    shutil.copytree(src, dest)

    # Copy parse_report.py into helper tools if helpful so generated project is self-contained
    scripts_dest = os.path.join(dest, "scripts")
    os.makedirs(scripts_dest, exist_ok=True)
    shutil.copy2(os.path.join(SKILL_ROOT, "scripts", "parse_report.py"), os.path.join(scripts_dest, "parse_report.py"))

    if args.lib:
        for cfg_name in ("Makefile", "run.py"):
            cfg_path = os.path.join(dest, cfg_name)
            if os.path.exists(cfg_path):
                with open(cfg_path, encoding="utf-8") as f:
                    txt = f.read()
                txt = txt.replace(
                    "/path/to/NangateOpenCellLibrary_typical.lib",
                    args.lib,
                )
                with open(cfg_path, "w", encoding="utf-8") as f:
                    f.write(txt)

    print(f"Scaffolded '{args.template}' -> {dest}")


if __name__ == "__main__":
    main()
