SELECT 
to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE
    vc_coin = 'ADA'
AND 
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-07-16T00:00:00.000') * 1000
AND 
	in_spacetime < EXTRACT(EPOCH FROM TIMESTAMP '2022-08-08T00:00:00.000') * 1000
-- ORDER BY
--     in_spacetime ASC
-- LIMIT 50  
;
