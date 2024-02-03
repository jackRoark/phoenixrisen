-- -- which COINS (grouped) have the highest returns
-- -- (with TP of 5 only)
-- SELECT
--     "vc_symbol" ,
--     AVG("Total Return [%]") return_avg,
--     SUM("Total Return [%]") return_sum
--     ,AVG("Win Rate [%]") winrate_avg
-- FROM
--     "tb_aps_231202_240121_aroonHTs_v2"
-- WHERE 1=1
--     -- AND "Total Return [%]" > 0
--     -- AND "Total Return [%]" < -5
--     AND "sn_atrMultiplierTP" = 5   -- ||||
-- GROUP BY
--     "vc_symbol"
-- HAVING
--     SUM("Total Return [%]") > 0
--     -- AND SUM("Win Rate [%]") >= 30 
-- ORDER BY
--     -- SUBSTRING("sn_stratToUse", 3, 3),
--     -- stratToUse, 
--     -- return_sum DESC
--     -- winrate_avg DESC
--     vc_symbol
    
    
------for import:---------------------------------------------------------------
SELECT
    concat('PHEMEX:', REPLACE("vc_symbol", 'u', ''), '.P')
FROM
    "tb_aps_231202_240121_aroonHTs_v2"
WHERE 
    "sn_atrMultiplierTP" = 5   -- ||||
GROUP BY
    "vc_symbol"
HAVING
    SUM("Total Return [%]") > 0
ORDER BY
    vc_symbol