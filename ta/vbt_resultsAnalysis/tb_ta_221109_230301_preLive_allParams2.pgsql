SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    "tb_ta_221109_230301_preLive_allParams"
WHERE   
    -- "Column" = '(''quad_short_rrrr'', 8, 6, ''KAVA'')'--76.40
    "Column" = '(''quad_short_rrrr'', 5, 5, ''SAND'')'
    
ORDER BY 
    inDate 
