`timescale 1ns/1ps
module elastic #(parameter W = 8) (
    input  wire         clk,
    input  wire         rst,
    input  wire [W-1:0] in_data,
    input  wire         in_valid,
    output wire         in_ready,
    output wire [W-1:0] out_data,
    output wire         out_valid,
    input  wire         out_ready
);
    reg [W-1:0] data_r;
    reg         valid_r;

    assign in_ready  = ~valid_r | out_ready;
    assign out_valid = valid_r;
    assign out_data  = data_r;

    always @(posedge clk) begin
        if (rst) begin
            valid_r <= 1'b0;
            data_r  <= {W{1'b0}};
        end else if (in_valid && in_ready) begin
            data_r  <= in_data;
            valid_r <= 1'b1;
        end else if (out_ready) begin
            valid_r <= 1'b0;
        end
    end
endmodule
