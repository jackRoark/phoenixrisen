SELECT 
    ts_opened, ts_closed, vc_symbol,
    dp_priceopen, dp_priceClose, 
    in_totalsize, dp_pnlrealised, dp_roi 
FROM   
    tb_txsClosedPNL
WHERE
    ts_opened > '2022-07-01'
AND
    abs(dp_roi) > 1

    /*
    
    SELECT * FROM tb_txsClosedPNL LIMIT 2
    */ 