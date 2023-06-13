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
        '2022-11-09 00:00:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 101 -->it won't be this anymore
ORDER BY
    in_spacetime DESC
-- LIMIT 200 ; 
*/
-- first one is most recent date common to all coins----------------------------
/*
SELECT 
    to_timestamp(in_spacetime/1000)
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-09 00:00:00.00-00') * 1000
    AND
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-01-25 23:55:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 101  -->it won't be this anymore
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
            '2022-09-13 00:00:00.00-00') * 1000
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 101  -->it won't be this anymore
ORDER BY
    in_spacetime asc
LIMIT 14 ;
-- for klineLoog__execute_values.py --------------------------------------------
SELECT 
    to_timestamp(in_spacetime/1000)
FROM
    tb_ohlcv 
GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 101  -->it won't be this anymore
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
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-01-24 23:55:00.00-00') * 1000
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

--vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
--    which date doesn't have all 54 coins      
/*
SELECT 
    to_timestamp(in_spacetime/1000) ts--,
    -- COUNT(in_spacetime) ct
FROM
    tb_ohlcv 
WHERE
    in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-11-01 00:00:00.00-00') * 1000
        '2023-01-26 00:00:00.00-00') * 1000
AND 
    vc_coin IN ('BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV','ADA','100000SHIB','TRX','AUDIO','ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA','SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE','AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW','FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN','1000DENT','QTUM','ENS','AR','BAL','ALGO', 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE')
AND --list_volatility_GT3p6  3333333333
    vc_coin IN ('KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX')

GROUP BY
    in_spacetime
HAVING
    COUNT(in_spacetime) < 54  -->it won't be this anymore
ORDER BY
    -- ct ASC
    ts
LIMIT 1 ;
*/
/*
-- 2 days before most recent date
SELECT 
    to_timestamp((in_spacetime)/1000) ts, vc_coin, 
    -- epoch_seconds - 2 days
    to_timestamp((in_spacetime)/1000-2*24*60*60) ts2
FROM
    tb_ohlcv e
-- WHERE  
--     vc_coin LIKE '%SHIB'
ORDER BY 
    ts desc
LIMIT 20
*/
-- 2 days before most recent date (just the one)

--- SELECT 
---     to_timestamp((in_spacetime)/1000-2*24*60*60) ts
--- FROM
---     tb_ohlcv 
--- ORDER BY 
---     ts desc
--- LIMIT 1;

-- two days before latest date--------------------------------------------------
SELECT 
    -- either one
    to_timestamp((in_spacetime)-2*24*60*60) ts, 
    to_timestamp(in_spacetime)  - INTERVAL '2 day' m2days    
FROM
    tb_ohlcv_phemex_usdt 
ORDER BY 
    ts desc
LIMIT 1;

