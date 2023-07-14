-- DEPRECATED
-- starting date for update
-- delete incomplete day and make that the start date
-- I found which date near the end still had 129 results->what?!

--is delete still needed now that there's a constraint on the table?
SELECT 
    to_timestamp(in_spacetime/1000),
    *
FROM 
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-08-08 18:55:00.00-00') * 1000
        '2023-08-08 18:55:00.00-00') * 1000
ORDER BY
    in_spacetime DESC
LIMIT 2 

;


DELETE FROM --safetyIsOn
    tb_ohlcv WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-04-01 00:00:00.00-00') * 1000
    AND vc_coin = 'ETH'