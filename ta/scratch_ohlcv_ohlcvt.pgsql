SELECT 

    to_timestamp(in_spacetime/1000),
        *
FROM
    tb_ohlcv 
ORDER BY 
    in_spacetime DESC
LIMIT 4;

SELECT 

    to_timestamp(in_spacetime),
        *
FROM
    tb_ohlcv_phemex_usdt
ORDER BY 
    in_spacetime DESC
LIMIT 4;