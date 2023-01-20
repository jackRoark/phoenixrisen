/* get date to start downloading more ohlcv from. (to update in
klineLoop__execute_values.py)
what was the last date that was fully completed, iow, all 129 coins exist 
for that date, so that we can begin getting starting with the following date
(don't include each coin's respective first day, since I was off by 4 hours when
I first began populating this db.(-->why does that matter?) refer to coinsStartDates.pgsql)
*/
-- just to see the incomplete ones----------------------------------------------

-- SELECT 
--     to_timestamp(in_spacetime/1000),
--     COUNT(in_spacetime)
-- FROM
--     tb_ohlcv 
-- WHERE
-- 	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
--         '2022-11-09 00:00:00.00-00') * 1000
--     AND 
-- 	vc_coin NOT IN ('100TRYB',
--         'CVC',
--         'BAND')
-- GROUP BY
--     in_spacetime
-- HAVING
--     COUNT(in_spacetime) < 143 -->it won't be this anymore
-- ORDER BY
--     in_spacetime DESC
-- LIMIT 500 ; 

-- first one is most recent date common to all coins----------------------------
/*
SELECT 
    to_timestamp(in_spacetime/1000)
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-09 00:00:00.00-00') * 1000
    AND
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2022-12-20 23:55:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 143  -->it won't be this anymore
ORDER BY
    in_spacetime ASC
LIMIT 1 ;
*/
-- check if any missing---------------------------------------------------------
/*
SELECT 
    to_timestamp(in_spacetime/1000),
    COUNT(in_spacetime)
FROM
    tb_ohlcv 
WHERE
	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-11-01 00:00:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 146  -->it won't be this anymore
ORDER BY
    in_spacetime ASC
LIMIT 14 ;
-- for klineLoog__execute_values.py --------------------------------------------
SELECT 
    to_timestamp(in_spacetime/1000)
FROM
    tb_ohlcv 
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 129  -->it won't be this anymore
ORDER BY
    in_spacetime DESC
LIMIT 1 ;
-- you can't go by 129 anymore because of new coins added and delisted coins still 
-- in db. so count bars that exist in table for a specific date range and get the
-- coins/dates of the ones that are short
SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin,
    COUNT(vc_coin) as howManyThisDateRange
FROM
    tb_ohlcv 
WHERE
	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP '2022-10-16 13:35:00.00-00') * 1000
    AND
	in_spacetime < EXTRACT(EPOCH FROM TIMESTAMP '2022-11-01 00:00:00.00-00') * 1000
GROUP BY
    vc_coin
-- HAVING
--     COUNT(in_spacetime) < 146  -->it won't be this anymore
ORDER BY
    -- howManyThisDateRange DESC
    vc_coin DESC


SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*17 as supposedToBe, 
    to_timestamp(min(in_spacetime)/1000),
    to_timestamp(max(in_spacetime)/1000)
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-10-01 00:00:00.00-00') * 1000
    AND
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2022-10-17 23:55:00.00-00') * 1000
GROUP BY
    vc_coin
ORDER BY
    numBars ASC
--------------------------------------------------------------------------------
SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*31 as supposedToBe, 
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-09 00:00:00.00-00') * 1000
    AND
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-30 23:55:00.00-00') * 1000
GROUP BY
    vc_coin    
HAVING
    60/5*24*31 <> COUNT(*)
ORDER BY
    maxTS ASC
------------------------------ single ------------------------------------------
SELECT 
    to_timestamp(max(in_spacetime)/1000) as maxTS
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-01 00:00:00.00-00') * 1000
    AND
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2022-12-01 23:55:00.00-00') * 1000
  
HAVING
    60/5*21*2 <> COUNT(*)
ORDER BY
    maxTS ASC
*/
    ---------
-- SELECT 
--     EXTRACT(EPOCH FROM TIMESTAMP 
--             -- '2022-11-01 00:00:00.00-00') * 1000
--                 '2022-11-01 00:00:00.00-00') * 1000 as in_spacetime

            
    SELECT 
        to_timestamp(in_spacetime/1000)
    FROM
        tb_ohlcv 
    WHERE
        in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
           -- '2022-11-01 00:00:00.00-00') * 1000
            '2022-11-09 00:00:00.00-00') * 1000
    AND 
	vc_coin NOT IN ('100TRYB',
        'CVC',
        'BAND')
    GROUP BY
        in_spacetime
    HAVING
        COUNT(in_spacetime) < 143  -->it won't be this anymore
    ORDER BY
        in_spacetime ASC
    LIMIT 1 ;