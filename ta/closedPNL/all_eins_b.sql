SELECT
    vc_symbol                   as coin,

    to_char((dp_pnlrealised)  , '0D99') as pnl,
    to_char((dp_roi)          , '0D99') as roi,
    ts_opened
FROM
    public.tb_txsClosedPNL_eins_b
WHERE
     ts_opened > '2022-10-27'
AND
    vc_symbol = 'API3USD'
ORDER by
	-- vc_symbol,
    -- dp_pnlrealised DESC
    ts_opened DESC
LIMIT 1000