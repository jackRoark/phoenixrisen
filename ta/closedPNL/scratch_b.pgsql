SELECT 
    max(ts_opened)
    -- , ts_closed, vc_symbol,
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, dp_pnlrealised, dp_roi 
FROM   
    tb_txsClosedPNL_eins_b
-- WHERE
--     ts_opened > '2022-07-01'
-- GROUP BY
--     ts_opened
-- ORDER BY 
--     ts_opened DESC
;
SELECT 
    ts_opened, ts_closed, vc_symbol,
    dp_priceopen, dp_priceClose, 
    in_totalsize, dp_pnlrealised, dp_roi 
FROM   
    tb_txsClosedPNL_eins_b
WHERE
    ts_opened > '2022-10-27'
ORDER BY 
    ts_opened DESC