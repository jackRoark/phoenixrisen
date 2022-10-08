
SELECT     
    -- *
    index, in_spacetime, vc_coin, dp_close
FROM
    "tb_ohlc_init"
WHERE
    index > 2334
    -- dp_close = 6.984
    -- in_spacetime = '2022-09-17 02:35:00'
ORDER BY
    index 