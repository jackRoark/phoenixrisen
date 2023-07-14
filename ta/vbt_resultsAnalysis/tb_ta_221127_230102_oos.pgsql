SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,"PnL"          pnl0
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    "tb_ta_230509_230628_usdt"
WHERE   
    "Column" = '(''quad_long_gggg'', 2, 2, ''BELUSDT'')'
ORDER BY 
    inDate 

-- chart type: line
-- data direction: vertical
-- data type: point 