-- CONNECTION: name=posgres
SELECT 
--"index", 
    "Entry Trade Id"           entry_trade_id, 
    "Column"                   column, --
    ROUND("Size"::DECIMAL, 2)  size,
    "Entry Timestamp"          entry_timestamp, 
    "Exit Timestamp"           exit_timestamp,
    
    EXTRACT(EPOCH FROM 
        -- first convert the text date to a timestamp
        TO_TIMESTAMP("Exit Timestamp", 'YYYY/MM/DD/HH24:MI:ss')
    ) * 1000 as in_spacetime, 
    -- you didn't have to do above here. you could've done it later in py, see this_thisTimeBarClose_epoch

    ROUND("Avg Entry Price"::DECIMAL, 4)avg_entry_price,
    ROUND("Avg Exit Price"::DECIMAL, 4) avg_exit_price, 
    ROUND("PnL"::DECIMAL, 2)            pnl,
    "Direction"                         direction
FROM tb_trades

