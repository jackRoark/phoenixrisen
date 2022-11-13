--from tb_trades__boxes.pgsql for use in boxes_closedPNL.py
SELECT 
    -- "Entry Trade Id"           entry_trade_id, 
    "vc_symbol"                   column, 
    -- ROUND("Size"::DECIMAL, 2)  size,
    "ts_opened"         entry_timestamp, 
    "ts_closed"         exit_timestamp,

    "dp_priceopen"      avg_entry_price,
    "dp_priceclose"     avg_exit_price, 
    "dp_pnlclosed"      pnl--,
    -- "Direction"                          direction
FROM   
    tb_txsClosedPNL_eins
WHERE
    -- ts_opened > '2022-10-27'
    ts_opened > '2022-11-07'
-- AND
--     vc_symbol LIKE upper('link%%')--first part only for full name
ORDER BY
    ts_opened DESC