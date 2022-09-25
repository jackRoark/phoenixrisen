-- DROP TABLE "tb_allParamsStats"
SELECT --"index", 
-- "sn_stochCrossee", "sn_rsiCrossee", 
"sn_macdOption",
"vc_coin", 
ROUND("Total Return [%]"::DECIMAL, 2) as "Total Return [%]", 
ROUND("Win Rate [%]"::DECIMAL, 2) as "Win Rate [%]",  
--"Start", "End", "Period", 
"Start Value", 
TRUNC("End Value"::numeric, 2) as "End Value", 
TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "Max Drawdown [%]",
"Max Drawdown Duration", "Total Trades"
, TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"
FROM "tb_allParamsStats"
ORDER BY
    -- "sn_deltaPercent",	"sn_emaFastLen",	"vc_coin"
    -- "Max Drawdown Duration" DESC
    -- "Win Rate [%]" DESC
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