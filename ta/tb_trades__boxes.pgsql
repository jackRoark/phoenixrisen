SELECT 
    "Entry Trade Id"           entry_trade_id, 
    "Column"                   column, 
    ROUND("Size"::DECIMAL, 2)  size,
    "Entry Timestamp"          entry_timestamp, 
    "Exit Timestamp"           exit_timestamp,

    ROUND("Avg Entry Price"::DECIMAL, 4)avg_entry_price,
    ROUND("Avg Exit Price"::DECIMAL, 4) avg_exit_price, 
    ROUND("PnL"::DECIMAL, 2)            pnl,
    "Direction"                         direction
--SELECT sum("PnL")
FROM "tb_ta_231023_231212_aroonHTs"
WHERE
--     "Direction" = 'Short'
    "Column" LIKE '%%FXSUSDT%%'

ORDER BY 
    entry_timestamp, exit_timestamp