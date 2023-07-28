SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,"PnL"          pnl_0
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
    ,"Column"
FROM 
    "tb_ta_230519_230716_usdt"
WHERE   
    "Column" = '(''quad_long_gggg'', 2, 2, ''ALPHAUSDT'')'
ORDER BY 
    inDate DESC

-- chart type: line
-- data direction: vertical
-- data type: point 