SELECT 
    t_3."sn_stratToUse",
    t_3."sn_atrMultiplierTP" TP,
    t_3."sn_atrMultiplierSL" SL,
    REPLACE(t_3."vc_symbol", 'USDT', '') coin

    ,ROUND(t_3."Win Rate [%]"::DECIMAL , 1) as "%" 
    ,t_3."Total Trades"                     t--t1-- totalTrades
    ,ROUND(t_3."Total Return [%]"::DECIMAL , 2) as "$$.$$"
    ,TRUNC(t_3."Profit Factor"::DECIMAL , 2) as pf

FROM 
    tb_aps_230519_230701_usdt t_3
ORDER BY
    "$$.$$" DESC