-- see individual trades for specific strats, coins, tp, sl
SELECT 
    substring("Column" from ' ''(.+USDT)')   symbol
    ,"Column"                             strat
    -- ,"Direction"                         side
    -- ,ROUND("Size"::DECIMAL, 2)           size
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,LEFT("Entry Timestamp", 10)         inDate
    ,SUBSTRING("Entry Timestamp", 12, 5) inTime
    ,LEFT("Exit Timestamp", 16)          exit
    -- ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM "tb_ta_231202_240121_aroonHTs_v2"

WHERE 1=1
    -- "Column" = '(''trio_short_grr'', 5, 5, ''THETA'')'-----------------------
    AND substring("Column" from '''(.*)'',') = 'm_1440_short'
    -- AND substring("Column" from ''',\s(\d+)') = '5'
    AND "Column" LIKE '%XVSUSDT%'
    -- AND "Column" LIKE '%m_480_short%'
    -- AND LEFT("Entry Timestamp", 10)         = '2023-12-05'
    -- AND SUBSTRING("Entry Timestamp", 12, 5) = '02:10'

ORDER BY 
    inDate, inTime, exit
    -- strat
    -- LIMIT 1000
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'x
AND table_name   = 'tb_tradesALL'
; 
*/
-- ;SELECT 'spacer'
-- chart type: line
-- data direction: vertical
-- data type: point 

-- SELECT * FROM "tb_ta_231202_240121_aroonHTs_v2" LIMIT 7