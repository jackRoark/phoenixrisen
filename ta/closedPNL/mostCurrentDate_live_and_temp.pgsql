-- used when exporting closedPNL from phemex transaction history

SELECT COUNT(*) FROM tb_txsClosedPNL_temp;

SELECT 
    ts_opened, ts_closed, vc_symbol,
    dp_priceopen, dp_priceClose, 
    in_totalsize, dp_pnlrealised, dp_roi 
FROM   
    tb_txsClosedPNL_temp --TEMP
ORDER BY
    ts_opened DESC
LIMIT
    6    
;

SELECT
    *
FROM
    tb_txsClosedPNL --NOT TEMP
ORDER BY
    ts_opened DESC
LIMIT
    7
    