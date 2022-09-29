--from SELECT.pgsql
SELECT 
    *
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-05-30 09:15:00.00-00') * 1000
        '2022-09-07 09:20:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-09-29 06:15:00.00-00') * 1000--check groupDate.pgsql
-- AND
--     vc_coin IN('STORJ', 'CHZ', 'ZEC', 'MATIC', 'IMX', 'BAKE' )
ORDER BY
    in_spacetime desc
;