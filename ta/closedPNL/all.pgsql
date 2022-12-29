
-----------------------------------------------
-- don't forget the sub-acct suffix!
-----------------------------------------------
SELECT
    vc_symbol                                                          as coin,
    ts_opened,
    in_totalsize                                                       as contracts,
    to_char((dp_pnlrealised)                                 , '0D99') as pnl,
    to_char(SUM(dp_pnlrealised) OVER (ORDER BY ts_opened ASC), '0D99') as pnl_Cum,
    to_char((dp_roi)                                         , '0D99') as roi,
    to_char(SUM(dp_roi)         OVER (ORDER BY ts_opened ASC), '0D99') as roi_Cum

    , 
    
    -- COUNT(dp_roi)                                                                     as total,
            case when dp_roi > 0 then 1 else 0 end                              as won,
            case when dp_roi < 0 then 1 else 0 end                              as lost,


        -- the positives
        SUM(case when dp_roi > 0 then 1 else 0 end)         OVER (ORDER BY ts_opened ASC) as wins_cum,
    
        -- the negatives
        SUM(case when dp_roi < 0 then 1 else 0 end)         OVER (ORDER BY ts_opened ASC) as losses_cum,
    
        -- both
        SUM(case when dp_roi < 0 then 1 else 0 end)         OVER (ORDER BY ts_opened ASC)
        +
        SUM(case when dp_roi > 0 then 1 else 0 end)         OVER (ORDER BY ts_opened ASC)  as both


    -- COUNT(dp_roi)                                                                     as total,
    --         SUM(case when dp_roi > 0 then 1 else 0 end)                               as wins,
    --         SUM(case when dp_roi < 0 then 1 else 0 end)                               as losses,            
    -- to_char(SUM(case when dp_roi > 0 then 1 else 0 end)/COUNT(dp_roi)::float, '0D99') as winrate,

FROM
    tb_txsClosedPNL_eins
WHERE
     ts_opened > '2022-12-17 21:50:00'
AND
    vc_symbol = '100PEOPLEUSD'
    -- vc_symbol = 'SUSHIUSD'
ORDER by
	-- vc_symbol,
    -- dp_pnlrealised DESC
    ts_opened DESC
   