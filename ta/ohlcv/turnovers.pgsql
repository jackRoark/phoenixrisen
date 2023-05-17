SELECT now();

WITH cte_turnovers as (

    SELECT 
        vc_symbol
        ,dp_volume
        ,dp_turnover

    FROM
        public.tb_ohlcv_phemex_usdt  
    WHERE
        -- in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-05-15 00:00:00.00-00') 
        in_spacetime >= EXTRACT(EPOCH FROM (NOW() - INTERVAL '1 day')- INTERVAL '15 minutes')

    AND 
        -- in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-05-16 00:00:00.00-00') 
        in_spacetime <= EXTRACT(EPOCH FROM  NOW() - INTERVAL '15 minutes')
)

SELECT
    vc_symbol 
    ,to_char(SUM(dp_turnover)/7, '999,999,999,999') as turnover24 --/28  
    ,to_char(SUM(dp_volume)  /7, '999,999,999,999') as volume24   --/28
    ,to_char(SUM(dp_turnover)  , '999,999,999,999') as turnover_week --/28  
    ,to_char(SUM(dp_volume)    , '999,999,999,999') as volume_week   --/28
FROM
    cte_turnovers
GROUP BY
    vc_symbol
ORDER BY
    turnover_week  DESC
LIMIT 1000  
;

SELECT now();
