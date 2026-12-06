# Yosys Internal Cell Library Index (Tier 2)

Transcribed from *YosysHQ Yosys 0.71-dev* Chapter 9 (pp. 249–408).

## Category Files

| File | Covers |
|---|---|
| [01-word-level-operators.md](01-word-level-operators.md) | Unary (`$not`, `$neg`, `$reduce_*`), Binary (`$add`, `$sub`, `$mul`, `$eq`, ...), Muxes (`$mux`, `$pmux`) |
| [02-word-level-state-arith.md](02-word-level-state-arith.md) | Registers (`$dff`, `$adff`, `$sdff`, `$dffe`, `$dlatch`), Memories (`$mem*`), `$fsm`, `$alu`, `$macc`, `$lut` |
| [03-word-level-formal-debug.md](03-word-level-formal-debug.md) | Specify rules, Formal (`$assert`, `$assume`, `$cover`, `$equiv`), Debug (`$print`), Wire cells |
| [04-gate-level-and-properties.md](04-gate-level-and-properties.md) | Gate-level `$_AND_`, `$_MUX_`, `$_DFF_*`, `$_DLATCH_*`, and Cell Properties |

## All Internal Cells (`$*` & `$_*`)

| Cell | File | Page | Summary |
|---|---|---|---|
| `$barrier` | [01-word-level-operators.md](01-word-level-operators.md#barrier-p250) | p.250 | A coarse-grain buffer cell type that acts as a barrier for optimizations. Optimization passes are for- |
| `$buf` | [01-word-level-operators.md](01-word-level-operators.md#buf-p250) | p.250 | A simple coarse-grain buffer cell type for the experimental buffered-normalized mode. Note this cell |
| `$logic_not` | [01-word-level-operators.md](01-word-level-operators.md#logic_not-p250) | p.250 | A logical inverter. This corresponds to the Verilog unary prefix ‘!’ operator. |
| `$neg` | [01-word-level-operators.md](01-word-level-operators.md#neg-p251) | p.251 | An arithmetic inverter. This corresponds to the Verilog unary prefix ‘-’ operator. |
| `$not` | [01-word-level-operators.md](01-word-level-operators.md#not-p252) | p.252 | Bit-wise inverter |
| `$pos` | [01-word-level-operators.md](01-word-level-operators.md#pos-p252) | p.252 | A buffer. This corresponds to the Verilog unary prefix ‘+’ operator. |
| `$reduce_and` | [01-word-level-operators.md](01-word-level-operators.md#reduce_and-p253) | p.253 | An AND reduction. This corresponds to the Verilog unary prefix ‘&’ operator. |
| `$reduce_bool` | [01-word-level-operators.md](01-word-level-operators.md#reduce_bool-p253) | p.253 | An OR reduction. This cell type is used instead of $reduce_or when a signal is implicitly converted |
| `$reduce_or` | [01-word-level-operators.md](01-word-level-operators.md#reduce_or-p254) | p.254 | An OR reduction. This corresponds to the Verilog unary prefix ‘\|’ operator. |
| `$reduce_xnor` | [01-word-level-operators.md](01-word-level-operators.md#reduce_xnor-p254) | p.254 | A XNOR reduction. This corresponds to the Verilog unary prefix ‘~^’ operator. |
| `$reduce_xor` | [01-word-level-operators.md](01-word-level-operators.md#reduce_xor-p255) | p.255 | A XOR reduction. This corresponds to the Verilog unary prefix ‘^’ operator. |
| `$add` | [01-word-level-operators.md](01-word-level-operators.md#add-p257) | p.257 | Addition of inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘+’ operator. |
| `$and` | [01-word-level-operators.md](01-word-level-operators.md#and-p257) | p.257 | A bit-wise AND. This corresponds to the Verilog ‘&’ operator. |
| `$bweqx` | [01-word-level-operators.md](01-word-level-operators.md#bweqx-p258) | p.258 | Bit-wise case equality |
| `$div` | [01-word-level-operators.md](01-word-level-operators.md#div-p258) | p.258 | Divider |
| `$divfloor` | [01-word-level-operators.md](01-word-level-operators.md#divfloor-p259) | p.259 | Division with floored result (rounded towards negative infinity). |
| `$eq` | [01-word-level-operators.md](01-word-level-operators.md#eq-p260) | p.260 | An equality comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘==’ operator. |
| `$eqx` | [01-word-level-operators.md](01-word-level-operators.md#eqx-p260) | p.260 | Case equality |
| `$ge` | [01-word-level-operators.md](01-word-level-operators.md#ge-p261) | p.261 | A greater-than-or-equal-to comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog |
| `$gt` | [01-word-level-operators.md](01-word-level-operators.md#gt-p262) | p.262 | A greater-than comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘>’ operator. |
| `$le` | [01-word-level-operators.md](01-word-level-operators.md#le-p262) | p.262 | A less-than-or-equal-to comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘<=’ |
| `$logic_and` | [01-word-level-operators.md](01-word-level-operators.md#logic_and-p263) | p.263 | A logical AND. This corresponds to the Verilog ‘&&’ operator. |
| `$logic_or` | [01-word-level-operators.md](01-word-level-operators.md#logic_or-p263) | p.263 | A logical OR. This corresponds to the Verilog ‘\|\|’ operator. |
| `$lt` | [01-word-level-operators.md](01-word-level-operators.md#lt-p264) | p.264 | A less-than comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘<’ operator. |
| `$mod` | [01-word-level-operators.md](01-word-level-operators.md#mod-p265) | p.265 | Modulo |
| `$modfloor` | [01-word-level-operators.md](01-word-level-operators.md#modfloor-p265) | p.265 | Modulo/remainder of division with floored result (rounded towards negative infinity). |
| `$mul` | [01-word-level-operators.md](01-word-level-operators.md#mul-p266) | p.266 | Multiplication of inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘*’ operator. |
| `$ne` | [01-word-level-operators.md](01-word-level-operators.md#ne-p267) | p.267 | An inequality comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘!=’ operator. |
| `$nex` | [01-word-level-operators.md](01-word-level-operators.md#nex-p267) | p.267 | Case inequality |
| `$or` | [01-word-level-operators.md](01-word-level-operators.md#or-p268) | p.268 | A bit-wise OR. This corresponds to the Verilog ‘\|’ operator. |
| `$pow` | [01-word-level-operators.md](01-word-level-operators.md#pow-p269) | p.269 | Exponentiation of an input (Y = A ** B). This corresponds to the Verilog ‘**’ operator. |
| `$shift` | [01-word-level-operators.md](01-word-level-operators.md#shift-p269) | p.269 | Variable shifter |
| `$shiftx` | [01-word-level-operators.md](01-word-level-operators.md#shiftx-p270) | p.270 | Indexed part-select |
| `$shl` | [01-word-level-operators.md](01-word-level-operators.md#shl-p271) | p.271 | A logical shift-left operation. This corresponds to the Verilog ‘<<’ operator. |
| `$shr` | [01-word-level-operators.md](01-word-level-operators.md#shr-p271) | p.271 | A logical shift-right operation. This corresponds to the Verilog ‘>>’ operator. |
| `$sshl` | [01-word-level-operators.md](01-word-level-operators.md#sshl-p272) | p.272 | An arithmatic shift-left operation. This corresponds to the Verilog ‘<<<’ operator. |
| `$sshr` | [01-word-level-operators.md](01-word-level-operators.md#sshr-p273) | p.273 | An arithmatic shift-right operation. This corresponds to the Verilog ‘>>>’ operator. |
| `$sub` | [01-word-level-operators.md](01-word-level-operators.md#sub-p273) | p.273 | Subtraction between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘-’ operator. |
| `$xnor` | [01-word-level-operators.md](01-word-level-operators.md#xnor-p274) | p.274 | A bit-wise XNOR. This corresponds to the Verilog ‘~^’ operator. |
| `$xor` | [01-word-level-operators.md](01-word-level-operators.md#xor-p274) | p.274 | A bit-wise XOR. This corresponds to the Verilog ‘^’ operator. |
| `$bmux` | [01-word-level-operators.md](01-word-level-operators.md#bmux-p275) | p.275 | Binary-encoded multiplexer |
| `$bwmux` | [01-word-level-operators.md](01-word-level-operators.md#bwmux-p276) | p.276 | Bit-wise multiplexer |
| `$demux` | [01-word-level-operators.md](01-word-level-operators.md#demux-p277) | p.277 | Demultiplexer i.e routing single input to several outputs based on select signal. Unselected outputs |
| `$mux` | [01-word-level-operators.md](01-word-level-operators.md#mux-p277) | p.277 | Multiplexer i.e selecting between two inputs based on select signal. |
| `$pmux` | [01-word-level-operators.md](01-word-level-operators.md#pmux-p278) | p.278 | Priority-encoded multiplexer |
| `$tribuf` | [01-word-level-operators.md](01-word-level-operators.md#tribuf-p278) | p.278 | A tri-state buffer. This buffer conditionally drives the output with the value of the input based on the |
| `$adff` | [02-word-level-state-arith.md](02-word-level-state-arith.md#adff-p281) | p.281 |  |
| `$adffe` | [02-word-level-state-arith.md](02-word-level-state-arith.md#adffe-p281) | p.281 |  |
| `$adlatch` | [02-word-level-state-arith.md](02-word-level-state-arith.md#adlatch-p282) | p.282 |  |
| `$aldff` | [02-word-level-state-arith.md](02-word-level-state-arith.md#aldff-p282) | p.282 |  |
| `$aldffe` | [02-word-level-state-arith.md](02-word-level-state-arith.md#aldffe-p283) | p.283 |  |
| `$dff` | [02-word-level-state-arith.md](02-word-level-state-arith.md#dff-p283) | p.283 |  |
| `$dffe` | [02-word-level-state-arith.md](02-word-level-state-arith.md#dffe-p284) | p.284 |  |
| `$dffsr` | [02-word-level-state-arith.md](02-word-level-state-arith.md#dffsr-p284) | p.284 |  |
| `$dffsre` | [02-word-level-state-arith.md](02-word-level-state-arith.md#dffsre-p285) | p.285 |  |
| `$dlatch` | [02-word-level-state-arith.md](02-word-level-state-arith.md#dlatch-p285) | p.285 |  |
| `$dlatchsr` | [02-word-level-state-arith.md](02-word-level-state-arith.md#dlatchsr-p286) | p.286 |  |
| `$sdff` | [02-word-level-state-arith.md](02-word-level-state-arith.md#sdff-p287) | p.287 |  |
| `$sdffce` | [02-word-level-state-arith.md](02-word-level-state-arith.md#sdffce-p287) | p.287 |  |
| `$sdffe` | [02-word-level-state-arith.md](02-word-level-state-arith.md#sdffe-p288) | p.288 |  |
| `$sr` | [02-word-level-state-arith.md](02-word-level-state-arith.md#sr-p288) | p.288 |  |
| `$mem` | [02-word-level-state-arith.md](02-word-level-state-arith.md#mem-p293) | p.293 |  |
| `$mem_v2` | [02-word-level-state-arith.md](02-word-level-state-arith.md#mem_v2-p295) | p.295 |  |
| `$meminit` | [02-word-level-state-arith.md](02-word-level-state-arith.md#meminit-p297) | p.297 |  |
| `$meminit_v2` | [02-word-level-state-arith.md](02-word-level-state-arith.md#meminit_v2-p298) | p.298 |  |
| `$memrd` | [02-word-level-state-arith.md](02-word-level-state-arith.md#memrd-p298) | p.298 |  |
| `$memrd_v2` | [02-word-level-state-arith.md](02-word-level-state-arith.md#memrd_v2-p299) | p.299 |  |
| `$memwr` | [02-word-level-state-arith.md](02-word-level-state-arith.md#memwr-p299) | p.299 |  |
| `$memwr_v2` | [02-word-level-state-arith.md](02-word-level-state-arith.md#memwr_v2-p300) | p.300 |  |
| `$fsm` | [02-word-level-state-arith.md](02-word-level-state-arith.md#fsm-p301) | p.301 |  |
| `$alu` | [02-word-level-state-arith.md](02-word-level-state-arith.md#alu-p303) | p.303 | Arithmetic logic unit |
| `$fa` | [02-word-level-state-arith.md](02-word-level-state-arith.md#fa-p304) | p.304 |  |
| `$lcu` | [02-word-level-state-arith.md](02-word-level-state-arith.md#lcu-p305) | p.305 | Lookahead carry unit A building block dedicated to fast computation of carry-bits used in binary |
| `$macc` | [02-word-level-state-arith.md](02-word-level-state-arith.md#macc-p306) | p.306 | Multiply and accumulate. A building block for summing any number of negated and unnegated signals |
| `$macc_v2` | [02-word-level-state-arith.md](02-word-level-state-arith.md#macc_v2-p309) | p.309 | Multiply and add. This cell represents a generic fused multiply-add operation, it supersedes the earlier |
| `$lut` | [02-word-level-state-arith.md](02-word-level-state-arith.md#lut-p311) | p.311 |  |
| `$sop` | [02-word-level-state-arith.md](02-word-level-state-arith.md#sop-p312) | p.312 |  |
| `$specify2` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#specify2-p313) | p.313 |  |
| `$specify3` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#specify3-p314) | p.314 |  |
| `$specrule` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#specrule-p317) | p.317 |  |
| `$allconst` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#allconst-p317) | p.317 |  |
| `$allseq` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#allseq-p318) | p.318 |  |
| `$anyconst` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#anyconst-p318) | p.318 |  |
| `$anyinit` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#anyinit-p318) | p.318 |  |
| `$anyseq` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#anyseq-p319) | p.319 |  |
| `$assert` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#assert-p319) | p.319 |  |
| `$assume` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#assume-p319) | p.319 |  |
| `$cover` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#cover-p320) | p.320 |  |
| `$equiv` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#equiv-p320) | p.320 |  |
| `$fair` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#fair-p320) | p.320 |  |
| `$ff` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#ff-p321) | p.321 |  |
| `$initstate` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#initstate-p321) | p.321 |  |
| `$live` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#live-p321) | p.321 |  |
| `$future_ff` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#future_ff-p322) | p.322 |  |
| `$get_tag` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#get_tag-p322) | p.322 |  |
| `$original_tag` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#original_tag-p322) | p.322 |  |
| `$overwrite_tag` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#overwrite_tag-p323) | p.323 |  |
| `$set_tag` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#set_tag-p323) | p.323 |  |
| `$check` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#check-p325) | p.325 |  |
| `$print` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#print-p325) | p.325 |  |
| `$scopeinfo` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#scopeinfo-p325) | p.325 |  |
| `$concat` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#concat-p327) | p.327 | Concatenation of inputs into a single output ( Y = {B, A} ). |
| `$connect` | [03-word-level-formal-debug.md](03-word-level-formal-debug.md#connect-p327) | p.327 |  |
| `$input_port` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#input_port-p328) | p.328 |  |
| `$slice` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#slice-p328) | p.328 |  |
| `$_AND_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_and_-p329) | p.329 | A 2-input AND gate. |
| `$_BUF_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_buf_-p329) | p.329 | A buffer. This cell type is always optimized away by the opt_clean pass. |
| `$_MUX_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_mux_-p330) | p.330 | A 2-input MUX gate. |
| `$_NAND_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_nand_-p330) | p.330 | A 2-input NAND gate. |
| `$_NOR_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_nor_-p331) | p.331 | A 2-input NOR gate. |
| `$_NOT_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_not_-p331) | p.331 | An inverter gate. |
| `$_OR_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_or_-p332) | p.332 | A 2-input OR gate. |
| `$_XNOR_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_xnor_-p332) | p.332 | A 2-input XNOR gate. |
| `$_XOR_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_xor_-p332) | p.332 | A 2-input XOR gate. |
| `$_ANDNOT_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_andnot_-p334) | p.334 | A 2-input AND-NOT gate. |
| `$_AOI3_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aoi3_-p334) | p.334 | A 3-input And-Or-Invert gate. |
| `$_AOI4_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aoi4_-p335) | p.335 | A 4-input And-Or-Invert gate. |
| `$_MUX16_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_mux16_-p335) | p.335 | A 16-input MUX gate. |
| `$_MUX4_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_mux4_-p336) | p.336 | A 4-input MUX gate. |
| `$_MUX8_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_mux8_-p337) | p.337 | An 8-input MUX gate. |
| `$_NMUX_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_nmux_-p337) | p.337 | A 2-input inverting MUX gate. |
| `$_OAI3_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_oai3_-p338) | p.338 | A 3-input Or-And-Invert gate. |
| `$_OAI4_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_oai4_-p338) | p.338 | A 4-input Or-And-Invert gate. |
| `$_ORNOT_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_ornot_-p339) | p.339 | A 2-input OR-NOT gate. |
| `$_ALDFFE_NNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_nnn_-p343) | p.343 | A negative edge D-type flip-flop with negative polarity async load and negative polarity clock enable. |
| `$_ALDFFE_NNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_nnp_-p343) | p.343 | A negative edge D-type flip-flop with negative polarity async load and positive polarity clock enable. |
| `$_ALDFFE_NPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_npn_-p344) | p.344 | A negative edge D-type flip-flop with positive polarity async load and negative polarity clock enable. |
| `$_ALDFFE_NPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_npp_-p344) | p.344 | A negative edge D-type flip-flop with positive polarity async load and positive polarity clock enable. |
| `$_ALDFFE_PNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_pnn_-p345) | p.345 | A positive edge D-type flip-flop with negative polarity async load and negative polarity clock enable. |
| `$_ALDFFE_PNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_pnp_-p345) | p.345 | A positive edge D-type flip-flop with negative polarity async load and positive polarity clock enable. |
| `$_ALDFFE_PPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_ppn_-p346) | p.346 | A positive edge D-type flip-flop with positive polarity async load and negative polarity clock enable. |
| `$_ALDFFE_PPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldffe_ppp_-p346) | p.346 | A positive edge D-type flip-flop with positive polarity async load and positive polarity clock enable. |
| `$_ALDFF_NN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldff_nn_-p347) | p.347 | A negative edge D-type flip-flop with negative polarity async load. |
| `$_ALDFF_NP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldff_np_-p347) | p.347 | A negative edge D-type flip-flop with positive polarity async load. |
| `$_ALDFF_PN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldff_pn_-p348) | p.348 | A positive edge D-type flip-flop with negative polarity async load. |
| `$_ALDFF_PP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_aldff_pp_-p348) | p.348 | A positive edge D-type flip-flop with positive polarity async load. |
| `$_DFFE_NN0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_nn0n_-p348) | p.348 | A negative edge D-type flip-flop with negative polarity reset and negative polarity clock enable. |
| `$_DFFE_NN0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_nn0p_-p349) | p.349 | A negative edge D-type flip-flop with negative polarity reset and positive polarity clock enable. |
| `$_DFFE_NN1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_nn1n_-p349) | p.349 | A negative edge D-type flip-flop with negative polarity set and negative polarity clock enable. |
| `$_DFFE_NN1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_nn1p_-p350) | p.350 | A negative edge D-type flip-flop with negative polarity set and positive polarity clock enable. |
| `$_DFFE_NN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_nn_-p350) | p.350 | A negative edge D-type flip-flop with negative polarity enable. |
| `$_DFFE_NP0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_np0n_-p351) | p.351 | A negative edge D-type flip-flop with positive polarity reset and negative polarity clock enable. |
| `$_DFFE_NP0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_np0p_-p351) | p.351 | A negative edge D-type flip-flop with positive polarity reset and positive polarity clock enable. |
| `$_DFFE_NP1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_np1n_-p352) | p.352 | A negative edge D-type flip-flop with positive polarity set and negative polarity clock enable. |
| `$_DFFE_NP1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_np1p_-p352) | p.352 | A negative edge D-type flip-flop with positive polarity set and positive polarity clock enable. |
| `$_DFFE_NP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_np_-p352) | p.352 | A negative edge D-type flip-flop with positive polarity enable. |
| `$_DFFE_PN0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pn0n_-p353) | p.353 | A positive edge D-type flip-flop with negative polarity reset and negative polarity clock enable. |
| `$_DFFE_PN0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pn0p_-p353) | p.353 | A positive edge D-type flip-flop with negative polarity reset and positive polarity clock enable. |
| `$_DFFE_PN1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pn1n_-p354) | p.354 | A positive edge D-type flip-flop with negative polarity set and negative polarity clock enable. |
| `$_DFFE_PN1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pn1p_-p354) | p.354 | A positive edge D-type flip-flop with negative polarity set and positive polarity clock enable. |
| `$_DFFE_PN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pn_-p355) | p.355 | A positive edge D-type flip-flop with negative polarity enable. |
| `$_DFFE_PP0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pp0n_-p355) | p.355 | A positive edge D-type flip-flop with positive polarity reset and negative polarity clock enable. |
| `$_DFFE_PP0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pp0p_-p356) | p.356 | A positive edge D-type flip-flop with positive polarity reset and positive polarity clock enable. |
| `$_DFFE_PP1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pp1n_-p356) | p.356 | A positive edge D-type flip-flop with positive polarity set and negative polarity clock enable. |
| `$_DFFE_PP1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pp1p_-p356) | p.356 | A positive edge D-type flip-flop with positive polarity set and positive polarity clock enable. |
| `$_DFFE_PP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffe_pp_-p357) | p.357 | A positive edge D-type flip-flop with positive polarity enable. |
| `$_DFFSRE_NNNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_nnnn_-p357) | p.357 | A negative edge D-type flip-flop with negative polarity set, negative polarity reset and negative polarity |
| `$_DFFSRE_NNNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_nnnp_-p358) | p.358 | A negative edge D-type flip-flop with negative polarity set, negative polarity reset and positive polarity |
| `$_DFFSRE_NNPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_nnpn_-p358) | p.358 | A negative edge D-type flip-flop with negative polarity set, positive polarity reset and negative polarity |
| `$_DFFSRE_NNPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_nnpp_-p359) | p.359 | A negative edge D-type flip-flop with negative polarity set, positive polarity reset and positive polarity |
| `$_DFFSRE_NPNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_npnn_-p359) | p.359 | A negative edge D-type flip-flop with positive polarity set, negative polarity reset and negative polarity |
| `$_DFFSRE_NPNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_npnp_-p360) | p.360 | A negative edge D-type flip-flop with positive polarity set, negative polarity reset and positive polarity |
| `$_DFFSRE_NPPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_nppn_-p361) | p.361 | A negative edge D-type flip-flop with positive polarity set, positive polarity reset and negative polarity |
| `$_DFFSRE_NPPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_nppp_-p361) | p.361 | A negative edge D-type flip-flop with positive polarity set, positive polarity reset and positive polarity |
| `$_DFFSRE_PNNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_pnnn_-p362) | p.362 | A positive edge D-type flip-flop with negative polarity set, negative polarity reset and negative polarity |
| `$_DFFSRE_PNNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_pnnp_-p362) | p.362 | A positive edge D-type flip-flop with negative polarity set, negative polarity reset and positive polarity |
| `$_DFFSRE_PNPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_pnpn_-p363) | p.363 | A positive edge D-type flip-flop with negative polarity set, positive polarity reset and negative polarity |
| `$_DFFSRE_PNPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_pnpp_-p363) | p.363 | A positive edge D-type flip-flop with negative polarity set, positive polarity reset and positive polarity |
| `$_DFFSRE_PPNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_ppnn_-p364) | p.364 | A positive edge D-type flip-flop with positive polarity set, negative polarity reset and negative polarity |
| `$_DFFSRE_PPNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_ppnp_-p364) | p.364 | A positive edge D-type flip-flop with positive polarity set, negative polarity reset and positive polarity |
| `$_DFFSRE_PPPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_pppn_-p365) | p.365 | A positive edge D-type flip-flop with positive polarity set, positive polarity reset and negative polarity |
| `$_DFFSRE_PPPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsre_pppp_-p365) | p.365 | A positive edge D-type flip-flop with positive polarity set, positive polarity reset and positive polarity |
| `$_DFFSR_NNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_nnn_-p366) | p.366 | A negative edge D-type flip-flop with negative polarity set and negative polarity reset. |
| `$_DFFSR_NNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_nnp_-p366) | p.366 | A negative edge D-type flip-flop with negative polarity set and positive polarity reset. |
| `$_DFFSR_NPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_npn_-p367) | p.367 | A negative edge D-type flip-flop with positive polarity set and negative polarity reset. |
| `$_DFFSR_NPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_npp_-p368) | p.368 | A negative edge D-type flip-flop with positive polarity set and positive polarity reset. |
| `$_DFFSR_PNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_pnn_-p368) | p.368 | A positive edge D-type flip-flop with negative polarity set and negative polarity reset. |
| `$_DFFSR_PNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_pnp_-p369) | p.369 | A positive edge D-type flip-flop with negative polarity set and positive polarity reset. |
| `$_DFFSR_PPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_ppn_-p369) | p.369 | A positive edge D-type flip-flop with positive polarity set and negative polarity reset. |
| `$_DFFSR_PPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dffsr_ppp_-p370) | p.370 | A positive edge D-type flip-flop with positive polarity set and positive polarity reset. |
| `$_DFF_NN0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_nn0_-p370) | p.370 | A negative edge D-type flip-flop with negative polarity reset. |
| `$_DFF_NN1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_nn1_-p371) | p.371 | A negative edge D-type flip-flop with negative polarity set. |
| `$_DFF_NP0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_np0_-p371) | p.371 | A negative edge D-type flip-flop with positive polarity reset. |
| `$_DFF_NP1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_np1_-p372) | p.372 | A negative edge D-type flip-flop with positive polarity set. |
| `$_DFF_N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_n_-p372) | p.372 | A negative edge D-type flip-flop. |
| `$_DFF_PN0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_pn0_-p373) | p.373 | A positive edge D-type flip-flop with negative polarity reset. |
| `$_DFF_PN1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_pn1_-p373) | p.373 | A positive edge D-type flip-flop with negative polarity set. |
| `$_DFF_PP0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_pp0_-p373) | p.373 | A positive edge D-type flip-flop with positive polarity reset. |
| `$_DFF_PP1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_pp1_-p374) | p.374 | A positive edge D-type flip-flop with positive polarity set. |
| `$_DFF_P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dff_p_-p374) | p.374 | A positive edge D-type flip-flop. |
| `$_FF_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_ff_-p375) | p.375 | A D-type flip-flop that is clocked from the implicit global clock. (This cell type is usually only used in |
| `$_SDFFCE_NN0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_nn0n_-p375) | p.375 | A negative edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock |
| `$_SDFFCE_NN0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_nn0p_-p375) | p.375 | A negative edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock |
| `$_SDFFCE_NN1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_nn1n_-p376) | p.376 | A negative edge D-type flip-flop with negative polarity synchronous set and negative polarity clock |
| `$_SDFFCE_NN1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_nn1p_-p377) | p.377 | A negative edge D-type flip-flop with negative polarity synchronous set and positive polarity clock |
| `$_SDFFCE_NP0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_np0n_-p377) | p.377 | A negative edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock |
| `$_SDFFCE_NP0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_np0p_-p378) | p.378 | A negative edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock |
| `$_SDFFCE_NP1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_np1n_-p378) | p.378 | A negative edge D-type flip-flop with positive polarity synchronous set and negative polarity clock |
| `$_SDFFCE_NP1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_np1p_-p379) | p.379 | A negative edge D-type flip-flop with positive polarity synchronous set and positive polarity clock |
| `$_SDFFCE_PN0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pn0n_-p379) | p.379 | A positive edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock |
| `$_SDFFCE_PN0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pn0p_-p380) | p.380 | A positive edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock |
| `$_SDFFCE_PN1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pn1n_-p380) | p.380 | A positive edge D-type flip-flop with negative polarity synchronous set and negative polarity clock |
| `$_SDFFCE_PN1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pn1p_-p381) | p.381 | A positive edge D-type flip-flop with negative polarity synchronous set and positive polarity clock |
| `$_SDFFCE_PP0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pp0n_-p381) | p.381 | A positive edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock |
| `$_SDFFCE_PP0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pp0p_-p382) | p.382 | A positive edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock |
| `$_SDFFCE_PP1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pp1n_-p382) | p.382 | A positive edge D-type flip-flop with positive polarity synchronous set and negative polarity clock |
| `$_SDFFCE_PP1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffce_pp1p_-p383) | p.383 | A positive edge D-type flip-flop with positive polarity synchronous set and positive polarity clock enable |
| `$_SDFFE_NN0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_nn0n_-p383) | p.383 | A negative edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock |
| `$_SDFFE_NN0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_nn0p_-p383) | p.383 | A negative edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock |
| `$_SDFFE_NN1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_nn1n_-p384) | p.384 | A negative edge D-type flip-flop with negative polarity synchronous set and negative polarity clock |
| `$_SDFFE_NN1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_nn1p_-p384) | p.384 | A negative edge D-type flip-flop with negative polarity synchronous set and positive polarity clock |
| `$_SDFFE_NP0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_np0n_-p385) | p.385 | A negative edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock |
| `$_SDFFE_NP0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_np0p_-p385) | p.385 | A negative edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock |
| `$_SDFFE_NP1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_np1n_-p386) | p.386 | A negative edge D-type flip-flop with positive polarity synchronous set and negative polarity clock |
| `$_SDFFE_NP1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_np1p_-p386) | p.386 | A negative edge D-type flip-flop with positive polarity synchronous set and positive polarity clock |
| `$_SDFFE_PN0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pn0n_-p387) | p.387 | A positive edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock |
| `$_SDFFE_PN0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pn0p_-p387) | p.387 | A positive edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock |
| `$_SDFFE_PN1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pn1n_-p388) | p.388 | A positive edge D-type flip-flop with negative polarity synchronous set and negative polarity clock |
| `$_SDFFE_PN1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pn1p_-p388) | p.388 | A positive edge D-type flip-flop with negative polarity synchronous set and positive polarity clock |
| `$_SDFFE_PP0N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pp0n_-p389) | p.389 | A positive edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock |
| `$_SDFFE_PP0P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pp0p_-p389) | p.389 | A positive edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock |
| `$_SDFFE_PP1N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pp1n_-p390) | p.390 | A positive edge D-type flip-flop with positive polarity synchronous set and negative polarity clock |
| `$_SDFFE_PP1P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdffe_pp1p_-p390) | p.390 | A positive edge D-type flip-flop with positive polarity synchronous set and positive polarity clock enable |
| `$_SDFF_NN0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_nn0_-p391) | p.391 | A negative edge D-type flip-flop with negative polarity synchronous reset. |
| `$_SDFF_NN1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_nn1_-p391) | p.391 | A negative edge D-type flip-flop with negative polarity synchronous set. |
| `$_SDFF_NP0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_np0_-p392) | p.392 | A negative edge D-type flip-flop with positive polarity synchronous reset. |
| `$_SDFF_NP1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_np1_-p392) | p.392 | A negative edge D-type flip-flop with positive polarity synchronous set. |
| `$_SDFF_PN0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_pn0_-p393) | p.393 | A positive edge D-type flip-flop with negative polarity synchronous reset. |
| `$_SDFF_PN1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_pn1_-p393) | p.393 | A positive edge D-type flip-flop with negative polarity synchronous set. |
| `$_SDFF_PP0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_pp0_-p394) | p.394 | A positive edge D-type flip-flop with positive polarity synchronous reset. |
| `$_SDFF_PP1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sdff_pp1_-p394) | p.394 | A positive edge D-type flip-flop with positive polarity synchronous set. |
| `$_DLATCHSR_NNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_nnn_-p396) | p.396 | A negative enable D-type latch with negative polarity set and negative polarity reset. |
| `$_DLATCHSR_NNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_nnp_-p396) | p.396 | A negative enable D-type latch with negative polarity set and positive polarity reset. |
| `$_DLATCHSR_NPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_npn_-p397) | p.397 | A negative enable D-type latch with positive polarity set and negative polarity reset. |
| `$_DLATCHSR_NPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_npp_-p397) | p.397 | A negative enable D-type latch with positive polarity set and positive polarity reset. |
| `$_DLATCHSR_PNN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_pnn_-p398) | p.398 | A positive enable D-type latch with negative polarity set and negative polarity reset. |
| `$_DLATCHSR_PNP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_pnp_-p398) | p.398 | A positive enable D-type latch with negative polarity set and positive polarity reset. |
| `$_DLATCHSR_PPN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_ppn_-p399) | p.399 | A positive enable D-type latch with positive polarity set and negative polarity reset. |
| `$_DLATCHSR_PPP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatchsr_ppp_-p399) | p.399 | A positive enable D-type latch with positive polarity set and positive polarity reset. |
| `$_DLATCH_NN0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_nn0_-p400) | p.400 | A negative enable D-type latch with negative polarity reset. |
| `$_DLATCH_NN1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_nn1_-p400) | p.400 | A negative enable D-type latch with negative polarity set. |
| `$_DLATCH_NP0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_np0_-p401) | p.401 | A negative enable D-type latch with positive polarity reset. |
| `$_DLATCH_NP1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_np1_-p401) | p.401 | A negative enable D-type latch with positive polarity set. |
| `$_DLATCH_N_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_n_-p402) | p.402 | A negative enable D-type latch. |
| `$_DLATCH_PN0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_pn0_-p402) | p.402 | A positive enable D-type latch with negative polarity reset. |
| `$_DLATCH_PN1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_pn1_-p403) | p.403 | A positive enable D-type latch with negative polarity set. |
| `$_DLATCH_PP0_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_pp0_-p403) | p.403 | A positive enable D-type latch with positive polarity reset. |
| `$_DLATCH_PP1_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_pp1_-p404) | p.404 | A positive enable D-type latch with positive polarity set. |
| `$_DLATCH_P_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_dlatch_p_-p404) | p.404 | A positive enable D-type latch. |
| `$_SR_NN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sr_nn_-p404) | p.404 | A set-reset latch with negative polarity SET and negative polarity RESET. |
| `$_SR_NP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sr_np_-p405) | p.405 | A set-reset latch with negative polarity SET and positive polarity RESET. |
| `$_SR_PN_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sr_pn_-p405) | p.405 | A set-reset latch with positive polarity SET and negative polarity RESET. |
| `$_SR_PP_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_sr_pp_-p406) | p.406 | A set-reset latch with positive polarity SET and positive polarity RESET. |
| `$_TBUF_` | [04-gate-level-and-properties.md](04-gate-level-and-properties.md#_tbuf_-p406) | p.406 | A tri-state buffer. |
