#!/usr/bin/env python3
"""Check a cocotb development environment.

Usage:
    python check_env.py
    python check_env.py --sim verilator
    python check_env.py --json

Exit code 0 if cocotb and the requested simulator are usable, 1 otherwise.
Optional packages (cocotb-bus, cocotbext-axi) are reported but do not fail
the check unless --strict is given.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=20,
            check=False,
        )
        return proc.returncode, proc.stdout.strip()
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 127, str(exc)


def first_line(text: str) -> str:
    return text.splitlines()[0].strip() if text else ""


def module_version(name: str) -> str | None:
    try:
        if importlib.util.find_spec(name) is None:
            return None
    except (ImportError, ModuleNotFoundError, ValueError):
        return None
    try:
        mod = __import__(name)
    except Exception as exc:  # pragma: no cover - broken install
        return f"import error: {exc}"
    version = getattr(mod, "__version__", None)
    if version is not None:
        return str(version)
    # Namespace modules and plain modules often have no __version__; fall
    # back to the installed distribution name.
    dist_names = {
        "cocotb_tools.runner": "cocotb",
        "cocotbext.axi": "cocotbext-axi",
    }
    dist = dist_names.get(name, name)
    try:
        return importlib.metadata.version(dist)
    except importlib.metadata.PackageNotFoundError:
        return "installed"


def which_or_venv(name: str) -> str | None:
    """Find a console script in the active interpreter's bin directory.

    `shutil.which` only searches PATH. Running `.venv/bin/python
    scripts/check_env.py` without activating the venv should still find
    `.venv/bin/cocotb-config`.
    """
    candidate = Path(sys.executable).parent / name
    if candidate.is_file() and os.access(candidate, os.X_OK):
        return str(candidate)
    return shutil.which(name)


def find_simulator(name: str) -> dict:
    executables = {
        "verilator": ["verilator"],
        "icarus": ["iverilog"],
        "ghdl": ["ghdl"],
        "nvc": ["nvc"],
        "questa": ["vsim"],
        "xcelium": ["xrun"],
        "vcs": ["vcs"],
        "riviera": ["vsimsa"],
        "cvc": ["cvc"],
    }
    exe = None
    for candidate in executables.get(name, [name]):
        exe = shutil.which(candidate)
        if exe:
            break
    if not exe:
        return {"found": False, "path": None, "version": None}

    code, out = run([exe, "--version"])
    if code != 0:
        code, out = run([exe, "-version"])
    return {"found": True, "path": exe, "version": first_line(out)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sim", default=None, help="simulator name, e.g. verilator")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="fail if optional packages are missing",
    )
    args = parser.parse_args()

    report: dict = {
        "python": {
            "version": sys.version.split()[0],
            "executable": sys.executable,
            "virtualenv": sys.prefix != getattr(sys, "base_prefix", sys.prefix),
            "prefix": sys.prefix,
        },
        "cwd": str(Path.cwd()),
        "packages": {},
        "simulators": {},
    }

    ok = True

    cocotb_version = module_version("cocotb")
    report["packages"]["cocotb"] = cocotb_version
    if cocotb_version is None:
        ok = False

    cocotb_config = which_or_venv("cocotb-config")
    report["cocotb_config"] = cocotb_config
    if cocotb_config:
        code, out = run([cocotb_config, "--version"])
        report["cocotb_config_version"] = out if code == 0 else f"error: {out}"
        if code != 0:
            ok = False

    for name in ("cocotb_tools.runner", "cocotb_bus", "cocotbext.axi", "pytest"):
        report["packages"][name] = module_version(name)

    if args.sim:
        info = find_simulator(args.sim)
        report["simulators"][args.sim] = info
        if not info["found"]:
            ok = False

    if not args.sim:
        for name in ("verilator", "icarus"):
            report["simulators"][name] = find_simulator(name)

    if args.strict:
        for optional in ("cocotb_bus", "cocotbext.axi"):
            if report["packages"].get(optional) is None:
                ok = False

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        py = report["python"]
        print(f"Python      : {py['version']} ({py['executable']})")
        print(f"venv        : {'yes' if py['virtualenv'] else 'no'}")
        print(f"cocotb      : {report['packages'].get('cocotb') or 'MISSING'}")
        print(f"cocotb-config: {report.get('cocotb_config_version') or 'MISSING'}")
        for name, version in report["packages"].items():
            if name == "cocotb":
                continue
            print(f"{name:12}: {version or '-'}")
        for name, info in report["simulators"].items():
            if info["found"]:
                print(f"{name:12}: {info['version']} ({info['path']})")
            else:
                print(f"{name:12}: NOT FOUND")
        print()
        if ok:
            print("OK: cocotb and the requested simulator are available.")
        else:
            print("FAIL: install cocotb and/or the requested simulator.")
            print("  uv pip install cocotb==2.1.0")
            print(
                "  https://raw.githubusercontent.com/cocotb/cocotb/v2.1.0/docs/source/install.rst"
            )

    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
