-- renaming from tb_aps_220531_230203.pgsql to tb_aps_220531_221022_inSample.pgsql
SELECT 
"sn_stratToUse",
ROUND("sn_atrMultiplierTP"::DECIMAL, 2) TP,
ROUND("sn_atrMultiplierSL"::DECIMAL, 2) SL,
"vc_coin" 
-- ,TRUNC(("Total Return [%]"/"Total Trades")::DECIMAL, 2) as avgReturn
,ROUND("Win Rate [%]"::DECIMAL, 1) as winrate
-- ,ROUND("Win Rate [%]"::DECIMAL-100, 1) as opposite
-- ,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL, 1) as absWinrate

--",Start", "End", "Period", 
--,"Start Value" 
--,TRUNC("End Value"::numeric, 2) as "End Value"

-- ,"Max Drawdown Duration" "ddDays"
,"Total Trades" tt-- totalTrades

-- ,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL/"Total Trades", 2) as wDt--winrate Divided by trades
-- ,ROUND(GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))::DECIMAL*"Total Trades", 1) as "wTt"--winrate TIMES trades

,ROUND("Total Return [%]"::DECIMAL, 2) as return
-- ,CASE WHEN "Total Return [%]" > 0 THEN '+' ELSE '-' END as opp
-- ,ROUND(abs("Total Return [%]")::DECIMAL, 2) as absReturn

, TRUNC("Profit Factor"::DECIMAL, 2) as "PF" --"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"

,TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "ddMax"
, substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int "ddDays"

 ,"Start" start
,substring("End" from 0 for position(' ' in "End")) end
-- , ("End" - "Start") numDays_interval
-- , EXTRACT(epoch FROM ("End" - "Start")/86400) numDays_int
-- , EXTRACT(epoch FROM ("End" - "Start")/86400/7) numWeeks_int
-- , EXTRACT(epoch FROM ("End" - "Start")/86400/30) numMonths_int
-- , EXTRACT(epoch FROM ("End" - "Start"))/86400 / 4.5 "tradeEveryNdays"
-- , "Period"
-- , substring("Period" from 0 for position(' ' in "Period")) days
-- , substring("Period" from 0 for position(' ' in "Period"))::int / "Total Trades" "tradeEveryNdays"
--select distinct vc_coin 
-- FROM "tb_allParamsStats"
FROM "tb_aps_220531_221022_inSample"
WHERE 
--     "sn_atrMultiplierTP" = 2 AND  
--     "sn_atrMultiplierSL" = 8 AND
    -- "sn_atrMultiplierTP" > "sn_atrMultiplierSL"  AND

    "Win Rate [%]"     >= 80.0 AND
    "Total Trades"     >= 30 AND
    "Total Return [%]" >= 33.00
    -- substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int < 20
    
-- -- WHERE
--     Left("sn_stratToUse", 5) = 'quad_'
--     AND
--   vc_coin = 'KAVA'
ORDER BY
    -- vc_coin, 
    -- "sn_stratToUse" DESC ,
    -- "sn_atrMultiplierTP" DESC, 
    -- "sn_atrMultiplierSL" DESC,
    -- -- "Profit Factor" DESC,
    -- -- vc_coin,
    -- -- tp desc, sl desc 
    -- -- -- ,
    winrate DESC
    -- "ddDays" ,
    -- "ddMax" 
    -- return DESC
    -- -- "tradeEveryNdays"
    -- tt DESC
-- LIMIT 140
/*
SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/

/*
-- copied to "test_created_tables.pgsql"
--create *NEW* table tb_...       as *A COPY OF* table "tb_allParamsStats"
CREATE TABLE tb_aps_220913_221109 AS TABLE "tb_allParamsStats";
CREATE TABLE  tb_ta_220913_221109 AS TABLE "tb_tradesALL" ;
SELECT "index",
"sn_stratToUse",
"sn_atrMultiplierTP",
"sn_atrMultiplierSL" FROM "tb_allParamsStats" LIMIT 5;
SELECT * FROM "tb_tradesALL"      LIMIT 5;
SELECT * FROM  tb_aps_220913_221109 LIMIT 5;
SELECT * FROM   tb_ta_220913_221109 LIMIT 5;
DROP TABLE tb_aps_220913_230119;
DROP TABLE tb_ta_220913_230123
*/


;
SELECT "sn_stratToUse", COUNT("sn_stratToUse") as numOcc
FROM "tb_aps_220531_221022_inSample"
WHERE
    "Win Rate [%]"     >= 80.0 AND
    "Total Trades"     >= 30 AND
    "Total Return [%]" >= 43.00
GROUP BY "sn_stratToUse"
ORDER BY numOcc DESC
;
SELECT COUNT(*) FROM "tb_aps_220531_221022_inSample"
 