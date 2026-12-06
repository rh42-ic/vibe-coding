module alu_demo (
    input  wire        clk,
    input  wire        rst_n,
    input  wire [1:0]  op,
    input  wire [7:0]  a,
    input  wire [7:0]  b,
    output reg  [7:0]  y
);
    wire [7:0] sum_sub = (op == 2'd0) ? (a + b) : (a + (~b) + 8'd1);
    wire [7:0] logic_y = (op == 2'd2) ? (a & b) : (a ^ b);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            y <= 8'd0;
        end else begin
            y <= op[1] ? logic_y : sum_sub;
        end
    end
endmodule
