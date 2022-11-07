SELECT
    vc_symbol                                                          as coin,
    in_totalsize                                                       as contracts,
    to_char((dp_pnlrealised)                                 , '0D99') as pnl,
    to_char(SUM(dp_pnlrealised) OVER (ORDER BY ts_opened ASC), '0D99') as pnl_Cum,
    to_char((dp_roi)                                         , '0D99') as roi,
    to_char(SUM(dp_roi)         OVER (ORDER BY ts_opened ASC), '0D99') as roi_Cum,
    ts_opened
FROM
    tb_txsClosedPNL_eins
WHERE
     ts_opened > '2022-10-27'
AND
    vc_symbol = 'LINKUSD'
    -- vc_symbol = 'SUSHIUSD'
ORDER by
	-- vc_symbol,
    -- dp_pnlrealised DESC
    ts_opened DESC
   