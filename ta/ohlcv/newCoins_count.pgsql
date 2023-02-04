SELECT
    -- to_timestamp(in_spacetime/1000) ts,
    vc_coin ,
	COUNT(vc_coin) as numBars
FROM tb_ohlcv
GROUP BY vc_coin --, in_spacetime
HAVING ( COUNT(vc_coin) < 40000 )
ORDER BY vc_coin