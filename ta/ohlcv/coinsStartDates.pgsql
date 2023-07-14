/*see how far back each coin goes
coinsStartDates.pgsql
*/
SELECT     
    to_timestamp(min(in_spacetime)) as dateFirstBar, --<----------------------------------the min is in here
    to_timestamp(max(in_spacetime)) as dateLastBar, --<----------------------------------the min is in here
    vc_symbol,
    COUNT(in_spacetime)
FROM
    tb_ohlcv_phemex_usdt 
GROUP BY
    vc_symbol
-- HAVING
-- 	min(in_spacetime) < EXTRACT(EPOCH FROM TIMESTAMP 
--         '2022-06-16 14:00:00.00-00') * 1000 -- #established coins that have been here since at least 2022-05-30T09:10:00+00:00
ORDER BY
    -- dateFirstBar ,
    vc_symbol 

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
/*
 05:55:49.921655 -- MASKUSDT/187 -- 6
     fetch start:2023.05.13 19:10:00.000000
     fetch end  :2023.05.16 09:41:21.000000
     batch start:2023.05.13 19:10:00.000000 (1684005000 -       )
     batch end  :2023.05.16 09:41:21.000000 (1684230081 = 225081)
     url        :https://api.phemex.com/exchange/public/md/v2/kline/list?symbol=MASKUSDT&from=1684005000&to=1684230081&resolution=300
     howManyKlines:751 returned in response
     waiting 2s, then next try will be (if whileLoop_startDateSeconds < whileLoop_endDateSeconds):
     whileLoop_startDateSeconds::2023-05-17 06:35:00+00:00 utc:1684305300 -
     whileLoop_endDateSeconds::::2023-05-16 09:41:21+00:00 utc:1684230081 = -75219
 vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv 56/187
 06:29:44.325373 -- STMXUSDT/187 -- 6
     fetch start:2023.05.13 19:10:00.000000
     fetch end  :2023.05.16 09:41:21.000000
     batch start:2023.05.13 19:10:00.000000 (1684005000 -       )
     batch end  :2023.05.16 09:41:21.000000 (1684230081 = 225081)
     url        :https://api.phemex.com/exchange/public/md/v2/kline/list?symbol=STMXUSDT&from=1684005000&to=1684230081&resolution=300
     howManyKlines:751 returned in response
     waiting 2s, then next try will be (if whileLoop_startDateSeconds < whileLoop_endDateSeconds):
     whileLoop_startDateSeconds::2023-05-17 06:35:00+00:00 utc:1684305300 -
     whileLoop_endDateSeconds::::2023-05-16 09:41:21+00:00 utc:1684230081 = -75219
 vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv 187/187
*/