SELECT 
    -- "Entry Timestamp",
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    "tb_ta_221109_230301_preLive_allParams"
WHERE   
    --trio_short_rrr	2.00	8.10	LTC	88.6	35	34.77	6.37
    -- quad_short_grrr	7.00	7.10	CHZ	85.7	14	57.15
    -- "Column" = '(''quad_long_gggg'', 2, 8, ''AXS'')'
    -- "Column" = '(''quad_short_grrr'', 3, 7, ''ETC'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 5, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 7, ''FIL'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 7, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 3, 4, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 8, ''COMP'')'
    -- "Column" = '(''quad_short_rrrr'', 4, 6, ''COMP'')'
    -- "Column" = '(''trio_short_rrr'', 2, 7, ''ZEC'')'
    -- "Column" = '(''trio_short_rrr'', 2, 6, ''CRV'')'

    -- "Column" = '(''quad_long_gggg'', 4, 5, ''CVX'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 6, ''KAVA'')'
    -- "Column" = '(''trio_short_rrr'', 2, 8, ''LTC'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 8, ''LTC'')'

    -- "Column" = '(''trio_short_rrr'', 2, 7, ''AUDIO'')'
    -- "Column" = '(''trio_short_grr'', 2, 2, ''NEAR'')'
    -- "Column" = '(''quad_short_rrrr'', 4, 4, ''MATIC'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 6, ''KAVA'')'
    -- "Column" = '(''trio_short_rrr'', 5, 5, ''AUDIO'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 7, ''KAVA'')'

    -- "Column" = '(''trio_short_rrr'', 4, 4, ''AXS'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 8, ''EOS'')'
    "Column" = '(''quad_long_gggg'', 4, 4, ''BAL'')'



 
ORDER BY 
    inDate 
;
-- chart type: line
-- data direction: vertical
-- data type: point 

