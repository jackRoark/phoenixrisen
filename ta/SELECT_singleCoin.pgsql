SELECT 
    *
FROM
    tb_ohlcv 
WHERE 
   vc_coin = 'API3'
AND 
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-10-06 13:40:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-10-17 13:40:00.00-00') * 1000
ORDER BY
    in_spacetime 