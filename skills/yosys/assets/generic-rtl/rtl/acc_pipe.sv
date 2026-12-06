module sat_clamp #(
    parameter int IN_W  = 18,
    parameter int OUT_W = 16
) (
    input  logic [IN_W-1:0]  din,
    output logic [OUT_W-1:0] dout
);
    localparam logic [IN_W-1:0] MAX_VAL = {{(IN_W-OUT_W){1'b0}}, {OUT_W{1'b1}}};
    always_comb begin
        dout = (din > MAX_VAL) ? MAX_VAL[OUT_W-1:0] : din[OUT_W-1:0];
    end
endmodule

module acc_pipe #(
    parameter int DATA_W = 16
) (
    input  logic              clk,
    input  logic              rst_n,
    input  logic              in_valid,
    input  logic              clr,
    input  logic [DATA_W-1:0] in_data,
    output logic              out_valid,
    output logic [DATA_W-1:0] out_sum
);
    typedef enum logic [1:0] {
        ST_IDLE  = 2'd0,
        ST_ACCUM = 2'd1,
        ST_HOLD  = 2'd2
    } state_t;

    state_t            state;
    logic [DATA_W+1:0] acc_reg;
    logic              stage1_valid;
    logic [DATA_W+1:0] next_acc;
    logic [DATA_W-1:0] clamped_sum;

    assign next_acc = clr ? {{2{1'b0}}, in_data} : (acc_reg + {{2{1'b0}}, in_data});

    sat_clamp #(
        .IN_W (DATA_W + 2),
        .OUT_W(DATA_W)
    ) u_clamp (
        .din (acc_reg),
        .dout(clamped_sum)
    );

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state        <= ST_IDLE;
            acc_reg      <= '0;
            stage1_valid <= 1'b0;
            out_valid    <= 1'b0;
            out_sum      <= '0;
        end else begin
            stage1_valid <= in_valid;
            out_valid    <= stage1_valid;
            out_sum      <= clamped_sum;

            unique case (state)
                ST_IDLE: begin
                    if (in_valid) begin
                        acc_reg <= next_acc;
                        state   <= ST_ACCUM;
                    end
                end
                ST_ACCUM: begin
                    if (clr && !in_valid) begin
                        acc_reg <= '0;
                        state   <= ST_IDLE;
                    end else if (in_valid) begin
                        acc_reg <= next_acc;
                        state   <= (&clamped_sum) ? ST_HOLD : ST_ACCUM;
                    end
                end
                ST_HOLD: begin
                    if (clr) begin
                        acc_reg <= in_valid ? {{2{1'b0}}, in_data} : '0;
                        state   <= in_valid ? ST_ACCUM : ST_IDLE;
                    end
                end
                default: begin
                    state   <= ST_IDLE;
                    acc_reg <= '0;
                end
            endcase
        end
    end
endmodule
