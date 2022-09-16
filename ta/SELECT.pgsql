SELECT 
-- to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE
    (
    -- vc_coin = '1000000NFT' 
    -- OR 
--     vc_coin = 'XMR' OR
    vc_coin = 'ZEN'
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
-- LIMIT 10001
-- and also extra date in SELECT
;