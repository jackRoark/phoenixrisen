SELECT 
to_timestamp(in_spacetime/1000),
    vc_coin
FROM
    tb_ohlcv 
WHERE 
    vc_coin = 'people'
    OR
    vc_coin = 'sushi'
ORDER BY
    vc_coin    



