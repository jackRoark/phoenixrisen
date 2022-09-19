--what
SELECT 
    vc_symbol,
    -- max(ts_opened) min__ts_opened , max(ts_closed) min__ts_closed, 
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, dp_pnlrealised, 
    -- COUNT(dp_roi) AS numOccur
    SUM(dp_roi) AS sum_roi
FROM   
    tb_txsClosedPNL
WHERE    ts_opened > '2022-07-01'

AND
    vc_symbol = 'OMGUSD'
--     -- abs(dp_roi) > 1s
--     dp_roi <s 0
GROUP BY 
    vc_symbol
ORDER BY
    vc_symbol DESC
LIMIT 100   