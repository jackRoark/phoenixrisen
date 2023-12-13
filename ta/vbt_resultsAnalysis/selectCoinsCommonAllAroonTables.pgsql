-- WITH 
-- cte_0725 AS (SELECT  vc_symbol FROM "tb_aps_230725_230903_aroonHTs" WHERE "Total Return [%]" > 7.00),
-- cte_0913 AS (SELECT  vc_symbol FROM "tb_aps_230913_231102_aroonHTs" WHERE "Total Return [%]" > 7.00),
-- cte_1013 AS (SELECT  vc_symbol FROM "tb_aps_231013_231202_aroonHTs" WHERE "Total Return [%]" > 7.00)
WITH 
cte_0725 AS (SELECT  vc_symbol FROM "tb_aps_230725_230913_aroonHTs" 
                WHERE "sn_stratToUse" = 'revs_long'                
                -- WHERE "sn_stratToUse" = 'revs_short'  
                GROUP BY vc_symbol
                HAVING SUM("Total Return [%]") > 7),
cte_0903 AS (SELECT  vc_symbol FROM "tb_aps_230903_231023_aroonHTs" 
                WHERE "sn_stratToUse" = 'revs_long'                
                -- WHERE "sn_stratToUse" = 'revs_short'  
                GROUP BY vc_symbol
                HAVING SUM("Total Return [%]") > 7),
cte_1013 AS (SELECT  vc_symbol FROM "tb_aps_231013_231202_aroonHTs" 
                WHERE "sn_stratToUse" = 'revs_long'                
                -- WHERE "sn_stratToUse" = 'revs_short'  
                GROUP BY vc_symbol
                HAVING SUM("Total Return [%]") > 7),
cte_1023 AS (SELECT  vc_symbol FROM "tb_aps_231023_231212_aroonHTs" 
                WHERE "sn_stratToUse" = 'revs_long'                
                -- WHERE "sn_stratToUse" = 'revs_short' 
                GROUP BY vc_symbol
                HAVING SUM("Total Return [%]") > 7)

SELECT vc_symbol FROM cte_0725 INTERSECT
SELECT vc_symbol FROM cte_0903 INTERSECT
SELECT vc_symbol FROM cte_1013 INTERSECT
SELECT vc_symbol FROM cte_1023 
-- WHERE
-- is this working right?

ORDER BY vc_symbol
