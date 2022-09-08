SELECT 
    vc_symbol,
    MIN(ts_opened) , max(ts_closed), 
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, dp_pnlrealised, 
    COUNT(dp_roi) AS numOccur
FROM   
    tb_txsClosedPNL
WHERE
    ts_opened > '2022-06-01'
AND
    -- abs(dp_roi) > 1
    dp_roi > 0
GROUP BY 
    vc_symbol--, ts_opened, ts_closed
ORDER BY
    numOccur DESC