-- from groupDate_numBars.pgsql
-- coin list for klineloop -----------------------------------------------------
SELECT  DISTINCT
    vc_coin
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-11-09 00:00:00.00-00') * 1000
    -- AND 
	-- in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
    --     '2022-12-28 09:55:00.00-00') * 1000
    AND 
	vc_coin NOT IN ('100TRYB',
        'CVC',
        'BAND')
-- GROUP BY
--     vc_coin    
-- HAVING
--     60/5*24*50 <> COUNT(*) 
-- ORDER BY
--     vc_coin DESC
