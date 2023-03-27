--'(''trio_short_rrr'', 2, 7, ''EOS'')'

SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
    ,"Column"
    , translate("Column", '() ,''',  '')
FROM 
    "tb_ta_221109_230301_preLive_allParams"
WHERE   
    -- "Column" = '(''quad_short_rrrr'', 8, 6, ''KAVA'')'--76.40
    -- "Column" = '(''quad_short_rrrr'', 3, 3, ''100JASMY'')'
    "Column" = '(''quad_short_rrrr'', 8, 8, ''EOS'')'

    -- 1=1
    -- AND "Column" LIKE '%trio_short_rrr%' 
    -- -- AND "Column" LIKE '%'', 7, 6, %' 
    -- AND "Column" LIKE '%AUDIO%' 
    -- AND "Column" LIKE '%trio_short_rrr%' 

ORDER BY 
    "Column" DESC, inDate 
LIMIT
    300
