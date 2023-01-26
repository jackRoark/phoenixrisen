SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS
FROM
    tb_ohlcv 
GROUP BY
    vc_coin    
ORDER BY
    -- maxTS ASC
    vc_coin