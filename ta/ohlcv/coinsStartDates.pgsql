/*see how far back each coin goes
coinsStartDates.pgsql
*/
SELECT     
    to_timestamp(min(in_spacetime)/1000) as dateFirstBar, --<----------------------------------the min is in here
    vc_coin,
    COUNT(in_spacetime)
FROM
    tb_ohlcv 
GROUP BY
    vc_coin
-- HAVING
-- 	min(in_spacetime) < EXTRACT(EPOCH FROM TIMESTAMP 
--         '2022-06-16 14:00:00.00-00') * 1000 -- #established coins that have been here since at least 2022-05-30T09:10:00+00:00
ORDER BY
    dateFirstBar DESC,
    vc_coin 
LIMIT 500 
;
--129	2022-05-30T09:15:00.000Z	REN
/*
SELECT 
    to_timestamp(in_spacetime/1000) as dateFirstBar,
    -- min(in_spacetime), 
    vc_coin
FROM
    tb_ohlcv 
WHERE
    vc_coin = 'REN'
ORDER BY
    dateFirstBar ASC
    -- 2022-09-09T15:45:00.000Z	/
*/