# Yosys Command Reference Index (Tier 2)

Browse by category below, then open the linked Markdown file (or grep for the command heading).
Transcribed verbatim from *YosysHQ Yosys 0.71-dev* Chapter 10 (pp. 409–694).

## Quick Category Files

| File | Covers |
|---|---|
| [01-io-and-kernel.md](01-io-and-kernel.md) | Env vars, `read_*`, `write_*`, kernel (`help`, `script`, `tcl`, `shell`) |
| [02-formal.md](02-formal.md) | Formal (`sat`, `qbfsat`, `miter`, `clk2fflogic`, `chformal`, `async2sync`, `xprop`) |
| [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md) | `hierarchy`, `flatten`, `proc*`, `fsm*`, `memory*` |
| [04-passes-opt.md](04-passes-opt.md) | `opt*`, `clean`, `wreduce`, `share`, `peepopt`, `muxpack` |
| [05-passes-techmap.md](05-passes-techmap.md) | `abc`, `abc9`, `dfflibmap`, `techmap`, `hilomap`, `extract*`, `clkbufmap` |
| [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md) | `equiv_*`, `sim`, `eval`, `check`, `stat`, `ltp`, `sta`, `show`, `select`, `tee` |
| [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md) | `synth`, `prep`, `opensta`, FPGA `synth_*` (Xilinx, iCE40, ECP5, Gowin, Intel, etc.) |
| [08-dev-and-help.md](08-dev-and-help.md) | Developer/test commands (`sdc`, `test_*`, help formatting) |

## All Commands (Alphabetical)

