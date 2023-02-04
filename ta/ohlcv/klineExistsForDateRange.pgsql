SELECT 
    vc_coin 
    -- ,
    -- COUNT(*) as numBars 
    -- 60/5*24*389 as supposedToBe, 
FROM
    tb_ohlcv 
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
