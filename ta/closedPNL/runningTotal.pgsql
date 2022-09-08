SELECT 
    vc_symbol
    ,ts_opened
    ,ts_closed
    -- max(ts_opened) min__ts_opened , max(ts_closed) min__ts_closed, 
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, 
    ,dp_pnlrealised as PNL
    ,SUM(dp_pnlrealised) OVER (ORDER BY ts_opened)::decimal * 1 as pnl_Cum
    ,dp_roi as roi
    ,SUM(dp_roi) OVER (ORDER BY ts_opened)::decimal as roi_Cum
FROM   
    tb_txsClosedPNL
WHERE
    ts_opened > '2022-07-29'
ORDER BY
    ts_opened ASC