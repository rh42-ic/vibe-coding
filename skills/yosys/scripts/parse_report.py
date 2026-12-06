#!/usr/bin/env python3
"""Parse Yosys synthesis log and stat.json into a structured diagnosis report."""

import argparse
import json
import os
import re
import sys
from collections import Counter


INTERNAL_CELL_PREFIXES = ("$", "$_")


def parse_stat_json(stat_path):
    with open(stat_path, encoding="utf-8") as f:
        data = json.load(f)
    design = data.get("design", {})
    modules = data.get("modules", {})
    return {
        "creator": data.get("creator", ""),
        "invocation": data.get("invocation", ""),
        "design": design,
        "modules": modules,
    }


def parse_log(log_path):
    with open(log_path, encoding="utf-8", errors="replace") as f:
        text = f.read()

    lines = text.splitlines()
    warnings = []
    errors = []
    ltp_lengths = []
    check_reports = []
    abc_relax_warnings = 0
    abc_results = {}
    unmapped_dff_lines = []
    runtime_line = ""

    for idx, line in enumerate(lines):
        s = line.strip()
        if s.startswith("Warning:"):
            warnings.append(s)
            if "Relaxing user-specified delay target" in s:
                abc_relax_warnings += 1
        elif s.startswith("ERROR:"):
            errors.append(s)
        elif "Longest topological path in" in s:
            m = re.search(r"Longest topological path in (\S+) \(length=(\d+)\)", s)
            if m:
                ltp_lengths.append({"module": m.group(1), "length": int(m.group(2))})
        elif "Found and reported" in s and "problem" in s:
            check_reports.append(s)
        elif s.startswith("ABC RESULTS:"):
            m = re.match(r"ABC RESULTS:\s+(.+?)\s+cells:\s+(\d+)", s)
            if m:
                abc_results[m.group(1).strip()] = int(m.group(2))
        elif "unmapped dff/dlatch cell:" in s:
            unmapped_dff_lines.append(s)
        elif s.startswith("End of script."):
            runtime_line = s

    return {
        "warnings": warnings,
        "unique_warnings": dict(Counter(warnings)),
        "errors": errors,
        "ltp": ltp_lengths,
        "check_reports": check_reports,
        "abc_relax_warnings": abc_relax_warnings,
        "abc_results": abc_results,
        "unmapped_dff_types": unmapped_dff_lines,
        "runtime_line": runtime_line,
    }


def analyze(stat_data, log_data):
    design = stat_data.get("design", {})
    modules = stat_data.get("modules", {})
    cells_by_type = design.get("num_cells_by_type", {})

    total_cells = design.get("num_cells", 0)
    total_area = design.get("area", None)
    seq_area = design.get("sequential_area", None)
    comb_area = (total_area - seq_area) if (total_area is not None and seq_area is not None) else None

    # Exclude user submodules (which may appear as $paramod$... or \submod in num_cells_by_type)
    submodule_names = set(modules.keys())
    submodule_names_stripped = {m.lstrip("\\") for m in submodule_names}

    def is_user_submodule(ctype):
        return (
            ctype in submodule_names
            or ctype.lstrip("\\") in submodule_names_stripped
            or ctype.startswith(("$paramod$", "$abstract"))
        )

    unmapped_cells = {
        k: v for k, v in cells_by_type.items()
        if k.startswith(INTERNAL_CELL_PREFIXES) and not is_user_submodule(k)
    }
    latches = {
        k: v for k, v in cells_by_type.items()
        if "DLATCH" in k.upper() or k.startswith(("DLH", "DLL"))
    }

    findings = []
    status = "PASS"

    if log_data and log_data["errors"]:
        status = "FAIL"
        findings.append(f"ERRORs detected in log ({len(log_data['errors'])}): {log_data['errors'][0]}")

    if unmapped_cells:
        status = "WARN" if status == "PASS" else status
        findings.append(f"Unmapped internal cells remain: {unmapped_cells}")

    if latches:
        status = "WARN" if status == "PASS" else status
        findings.append(f"Latch cells inferred/present: {latches} (verify intentional vs incomplete case/if)")

    if log_data and log_data["abc_relax_warnings"] > 0:
        findings.append(
            f"ABC relaxed delay target ({log_data['abc_relax_warnings']}x) — requested -D period is tighter than critical path; inspect timing in OpenSTA."
        )

    if design.get("num_memories", 0) > 0:
        findings.append(
            f"Unlowered RTLIL memories remain: {design.get('num_memories')} ({design.get('num_memory_bits', 0)} bits)"
        )

    if log_data:
        for cr in log_data["check_reports"]:
            if "0 problems" not in cr:
                status = "FAIL"
                findings.append(f"Check pass reported issue: {cr}")

    return {
        "status": status,
        "num_wires": design.get("num_wires", 0),
        "num_wire_bits": design.get("num_wire_bits", 0),
        "num_ports": design.get("num_ports", 0),
        "num_port_bits": design.get("num_port_bits", 0),
        "num_cells": total_cells,
        "num_submodules": design.get("num_submodules", 0),
        "total_area": total_area,
        "sequential_area": seq_area,
        "combinational_area": comb_area,
        "sequential_pct": (100.0 * seq_area / total_area) if (total_area and seq_area is not None) else None,
        "cells_by_type": cells_by_type,
        "unmapped_cells": unmapped_cells,
        "latches": latches,
        "ltp": log_data["ltp"] if log_data else [],
        "check_reports": log_data["check_reports"] if log_data else [],
        "warning_count": len(log_data["warnings"]) if log_data else 0,
        "unique_warnings": log_data["unique_warnings"] if log_data else {},
        "runtime_line": log_data["runtime_line"] if log_data else "",
        "findings": findings,
    }


