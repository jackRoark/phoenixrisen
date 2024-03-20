SELECT 
to_timestamp(in_spacetime),
    *
FROM 
    tb_ohlcv_phemex_usdt 
-- WHERE
--     -- oldest date common to all coins (coinsStartDates.pgsql)
-- 	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
--         '2023-04-25 00:00:00.00-00')
-- AND 
--     -- most recent date common to all coins (groupDate.pgsql)
-- 	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
--         '2023-04-28 23:05:00.00-00') 
WHERE
    vc_symbol = 'WIFUSDT'
ORDER BY
    -- in_spacetime  DESC
    dp_turnover  DESC

-- don't forget to turn this fucker off:
LIMIT 10
-- and also extra date in SELECT
;

-- SELECT COUNT (*) from tb_ohlcv_phemex_usdt;