SELECT 
    "sn_stratToUse",
    ROUND("sn_atrMultiplierTP"::DECIMAL, 2) TP,
    ROUND("sn_atrMultiplierSL"::DECIMAL, 2) SL,
    "vc_coin" 
    ,ROUND("Win Rate [%]"::DECIMAL, 1) as winrate
    ,"Total Trades" tt-- totalTrades
    ,ROUND("Total Return [%]"::DECIMAL, 2) as return
    , TRUNC("Profit Factor"::DECIMAL, 2) as "PF" --"Profit Factor"
    ,TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "ddMax"
    , substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int "ddDays"
    ,"Start" start
    ,substring("End" from 0 for position(' ' in "End")) end
FROM "tb_aps_221109_230301_preLive_onlyRelevantParams"
WHERE 
    -- AND "Win Rate [%]" >= 80.0 
    -- AND "Total Trades" >= 34
    -- AND "Total Return [%]" >= 70.00
    -- substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int < 20
    (
    "sn_stratToUse" = 'quad_long_gggg'  AND "sn_atrMultiplierTP" = 2 AND "sn_atrMultiplierSL" = 8 AND vc_coin= 'AXS' ) OR(
    "sn_stratToUse" = 'quad_short_grrr' AND "sn_atrMultiplierTP" = 3 AND "sn_atrMultiplierSL" = 7 AND vc_coin= 'ETC' ) OR(
    "sn_stratToUse" = 'quad_short_rrrr' AND "sn_atrMultiplierTP" = 2 AND "sn_atrMultiplierSL" = 5 AND vc_coin= 'KAVA') OR(
    "sn_stratToUse" = 'quad_short_rrrr' AND "sn_atrMultiplierTP" = 2 AND "sn_atrMultiplierSL" = 7 AND vc_coin= 'FIL' ) OR(
    "sn_stratToUse" = 'quad_short_rrrr' AND "sn_atrMultiplierTP" = 2 AND "sn_atrMultiplierSL" = 7 AND vc_coin= 'KAVA') OR(
    "sn_stratToUse" = 'quad_short_rrrr' AND "sn_atrMultiplierTP" = 3 AND "sn_atrMultiplierSL" = 4 AND vc_coin= 'KAVA') OR(
    "sn_stratToUse" = 'quad_short_rrrr' AND "sn_atrMultiplierTP" = 8 AND "sn_atrMultiplierSL" = 8 AND vc_coin= 'COMP') OR(
    "sn_stratToUse" = 'quad_short_rrrr' AND "sn_atrMultiplierTP" = 4 AND "sn_atrMultiplierSL" = 6 AND vc_coin= 'COMP') OR(
    "sn_stratToUse" = 'trio_short_rrr'  AND "sn_atrMultiplierTP" = 2 AND "sn_atrMultiplierSL" = 7 AND vc_coin= 'ZEC' ) OR(
    "sn_stratToUse" = 'trio_short_rrr'  AND "sn_atrMultiplierTP" = 2 AND "sn_atrMultiplierSL" = 6 AND vc_coin= 'CRV' )        

ORDER BY
    winrate DESC,
    return DESC
