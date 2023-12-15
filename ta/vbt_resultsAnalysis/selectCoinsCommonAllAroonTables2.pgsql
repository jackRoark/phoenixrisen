SELECT  vc_symbol 
    ,SUM("Total Return [%]") returnsum
    ,SUM("Total Trades") ttsum
    ,SUM("Total Return [%]")/SUM("Total Trades") AS avgt
FROM 
    -- tb_aps_230715_230903_aroon  
    "tb_aps_230725_230913_aroonHTs"
WHERE 
     "sn_stratToUse" = 'revs_long'
    --  OR
    --  "sn_stratToUse" = 'revs_short' 
GROUP BY vc_symbol
HAVING
    SUM("Total Return [%]") > 7 --10/7 973/1043, 0.71/0.62
ORDER BY vc_symbol
;
SELECT  vc_symbol, 
    SUM("Total Return [%]"), 
    SUM("Total Trades") , 
    SUM("Total Return [%]")/SUM("Total Trades") AS avgt
FROM "tb_aps_230725_230913_aroonHTs" 
WHERE 
--      "sn_stratToUse" = 'revs_long'
     "sn_stratToUse" = 'revs_short' 
GROUP BY vc_symbol
HAVING
    SUM("Total Return [%]") > 7 --10/7 2597/2644, 1.31/1.26
ORDER BY vc_symbol