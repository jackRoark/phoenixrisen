SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*50 as supposedToBe, 
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-11-09 00:00:00.00-00') * 1000
    AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-12-28 10:55:00.00-00') * 1000
    AND 
	vc_coin NOT IN ('100TRYB',
        'CVC',
        'BAND')
GROUP BY
    vc_coin    
HAVING
    60/5*24*50 <> COUNT(*)
ORDER BY
    maxTS ASC

-- start date for klineloop ----------------------------------------------------

-- coin list for klineloop -----------------------------------------------------
see SELECT_coinListForKlineloop.pgsql