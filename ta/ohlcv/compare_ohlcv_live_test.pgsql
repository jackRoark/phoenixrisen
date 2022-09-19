SELECT
    to_timestamp(tbo.in_spacetime/1000),
    tbo.vc_coin,
    tbo.dp_open ,
    tbo.dp_high ,
    tbo.dp_low  ,
    tbo.dp_close, 
    
    tbo2.dp_open ,
    tbo2.dp_high ,
    tbo2.dp_low  ,
    tbo2.dp_close    
FROM
    tb_ohlcv tbo
INNER JOIN
    tb_ohlcv_TEST tbo2
ON
    tbo.in_spacetime = tbo2.in_spacetime
    AND
    tbo.vc_coin = tbo2.vc_coin
LIMIT
    100


  