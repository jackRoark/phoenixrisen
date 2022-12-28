SELECT 
    "Column"                             strat
    ,"Direction"                         side
    ,ROUND("Size"::DECIMAL, 2)           size
    ,LEFT("Entry Timestamp", 10)         inDate
    ,SUBSTRING("Entry Timestamp", 12, 5) inTime
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,LEFT("Exit Timestamp", 16)          exit
FROM 
    "tb_tradesALL"
WHERE 
    -- "Column" = '(''quad_long_gggg'', ''SUSHI'')'
    "Column" LIKE '(''quad_long_gggg''%'
ORDER BY 
    inDate
LIMIT 500
