#!/usr/bin/env python3
"""Run Yosys equivalence check between golden and revised RTL."""

import os
import subprocess
import sys


def main():
    os.makedirs("build", exist_ok=True)
    r = subprocess.run(["yosys", "-l", "build/equiv.log", "-s", "scripts/equiv.ys"], check=False)
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
