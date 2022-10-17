-- CONNECTION: name=posgres
SELECT 
--"index", 
    "Entry Trade Id"           entry_trade_id, 
    "Column"                   column, --
    ROUND("Size"::DECIMAL, 2)  size,
    "Entry Timestamp"          entry_timestamp, 
    -- "Exit Timestamp"           exit_timestamp,
    
--    EXTRACT(EPOCH FROM 
--        -- first convert the text date to a timestamp
--        TO_TIMESTAMP("Exit Timestamp", 'YYYY/MM/DD/HH24:MI:ss')
--    ) * 1000 as in_spacetime, 
    -- you didn't have to do above here. you could've done it later in py, see this_thisTimeBarClose_epoch
    
    ROUND("Avg Entry Price"::DECIMAL, 4) entry,
    ROUND("Avg Exit Price"::DECIMAL, 4)  exit, 
    ROUND(("Avg Entry Price"-"Avg Exit Price")::DECIMAL, 4)  priceDelta, 
    
    ROUND((("Avg Entry Price"-"Avg Exit Price")*"Size")::DECIMAL, 4)  "pd*size", 
    TRUNC("PnL"::DECIMAL, 2)                                           pnl,

	ROUND(("PnL"/"Size")::DECIMAL,2)                       as "%increaseReturn",
	ROUND(("Avg Exit Price"/"Avg Entry Price")::DECIMAL,3) as "price%",

	ROUND(   (     (("Avg Exit Price"/"Avg Entry Price") * "Size" )  )::DECIMAL,3      ) as "price%*size",
    "Direction"                        direction
FROM tb_trades
order by entry_timestamp

