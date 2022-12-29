-- for analysing tb_txsClosedPNL
-----------------------------------------------
-- don't forget the sub-acct suffix!
-----------------------------------------------
SELECT
    vc_symbol                                                              as coin,

    to_char(sum(dp_pnlrealised)                                             , '0D99') as pnl_sum,
    to_char(max(case when dp_pnlrealised > 0 then dp_pnlrealised else 0 end), '0D99') as pnl_max,
    to_char(min(case when dp_pnlrealised < 0 then dp_pnlrealised else 0 end), '0D99') as pnl_min,

    to_char(avg(dp_pnlrealised)                                             , '0D999') as pnl_avg,   
    to_char(avg(case when dp_pnlrealised > 0 then dp_pnlrealised else 0 end), '0D999') as pnl_avgP,
    to_char(avg(case when dp_pnlrealised < 0 then dp_pnlrealised else 0 end), '0D999') as pnl_avgN,

    COUNT(dp_roi)                                                                     as total,
            SUM(case when dp_roi > 0 then 1 else 0 end)                               as wins,
            SUM(case when dp_roi < 0 then 1 else 0 end)                               as losses,            
    to_char(SUM(case when dp_roi > 0 then 1 else 0 end)/COUNT(dp_roi)::float, '0D99') as winrate,

    to_char(max(case when dp_roi > 0 then dp_roi else 0 end)                , '0D99') as roi_max,
    to_char(min(case when dp_roi < 0 then dp_roi else 0 end)                , '0D99') as roi_min,
    to_char(avg(dp_roi)                                                     , '0D99') as roi_avg
FROM
    tb_txsClosedPNL_eins
WHERE
     ts_opened > '2022-12-01'
GROUP BY    
    vc_symbol
-- HAVING --for aggregates, remember?
--     COUNT(dp_roi) > 10
ORDER by
	sum(dp_pnlrealised) DESC ;
-- SELECT min(ts_opened), max(ts_opened) from tb_txsclosedpnl_eins
