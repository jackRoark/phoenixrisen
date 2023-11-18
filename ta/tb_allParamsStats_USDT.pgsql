SELECT 
"sn_stratToUse",
ROUND("sn_atrMultiplierTP"::DECIMAL, 2)       TP,
ROUND("sn_atrMultiplierSL"::DECIMAL, 2)       SL,
"vc_symbol" 
,ROUND("Win Rate [%]"::DECIMAL, 1)         as winrate
,"Total Trades"                                tt-- totalTrades
,ROUND("Total Return [%]"::DECIMAL, 2)     as return
, TRUNC("Profit Factor"::DECIMAL, 2)       as "Profit Factor"
,TRUNC("Max Drawdown [%]"::DECIMAL, 2)     as "ddMax"
, substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration")) "ddDays"
 ,"Start"                                                                                  start
,substring("End" from 0 for position(' ' in "End"))                                       end
FROM tb_aps_230715_230903_aroon


WHERE 
    1 =1
    -- "sn_atrMultiplierTP" = 8 AND  
    -- "sn_atrMultiplierSL" = 2 AND
-- --     -- "sn_atrMultiplierTP" > "sn_atrMultiplierSL"  AND
    -- AND "Win Rate [%]"     >= 67.0 
    -- "Total Trades"     > 30    AND 
    -- "Total Return [%]" > 30.00 AND
-- -- WHERE
    -- Left("sn_stratToUse", 5) = 'trio_' AND
--   vc_symbol = 'WOOUSDT'
ORDER BY
    -- winrate DESC,
    -- return DESC
    vc_symbol, "sn_stratToUse", TP DESC, SL-- LIMIT 15
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/

