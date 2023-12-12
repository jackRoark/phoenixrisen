SELECT  vc_symbol 
    ,SUM("Total Return [%]") returnsum
    ,SUM("Total Trades") ttsum
    ,SUM("Total Return [%]")/SUM("Total Trades") AS avgt
FROM 
    -- tb_aps_230715_230903_aroon  
    "tb_aps_231013_231202_aroonHTs"
WHERE 
     "sn_stratToUse" = 'revs_long'
    --  OR
    --  "sn_stratToUse" = 'revs_short' 
GROUP BY vc_symbol
HAVING
    SUM("Total Return [%]") > 10
ORDER BY vc_symbol
;
SELECT  vc_symbol, 
    SUM("Total Return [%]"), 
    SUM("Total Trades") ttsum , 
    SUM("Total Return [%]")/SUM("Total Trades") AS avgt
FROM "tb_aps_231013_231202_aroonHTs" 
WHERE 
--      "sn_stratToUse" = 'revs_long'
     "sn_stratToUse" = 'revs_short' 
GROUP BY vc_symbol
HAVING
    SUM("Total Return [%]") > 10
ORDER BY vc_symbol