| Command | Description | File | Page |
|---|---|---|---|
| `abc` | use ABC for technology mapping | [05-passes-techmap.md](05-passes-techmap.md#abc---use-abc-for-technology-mapping-p524) | p.524 |
| `abc9` | use ABC9 for technology mapping | [05-passes-techmap.md](05-passes-techmap.md#abc9---use-abc9-for-technology-mapping-p528) | p.528 |
| `abc9_exe` | use ABC9 for technology mapping | [05-passes-techmap.md](05-passes-techmap.md#abc9_exe---use-abc9-for-technology-mapping-p531) | p.531 |
| `abc9_ops` | helper functions for ABC9 | [05-passes-techmap.md](05-passes-techmap.md#abc9_ops---helper-functions-for-abc9-p533) | p.533 |
| `abc_new` | (experimental) use ABC for SC technology mapping (new) | [05-passes-techmap.md](05-passes-techmap.md#abc_new---experimental-use-abc-for-sc-technology-mapping-new-p535) | p.535 |
| `abc_ops_reintegrate` | reintegrate ABC mapped design into module | [05-passes-techmap.md](05-passes-techmap.md#abc_ops_reintegrate---reintegrate-abc-mapped-design-into-module-p536) | p.536 |
| `abstract` | replace signals with abstract values during formal verification | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#abstract---replace-signals-with-abstract-values-during-formal-verification-p565) | p.565 |
| `add` | add objects to the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#add---add-objects-to-the-design-p567) | p.567 |
| `aigmap` | map logic to and-inverter-graph circuit | [05-passes-techmap.md](05-passes-techmap.md#aigmap---map-logic-to-and-inverter-graph-circuit-p537) | p.537 |
| `alumacc` | extract ALU and MACC cells | [05-passes-techmap.md](05-passes-techmap.md#alumacc---extract-alu-and-macc-cells-p537) | p.537 |
| `anlogic_eqn` | Anlogic: Calculate equations for luts | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#anlogic_eqn---anlogic-calculate-equations-for-luts-p626) | p.626 |
| `anlogic_fixcarry` | Anlogic: fix carry chain | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#anlogic_fixcarry---anlogic-fix-carry-chain-p627) | p.627 |
| `arith_tree` | convert add/sub/macc/alu chains to carry-save adder trees | [05-passes-techmap.md](05-passes-techmap.md#arith_tree---convert-addsubmaccalu-chains-to-carry-save-adder-trees-p538) | p.538 |
| `assertpmux` | adds asserts for parallel muxes | [02-formal.md](02-formal.md#assertpmux---adds-asserts-for-parallel-muxes-p470) | p.470 |
| `async2sync` | convert async FF inputs to sync circuits | [02-formal.md](02-formal.md#async2sync---convert-async-ff-inputs-to-sync-circuits-p470) | p.470 |
| `attrmap` | renaming attributes | [05-passes-techmap.md](05-passes-techmap.md#attrmap---renaming-attributes-p538) | p.538 |
| `attrmvcp` | move or copy attributes from wires to driving cells | [05-passes-techmap.md](05-passes-techmap.md#attrmvcp---move-or-copy-attributes-from-wires-to-driving-cells-p539) | p.539 |
| `autoname` | automatically assign names to objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#autoname---automatically-assign-names-to-objects-p568) | p.568 |
| `blackbox` | convert modules into blackbox modules | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#blackbox---convert-modules-into-blackbox-modules-p568) | p.568 |
| `bmuxmap` | transform $bmux cells to trees of $mux cells | [05-passes-techmap.md](05-passes-techmap.md#bmuxmap---transform-bmux-cells-to-trees-of-mux-cells-p540) | p.540 |
| `booth` | map $mul cells to Booth multipliers | [05-passes-techmap.md](05-passes-techmap.md#booth---map-mul-cells-to-booth-multipliers-p540) | p.540 |
| `box_derive` | derive box modules | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#box_derive---derive-box-modules-p568) | p.568 |
| `bufnorm` | (experimental) convert design into buffered-normalized form | [05-passes-techmap.md](05-passes-techmap.md#bufnorm---experimental-convert-design-into-buffered-normalized-form-p540) | p.540 |
| `bugpoint` | minimize testcases | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#bugpoint---minimize-testcases-p569) | p.569 |
| `bwmuxmap` | replace $bwmux cells with equivalent logic | [05-passes-techmap.md](05-passes-techmap.md#bwmuxmap---replace-bwmux-cells-with-equivalent-logic-p542) | p.542 |
| `cd` | a shortcut for ‘select -module <name>’ | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#cd---a-shortcut-for-select--module-name-p595) | p.595 |
| `cellmatch` | match cells to their targets in cell library | [05-passes-techmap.md](05-passes-techmap.md#cellmatch---match-cells-to-their-targets-in-cell-library-p542) | p.542 |
| `check` | check for obvious problems in the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#check---check-for-obvious-problems-in-the-design-p596) | p.596 |
| `check_mem` | check for obvious memory problems in the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#check_mem---check-for-obvious-memory-problems-in-the-design-p597) | p.597 |
| `chformal` | change formal constraints of the design | [02-formal.md](02-formal.md#chformal---change-formal-constraints-of-the-design-p471) | p.471 |
| `chparam` | re-evaluate modules with new parameters | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#chparam---re-evaluate-modules-with-new-parameters-p571) | p.571 |
| `chtype` | change type of cells in the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#chtype---change-type-of-cells-in-the-design-p571) | p.571 |
| `clean` | remove unused cells and wires | [04-passes-opt.md](04-passes-opt.md#clean---remove-unused-cells-and-wires-p511) | p.511 |
| `clean_zerowidth` | clean zero-width connections from the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#clean_zerowidth---clean-zero-width-connections-from-the-design-p572) | p.572 |
| `clk2fflogic` | convert clocked FFs to generic $ff cells | [02-formal.md](02-formal.md#clk2fflogic---convert-clocked-ffs-to-generic-ff-cells-p471) | p.471 |
| `clkbufmap` | insert clock buffers on clock networks | [05-passes-techmap.md](05-passes-techmap.md#clkbufmap---insert-clock-buffers-on-clock-networks-p543) | p.543 |
| `clockgate` | extract clock gating out of flip flops | [05-passes-techmap.md](05-passes-techmap.md#clockgate---extract-clock-gating-out-of-flip-flops-p543) | p.543 |
| `connect` | create or remove connections | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#connect---create-or-remove-connections-p572) | p.572 |
| `connect_rpc` | connect to RPC frontend | [01-io-and-kernel.md](01-io-and-kernel.md#connect_rpc---connect-to-rpc-frontend-p411) | p.411 |
| `connwrappers` | match width of input-output port pairs | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#connwrappers---match-width-of-input-output-port-pairs-p573) | p.573 |
| `constmap` | technology mapping of coarse constant value | [05-passes-techmap.md](05-passes-techmap.md#constmap---technology-mapping-of-coarse-constant-value-p544) | p.544 |
| `copy` | copy modules in the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#copy---copy-modules-in-the-design-p573) | p.573 |
| `cutpoint` | adds formal cut points to the design | [02-formal.md](02-formal.md#cutpoint---adds-formal-cut-points-to-the-design-p472) | p.472 |
| `debug` | run command with debug log messages enabled | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#debug---run-command-with-debug-log-messages-enabled-p597) | p.597 |
| `delete` | delete objects in the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#delete---delete-objects-in-the-design-p573) | p.573 |
| `deminout` | demote inout ports to input or output | [05-passes-techmap.md](05-passes-techmap.md#deminout---demote-inout-ports-to-input-or-output-p545) | p.545 |
| `demuxmap` | transform $demux cells to $eq + $mux cells | [05-passes-techmap.md](05-passes-techmap.md#demuxmap---transform-demux-cells-to-eq-mux-cells-p545) | p.545 |
| `design` | save, restore and reset current design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#design---save-restore-and-reset-current-design-p574) | p.574 |
| `design_equal` | check if two designs are the same | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#design_equal---check-if-two-designs-are-the-same-p575) | p.575 |
| `dffinit` | set INIT param on FF cells | [05-passes-techmap.md](05-passes-techmap.md#dffinit---set-init-param-on-ff-cells-p545) | p.545 |
| `dfflegalize` | convert FFs and LATCHes to types supported by the target | [05-passes-techmap.md](05-passes-techmap.md#dfflegalize---convert-ffs-and-latches-to-types-supported-by-the-target-p546) | p.546 |
| `dfflibmap` | technology mapping of flip-flops and latches | [05-passes-techmap.md](05-passes-techmap.md#dfflibmap---technology-mapping-of-flip-flops-and-latches-p547) | p.547 |
| `dffunmap` | unmap clock enable and synchronous reset from FFs | [05-passes-techmap.md](05-passes-techmap.md#dffunmap---unmap-clock-enable-and-synchronous-reset-from-ffs-p548) | p.548 |
| `dft_tag` | create tagging logic for data flow tracking | [02-formal.md](02-formal.md#dft_tag---create-tagging-logic-for-data-flow-tracking-p473) | p.473 |
| `dump` | print parts of the design in RTLIL format | [01-io-and-kernel.md](01-io-and-kernel.md#dump---print-parts-of-the-design-in-rtlil-format-p437) | p.437 |
| `echo` | turning echoing back of commands on and off | [01-io-and-kernel.md](01-io-and-kernel.md#echo---turning-echoing-back-of-commands-on-and-off-p466) | p.466 |
| `edgetypes` | list all types of edges in selection | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#edgetypes---list-all-types-of-edges-in-selection-p597) | p.597 |
| `efinix_fixcarry` | Efinix: fix carry chain | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#efinix_fixcarry---efinix-fix-carry-chain-p630) | p.630 |
| `equiv_add` | add a $equiv cell | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_add---add-a-equiv-cell-p585) | p.585 |
| `equiv_induct` | proving $equiv cells using temporal induction | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_induct---proving-equiv-cells-using-temporal-induction-p586) | p.586 |
| `equiv_make` | prepare a circuit for equivalence checking | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_make---prepare-a-circuit-for-equivalence-checking-p586) | p.586 |
| `equiv_mark` | mark equivalence checking regions | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_mark---mark-equivalence-checking-regions-p587) | p.587 |
| `equiv_miter` | extract miter from equiv circuit | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_miter---extract-miter-from-equiv-circuit-p587) | p.587 |
| `equiv_opt` | prove equivalence for optimized circuit | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_opt---prove-equivalence-for-optimized-circuit-p588) | p.588 |
| `equiv_purge` | purge equivalence checking module | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_purge---purge-equivalence-checking-module-p589) | p.589 |
| `equiv_remove` | remove $equiv cells | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_remove---remove-equiv-cells-p590) | p.590 |
| `equiv_simple` | try proving simple $equiv instances | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_simple---try-proving-simple-equiv-instances-p590) | p.590 |
| `equiv_status` | print status of equivalent checking module | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_status---print-status-of-equivalent-checking-module-p591) | p.591 |
| `equiv_struct` | structural equivalence checking | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#equiv_struct---structural-equivalence-checking-p591) | p.591 |
| `eval` | evaluate the circuit given an input | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#eval---evaluate-the-circuit-given-an-input-p592) | p.592 |
| `example_dt` | drivertools example | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#example_dt---drivertools-example-p678) | p.678 |
| `exec` | execute commands in the operating system shell | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#exec---execute-commands-in-the-operating-system-shell-p598) | p.598 |
| `expose` | convert internal signals to module ports | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#expose---convert-internal-signals-to-module-ports-p575) | p.575 |
| `extract` | find subcircuits and replace them with cells | [05-passes-techmap.md](05-passes-techmap.md#extract---find-subcircuits-and-replace-them-with-cells-p548) | p.548 |
| `extract_counter` | Extract GreenPak4 counter cells | [05-passes-techmap.md](05-passes-techmap.md#extract_counter---extract-greenpak4-counter-cells-p550) | p.550 |
| `extract_fa` | find and extract full/half adders | [05-passes-techmap.md](05-passes-techmap.md#extract_fa---find-and-extract-fullhalf-adders-p551) | p.551 |
| `extract_reduce` | converts gate chains into $reduce_* cells | [05-passes-techmap.md](05-passes-techmap.md#extract_reduce---converts-gate-chains-into-reduce_-cells-p551) | p.551 |
| `extractinv` | extract explicit inverter cells for invertible cell pins | [05-passes-techmap.md](05-passes-techmap.md#extractinv---extract-explicit-inverter-cells-for-invertible-cell-pins-p552) | p.552 |
| `flatten` | flatten design | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#flatten---flatten-design-p491) | p.491 |
| `fmcombine` | combine two instances of a cell into one | [02-formal.md](02-formal.md#fmcombine---combine-two-instances-of-a-cell-into-one-p473) | p.473 |
| `fminit` | set init values/sequences for formal | [02-formal.md](02-formal.md#fminit---set-init-valuessequences-for-formal-p474) | p.474 |
| `formalff` | prepare FFs for formal | [02-formal.md](02-formal.md#formalff---prepare-ffs-for-formal-p474) | p.474 |
| `freduce` | perform functional reduction | [02-formal.md](02-formal.md#freduce---perform-functional-reduction-p476) | p.476 |
| `fsm` | extract and optimize finite state machines | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm---extract-and-optimize-finite-state-machines-p500) | p.500 |
| `fsm_detect` | finding FSMs in design | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_detect---finding-fsms-in-design-p501) | p.501 |
| `fsm_expand` | expand FSM cells by merging logic into it | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_expand---expand-fsm-cells-by-merging-logic-into-it-p502) | p.502 |
| `fsm_export` | exporting FSMs to KISS2 files | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_export---exporting-fsms-to-kiss2-files-p502) | p.502 |
| `fsm_extract` | extracting FSMs in design | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_extract---extracting-fsms-in-design-p502) | p.502 |
| `fsm_info` | print information on finite state machines | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_info---print-information-on-finite-state-machines-p503) | p.503 |
| `fsm_map` | mapping FSMs to basic logic | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_map---mapping-fsms-to-basic-logic-p503) | p.503 |
| `fsm_opt` | optimize finite state machines | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_opt---optimize-finite-state-machines-p503) | p.503 |
| `fsm_recode` | recoding finite state machines | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#fsm_recode---recoding-finite-state-machines-p504) | p.504 |
| `fst2tb` | generate testbench out of fst file | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#fst2tb---generate-testbench-out-of-fst-file-p592) | p.592 |
| `future` | resolve future sampled value functions | [02-formal.md](02-formal.md#future---resolve-future-sampled-value-functions-p477) | p.477 |
| `gatemate_foldinv` | fold inverters into Gatemate LUT trees | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#gatemate_foldinv---fold-inverters-into-gatemate-lut-trees-p636) | p.636 |
| `glift` | create GLIFT models and optimization problems | [02-formal.md](02-formal.md#glift---create-glift-models-and-optimization-problems-p477) | p.477 |
| `help` | display help messages | [01-io-and-kernel.md](01-io-and-kernel.md#help---display-help-messages-p467) | p.467 |
| `hierarchy` | check, expand and clean up design hierarchy | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#hierarchy---check-expand-and-clean-up-design-hierarchy-p492) | p.492 |
| `hilomap` | technology mapping of constant hi- and/or lo-drivers | [05-passes-techmap.md](05-passes-techmap.md#hilomap---technology-mapping-of-constant-hi--andor-lo-drivers-p552) | p.552 |
| `history` | show last interactive commands | [01-io-and-kernel.md](01-io-and-kernel.md#history---show-last-interactive-commands-p467) | p.467 |
| `ice40_braminit` | iCE40: perform SB_RAM40_4K initialization from file | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ice40_braminit---ice40-perform-sb_ram40_4k-initialization-from-file-p643) | p.643 |
| `ice40_dsp` | iCE40: map multipliers | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ice40_dsp---ice40-map-multipliers-p643) | p.643 |
| `ice40_opt` | iCE40: perform simple optimizations | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ice40_opt---ice40-perform-simple-optimizations-p644) | p.644 |
| `ice40_wrapcarry` | iCE40: wrap carries | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ice40_wrapcarry---ice40-wrap-carries-p644) | p.644 |
| `icell_liberty` | write Liberty interfaces for used internal cells | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#icell_liberty---write-liberty-interfaces-for-used-internal-cells-p576) | p.576 |
| `insbuf` | insert buffer cells for connected wires | [05-passes-techmap.md](05-passes-techmap.md#insbuf---insert-buffer-cells-for-connected-wires-p553) | p.553 |
| `internal_stats` | print internal statistics | [08-dev-and-help.md](08-dev-and-help.md#internal_stats---print-internal-statistics-p679) | p.679 |
| `iopadmap` | technology mapping of i/o pads (or buffers) | [05-passes-techmap.md](05-passes-techmap.md#iopadmap---technology-mapping-of-io-pads-or-buffers-p553) | p.553 |
| `jny` | write design and metadata | [01-io-and-kernel.md](01-io-and-kernel.md#jny---write-design-and-metadata-p438) | p.438 |
| `json` | write design in JSON format | [01-io-and-kernel.md](01-io-and-kernel.md#json---write-design-in-json-format-p439) | p.439 |
| `keep_hierarchy` | selectively add the keep_hierarchy attribute | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#keep_hierarchy---selectively-add-the-keep_hierarchy-attribute-p494) | p.494 |
| `lattice_dsp_nexus` | Lattice Nexus DSP inference | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#lattice_dsp_nexus---lattice-nexus-dsp-inference-p653) | p.653 |
| `lattice_gsr` | Lattice: handle GSR | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#lattice_gsr---lattice-handle-gsr-p654) | p.654 |
| `libcache` | control caching of technology library data parsed from liberty files | [05-passes-techmap.md](05-passes-techmap.md#libcache---control-caching-of-technology-library-data-parsed-from-liberty-files-p554) | p.554 |
| `license` | print license terms | [01-io-and-kernel.md](01-io-and-kernel.md#license---print-license-terms-p467) | p.467 |
| `linecoverage` | report coverage information | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#linecoverage---report-coverage-information-p576) | p.576 |
| `linux_perf` | turn linux perf recording off or on | [08-dev-and-help.md](08-dev-and-help.md#linux_perf---turn-linux-perf-recording-off-or-on-p679) | p.679 |
| `log` | print text and log files | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#log---print-text-and-log-files-p599) | p.599 |
| `logger` | set logger properties | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#logger---set-logger-properties-p599) | p.599 |
| `ls` | list modules or objects in modules | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#ls---list-modules-or-objects-in-modules-p600) | p.600 |
| `ltp` | print longest topological path | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#ltp---print-longest-topological-path-p601) | p.601 |
| `lut2bmux` | convert $lut to $bmux | [05-passes-techmap.md](05-passes-techmap.md#lut2bmux---convert-lut-to-bmux-p555) | p.555 |
| `lut2mux` | convert $lut to $mux/$_MUX_ | [05-passes-techmap.md](05-passes-techmap.md#lut2mux---convert-lut-to-mux_mux_-p556) | p.556 |
| `maccmap` | mapping macc cells | [05-passes-techmap.md](05-passes-techmap.md#maccmap---mapping-macc-cells-p556) | p.556 |
| `mcm` | replace constant multipliers with shared adder graphs | [05-passes-techmap.md](05-passes-techmap.md#mcm---replace-constant-multipliers-with-shared-adder-graphs-p556) | p.556 |
| `memory` | translate memories to basic cells | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory---translate-memories-to-basic-cells-p504) | p.504 |
| `memory_bmux2rom` | convert muxes to ROMs | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_bmux2rom---convert-muxes-to-roms-p505) | p.505 |
| `memory_bram` | map memories to block rams | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_bram---map-memories-to-block-rams-p505) | p.505 |
| `memory_collect` | creating multi-port memory cells | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_collect---creating-multi-port-memory-cells-p507) | p.507 |
| `memory_dff` | merge input/output DFFs into memory read ports | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_dff---merge-inputoutput-dffs-into-memory-read-ports-p507) | p.507 |
| `memory_libmap` | map memories to cells | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_libmap---map-memories-to-cells-p508) | p.508 |
| `memory_map` | translate multiport memories to basic cells | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_map---translate-multiport-memories-to-basic-cells-p509) | p.509 |
| `memory_memx` | emulate vlog sim behavior for mem ports | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_memx---emulate-vlog-sim-behavior-for-mem-ports-p510) | p.510 |
| `memory_narrow` | split up wide memory ports | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_narrow---split-up-wide-memory-ports-p510) | p.510 |
| `memory_nordff` | extract read port FFs from memories | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_nordff---extract-read-port-ffs-from-memories-p510) | p.510 |
| `memory_share` | consolidate memory ports | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#memory_share---consolidate-memory-ports-p510) | p.510 |
| `memory_unpack` | unpack multi-port memory cells | [04-passes-opt.md](04-passes-opt.md#memory_unpack---unpack-multi-port-memory-cells-p511) | p.511 |
| `Microchip` | SmartFusion2/IGLOO2 | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#microchip---smartfusion2igloo2-p662) | p.662 |
| `microchip_dffopt` | MICROCHIP: optimize FF control signal usage | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#microchip_dffopt---microchip-optimize-ff-control-signal-usage-p658) | p.658 |
| `microchip_dsp` | MICROCHIP: pack resources into DSPs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#microchip_dsp---microchip-pack-resources-into-dsps-p658) | p.658 |
| `miter` | automatically create a miter circuit | [02-formal.md](02-formal.md#miter---automatically-create-a-miter-circuit-p479) | p.479 |
| `mutate` | generate or apply design mutations | [02-formal.md](02-formal.md#mutate---generate-or-apply-design-mutations-p480) | p.480 |
| `muxcover` | cover trees of MUX cells with wider MUXes | [05-passes-techmap.md](05-passes-techmap.md#muxcover---cover-trees-of-mux-cells-with-wider-muxes-p557) | p.557 |
| `muxpack` | $mux/$pmux cascades to $pmux | [04-passes-opt.md](04-passes-opt.md#muxpack---muxpmux-cascades-to-pmux-p512) | p.512 |
| `nx_carry` | NanoXplore: create carry cells | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#nx_carry---nanoxplore-create-carry-cells-p664) | p.664 |
| `onehot` | optimize $eq cells for onehot signals | [04-passes-opt.md](04-passes-opt.md#onehot---optimize-eq-cells-for-onehot-signals-p512) | p.512 |
| `opensta` | run OpenSTA | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#opensta---run-opensta-p616) | p.616 |
| `opt` | perform simple optimizations | [04-passes-opt.md](04-passes-opt.md#opt---perform-simple-optimizations-p512) | p.512 |
| `opt_balance_tree` | $and/$or/$xor/$add/$mul cascades to trees | [04-passes-opt.md](04-passes-opt.md#opt_balance_tree---andorxoraddmul-cascades-to-trees-p513) | p.513 |
| `opt_clean` | remove unused cells and wires | [04-passes-opt.md](04-passes-opt.md#opt_clean---remove-unused-cells-and-wires-p514) | p.514 |
| `opt_demorgan` | Optimize reductions with DeMorgan equivalents | [04-passes-opt.md](04-passes-opt.md#opt_demorgan---optimize-reductions-with-demorgan-equivalents-p514) | p.514 |
| `opt_dff` | perform DFF optimizations | [04-passes-opt.md](04-passes-opt.md#opt_dff---perform-dff-optimizations-p514) | p.514 |
| `opt_expr` | perform const folding and simple expression rewriting | [04-passes-opt.md](04-passes-opt.md#opt_expr---perform-const-folding-and-simple-expression-rewriting-p515) | p.515 |
| `opt_ffinv` | push inverters through FFs | [04-passes-opt.md](04-passes-opt.md#opt_ffinv---push-inverters-through-ffs-p516) | p.516 |
| `opt_hier` | perform cross-boundary optimization | [04-passes-opt.md](04-passes-opt.md#opt_hier---perform-cross-boundary-optimization-p516) | p.516 |
| `opt_lut` | optimize LUT cells | [04-passes-opt.md](04-passes-opt.md#opt_lut---optimize-lut-cells-p517) | p.517 |
| `opt_lut_ins` | discard unused LUT inputs | [04-passes-opt.md](04-passes-opt.md#opt_lut_ins---discard-unused-lut-inputs-p517) | p.517 |
| `opt_mem` | optimize memories | [04-passes-opt.md](04-passes-opt.md#opt_mem---optimize-memories-p518) | p.518 |
| `opt_mem_feedback` | convert memory read-to-write port feedback paths to write enables | [04-passes-opt.md](04-passes-opt.md#opt_mem_feedback---convert-memory-read-to-write-port-feedback-paths-to-write-enables-p518) | p.518 |
| `opt_mem_priority` | remove priority relations between write ports that can never collide | [04-passes-opt.md](04-passes-opt.md#opt_mem_priority---remove-priority-relations-between-write-ports-that-can-never-collide-p518) | p.518 |
| `opt_mem_widen` | optimize memories where all ports are wide | [04-passes-opt.md](04-passes-opt.md#opt_mem_widen---optimize-memories-where-all-ports-are-wide-p518) | p.518 |
| `opt_merge` | consolidate identical cells | [04-passes-opt.md](04-passes-opt.md#opt_merge---consolidate-identical-cells-p519) | p.519 |
| `opt_muxtree` | eliminate dead trees in multiplexer trees | [04-passes-opt.md](04-passes-opt.md#opt_muxtree---eliminate-dead-trees-in-multiplexer-trees-p519) | p.519 |
| `opt_reduce` | simplify large MUXes and AND/OR gates | [04-passes-opt.md](04-passes-opt.md#opt_reduce---simplify-large-muxes-and-andor-gates-p520) | p.520 |
| `opt_share` | merge mutually exclusive cells of the same type that share an input signal | [04-passes-opt.md](04-passes-opt.md#opt_share---merge-mutually-exclusive-cells-of-the-same-type-that-share-an-input-signal-p520) | p.520 |
| `optbarriers` | (experimental) insert optimization barriers | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#optbarriers---experimental-insert-optimization-barriers-p577) | p.577 |
| `paramap` | renaming cell parameters | [05-passes-techmap.md](05-passes-techmap.md#paramap---renaming-cell-parameters-p558) | p.558 |
| `peepopt` | collection of peephole optimizers | [04-passes-opt.md](04-passes-opt.md#peepopt---collection-of-peephole-optimizers-p520) | p.520 |
| `plugin` | load and list loaded plugins | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#plugin---load-and-list-loaded-plugins-p601) | p.601 |
| `pmux2shiftx` | transform $pmux cells to $shiftx cells | [04-passes-opt.md](04-passes-opt.md#pmux2shiftx---transform-pmux-cells-to-shiftx-cells-p521) | p.521 |
| `pmuxtree` | transform $pmux cells to trees of $mux cells | [05-passes-techmap.md](05-passes-techmap.md#pmuxtree---transform-pmux-cells-to-trees-of-mux-cells-p559) | p.559 |
| `portarcs` | derive port arcs for propagation delay | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#portarcs---derive-port-arcs-for-propagation-delay-p601) | p.601 |
| `portlist` | list (top-level) ports | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#portlist---list-top-level-ports-p602) | p.602 |
| `prep` | generic synthesis script | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#prep---generic-synthesis-script-p616) | p.616 |
| `printattrs` | print attributes of selected objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#printattrs---print-attributes-of-selected-objects-p602) | p.602 |
| `proc` | translate processes to netlists | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc---translate-processes-to-netlists-p496) | p.496 |
| `proc_arst` | detect asynchronous resets | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_arst---detect-asynchronous-resets-p497) | p.497 |
| `proc_clean` | remove empty parts of processes | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_clean---remove-empty-parts-of-processes-p497) | p.497 |
| `proc_dff` | extract flip-flops from processes | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_dff---extract-flip-flops-from-processes-p498) | p.498 |
| `proc_dlatch` | extract latches from processes | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_dlatch---extract-latches-from-processes-p498) | p.498 |
| `proc_init` | convert initial block to init attributes | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_init---convert-initial-block-to-init-attributes-p498) | p.498 |
| `proc_memwr` | extract memory writes from processes | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_memwr---extract-memory-writes-from-processes-p499) | p.499 |
| `proc_mux` | convert decision trees to multiplexers | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_mux---convert-decision-trees-to-multiplexers-p499) | p.499 |
| `proc_prune` | remove redundant assignments | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_prune---remove-redundant-assignments-p499) | p.499 |
| `proc_rmdead` | eliminate dead trees in decision trees | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_rmdead---eliminate-dead-trees-in-decision-trees-p499) | p.499 |
| `proc_rom` | convert switches to ROMs | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#proc_rom---convert-switches-to-roms-p500) | p.500 |
| `qbfsat` | solve a 2QBF-SAT problem in the circuit | [02-formal.md](02-formal.md#qbfsat---solve-a-2qbf-sat-problem-in-the-circuit-p482) | p.482 |
| `ql_bram_merge` | Infers QuickLogic k6n10f BRAM pairs that can operate independently | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ql_bram_merge---infers-quicklogic-k6n10f-bram-pairs-that-can-operate-independently-p668) | p.668 |
| `ql_bram_types` | Change TDP36K type to subtypes | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ql_bram_types---change-tdp36k-type-to-subtypes-p668) | p.668 |
| `ql_dsp_io_regs` | change types of QL_DSP2 depending on configuration | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ql_dsp_io_regs---change-types-of-ql_dsp2-depending-on-configuration-p668) | p.668 |
| `ql_dsp_macc` | infer QuickLogic multiplier-accumulator DSP cells | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ql_dsp_macc---infer-quicklogic-multiplier-accumulator-dsp-cells-p668) | p.668 |
| `ql_dsp_simd` | merge QuickLogic K6N10f DSP pairs to operate in SIMD mode | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ql_dsp_simd---merge-quicklogic-k6n10f-dsp-pairs-to-operate-in-simd-mode-p669) | p.669 |
| `ql_ioff` | Infer I/O FFs for qlf_k6n10f architecture | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#ql_ioff---infer-io-ffs-for-qlf_k6n10f-architecture-p669) | p.669 |
| `raise_error` | raise errors from attributes | [08-dev-and-help.md](08-dev-and-help.md#raise_error---raise-errors-from-attributes-p679) | p.679 |
| `read` | load HDL designs | [01-io-and-kernel.md](01-io-and-kernel.md#read---load-hdl-designs-p412) | p.412 |
| `read_aiger` | read AIGER file | [01-io-and-kernel.md](01-io-and-kernel.md#read_aiger---read-aiger-file-p413) | p.413 |
| `read_blif` | read BLIF file | [01-io-and-kernel.md](01-io-and-kernel.md#read_blif---read-blif-file-p413) | p.413 |
| `read_json` | read JSON file | [01-io-and-kernel.md](01-io-and-kernel.md#read_json---read-json-file-p414) | p.414 |
| `read_liberty` | read cells from liberty file | [01-io-and-kernel.md](01-io-and-kernel.md#read_liberty---read-cells-from-liberty-file-p414) | p.414 |
| `read_rtlil` | read modules from RTLIL file | [01-io-and-kernel.md](01-io-and-kernel.md#read_rtlil---read-modules-from-rtlil-file-p415) | p.415 |
| `read_slang` | read SystemVerilog (slang) | [01-io-and-kernel.md](01-io-and-kernel.md#read_slang---read-systemverilog-slang-p416) | p.416 |
| `read_verilog` | read modules from Verilog file | [01-io-and-kernel.md](01-io-and-kernel.md#read_verilog---read-modules-from-verilog-file-p425) | p.425 |
| `read_verilog_file_list` | parse a Verilog file list | [01-io-and-kernel.md](01-io-and-kernel.md#read_verilog_file_list---parse-a-verilog-file-list-p429) | p.429 |
| `recover_names` | Execute a lossy mapping command and recover original netnames | [04-passes-opt.md](04-passes-opt.md#recover_names---execute-a-lossy-mapping-command-and-recover-original-netnames-p522) | p.522 |
| `rename` | rename object in the design | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#rename---rename-object-in-the-design-p578) | p.578 |
| `rmports` | remove module ports with no connections | [04-passes-opt.md](04-passes-opt.md#rmports---remove-module-ports-with-no-connections-p522) | p.522 |
| `sat` | solve a SAT problem in the circuit | [02-formal.md](02-formal.md#sat---solve-a-sat-problem-in-the-circuit-p483) | p.483 |
| `scatter` | add additional intermediate nets | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#scatter---add-additional-intermediate-nets-p579) | p.579 |
| `scc` | detect strongly connected components (logic loops) | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#scc---detect-strongly-connected-components-logic-loops-p602) | p.602 |
| `scratchpad` | get/set values in the scratchpad | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#scratchpad---getset-values-in-the-scratchpad-p603) | p.603 |
| `script` | execute commands from file or wire | [01-io-and-kernel.md](01-io-and-kernel.md#script---execute-commands-from-file-or-wire-p468) | p.468 |
| `sdc` | Read an SDC file | [08-dev-and-help.md](08-dev-and-help.md#sdc---read-an-sdc-file-p680) | p.680 |
| `sdc_expand` | expand SDC design with opensta | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#sdc_expand---expand-sdc-design-with-opensta-p618) | p.618 |
| `select` | modify and view the list of selected objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#select---modify-and-view-the-list-of-selected-objects-p604) | p.604 |
| `setattr` | set/unset attributes on objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#setattr---setunset-attributes-on-objects-p579) | p.579 |
| `setenv` | set an environment variable | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#setenv---set-an-environment-variable-p609) | p.609 |
| `setparam` | set/unset parameters on objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#setparam---setunset-parameters-on-objects-p580) | p.580 |
| `setundef` | replace undef values with defined constants | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#setundef---replace-undef-values-with-defined-constants-p580) | p.580 |
| `share` | perform sat-based resource sharing | [04-passes-opt.md](04-passes-opt.md#share---perform-sat-based-resource-sharing-p523) | p.523 |
| `shell` | enter interactive command mode | [01-io-and-kernel.md](01-io-and-kernel.md#shell---enter-interactive-command-mode-p468) | p.468 |
| `show` | generate schematics using graphviz | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#show---generate-schematics-using-graphviz-p609) | p.609 |
| `shregmap` | map shift registers | [05-passes-techmap.md](05-passes-techmap.md#shregmap---map-shift-registers-p559) | p.559 |
| `shuffle` | deterministically reorder design objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#shuffle---deterministically-reorder-design-objects-p581) | p.581 |
| `sim` | simulate the circuit | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#sim---simulate-the-circuit-p593) | p.593 |
| `simplemap` | mapping simple coarse-grain cells | [05-passes-techmap.md](05-passes-techmap.md#simplemap---mapping-simple-coarse-grain-cells-p560) | p.560 |
| `slang_defaults` | set default options for read_slang | [01-io-and-kernel.md](01-io-and-kernel.md#slang_defaults---set-default-options-for-read_slang-p429) | p.429 |
| `slang_version` | display revision of slang frontend | [01-io-and-kernel.md](01-io-and-kernel.md#slang_version---display-revision-of-slang-frontend-p429) | p.429 |
| `sort` | sort the design objects | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#sort---sort-the-design-objects-p581) | p.581 |
| `splice` | create explicit splicing cells | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#splice---create-explicit-splicing-cells-p581) | p.581 |
| `splitcells` | split up multi-bit cells | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#splitcells---split-up-multi-bit-cells-p582) | p.582 |
| `splitnets` | split up multi-bit nets | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#splitnets---split-up-multi-bit-nets-p583) | p.583 |
| `sta` | perform static timing analysis | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#sta---perform-static-timing-analysis-p612) | p.612 |
| `stat` | print some statistics | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#stat---print-some-statistics-p612) | p.612 |
| `submod` | moving part of a module to a new submodule | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#submod---moving-part-of-a-module-to-a-new-submodule-p495) | p.495 |
| `supercover` | add hi/lo cover cells for each wire bit | [02-formal.md](02-formal.md#supercover---add-hilo-cover-cells-for-each-wire-bit-p487) | p.487 |
| `symfpu` | SymFPU based floating point netlist generator | [02-formal.md](02-formal.md#symfpu---symfpu-based-floating-point-netlist-generator-p487) | p.487 |
| `symfpu_convert` | SymFPU based floating point conversion netlist generator | [02-formal.md](02-formal.md#symfpu_convert---symfpu-based-floating-point-conversion-netlist-generator-p488) | p.488 |
| `synth` | generic synthesis script | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth---generic-synthesis-script-p619) | p.619 |
| `synth_achronix` | synthesis for Achronix Speedster22i FPGAs. | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_achronix---synthesis-for-achronix-speedster22i-fpgas-p622) | p.622 |
| `synth_analogdevices` | synthesis for Analog Devices FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_analogdevices---synthesis-for-analog-devices-fpgas-p623) | p.623 |
| `synth_anlogic` | synthesis for Anlogic FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_anlogic---synthesis-for-anlogic-fpgas-p627) | p.627 |
| `synth_easic` | synthesis for eASIC platform | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_easic---synthesis-for-easic-platform-p629) | p.629 |
| `synth_ecp5` | synthesis for ECP5 FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_ecp5---synthesis-for-ecp5-fpgas-p654) | p.654 |
| `synth_efinix` | synthesis for Efinix FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_efinix---synthesis-for-efinix-fpgas-p631) | p.631 |
| `synth_fabulous` | FABulous synthesis script | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_fabulous---fabulous-synthesis-script-p633) | p.633 |
| `synth_gatemate` | synthesis for Cologne Chip GateMate FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_gatemate---synthesis-for-cologne-chip-gatemate-fpgas-p637) | p.637 |
| `synth_gowin` | synthesis for Gowin FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_gowin---synthesis-for-gowin-fpgas-p640) | p.640 |
| `synth_ice40` | synthesis for iCE40 FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_ice40---synthesis-for-ice40-fpgas-p644) | p.644 |
| `synth_intel` | synthesis for Intel (Altera) FPGAs. | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_intel---synthesis-for-intel-altera-fpgas-p648) | p.648 |
| `synth_intel_alm` | synthesis for ALM-based Intel (Altera) FPGAs. | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_intel_alm---synthesis-for-alm-based-intel-altera-fpgas-p651) | p.651 |
| `synth_lattice` | synthesis for Lattice FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_lattice---synthesis-for-lattice-fpgas-p654) | p.654 |
| `synth_microchip` | synthesis for Microchip FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_microchip---synthesis-for-microchip-fpgas-p659) | p.659 |
| `synth_nanoxplore` | synthesis for NanoXplore FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_nanoxplore---synthesis-for-nanoxplore-fpgas-p665) | p.665 |
| `synth_nexus` | synthesis for Nexus FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_nexus---synthesis-for-nexus-fpgas-p658) | p.658 |
| `synth_quicklogic` | Synthesis for QuickLogic FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_quicklogic---synthesis-for-quicklogic-fpgas-p669) | p.669 |
| `synth_sf2` | synthesis for SmartFusion2 and IGLOO2 FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_sf2---synthesis-for-smartfusion2-and-igloo2-fpgas-p662) | p.662 |
| `synth_xilinx` | synthesis for Xilinx FPGAs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#synth_xilinx---synthesis-for-xilinx-fpgas-p673) | p.673 |
| `synthprop` | synthesize SVA properties | [02-formal.md](02-formal.md#synthprop---synthesize-sva-properties-p489) | p.489 |
| `tcl` | execute a TCL script file | [01-io-and-kernel.md](01-io-and-kernel.md#tcl---execute-a-tcl-script-file-p469) | p.469 |
| `techmap` | generic technology mapper | [05-passes-techmap.md](05-passes-techmap.md#techmap---generic-technology-mapper-p561) | p.561 |
| `tee` | redirect command output to file | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#tee---redirect-command-output-to-file-p613) | p.613 |
| `test_abcloop` | automatically test handling of loops in abc command | [08-dev-and-help.md](08-dev-and-help.md#test_abcloop---automatically-test-handling-of-loops-in-abc-command-p681) | p.681 |
| `test_autotb` | generate simple test benches | [08-dev-and-help.md](08-dev-and-help.md#test_autotb---generate-simple-test-benches-p681) | p.681 |
| `test_cell` | automatically test the implementation of a cell type | [08-dev-and-help.md](08-dev-and-help.md#test_cell---automatically-test-the-implementation-of-a-cell-type-p682) | p.682 |
| `test_generic` | test the generic compute graph | [08-dev-and-help.md](08-dev-and-help.md#test_generic---test-the-generic-compute-graph-p683) | p.683 |
| `test_kogge_stone` | build adders for Kogge-Stone equivalence testing | [08-dev-and-help.md](08-dev-and-help.md#test_kogge_stone---build-adders-for-kogge-stone-equivalence-testing-p684) | p.684 |
| `test_pmgen` | test pass for pmgen | [08-dev-and-help.md](08-dev-and-help.md#test_pmgen---test-pass-for-pmgen-p684) | p.684 |
| `test_select` | call internal selection methods on design for testing purposes | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#test_select---call-internal-selection-methods-on-design-for-testing-purposes-p583) | p.583 |
| `test_slangdiag` | test diagnostics emission by the slang frontend | [01-io-and-kernel.md](01-io-and-kernel.md#test_slangdiag---test-diagnostics-emission-by-the-slang-frontend-p430) | p.430 |
| `test_slangexpr` | test expression evaluation within slang frontend | [01-io-and-kernel.md](01-io-and-kernel.md#test_slangexpr---test-expression-evaluation-within-slang-frontend-p430) | p.430 |
| `timeest` | estimate timing | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#timeest---estimate-timing-p584) | p.584 |
| `torder` | print cells in topological order | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#torder---print-cells-in-topological-order-p613) | p.613 |
| `trace` | redirect command output to file | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#trace---redirect-command-output-to-file-p614) | p.614 |
| `tribuf` | infer tri-state buffers | [05-passes-techmap.md](05-passes-techmap.md#tribuf---infer-tri-state-buffers-p564) | p.564 |
| `uniquify` | create unique copies of modules | [03-passes-hierarchy-proc-fsm-mem.md](03-passes-hierarchy-proc-fsm-mem.md#uniquify---create-unique-copies-of-modules-p495) | p.495 |
| `verific` | load Verilog and VHDL designs using Verific | [01-io-and-kernel.md](01-io-and-kernel.md#verific---load-verilog-and-vhdl-designs-using-verific-p430) | p.430 |
| `verilog_defaults` | set default options for read_verilog | [01-io-and-kernel.md](01-io-and-kernel.md#verilog_defaults---set-default-options-for-read_verilog-p436) | p.436 |
| `verilog_defines` | define and undefine verilog defines | [01-io-and-kernel.md](01-io-and-kernel.md#verilog_defines---define-and-undefine-verilog-defines-p437) | p.437 |
| `viz` | visualize data flow graph | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#viz---visualize-data-flow-graph-p614) | p.614 |
| `wbflip` | flip the whitebox attribute | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#wbflip---flip-the-whitebox-attribute-p584) | p.584 |
| `wrapcell` | wrap individual cells into new modules | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#wrapcell---wrap-individual-cells-into-new-modules-p585) | p.585 |
| `wreduce` | reduce the word size of operations if possible | [04-passes-opt.md](04-passes-opt.md#wreduce---reduce-the-word-size-of-operations-if-possible-p523) | p.523 |
| `write_aiger` | write design to AIGER file | [01-io-and-kernel.md](01-io-and-kernel.md#write_aiger---write-design-to-aiger-file-p439) | p.439 |
| `write_aiger2` | (experimental) write design to AIGER file | [01-io-and-kernel.md](01-io-and-kernel.md#write_aiger2---experimental-write-design-to-aiger-file-p440) | p.440 |
| `write_blif` | write design to BLIF file | [01-io-and-kernel.md](01-io-and-kernel.md#write_blif---write-design-to-blif-file-p441) | p.441 |
| `write_btor` | write design to BTOR file | [01-io-and-kernel.md](01-io-and-kernel.md#write_btor---write-design-to-btor-file-p443) | p.443 |
| `write_cxxrtl` | convert design to C++ RTL simulation | [01-io-and-kernel.md](01-io-and-kernel.md#write_cxxrtl---convert-design-to-c-rtl-simulation-p443) | p.443 |
| `write_edif` | write design to EDIF netlist file | [01-io-and-kernel.md](01-io-and-kernel.md#write_edif---write-design-to-edif-netlist-file-p448) | p.448 |
| `write_file` | write a text to a file | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#write_file---write-a-text-to-a-file-p615) | p.615 |
| `write_firrtl` | write design to a FIRRTL file | [01-io-and-kernel.md](01-io-and-kernel.md#write_firrtl---write-design-to-a-firrtl-file-p449) | p.449 |
| `write_functional_cxx` | convert design to C++ using the functional backend | [01-io-and-kernel.md](01-io-and-kernel.md#write_functional_cxx---convert-design-to-c-using-the-functional-backend-p449) | p.449 |
| `write_functional_rosette` | Generate Rosette compatible Racket from Functional IR | [01-io-and-kernel.md](01-io-and-kernel.md#write_functional_rosette---generate-rosette-compatible-racket-from-functional-ir-p450) | p.450 |
| `write_functional_smt2` | Generate SMT-LIB from Functional IR | [01-io-and-kernel.md](01-io-and-kernel.md#write_functional_smt2---generate-smt-lib-from-functional-ir-p450) | p.450 |
| `write_intersynth` | write design to InterSynth netlist file | [01-io-and-kernel.md](01-io-and-kernel.md#write_intersynth---write-design-to-intersynth-netlist-file-p450) | p.450 |
| `write_jny` | generate design metadata | [01-io-and-kernel.md](01-io-and-kernel.md#write_jny---generate-design-metadata-p451) | p.451 |
| `write_json` | write design to a JSON file | [01-io-and-kernel.md](01-io-and-kernel.md#write_json---write-design-to-a-json-file-p451) | p.451 |
| `write_rtlil` | write design to RTLIL file | [01-io-and-kernel.md](01-io-and-kernel.md#write_rtlil---write-design-to-rtlil-file-p456) | p.456 |
| `write_simplec` | convert design to simple C code | [01-io-and-kernel.md](01-io-and-kernel.md#write_simplec---convert-design-to-simple-c-code-p457) | p.457 |
| `write_smt2` | write design to SMT-LIBv2 file | [01-io-and-kernel.md](01-io-and-kernel.md#write_smt2---write-design-to-smt-libv2-file-p457) | p.457 |
| `write_smv` | write design to SMV file | [01-io-and-kernel.md](01-io-and-kernel.md#write_smv---write-design-to-smv-file-p461) | p.461 |
| `write_spice` | write design to SPICE netlist file | [01-io-and-kernel.md](01-io-and-kernel.md#write_spice---write-design-to-spice-netlist-file-p461) | p.461 |
| `write_table` | write design as connectivity table | [01-io-and-kernel.md](01-io-and-kernel.md#write_table---write-design-as-connectivity-table-p462) | p.462 |
| `write_verilog` | write design to Verilog file | [01-io-and-kernel.md](01-io-and-kernel.md#write_verilog---write-design-to-verilog-file-p462) | p.462 |
| `write_xaiger` | write design to XAIGER file | [01-io-and-kernel.md](01-io-and-kernel.md#write_xaiger---write-design-to-xaiger-file-p465) | p.465 |
| `write_xaiger2` | write module to XAIGER file | [01-io-and-kernel.md](01-io-and-kernel.md#write_xaiger2---write-module-to-xaiger-file-p466) | p.466 |
| `xilinx_dffopt` | Xilinx: optimize FF control signal usage | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#xilinx_dffopt---xilinx-optimize-ff-control-signal-usage-p676) | p.676 |
| `xilinx_dsp` | Xilinx: pack resources into DSPs | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#xilinx_dsp---xilinx-pack-resources-into-dsps-p677) | p.677 |
| `xilinx_srl` | Xilinx shift register extraction | [07-techlibs-generic-and-fpga.md](07-techlibs-generic-and-fpga.md#xilinx_srl---xilinx-shift-register-extraction-p678) | p.678 |
| `xprop` | formal x propagation | [02-formal.md](02-formal.md#xprop---formal-x-propagation-p490) | p.490 |
| `zinit` | add inverters so all FF are zero-initialized | [06-passes-design-equiv-sim-status.md](06-passes-design-equiv-sim-status.md#zinit---add-inverters-so-all-ff-are-zero-initialized-p565) | p.565 |
