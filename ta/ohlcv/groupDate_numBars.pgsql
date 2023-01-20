SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*5 as supposedToBe, 
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-14 00:00:00.00-00') * 1000
    AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-18 23:55:00.00-00') * 1000
    AND 
	vc_coin NOT IN ('100TRYB',
        'CVC',
        'BAND')--GMX, HFT
GROUP BY
    vc_coin    
-- HAVING
--     60/5*24*6 <> COUNT(*)
ORDER BY
    -- maxTS ASC
    numbars DESC

-- start date for klineloop ----------------------------------------------------

-- coin list for klineloop -----------------------------------------------------
-- see SELECT_coinListForKlineloop.pgsql
;
/*
--vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
-- these coins are have complete data from my window
SELECT 
    vc_coin 
    -- ,
    -- COUNT(*) as numBars, 
    -- 60/5*24*3 as supposedToBe
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-14 00:00:00.00-00') * 1000
    AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-19 23:55:00.00-00') * 1000
GROUP BY
    vc_coin    
HAVING
    60/5*24*6 = COUNT(*)
--^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
*/