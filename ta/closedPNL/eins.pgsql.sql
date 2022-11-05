SELECT 
    -- min(ts_opened)
    -- ts_opened, ts_closed, vc_symbol,
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, dp_pnlrealised, dp_roi 
    DISTINCT vc_symbol
FROM   
    tb_txsClosedPNL_eins
WHERE
    ts_opened > '2022-10-27'
-- ORDER BY 
--     ts_opened DESC