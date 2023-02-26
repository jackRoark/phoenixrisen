-- DROP TABLE "tb_allParamsStats"
SELECT 
    t_is."sn_stratToUse",
    ROUND(t_is."sn_atrMultiplierTP"::DECIMAL, 2) TP,
    ROUND(t_is."sn_atrMultiplierSL"::DECIMAL, 2) SL,
     t_is."vc_coin" 

    ,ROUND(t_is."Win Rate [%]"::DECIMAL, 1) as winrate_129
    ,ROUND(t_oos."Win Rate [%]"::DECIMAL, 1) as winrate_203
    ,t_is."Total Trades" tt1-- totalTrades
    ,t_oos."Total Trades" tt2-- totalTrades
    ,ROUND(t_is."Total Return [%]"::DECIMAL, 2) as return_129
    ,ROUND(t_oos."Total Return [%]"::DECIMAL, 2) as return_203
    ,TRUNC(t_is."Profit Factor"::DECIMAL, 2) as pf_129
    ,TRUNC(t_oos."Profit Factor"::DECIMAL, 2) as pf_203

FROM 
    "tb_aps_220531_221022_inSample" t_is
INNER JOIN
    tb_aps_221022_221127_oos t_oos
ON
    t_is."sn_stratToUse"      = t_oos."sn_stratToUse"
    AND
    t_is."sn_atrMultiplierTP" = t_oos."sn_atrMultiplierTP"
    AND
    t_is."sn_atrMultiplierSL" = t_oos."sn_atrMultiplierSL"
    AND
    t_is."vc_coin"            = t_oos."vc_coin"
WHERE
    -- t_is."Total Return [%]" < t_oos."Total Return [%]" 
    
    t_is."Win Rate [%]"     >= 80.0 AND
    t_is."Total Trades"     >= 30 AND
    t_is."Total Return [%]" >= 33.00
ORDER BY
    -- vc_coin,  
    -- "sn_stratToUse" DESC ,
    -- "sn_atrMultiplierTP" ASC, 
    -- "sn_atrMultiplierSL" ASC,
    -- "Profit Factor" DESC,
    -- vc_coin,
    -- tp desc, sl desc 
    -- -- ,
    t_oos."Win Rate [%]" DESC
    -- return_129 DESC
