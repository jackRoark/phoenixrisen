-- DROP TABLE "tb_allParamsStats"
SELECT 
"sn_stratToUse",
"vc_coin" 
-- ,ROUND("Total Return [%]"::DECIMAL, 1) as return
-- ,TRUNC(("Total Return [%]"/"Total Trades")::DECIMAL, 2) as avgReturn
-- ,ROUND("Win Rate [%]"::DECIMAL, 1) as winrate
-- ,ROUND("Win Rate [%]"::DECIMAL-100, 1) as opposite
,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL, 1) as absWinrate

--",Start", "End", "Period", 
--,"Start Value" 
--,TRUNC("End Value"::numeric, 2) as "End Value"
--TRUNC("Max Drawdown [%]"::DECIMAL, 2) as drawdown, 
--"Max Drawdown Duration" drawdown, 
,"Total Trades" totalTrades

,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL/"Total Trades", 1) as wDt
-- , TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"
, "Start"
,"End"
FROM "tb_allParamsStats"
WHERE 
    "Total Trades" >= 7
    AND
    GREATEST("Win Rate [%]", abs("Win Rate [%]"-100)) >= 66
ORDER by
    -- "sn_stratToUse" DESC ,
    -- "Profit Factor" DESC
    absWinrate asc
    ,
    totalTrades DESC
-- LIMIT 140
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/
