#!/usr/bin/env python3
"""Copy a cocotb-dv template into a new project directory.

Examples:
    python scaffold.py --list
    python scaffold.py runner-basic my_counter
    python scaffold.py axil-loopback my_axil_dut --force

The template directory lives next to this script:
    <skill>/assets/<template>/
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


TEMPLATES = {
    "runner-basic": "Python runner + Verilator, a counter and two self-checking tests",
    "make-basic": "Makefile flow + Verilator, same counter and tests",
    "bfm-valid-ready": "Valid/ready driver + monitor + random backpressure test",
    "axil-loopback": "AXI-Lite master/RAM loopback using cocotbext-axi",
}

IGNORE = shutil.ignore_patterns(
    "sim_build",
    "__pycache__",
    "*.pyc",
    "*.vcd",
    "*.fst",
    "results.xml",
)


def skill_root() -> Path:
    return Path(__file__).resolve().parent.parent


def list_templates() -> None:
    print("Available templates:\n")
    for name, description in TEMPLATES.items():
        print(f"  {name:20} {description}")
    print("\nUsage: python scaffold.py <template> <target-dir>")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", nargs="?", help="template name")
    parser.add_argument("target", nargs="?", help="directory to create")
    parser.add_argument("--list", action="store_true", help="list templates")
    parser.add_argument(
        "--force",
        action="store_true",
        help="merge into an existing target directory",
    )
    args = parser.parse_args()

    if args.list or not args.template:
        list_templates()
        return 0 if args.list else 1

    if args.template not in TEMPLATES:
        print(f"unknown template: {args.template}", file=sys.stderr)
        list_templates()
        return 1

    if not args.target:
        print("missing target directory", file=sys.stderr)
        return 1

    source = skill_root() / "assets" / args.template
    target = Path(args.target).expanduser().resolve()

    if not source.is_dir():
        print(f"template not found: {source}", file=sys.stderr)
        return 1
    if target.exists() and any(target.iterdir()) and not args.force:
        print(f"target exists and is not empty: {target}", file=sys.stderr)
        print("pass --force to merge, or choose another directory", file=sys.stderr)
        return 1

    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target, dirs_exist_ok=True, ignore=IGNORE)

    print(f"copied {args.template} -> {target}")
    if args.template in ("runner-basic", "make-basic"):
        print("\nNext:")
        print(f"  cd {target}")
        print("  uv venv && . .venv/bin/activate")
        print("  uv pip install cocotb==2.1.0")
        if args.template == "runner-basic":
            print("  python run.py --sim verilator")
        else:
            print("  make SIM=verilator")
    elif args.template == "bfm-valid-ready":
        print("\nNext:")
        print(f"  cd {target}")
        print("  python run.py --sim verilator")
    elif args.template == "axil-loopback":
        print("\nNext:")
        print(f"  cd {target}")
        print("  uv pip install -r requirements.txt")
        print("  python run.py --sim verilator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