def render_markdown(summary):
    lines = [
        f"# Yosys Synthesis Report Summary ({summary['status']})",
        "",
        "## Overview",
        "",
        f"- **Status**: `{summary['status']}`",
        f"- **Cells**: {summary['num_cells']} (submodules: {summary['num_submodules']})",
        f"- **Wires / Bits**: {summary['num_wires']} / {summary['num_wire_bits']}",
        f"- **Ports / Bits**: {summary['num_ports']} / {summary['num_port_bits']}",
    ]
    if summary["total_area"] is not None:
        seq_str = (
            f"{summary['sequential_area']:.3f} ({summary['sequential_pct']:.2f}%)"
            if summary["sequential_area"] is not None else "N/A"
        )
        comb_str = f"{summary['combinational_area']:.3f}" if summary["combinational_area"] is not None else "N/A"
        lines.extend([
            f"- **Total Chip Area**: {summary['total_area']:.3f}",
            f"- **Sequential Area**: {seq_str}",
            f"- **Combinational Area**: {comb_str}",
        ])
    if summary["ltp"]:
        ltp_str = ", ".join(f"{x['module']}: {x['length']}" for x in summary["ltp"])
        lines.append(f"- **Longest Topological Path (pre-map logic depth)**: {ltp_str}")
    if summary["check_reports"]:
        lines.append(f"- **Check Pass**: {'; '.join(summary['check_reports'])}")
    if summary["runtime_line"]:
        lines.append(f"- **Runtime**: `{summary['runtime_line']}`")

    lines.extend(["", "## Diagnostics & Findings", ""])
    if summary["findings"]:
        for f in summary["findings"]:
            lines.append(f"- {f}")
    else:
        lines.append("- No issues found (all cells mapped, 0 latches, 0 check problems).")

    lines.extend(["", "## Cell Breakdown", "", "| Cell Type | Count |", "|---|---|"])
    for ctype, cnt in sorted(summary["cells_by_type"].items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"| `{ctype}` | {cnt} |")

    if summary["unique_warnings"]:
        lines.extend(["", f"## Log Warnings ({summary['warning_count']} total)", ""])
        for w, cnt in sorted(summary["unique_warnings"].items(), key=lambda kv: -kv[1])[:15]:
            lines.append(f"- ({cnt}x) `{w}`")

    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Summarize Yosys stat.json and synth.log.")
    parser.add_argument("--stat-json", required=True, help="Path to Yosys stat -json output")
    parser.add_argument("--log", help="Optional path to Yosys log file")
    parser.add_argument("--out", help="Optional output file path (Markdown or JSON)")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = parser.parse_args()

    stat_data = parse_stat_json(args.stat_json)
    log_data = parse_log(args.log) if args.log and os.path.exists(args.log) else None
    summary = analyze(stat_data, log_data)

    out_text = json.dumps(summary, indent=2, ensure_ascii=False) if args.json else render_markdown(summary)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(out_text)
    else:
        print(out_text)

    if summary["status"] == "FAIL":
        sys.exit(1)


if __name__ == "__main__":
    main()
