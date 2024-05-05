-- see list_coins_liveDataAvailTurnovVolat.py
SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_symbol ,
    COUNT(*) as numBars, 
    60/5*24*(SELECT('2024-05-03'::DATE - '2024-03-17'::DATE)+1) as supposedToBe, 
     
    -- to_timestamp(max(in_spacetime)/1000) as maxTS,
    to_timestamp(min(in_spacetime)) as ts_min,
    to_timestamp(max(in_spacetime)) as ts_max--,
--select count(*)
FROM
    tb_ohlcv_phemex_usdt

-- these are the dates we want to count (this is the subset)
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2024-03-17 00:00:00.00-00') 
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2024-05-03 23:55:00.00-00') 

--weed out undesirable coins in backtesting, not in ohlcvt database
-- AND --list_24hTurnover_GT1M 22222222
--     vc_symbol IN ('BTCUSDT','ETHUSDT',...
GROUP BY
    vc_symbol    
HAVING
    60/5*24*(SELECT('2024-05-03'::DATE - '2024-03-17'::DATE)+1) != COUNT(*)
    AND
    -- the upper and lower limits must be reached
    MIN(in_spacetime) <= EXTRACT(EPOCH FROM TIMESTAMP '2024-03-17 00:00:00.00-00')
    AND
    MAX(in_spacetime) >= EXTRACT(EPOCH FROM TIMESTAMP '2024-05-03 23:55:00.00-00')
    -- count the rows to see how many you have so far

ORDER BY
    -- vc_symbol ,
    numbars DESC,
    ts_min 
;

-- select to_timestamp(1684508700);

-- 236 != 5/04/24 7:32P Saturday 
-- 255 without HAVING
-- 104 = 5/04/24 9:18P Saturday