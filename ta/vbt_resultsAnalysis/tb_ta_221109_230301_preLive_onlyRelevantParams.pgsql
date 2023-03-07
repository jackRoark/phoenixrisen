SELECT  --DISTINCT
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    "tb_ta_221109_230301_preLive_onlyRelevantParams"
WHERE   
    "Column" = '(''quad_long_gggg'', 2, 8, ''AXS'')'
    -- "Column" = '(''quad_short_grrr'', 3, 7, ''ETC'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 5, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 7, ''FIL'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 7, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 3, 4, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 8, ''COMP'')'
    -- "Column" = '(''quad_short_rrrr'', 4, 6, ''COMP'')'
    -- "Column" = '(''trio_short_rrr'', 2, 8, ''ZEC'')'
    -- "Column" = '(''trio_short_rrr'', 2, 6, ''CRV'')'

    -- "Column" = '(''quad_long_gggg'', 4, 5, ''CVX'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 6, ''KAVA'')'
    -- "Column" = '(''trio_short_rrr'', 2, 8, ''LTC'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 8, ''LTC'')'

    -- "Column" = '(''trio_short_rrr'', 2, 7, ''AUDIO'')'
    -- "Column" = '(''quad_short_rrrr'', 4, 4, ''MATIC'')'
-- AND 
--     LEFT("Entry Timestamp", 10) > '2023-02-02'
ORDER BY 
    inDate 

-- chart type: line
-- data direction: vertical
-- data type: point 


-- SELECT column_name, data_type 
-- FROM information_schema.columns
-- WHERE table_schema = 'public'
-- AND table_name   = 'tb_ta_221109_230301_preLive_onlyRelevantParams'