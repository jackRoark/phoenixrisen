-- DROP TABLE "tb_allParamsStats"
SELECT 
"sn_stratToUse",
ROUND("sn_atrMultiplierTP"::DECIMAL, 2) TP,
ROUND("sn_atrMultiplierSL"::DECIMAL, 2) SL,
"vc_coin" 
-- ,TRUNC(("Total Return [%]"/"Total Trades")::DECIMAL, 2) as avgReturn
-- ,ROUND("Win Rate [%]"::DECIMAL, 1) as winrate
-- ,ROUND("Win Rate [%]"::DECIMAL-100, 1) as opposite
,CASE WHEN "Win Rate [%]" > 50 THEN '+' ELSE '-' END as opp

,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL, 1) as absWinrate

--",Start", "End", "Period", 
--,"Start Value" 
--,TRUNC("End Value"::numeric, 2) as "End Value"
-- ,TRUNC("Max Drawdown [%]"::DECIMAL, 2) as ddMax
-- ,"Max Drawdown Duration" ddDuration
,"Total Trades" tt-- totalTrades

,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL/"Total Trades", 2) as wDt--winrate Divided by trades
,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL*"Total Trades", 1) as wtt--winrate Divided by trades
,ROUND("Total Return [%]"::DECIMAL, 2) as return
-- , TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"
, to_char("Start", 'yymmdd') start
, to_char("End", 'yymmdd') end
--select distinct vc_coin 
FROM "tb_allParamsStats"
-- WHERE 
--     "Total Trades" >= 34
--     AND
--     GREATEST("Win Rate [%]", abs("Win Rate [%]"-100)) >= 66
    -- vc_coin = 'COMP'
ORDER BY
    -- "sn_stratToUse" DESC ,
    -- "Profit Factor" DESC
    -- tt DESC,
    vc_coin,
    -- absWinrate DESC,
    -- wtt DESC,
    return DESC
-- LIMIT 140
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/

/* comment this one line to work
--create *NEW* table tb_...                  as *A COPY OF* table  "tb_allParamsStats"
CREATE TABLE tb_aps_220913_230123 AS TABLE "tb_allParamsStats";
CREATE TABLE  tb_ta_220913_230123 AS TABLE "tb_tradesALL" 
SELECT * FROM "tb_allParamsStats"
SELECT * FROM "tb_tradesALL"
SELECT * FROM tb_aps_220913_230119;
SELECT * FROM tb_ta_220913_230119
DROP TABLE tb_aps_220913_230119;
DROP TABLE tb_ta_220913_230119
*/