SELECT 
    vc_symbol,
    ts_opened, ts_closed,
    -- max(ts_opened) min__ts_opened , max(ts_closed) min__ts_closed, 
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, dp_pnlrealised, 
    dp_roi
    -- COUNT(dp_roi) AS numOccur, 
    -- cOUNT(dp_roi) as total
FROM   
    tb_txsClosedPNL
WHERE
    ts_opened > '2022-07-01'
AND
    -- abs(dp_roi) > 1
    -- dp_roi > 0
    vc_symbol = 'OMGUSD'
-- GROUP BY 
-- --     vc_symbol,
--  dp_roi
ORDER BY
    -- numOccur DESC, 
    ts_opened DESC
    -- dp_roi