SELECT 
    "Column"                             strat
    ,"Direction"                         side
    ,ROUND("Size"::DECIMAL, 2)           size
    ,LEFT("Entry Timestamp", 10)         inDate
    ,SUBSTRING("Entry Timestamp", 12, 5) inTime
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,LEFT("Exit Timestamp", 16)          exit
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    "tb_tradesALL"
WHERE 
    "Column" = '(''quad_long_gggg'', ''CHZ'')'
    -- "Column" LIKE '(''quad_long_gggg''%'
ORDER BY 
    inDate
LIMIT 500
;
select * from tb_ohlcv LIMIT 5