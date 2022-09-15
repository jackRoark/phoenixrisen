--from SELECT.pgsql
SELECT 
    *
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-05-30 09:15:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-09-09 15:00:00.00-00') * 1000
ORDER BY
    in_spacetime desc
;