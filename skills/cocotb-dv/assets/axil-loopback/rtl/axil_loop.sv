`timescale 1ns/1ps
module axil_loop #(
    parameter DATA_W = 32,
    parameter ADDR_W = 16
) (
    input  wire              clk,
    input  wire              rst,
    inout  wire [ADDR_W-1:0] s_axil_awaddr,
    inout  wire              s_axil_awvalid,
    inout  wire              s_axil_awready,
    inout  wire [DATA_W-1:0] s_axil_wdata,
    inout  wire [DATA_W/8-1:0] s_axil_wstrb,
    inout  wire              s_axil_wvalid,
    inout  wire              s_axil_wready,
    inout  wire [1:0]        s_axil_bresp,
    inout  wire              s_axil_bvalid,
    inout  wire              s_axil_bready,
    inout  wire [ADDR_W-1:0] s_axil_araddr,
    inout  wire              s_axil_arvalid,
    inout  wire              s_axil_arready,
    inout  wire [DATA_W-1:0] s_axil_rdata,
    inout  wire [1:0]        s_axil_rresp,
    inout  wire              s_axil_rvalid,
    inout  wire              s_axil_rready
);
endmodule
