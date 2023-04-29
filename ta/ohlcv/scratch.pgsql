SELECT
    to_timestamp(in_spacetime),
    *
FROM --DROP TABLE
    tb_ohlcv_phemex_usdt 
WHERE
    vc_symbol = 'BTCUSDT'
ORDER BY 
    in_spacetime ASC
LIMIT 10000

-- SELECT COUNT (*) from tb_ohlcv_phemex_usdt

-- from=1682546400 Wed Apr 26 2023 22:00:00 GMT+0000
--  &to=1682846400 Sun Apr 30 2023 09:20:00 GMT+0000