SELECT
    vc_symbol, 
    TO_TIMESTAMP(MIN(in_spacetime)) as min_ts,
    TO_TIMESTAMP(MAX(in_spacetime)) as max_ts
FROM
    tb_ohlcv_phemex_usdt  
-- WHERE
--     in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-02-01 00:00:00.00-00') 
--     -- in_spacetime >= EXTRACT(EPOCH FROM  NOW() - INTERVAL '7 day')

GROUP BY
    vc_symbol    
HAVING
    MIN(in_spacetime) <= EXTRACT(EPOCH FROM (NOW() - INTERVAL '7 day')- INTERVAL '1 hour')
    AND
    MAX(in_spacetime) >= EXTRACT(EPOCH FROM  NOW()                    - INTERVAL '1 hour')
ORDER BY 
    max_ts DESC;

-- ********************************************
-- this is already the cte of turnovers.pgsql!
-- and also ohlcv\groupDate_numBarsUSDT.pgsql
-- ********************************************
