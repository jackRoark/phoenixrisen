SELECT 
-- to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE
    (
    vc_coin = 'INJ' 
    -- OR 
    -- vc_coin = 'XRP' OR
    -- vc_coin = 'ADA' OR
    -- vc_coin = 'AVAX' OR
    -- vc_coin = 'DAO' OR
    -- vc_coin = 'SOL' OR
    -- vc_coin = 'XLM'
     )
AND 
    -- oldest date common to all coins (coinsStartDates.pgsql)
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-05-30 09:15:00.00-00') * 1000
AND 
    -- most recent date common to all coins (groupDate.pgsql)
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-05-30 09:15:00.00-00') * 1000
        '2022-09-09 15:00:00.00-00') * 1000
ORDER BY
    in_spacetime desc

-- don't forget to turn this fucker off:
-- LIMIT 10000
-- and also extra date in SELECT
;