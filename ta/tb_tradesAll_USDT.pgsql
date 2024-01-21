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

    -- "tb_tradesALL"
-- FROM "tb_ta_230715_230903_aroon"
-- FROM "tb_ta_230913_231102_aroon"

-- FROM "tb_ta_230715_230903_aroonHTs"
-- FROM "tb_ta_230913_231102_aroonHTs"

FROM "tb_ta_231202_240121_aroonHTs_v2"
-- FROM "tb_ta_230913_231102_aroonHTs"
-- FROM "tb_ta_231013_231202_aroonHTs"
-- FROM "tb_ta_231023_231212_aroonHTs"

WHERE 1=1

    -- "Column" = '(''trio_short_grr'', 5, 5, ''THETA'')'
    AND "Column" LIKE '%ALPHAUSDT%'
    -- AND
    -- "Column" LIKE '%10%'
    -- AND
    -- "Column" LIKE '%m_180_long%'
--     -- SO 1490942
--     -- SO 71437245 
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