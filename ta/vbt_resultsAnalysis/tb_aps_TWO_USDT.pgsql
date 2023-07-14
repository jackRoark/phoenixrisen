-- DROP TABLE "tb_allParamsStats"
SELECT 
    t_is."sn_stratToUse",
    t_is."sn_atrMultiplierTP" TP,
    t_is."sn_atrMultiplierSL" SL,
    REPLACE(t_is."vc_symbol", 'USDT', '') coin

    ,ROUND(t_is."Win Rate [%]"::DECIMAL , 1) as "%" 
    ,ROUND(t_oos."Win Rate [%]"::DECIMAL, 1) as "%"
    ,t_is."Total Trades"                     t--t1-- totalTrades
    ,t_oos."Total Trades"                    t--t2-- totalTrades
    ,ROUND(t_is."Total Return [%]"::DECIMAL , 2) as "$$.$$"
    ,ROUND(t_oos."Total Return [%]"::DECIMAL, 2) as "$$.$$_"
    ,TRUNC(t_is."Profit Factor"::DECIMAL , 2) as pf
    ,TRUNC(t_oos."Profit Factor"::DECIMAL, 2) as pf

FROM 
    tb_aps_230509_230628_usdt t_is
INNER JOIN
    -- tb_aps_230509_230628_usdt t_oos
    tb_aps_230519_230708_usdt t_oos
ON
    t_is."sn_stratToUse"      = t_oos."sn_stratToUse"
    AND
    t_is."sn_atrMultiplierTP" = t_oos."sn_atrMultiplierTP"
    AND
    t_is."sn_atrMultiplierSL" = t_oos."sn_atrMultiplierSL"
    AND
    t_is."vc_symbol"            = t_oos."vc_symbol"
WHERE
--     t_is."Total Return [%]" < t_oos."Total Return [%]" AND    
    t_is."Win Rate [%]"     >= 95.0 
    AND 
    t_oos."Win Rate [%]"     >= 95.0 
    AND
    t_is."Total Trades"     >= 4 AND
    t_is."Total Return [%]" >= 9.00 
    -- AND
    -- t_is."sn_atrMultiplierTP" >= t_is."sn_atrMultiplierSL"
    -- AND
    -- t_oos."sn_atrMultiplierTP" >= t_oos."sn_atrMultiplierSL"
    -- AND
    -- t_is."vc_symbol" = 'LUNCUSDT'
ORDER BY
    coin,  
    -- "sn_stratToUse" DESC ,
    -- t_is."sn_atrMultiplierTP" DESC, 
    -- t_is."sn_atrMultiplierSL" DESC,
    -- "Profit Factor" DESC,
    -- tp desc, sl desc 
    -- -- ,
    -- t_oos."Win Rate [%]" DESC
    t_oos."Total Return [%]" DESC
