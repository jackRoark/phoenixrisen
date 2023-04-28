SELECT 
    to_timestamp(in_spacetime),
    *
FROM
    tb_ohlcv_phemex_usdt 

-- WHERE 
--     vc_coin LIKE '%SUSHI%'
ORDER BY 
    in_spacetime ASC
LIMIT 100000

