-- from SELECT_topCoinsUSDT.pgsql  
--      turnovers.pssql (coin has to have enough turnover TODAY, otherwise why 
--          bother (so this would've prevented vectorbt from including in tb_ta_, 
--          tb_aps_ if run at a time of low turnaround))
--      scratch_day.pgsql
--      groupDate_numBarsUSDT__vc_symbol__only.pgsql (data must exist for each
--          record in the date range)

-- change dates in 3 places
-- then change in tableNameOhnePrefix in ta\vbt_sushi-trioUSDT.py
-- 3002400 row(s) affected) 3:37 min 6/15/23 6:54A Thursday
SELECT 
    to_timestamp(in_spacetime),
    *
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-09-13 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-11-02 23:55:00.00-00')
AND
        vc_symbol = 'XMRUSDT'
-- AND
--         vc_symbol IN (
--                         WITH cte_turnovers as (
--                             SELECT 
--                                 vc_symbol
--                                 ,dp_volume
--                                 ,dp_turnover
--                             FROM
--                                 public.tb_ohlcv_phemex_usdt  
--                             WHERE
--                                 in_spacetime >= EXTRACT(EPOCH FROM (NOW() - INTERVAL '30 day')- INTERVAL '25 minutes')
--                             AND 
--                                 in_spacetime <= EXTRACT(EPOCH FROM  NOW()                     - INTERVAL '25 minutes')
--                         ),
--                         cte_top_turnovers as (
--                         SELECT
--                             vc_symbol 
--                             ,SUM(dp_turnover) AS turnover_month
--                         FROM
--                             cte_turnovers
--                         GROUP BY
--                             vc_symbol
--                         HAVING
--                             SUM(dp_turnover)/30 > 1000000
--                         ORDER BY
--                             turnover_month  DESC
--                         LIMIT 1000  
--                         )
--                         SELECT
--                             vc_symbol
--                         FROM
--                             cte_top_turnovers
--     )
-- AND
--     vc_symbol IN (
--                         WITH cte_max_mix_dates as (
--                         SELECT 
--                             vc_symbol ,
--                             to_timestamp(min(in_spacetime)) as ts_min,
--                             to_timestamp(max(in_spacetime)) as ts_max

--                         FROM
--                             tb_ohlcv_phemex_usdt
--                         WHERE
--                             in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-09-13 00:00:00.00-00') 
--                         AND 
--                             in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-11-02 23:55:00.00-00') 
--                         GROUP BY
--                             vc_symbol    
--                         HAVING
--                             MIN(in_spacetime) <= EXTRACT(EPOCH FROM TIMESTAMP '2023-09-13 00:00:00.00-00')
--                             AND
--                             MAX(in_spacetime) >= EXTRACT(EPOCH FROM TIMESTAMP '2023-11-02 23:55:00.00-00')
--                         )
--                         SELECT
--                             vc_symbol
--                         FROM
--                             cte_max_mix_dates
--     )
-- -- LIMIT 10
-- ;