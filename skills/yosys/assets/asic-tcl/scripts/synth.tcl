# Yosys Tcl synthesis script (run via: yosys -c scripts/synth.tcl)
# Required for non-ASCII filesystem paths in Tcl's env/string handling
encoding system utf-8
yosys -import

proc getenv_or {name default} {
    if {[info exists ::env($name)] && $::env($name) ne ""} {
        return $::env($name)
    }
    return $default
}

set top       [getenv_or "TOP"       "acc_pipe"]
set rtl_files [getenv_or "RTL_FILES" "rtl/acc_pipe.v"]
set lib_file  [getenv_or "LIB_FILE"  "/path/to/cells.lib"]
set delay_ps  [getenv_or "DELAY_PS"  "1500"]
set dont_use  [getenv_or "DONT_USE"  ""]
set hicell    [getenv_or "HICELL"    ""]
set locell    [getenv_or "LOCELL"    ""]
set out_dir   [getenv_or "OUT_DIR"   "build"]
set use_slang [getenv_or "USE_SLANG" "0"]
set do_flatten [getenv_or "FLATTEN"  "1"]

file mkdir $out_dir

# 1. Load Liberty
read_liberty -lib $lib_file

# 2. Load RTL
if {$use_slang eq "1"} {
    eval read_slang --top $top $rtl_files
} else {
    foreach f $rtl_files {
        read_verilog $f
    }
}

# 3. Elaborate & lower RTL (note: 'proc' is a Tcl builtin, so call 'yosys proc')
hierarchy -check -top $top
if {$do_flatten eq "1"} {
    flatten
}
yosys proc
opt
fsm
opt
memory
opt
check -nolatches

# 4. Generic mapping & pre-map topological depth
techmap
opt
ltp -noff

# 5. Standard-cell mapping
dfflibmap -liberty $lib_file

set abc_cmd [list abc -liberty $lib_file -D $delay_ps]
foreach cell $dont_use {
    lappend abc_cmd -dont_use $cell
}
eval $abc_cmd

# 6. Optional tie cells & cleanup
if {$hicell ne "" && $locell ne ""} {
    lassign $hicell hi_c hi_p
    lassign $locell lo_c lo_p
    hilomap -hicell $hi_c $hi_p -locell $lo_c $lo_p
}
setundef -zero
opt_clean -purge

# 7. Verification, stats & outputs
check -mapped -assert
tee -o "$out_dir/stat.txt"  stat -liberty $lib_file
tee -o "$out_dir/stat.json" stat -json -liberty $lib_file
write_verilog -noattr -noexpr "$out_dir/${top}_synth.v"
write_json "$out_dir/${top}_synth.json"
