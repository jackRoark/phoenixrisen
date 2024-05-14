WITH cte_turnovers as (

    SELECT 
        vc_symbol
        ,dp_volume
        ,dp_turnover

    FROM
        public.tb_ohlcv_phemex_usdt  
    WHERE
        in_spacetime >= EXTRACT(EPOCH FROM (NOW() - INTERVAL '1 day'))
),

cte_top_turnovers as (
SELECT
    vc_symbol 
    ,to_char(SUM(dp_turnover)   , '    999,999,999,999') as turnover_month --/28  
    ,to_char(SUM(dp_volume)     , '999,999,999,999,999') as volume_month   --/28
FROM
    cte_turnovers
GROUP BY
    vc_symbol
-- HAVING
--     -- SUM(dp_turnover)/30 > 1000000
--     SUM(dp_turnover)       > 1000000 -- 1_000_000
ORDER BY
    turnover_month  DESC
LIMIT 1000  
)

SELECT
    --for tradingview watchlist import
    -- REPLACE(CONCAT('PHEMEX:', vc_symbol, '.P'), ':u', ':') AS allPhemex_240505
    -- for aroon_5_200_v4.pine
    REPLACE(CONCAT('f_checkThisCoin("PHEMEX:', vc_symbol, '.P")'), ':u', ':') AS allPhemex_240505
    -- *
FROM
    cte_top_turnovers
;

-- PHEMEX:PAXGUSDT.P was last and I deleted it
