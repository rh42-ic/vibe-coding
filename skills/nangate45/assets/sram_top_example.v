// Verified example: design instantiating an OpenRAM SRAM macro (netlist path output).
// The SRAM is defined purely by its Liberty (read_liberty -lib); no .v model is read
// during synthesis. Run with assets/yosys_sram_example.ys.

module top (
    input  wire       clk,
    input  wire       csb,
    input  wire       web,
    input  wire [4:0] addr,
    input  wire [7:0] din,
    output wire [7:0] dout
);
    sram_8x32
      u_sram (
        .clk0  (clk),
        .csb0  (csb),
        .web0  (web),
        .addr0 (addr),
        .din0  (din),
        .dout0 (dout)
    );
endmodule
