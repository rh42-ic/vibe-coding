TOP      ?= acc_pipe
RTL      ?= rtl/acc_pipe.v
LIB_FILE ?= /path/to/NangateOpenCellLibrary_typical.lib
DELAY_PS ?= 1500
OUT_DIR  ?= build

.PHONY: all synth clean

all: synth

synth:
	python3 run.py --top $(TOP) --rtl $(RTL) --lib "$(LIB_FILE)" --delay-ps $(DELAY_PS) --out-dir $(OUT_DIR)

clean:
	rm -rf $(OUT_DIR)
