SELECT 
    "Column"                             strat
    -- ,"Direction"                         side
    ,ROUND("Size"::DECIMAL, 2)           size
    ,LEFT("Entry Timestamp", 10)         inDate
    ,SUBSTRING("Entry Timestamp", 12, 5) inTime
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,LEFT("Exit Timestamp", 16)          exit
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    -- "tb_tradesALL"
    tb_ta_220531_230203
WHERE 
--     "Column" = '(''trio_long_ggg'', ''COMP'')'
    -- "Column" LIKE '(''quad_long_gggg''%'

    -- "Column" LIKE '%381, ''COMP%' --31.30
    -- "Column" LIKE '%2.0, ''COMP%' --29.61

    -- "Column" LIKE '%3.5, ''COMP%' -- 29.42
    -- "Column" LIKE '%4.0, ''COMP%' --39.44
    
    -- "Column" LIKE '%3.5, ''LDO%' --32.66
    -- "Column" LIKE '%3.5, ''SAND%' --29.36

    -- "Column" LIKE '%4.0, ''AUDIO%' --20.46

    -- "Column" LIKE '%COMP%' 

    -- "Column" LIKE '%5, 5, ''COMP%' -- 59.46
    -- "Column" LIKE '%6, ''COMP%' -- 56.45
    -- "Column" = '(''trio_long_ggg'', 5, 5, ''COMP'')'--77.49
    -- "Column" = '(''trio_short_rrr'', 2, 7, ''COMP'')'--22.49

    -- "Column" = '(''quad_long_gggg'', 8, 7.1, ''AXS'')'
    -- AND "PnL" < 200
    -- quad_long_gggg	6.00	6.10	CVX	70.8	25	74.49
    "Column" = '(''trio_short_grr'', 5, 5, ''THETA'')'
    -- SO 1490942
    -- SO 71437245 
ORDER BY 
    inDate
    
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_tradesALL'
; 
*/
-- ;SELECT 'spacer'
-- chart type: line
-- data direction: vertical
-- data type: point 