

WITH 
cte_903 AS (SELECT  vc_symbol FROM tb_aps_230715_230903_aroon WHERE "Total Return [%]" > 15.00),
cte_913 AS (SELECT  vc_symbol FROM tb_aps_230725_230913_aroon WHERE "Total Return [%]" > 15.00),
cte_923 AS (SELECT  vc_symbol FROM tb_aps_230804_230923_aroon WHERE "Total Return [%]" > 15.00),
cte_003 AS (SELECT  vc_symbol FROM tb_aps_230814_231003_aroon WHERE "Total Return [%]" > 15.00),
cte_013 AS (SELECT  vc_symbol FROM tb_aps_230824_231013_aroon WHERE "Total Return [%]" > 15.00),
cte_023 AS (SELECT  vc_symbol FROM tb_aps_230903_231023_aroon WHERE "Total Return [%]" > 15.00),
cte_102 AS (SELECT  vc_symbol FROM tb_aps_230913_231102_aroon WHERE "Total Return [%]" > 15.00)

SELECT cte_903.vc_symbol, count(cte_903.vc_symbol)/7
FROM       cte_903  
INNER JOIN cte_913 ON cte_903.vc_symbol = cte_913.vc_symbol 
INNER JOIN cte_923 ON cte_903.vc_symbol = cte_923.vc_symbol 
INNER JOIN cte_003 ON cte_903.vc_symbol = cte_003.vc_symbol 
INNER JOIN cte_013 ON cte_903.vc_symbol = cte_013.vc_symbol 
INNER JOIN cte_023 ON cte_903.vc_symbol = cte_023.vc_symbol 
INNER JOIN cte_102 ON cte_903.vc_symbol = cte_102.vc_symbol 

GROUP BY
    cte_903.vc_symbol

-- is this working right?-->no, see ta\vbt_resultsAnalysis\selectCoinsCommonAllAroonTables.pgsql