-- DROP TABLE "tb_allParamsStats"
SELECT --"index", 
-- "sn_stochCrossee",-- "sn_rsiCrossee", 
-- "sn_macdOption",
-- "sn_fanXfromY", "sn_deltaMa",
"sn_rsiWindow"     wind, 
"sn_rsiBoundary"   bound,
"sn_atrMultiplierTP" atr_tp,
"sn_atrMultiplierSL" atr_sl,
"Start",
"vc_coin" 
,ROUND("Total Return [%]"::DECIMAL, 2) as return
,TRUNC(("Total Return [%]"/"Total Trades")::DECIMAL, 2) as avgReturn
,ROUND("Win Rate [%]"::DECIMAL, 2) as winrate
--",Start", "End", "Period", 
--,"Start Value" 
--,TRUNC("End Value"::numeric, 2) as "End Value"
--TRUNC("Max Drawdown [%]"::DECIMAL, 2) as drawdown, 
--"Max Drawdown Duration" drawdown, 
,"Total Trades" totalTrades
, TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"
,"End"
FROM "tb_allParamsStats"
ORDER by
--"sn_atrMultiplier"
    -- "sn_fanXfromY", "sn_deltaMa", "vc_coin"
--     "vc_coin"
    -- "Total Return [%]" DESC, "sn_stochCrossee"-- , "sn_rsiCrossee"
    -- "Max Drawdown Duration" DESC
--     "Win Rate [%]" DESC
    "Total Return [%]" DESC 
    -- "Profit Factor" DESC
-- LIMIT 140
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/
--    select sum("Total Return [%]") from "tb_allParamsStats"
     