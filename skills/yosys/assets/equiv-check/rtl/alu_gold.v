module alu_demo (
    input  wire        clk,
    input  wire        rst_n,
    input  wire [1:0]  op,
    input  wire [7:0]  a,
    input  wire [7:0]  b,
    output reg  [7:0]  y
);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            y <= 8'd0;
        end else begin
            case (op)
                2'd0: y <= a + b;
                2'd1: y <= a - b;
                2'd2: y <= a & b;
                2'd3: y <= a ^ b;
            endcase
        end
    end
endmodule
