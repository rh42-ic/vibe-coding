# Yosys ASIC Standard-Cell Synthesis Flow

Practical playbook for standard-cell RTL synthesis targeting any Liberty (`.lib`) cell library (verified with Nangate45 as a reference test library).

---

## 1. Canonical Pass Sequence & Why Order Matters

1. **`read_liberty -lib <cells.lib>`**: Load cell definitions and blackbox interfaces before or alongside RTL so cell types are known (also caches parsed SCL for ABC via `libcache`).
2. **`read_verilog` / `read_slang`**:
   - Use `read_verilog` (optionally `-sv` or `-I<dir> -D<MACRO>`) for Verilog-2005 and basic SystemVerilog.
   - Use `read_slang --top <top> <files...>` when the design uses modern SystemVerilog (`always_ff`, `always_comb`, `logic`, `enum`, `typedef`, interfaces, packages).
3. **`hierarchy -check -top <top>`**: Elaborate parameterized modules (`$paramod$...`), prune unused modules, and catch missing submodules early.
4. **`flatten`** *(optional, recommended for flat block synthesis)*: Enables cross-module ABC optimization and accurate end-to-end `ltp -noff`. Omit (or use `keep_hierarchy` / `opt_hier`) if preserving module boundaries for hierarchical PnR.
5. **Coarse-grain lowering**: `proc; opt; fsm; opt; memory; opt`
   - `proc`: lowers `always` blocks into muxes and `$dff`/`$adff`/`$sdff`/`$dlatch`.
   - `fsm`: extracts and recodes state machines (`-encoding onehot|binary|auto`).
   - `memory`: collects and maps memories (`memory -nomap` if keeping SRAM blackboxes or running custom `memory_libmap`).
6. **`check -nolatches`**: Catch accidental latches while RTL signals and process boundaries are still recognizable.
7. **Fine-grain prep & pre-map depth**: `techmap; opt; ltp -noff`
   - Lowers coarse `$add`, `$mul`, `$mux`, `$alu` into fine-grain `$_*` gates before ABC.
   - `ltp -noff` reports true combinational logic depth before standard-cell FFs become blackboxes.
   - *Optional custom adders*: `techmap -map <cells_adders.v>` before general `techmap` (using a library-provided adder map file if available).
8. **Sequential mapping**: `dfflibmap -liberty <cells.lib>` (optionally `-prepare` + `abc -dff` if retiming/sequential opt in ABC is needed; run `dfflegalize` first if the library lacks certain FF polarities/resets).
9. **Combinational mapping**: `abc -liberty <cells.lib> [-dont_use <cell>...] -D <delay_ps>`
   - `-D` is in **picoseconds** (`1500` = 1.5 ns).
   - Pass `-dont_use` for cells disallowed by PnR (e.g. Nangate45 `TAPCELL_X1`, `FILLCELL_X1`, `AOI211_X1`, `OAI211_X1`).
10. **Tie cells & cleanup**: `hilomap -hicell <HI_CELL> <HI_PIN> -locell <LO_CELL> <LO_PIN>`, `setundef -zero`, `opt_clean -purge`
    - Avoids raw `1'b0`/`1'b1` constants in gate-level netlists (Nangate45 uses `LOGIC1_X1 Z` and `LOGIC0_X1 Z`).
11. **Verification & reports**: `check -mapped -assert`, `tee -o stat.txt stat -liberty <lib>`, `tee -o stat.json stat -json -liberty <lib>`.
12. **Outputs**: `write_verilog -noattr -noexpr <out.v>`, `write_json <out.json>`.
    - Avoid `splitnets -ports` unless the downstream tool explicitly requires scalarized ports (standard Verilog netlist flows usually keep bus ports; BLIF/EDIF flows need scalarization).

---

## 2. `.ys` Script vs Tcl (`yosys -c`) Pitfalls

- **`.ys` scripts do NOT expand shell `$ENV` variables.** Template `.ys` files via `run.py` / `Makefile` (as in `assets/asic-ys/`) or pass explicit paths.
- **Tcl (`yosys -c`) pitfalls on Linux environments:**
  1. **Non-ASCII paths**: Yosys Tcl defaults `[encoding system]` to `iso8859-1`, corrupting UTF-8 paths like `/path/to/中文目录/...`. Always put `encoding system utf-8` at line 1 of `synth.tcl`.
  2. **Command collisions**: `yosys -import` skips commands whose names collide with Tcl built-ins (`proc`, `cd`, `eval`, `exec`, `read`, `trace`). Always write **`yosys proc`** (not bare `proc`) in Tcl scripts!

---

## 3. Equivalence Checking Caveat (`async2sync`)

When proving equivalence (`equiv_make` -> `equiv_simple` -> `equiv_induct` -> `equiv_status -assert`) on designs with asynchronous reset/set flip-flops (`$_DFF_PN0_`, `$adff`), `equiv_simple` will fail with:
`ERROR: No SAT model available for async FF cell ... Consider running async2sync or clk2fflogic first.`
Always run `async2sync` (or `clk2fflogic` for multi-clock) on both gold and gate designs before `equiv_make` (see `assets/equiv-check/scripts/equiv.ys`).
