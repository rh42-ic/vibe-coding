// Submodule: unsigned saturating clamp to 16 bits
module sat_clamp #(
    parameter IN_W  = 18,
    parameter OUT_W = 16
) (
    input  wire [IN_W-1:0]  din,
    output wire [OUT_W-1:0] dout
);
    localparam [IN_W-1:0] MAX_VAL = {{(IN_W-OUT_W){1'b0}}, {OUT_W{1'b1}}};
    assign dout = (din > MAX_VAL) ? MAX_VAL[OUT_W-1:0] : din[OUT_W-1:0];
endmodule

// Top module: pipelined saturating accumulator with 3-state control FSM
module acc_pipe #(
    parameter DATA_W = 16
) (
    input  wire              clk,
    input  wire              rst_n,
    input  wire              in_valid,
    input  wire              clr,
    input  wire [DATA_W-1:0] in_data,
    output reg               out_valid,
    output reg  [DATA_W-1:0] out_sum
);
    localparam [1:0] ST_IDLE   = 2'd0;
    localparam [1:0] ST_ACCUM  = 2'd1;
    localparam [1:0] ST_HOLD   = 2'd2;

    reg  [1:0]        state;
    reg  [DATA_W+1:0] acc_reg;
    reg               stage1_valid;
    wire [DATA_W+1:0] next_acc;
    wire [DATA_W-1:0] clamped_sum;

    assign next_acc = clr ? {{2{1'b0}}, in_data} : (acc_reg + {{2{1'b0}}, in_data});

    sat_clamp #(
        .IN_W (DATA_W + 2),
        .OUT_W(DATA_W)
    ) u_clamp (
        .din (acc_reg),
        .dout(clamped_sum)
    );

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state        <= ST_IDLE;
            acc_reg      <= {(DATA_W+2){1'b0}};
            stage1_valid <= 1'b0;
            out_valid    <= 1'b0;
            out_sum      <= {DATA_W{1'b0}};
        end else begin
            stage1_valid <= in_valid;
            out_valid    <= stage1_valid;
            out_sum      <= clamped_sum;

            case (state)
                ST_IDLE: begin
                    if (in_valid) begin
                        acc_reg <= next_acc;
                        state   <= ST_ACCUM;
                    end
                end
                ST_ACCUM: begin
                    if (clr && !in_valid) begin
                        acc_reg <= {(DATA_W+2){1'b0}};
                        state   <= ST_IDLE;
                    end else if (in_valid) begin
                        acc_reg <= next_acc;
                        state   <= (&clamped_sum) ? ST_HOLD : ST_ACCUM;
                    end
                end
                ST_HOLD: begin
                    if (clr) begin
                        acc_reg <= in_valid ? {{2{1'b0}}, in_data} : {(DATA_W+2){1'b0}};
                        state   <= in_valid ? ST_ACCUM : ST_IDLE;
                    end
                end
                default: begin
                    state   <= ST_IDLE;
                    acc_reg <= {(DATA_W+2){1'b0}};
                end
            endcase
        end
    end
endmodule
