with cte_turnovers as (

    SELECT 
        vc_symbol
        ,dp_volume
        ,dp_turnover

    FROM
        public.tb_ohlcv_phemex_usdt  
    WHERE
        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
            '2023-04-28 15:55:00.00-00') 
    AND 
        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
            '2023-04-29 20:55:00.00-00') 
)

SELECT
    vc_symbol 
    ,to_char(SUM(dp_turnover), '999,999,999,999') as turnover24 --/28  
    ,to_char(SUM(dp_volume)  , '999,999,999,999') as volume24   --/28
FROM
    cte_turnovers
GROUP BY
    vc_symbol
ORDER BY
    turnover24  DESC
LIMIT 1000
;
230515_101316