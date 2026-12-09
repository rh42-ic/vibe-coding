#!/usr/bin/env bash
# Fetch Nangate45 platform assets from OpenROAD-flow-scripts via sparse clone.
#
# Usage: get_nangate45.sh [DEST_DIR] [--full]
#   DEST_DIR  target directory (default: ./OpenROAD-flow-scripts)
#   --full    check out the whole nangate45 platform (lef/gds/cdl/drc/...),
#             not just the lib/ directory needed for yosys synthesis
#
# The default (lib only) is ~7 MB and is enough for yosys synthesis.
# Full platform adds standard-cell LEF/GDS/CDL for OpenROAD P&R.
#
# If GitHub is unreachable from this host, export HTTPS_PROXY first, e.g.:
#   export HTTPS_PROXY=http://127.0.0.1:10808
set -euo pipefail

DEST="${1:-OpenROAD-flow-scripts}"
MODE="lib"
if [[ "${2:-}" == "--full" ]]; then MODE="full"; fi

if [[ -d "$DEST/.git" ]]; then
  echo "Reusing existing clone at $DEST"
else
  git clone --depth 1 --filter=blob:none --sparse \
    https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts.git "$DEST"
fi

cd "$DEST"
if [[ "$MODE" == "full" ]]; then
  git sparse-checkout set flow/platforms/nangate45
else
  git sparse-checkout set flow/platforms/nangate45/lib
fi

echo
echo "Nangate45 assets ready: $DEST/flow/platforms/nangate45"
echo "Synthesis library:      $DEST/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib"
if [[ "$MODE" == "full" ]]; then
  echo "P&R abstracts:          $DEST/flow/platforms/nangate45/lef/"
  echo "Cell layouts:           $DEST/flow/platforms/nangate45/gds/"
fi
