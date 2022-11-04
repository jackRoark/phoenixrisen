SELECT
    vc_symbol                                                              as coin,

    to_char((dp_pnlrealised)                                             , '0D99') as pnl,
    to_char((dp_roi)                                                     , '0D99') as roi
FROM
    tb_txsClosedPNL
WHERE
     ts_opened > '2022-10-27'
ORDER by
	vc_symbol,
    dp_pnlrealised DESC
   