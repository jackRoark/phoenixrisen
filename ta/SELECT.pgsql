SELECT 
to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE(
    vc_coin = 'ADA' OR 
    vc_coin = 'XMR' OR
    vc_coin = 'CHZ' )
AND 
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-01-08 20:38:40.12-08') * 1000
AND 
	in_spacetime < EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-08-08 20:38:40.12-08') * 1000
ORDER BY
    in_spacetime ASC
-- LIMIT 100 
;