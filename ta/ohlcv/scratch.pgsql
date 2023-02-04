SELECT 
    vc_coin ,
    COUNT(*) as numBars 
    -- 60/5*24*389 as supposedToBe, 
    -- -- to_timestamp(max(in_spacetime)/1000) as maxTS,
    -- to_timestamp(min(in_spacetime)/1000) as min_ts,
    -- to_timestamp(max(in_spacetime)/1000) as max_ts

FROM
    tb_ohlcv 
-- WHERE
-- 	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
--         '2022-05-31 00:00:00.00-00') * 1000
-- AND 
-- 	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
--         '2023-02-03 23:55:00.00-00') * 1000
GROUP BY
    vc_coin    
HAVING
    to_timestamp(min(in_spacetime)/1000) <= '2022-05-31'
    AND
    to_timestamp(max(in_spacetime)/1000) >= '2023-02-02'
-- ORDER BY
--     min_ts asc,
--     max_ts asc,
--     numbars DESC,
--     vc_coin asc
