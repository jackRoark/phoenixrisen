SELECT 
    to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv_kucoinfutures 

-- WHERE 
--     vc_coin LIKE '%SUSHI%'
ORDER BY 
    in_spacetime ASC
LIMIT 100000