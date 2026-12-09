#!/usr/bin/env bash
# Generate a Nangate45-compatible SRAM macro with OpenRAM (freepdk45 technology).
#
# Usage: gen_sram.sh <config.py> [extra sram_compiler args...]
#   e.g. gen_sram.sh sram_config_example.py -v
#
# Env overrides:
#   OPENRAM_DIR    OpenRAM repo checkout (default: ~/OpenRAM, then ./OpenRAM)
#   OPENRAM_VENV   venv location            (default: ~/.cache/openram-venv)
#
# What this does:
#   1. Locates the OpenRAM checkout and exports OPENRAM_HOME / OPENRAM_TECH
#   2. Ensures a Python venv with the minimal deps (numpy + scikit-learn)
#   3. Runs sram_compiler.py with your config
#
# This wrapper covers the no-toolchain path (netlist and/or pure-Python macro
# output). DRC/LVS/ngspice characterization needs nix or docker — see
# references/openram.md in the nangate45 skill.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: gen_sram.sh <config.py> [extra sram_compiler args...]" >&2
  exit 1
fi
CONFIG="$1"
shift

# 1. Locate OpenRAM
if [[ -n "${OPENRAM_HOME:-}" && -n "${OPENRAM_TECH:-}" ]]; then
  OR_DIR="$(dirname "$OPENRAM_HOME")"
elif [[ -n "${OPENRAM_DIR:-}" ]]; then
  OR_DIR="$OPENRAM_DIR"
elif [[ -d "$HOME/OpenRAM/compiler" ]]; then
  OR_DIR="$HOME/OpenRAM"
elif [[ -d "./OpenRAM/compiler" ]]; then
  OR_DIR="$PWD/OpenRAM"
else
  echo "ERROR: cannot find an OpenRAM checkout." >&2
  echo "  git clone https://github.com/VLSIDA/OpenRAM.git   # or set OPENRAM_DIR" >&2
  exit 1
fi
export OPENRAM_HOME="$OR_DIR/compiler"
export OPENRAM_TECH="$OR_DIR/technology"
echo "OpenRAM: $OR_DIR (VERSION $(cat "$OR_DIR/VERSION" 2>/dev/null || echo '?'))"

# 2. Ensure venv with minimal deps
VENV="${OPENRAM_VENV:-$HOME/.cache/openram-venv}"
if [[ ! -x "$VENV/bin/python" ]]; then
  echo "Creating venv at $VENV (numpy + scikit-learn)"
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install -q numpy scikit-learn
fi
"$VENV/bin/python" -c "import numpy, sklearn" 2>/dev/null \
  || "$VENV/bin/pip" install -q numpy scikit-learn

# 3. Run (reminder: set use_nix = False in the config if nix is absent)
echo "Running sram_compiler on $CONFIG ..."
exec "$VENV/bin/python" "$OR_DIR/sram_compiler.py" "$CONFIG" "$@"
