/*what was the last date that was not completed, iow, not all 129 coins exist 
for that date
(don't include each coin's respective first day, since I was off by 4 hours when
I first begain populating this db. refer to coinsStartDates.pgsql)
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
    COUNT(in_spacetime) < 129 
ORDER BY
    in_spacetime DESC
LIMIT 500 ; */
-- first one is most recent date common to all coins----------------------------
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
    COUNT(in_spacetime) = 129 
ORDER BY
    in_spacetime DESC
LIMIT 5 ;