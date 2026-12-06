#!/usr/bin/env python3
"""Check Yosys synthesis environment, auxiliary tools, and optional Liberty library."""

import argparse
import json
import os
import shutil
import subprocess
import sys

DEFAULT_LIB_ENV = "LIB_FILE"


def run_cmd(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        return r.returncode, r.stdout.strip(), r.stderr.strip()
    except Exception as exc:
        return -1, "", str(exc)


def check_env(lib_path=None):
    info = {
        "python": sys.version.split()[0],
        "tools": {},
        "features": {},
        "liberty": None,
        "ok": True,
        "warnings": [],
    }

    for tool in ["yosys", "yosys-abc", "yosys-smtbmc", "yosys-filterlib", "dot", "opensta"]:
        path = shutil.which(tool)
        info["tools"][tool] = path

    if not info["tools"]["yosys"]:
        info["ok"] = False
        info["warnings"].append("yosys not found in PATH")
    else:
        rc, out, err = run_cmd(["yosys", "-V"])
        info["yosys_version"] = out if rc == 0 else err

        # Check read_slang availability
        rc_s, _, _ = run_cmd(["yosys", "-q", "-p", "help read_slang"])
        info["features"]["read_slang"] = (rc_s == 0)

        # Check tcl support
        rc_t, _, _ = run_cmd(["yosys", "-q", "-p", "help tcl"])
        info["features"]["tcl"] = (rc_t == 0)

    if not info["tools"]["yosys-abc"]:
        info["warnings"].append("yosys-abc not found in PATH (required for abc technology mapping)")
    if not info["tools"]["dot"]:
        info["warnings"].append("graphviz 'dot' not found (only needed for 'show' schematic output)")

    target_lib = lib_path or os.environ.get(DEFAULT_LIB_ENV)
    if target_lib:
        exists = os.path.isfile(target_lib)
        info["liberty"] = {
            "path": target_lib,
            "exists": exists,
            "size_bytes": os.path.getsize(target_lib) if exists else 0,
        }
        if not exists:
            info["ok"] = False
            info["warnings"].append(f"Liberty file not found: {target_lib}")
    else:
        info["liberty"] = None

    return info


def main():
    parser = argparse.ArgumentParser(description="Check Yosys synthesis environment.")
    parser.add_argument("--lib", help="Optional Liberty (.lib) file to verify")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on missing required tools")
    args = parser.parse_args()

    res = check_env(args.lib)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Python        : {res['python']}")
        print(f"Yosys         : {res.get('yosys_version', 'MISSING')}")
        for t, p in res["tools"].items():
            print(f"Tool {t:<15}: {p or 'not found'}")
        for f, ok in res["features"].items():
            print(f"Feature {f:<12}: {'yes' if ok else 'no'}")
        if res["liberty"]:
            lb = res["liberty"]
            print(f"Liberty       : {lb['path']} ({'OK, ' + str(lb['size_bytes']) + ' B' if lb['exists'] else 'MISSING'})")
        if res["warnings"]:
            print("Warnings:")
            for w in res["warnings"]:
                print(f"  - {w}")

    if args.strict and (not res["ok"] or not res["tools"].get("yosys-abc")):
        sys.exit(1)
    if not res["ok"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
