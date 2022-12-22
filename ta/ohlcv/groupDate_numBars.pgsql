SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*38 as supposedToBe, 
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-09 00:00:00.00-00') * 1000
    AND
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2022-12-16 23:55:00.00-00') * 1000
GROUP BY
    vc_coin    
HAVING
    60/5*24*38 <> COUNT(*)
ORDER BY
    maxTS ASC