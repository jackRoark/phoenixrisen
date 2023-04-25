SELECT 
to_timestamp(in_spacetime/1000),
    *
FROM --DELETE FROM 
    tb_ohlcv_kucoinfutures 
WHERE
    -- (
    -- vc_coin = 'XRP' 
    -- OR 
    -- vc_coin = 'ADA' OR
    -- vc_coin = 'ETH'
    --  OR
    -- vc_coin = 'AVAX' OR
    -- vc_coin = 'MATIC' 
    -- OR
    -- vc_coin = 'XLM' OR
    -- vc_coin = 'SOL'
--      )
-- AND 
    -- oldest date common to all coins (coinsStartDates.pgsql)
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-05-30 09:15:00.00-00') * 1000
        '2023-03-31 09:20:00.00-00') * 1000
AND 
    -- most recent date common to all coins (groupDate.pgsql)
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-09-20 13:55:00.00-00') * 1000
        '2023-04-20 23:05:00.00-00') * 1000
ORDER BY
    in_spacetime  DESC

-- don't forget to turn this fucker off:
LIMIT 10000
-- and also extra date in SELECT
;