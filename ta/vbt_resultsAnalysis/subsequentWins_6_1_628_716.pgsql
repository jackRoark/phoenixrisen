SELECT
    tb61.strat, tb61.coin, 
    tb61.date7 AS "6+1 startDate", tb71.date8 AS "7+1 startDate",  

    tb61.pnl_7, tb71.pnl8,  

    tb61.pnl_0, 
    tb71.pnl1, tb71.pnl0

FROM
    tb_temp_6_1_628_maxlast tb61
LEFT JOIN
    tb_temp_7_1_716 tb71
ON
    tb61.strat = tb71.strat

-- when pnl max better? --> no
-- WHERE
--     tb61.pnl_0 IN (
--                     SELECT
--                         MAX(pnl_0)--, substring(strat from ' ''(.+)USDT')
--                     FROM
--                         tb_temp_6_1_628_maxlast
--                     WHERE
--                         substring(strat from ' ''(.+)USDT') = tb61.coin
--                     GROUP BY
--                         substring(strat from ' ''(.+)USDT')
--                     )
-- WHERE 
--     tb61.date7 != tb71.date8
ORDER BY
    -- coin, tb61.pnl_0 DESC
    tb71.date8