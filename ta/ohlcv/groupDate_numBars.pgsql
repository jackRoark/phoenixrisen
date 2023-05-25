-- see list_coins_liveDataAvailTurnovVolat.py
SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*27 as supposedToBe, 
    -- to_timestamp(max(in_spacetime)/1000) as maxTS,
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS--,

FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-03-23 00:00:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-04-18 23:55:00.00-00') * 1000

AND --list_24hTurnover_GT1M 22222222
    vc_coin IN ('1000DENT', 
                'DOGE ',
                'KAVA ',
                'SAND',
                'EGLD',
                'AXS')
GROUP BY
    vc_coin    
-- HAVING
--     60/5*24*18 = COUNT(*)
ORDER BY
    -- mints asc,
    maxts DESC,
    numbars DESC
      -- vc_coin asc

-- start date for klineloop ----------------------------------------------------

-- coin list for klineloop -----------------------------------------------------
-- see SELECT_coinListForKlineloop.pgsql
;
/*
--vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
SELECT 
    vc_coin 
    ,
    -- COUNT(*) as numBars, 
    60/5*24*1 as supposedToBe
    ,
    to_timestamp(in_spacetime/1000)
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-24 00:00:00.00-00') * 1000
    AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-24 23:55:00.00-00') * 1000
    AND
        vc_coin LIKE '%KSM%'
ORDER BY
    in_spacetime
    -- see whichDatesAreMissing.pgsql
--^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
*/
