
SELECT 
    * 
FROM 
    tb_link
WHERE
    in_spacetime > 1659878496
ORDER BY 
    in_spacetime DESC
GO

select 
    in_spacetime, vc_coin, dp_close, to_timestamp(in_spacetime/1000)  from tb_ohlcv where vc_coin = 'BTC' order by in_spacetime limit 50 g