SELECT     
     to_timestamp(in_spacetime/1000), *
FROM
    tb_ohlcv 
WHERE
    vc_coin LIKE '%PEOPLE%'
ORDER BY
    in_spacetime DESC
LIMIT 500 