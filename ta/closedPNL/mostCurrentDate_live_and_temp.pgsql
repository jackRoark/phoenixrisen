-- used when exporting closedPNL from phemex transaction history

-- REPLACE 'xxx' everywhere with sub-acct


-- tb_txsClosedPNL_temp_xxx --------------------------------------------------------
DELETE FROM  tb_txsClosedPNL_temp_eins;
SELECT COUNT(*) FROM tb_txsClosedPNL_temp_eins;
SELECT *
    -- ts_opened, ts_closed, vc_symbol,
    -- dp_priceopen, dp_priceClose, 
    -- in_totalsize, dp_pnlrealised, dp_roi 
FROM   
    tb_txsClosedPNL_temp_eins --TEMP
ORDER BY
    ts_opened DESC
LIMIT
    6    
;

-- tb_txsClosedPNL_xxx -------------------------------------------------------------
SELECT COUNT(*) FROM tb_txsClosedPNL_eins;
SELECT
    *
FROM
    tb_txsClosedPNL_eins --NOT TEMP
ORDER BY
    ts_opened DESC
LIMIT
    7
    