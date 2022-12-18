/* get date to start downloading more ohlcv from. (to update in
klineLoop__execute_values.py)
what was the last date that was fully completed, iow, all 129 coins exist 
for that date, so that we can begin getting starting with the following date
(don't include each coin's respective first day, since I was off by 4 hours when
I first began populating this db.(-->why does that matter?) refer to coinsStartDates.pgsql)
*/
-- just to see the incomplete ones----------------------------------------------
/*
SELECT 
    to_timestamp(in_spacetime/1000),
    COUNT(in_spacetime)
FROM
    tb_ohlcv 
WHERE
	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-06-16 00:00:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 129 -->it won't be this anymore
ORDER BY
    in_spacetime DESC
LIMIT 500 ; */
-- first one is most recent date common to all coins----------------------------
SELECT 
    to_timestamp(in_spacetime/1000),
    COUNT(in_spacetime)
FROM
    tb_ohlcv 
-- WHERE
-- 	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
--         '2022-06-16 00:00:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) >= 129  -->it won't be this anymore
ORDER BY
    in_spacetime DESC
LIMIT 5 ;

-- check if any missing---------------------------------------------------------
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
    to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*)
FROM
    tb_ohlcv 
WHERE
    (
    vc_coin LIKE '%people%'
    OR 
    vc_coin LIKE '%PEOPLE%'
    )
    AND
	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP '2022-10-17 13:35:00.00-00') * 1000
GROUP BY
    in_spacetime, vc_coin
ORDER BY
    thisTimeStamp