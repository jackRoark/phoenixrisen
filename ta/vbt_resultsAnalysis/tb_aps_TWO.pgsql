-- DROP TABLE "tb_allParamsStats"
SELECT 
    t123."sn_stratToUse",
    ROUND(t123."sn_atrMultiplierTP"::DECIMAL, 2) TP,
    ROUND(t123."sn_atrMultiplierSL"::DECIMAL, 2) SL,
     t123."vc_coin" 

    ,ROUND(t123."Win Rate [%]"::DECIMAL, 1) as winrate_129
    ,ROUND(t203."Win Rate [%]"::DECIMAL, 1) as winrate_203
    ,t123."Total Trades" tt1-- totalTrades
    ,t203."Total Trades" tt2-- totalTrades
    ,ROUND(t123."Total Return [%]"::DECIMAL, 2) as return_129
    ,ROUND(t203."Total Return [%]"::DECIMAL, 2) as return_203
    ,TRUNC(t123."Profit Factor"::DECIMAL, 2) as pf_129
    ,TRUNC(t203."Profit Factor"::DECIMAL, 2) as pf_203

FROM 
    "tb_aps_220531_221022_inSample" t123
INNER JOIN
    tb_aps_221022_221127_oos t203
ON
    t123."sn_stratToUse"      = t203."sn_stratToUse"
    AND
    t123."sn_atrMultiplierTP" = t203."sn_atrMultiplierTP"
    AND
    t123."sn_atrMultiplierSL" = t203."sn_atrMultiplierSL"
    AND
    t123."vc_coin"            = t203."vc_coin"
WHERE
    t123."Total Return [%]" < t203."Total Return [%]" 
ORDER BY
    -- vc_coin,  
    -- "sn_stratToUse" DESC ,
    -- "sn_atrMultiplierTP" ASC, 
    -- "sn_atrMultiplierSL" ASC,
    -- "Profit Factor" DESC,
    -- vc_coin,
    -- tp desc, sl desc 
    -- -- ,
    -- winrate DESC,
    return_129 DESC
