SELECT 
"vc_symbol" 
,"sn_stratToUse"
,ROUND("sn_atrMultiplierTP"::DECIMAL, 2)       TP
,ROUND("sn_atrMultiplierSL"::DECIMAL, 2)       SL
,ROUND("Win Rate [%]"::DECIMAL, 1)         as winrate
,"Total Trades"                                tt-- totalTrades
,ROUND("Total Return [%]"::DECIMAL, 2)     as return
, TRUNC("Profit Factor"::DECIMAL, 2)       as "Profit Factor"
,TRUNC("Max Drawdown [%]"::DECIMAL, 2)     as "ddMax"
, substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration")) "ddDays"
 ,"Start"                                                                                  start
,substring("End" from 0 for position(' ' in "End"))                                       end
-- FROM "tb_aps_230715_230903_aroon"
-- FROM "tb_aps_230913_231102_aroon"
-- FROM "tb_aps_230715_230903_aroonHTs"
FROM "tb_aps_230913_231102_aroonHTs"

WHERE 
    1 =1
    -- AND "sn_atrMultiplierTP" >= 5  
    -- AND "sn_atrMultiplierSL" >= 2
-- --     -- "sn_atrMultiplierTP" > "sn_atrMultiplierSL"  AND
    -- AND "Win Rate [%]"     >= 67.0 
    -- "Total Trades"     > 30    AND 
    -- AND "Total Return [%]" > 15.00
-- -- WHERE
    -- AND RIGHT("sn_stratToUse", 4) = 'long' 
    -- AND RIGHT("sn_stratToUse", 5) = 'short' --3952
    -- AND LEFT("sn_stratToUse", 4) = 'cont' 
    -- AND "sn_stratToUse" = 'revs_short' -- $3176
    -- AND "sn_stratToUse" = 'cont_short' -- $775
    AND "sn_stratToUse" = 'revs_long' -- $3176
    -- AND "sn_stratToUse" = 'cont_long' -- $775
  AND vc_symbol = 'WOOUSDT'
ORDER BY
    -- winrate DESC,
    -- return DESC
    vc_symbol, "sn_stratToUse", TP DESC, SL-- LIMIT 15
    -- vc_symbol, "sn_stratToUse", return
    -- vc_symbol, return DESC, "sn_stratToUse"
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/

