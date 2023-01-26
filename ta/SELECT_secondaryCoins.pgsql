SELECT 
to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE 
--    vc_coin IN (
-- '100PEOPLE','SUSHI',
-- 'DOGE',
-- 'DYDX',
-- 'CHZ',
-- 'KAVA',
-- 'SOL'
--    )
	vc_coin NOT IN ('100TRYB',
        'CVC',
        'BAND')
AND 
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-11-09 00:00:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-12-29 00:00:00.00-00') * 1000
ORDER BY
    in_spacetime 

LIMIT 10
