SELECT 
to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv_TEST
WHERE(
    -- vc_coin = 'BTC' )
    vc_coin = 'btc' )
-- AND 
	-- in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
    --     '2022-08-08 18:00:00.00-00') * 1000
-- AND 
-- -- 	in_spacetime < EXTRACT(EPOCH FROM TIMESTAMP 
-- --         '2022-09-02 20:38:40.12-08') * 1000
--     -- dp_close = 20180.5
--     dp_close = 1.5500
--  dp_open  = 1.619 AND  -- 20209.5
--  dp_high  = 1.621 AND  -- 20245.0
--  dp_low   = 1.618 AND  -- 20209.5
--  dp_close = 1.620      -- 20241.5
ORDER BY
    in_spacetime ASC
-- LIMIT 100 
;




