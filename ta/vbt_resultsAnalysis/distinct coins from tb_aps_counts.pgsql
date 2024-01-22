-- distinct coins from tb_aps_counts.pgsql
WITH cte_ AS (
SELECT 
    "vc_symbol",
    "sn_stratToUse",
    "sn_atrMultiplierTP",
    "Total Trades",
    "Total Return [%]"
FROM
    "tb_aps_231102_231219_aroonHTs_v2"
WHERE 1=1
    AND "Total Return [%]" > 7 
    -- AND "Total Return [%]" < -20
AND
    "sn_stratToUse" = 'm_360_short'
ORDER BY
    "vc_symbol"
)
SELECT 
    DISTINCt "vc_symbol"
FROM 
    cte_
ORDER BY
    "vc_symbol"
