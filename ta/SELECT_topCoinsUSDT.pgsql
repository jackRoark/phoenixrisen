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
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-08-01 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-11-10 23:55:00.00-00')
AND
                vc_symbol = 'ADAUSDT'