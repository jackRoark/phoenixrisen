-- DROP TABLE "tb_allParamsStats"
SELECT 
-- "sn_stratToUse",
-- ROUND("sn_atrMultiplierTP"::DECIMAL, 2) TP,
-- ROUND("sn_atrMultiplierSL"::DECIMAL, 2) SL,
-- "vc_coin" 



ROUND(      AVG(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_avg,
ROUND(      MAX(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_max,
ROUND(      MIN(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_min,
ROUND(      AVG(       "Total Trades"      )::DECIMAL, 1) as tt_avg,
ROUND(      MAX(       "Total Trades"      )::DECIMAL, 1) as tt_max,
ROUND(      MIN(       "Total Trades"      )::DECIMAL, 1) as tt_min,

mode()   WITHIN GROUP (ORDER BY "Total Trades")                                              AS tt_mode,
-- median = middle value in list
ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 1) as tt_maxMinusMean,
ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 1) as tt_maxMinusMode, 
ROUND(      MAX("Total Trades")/2::DECIMAL, 1) as tt_maxDividedByTwo

-- ROUND(      max(EXTRACT(epoch FROM ("Start" - "End")/86400)))       as numDays_int,
-- ROUND(      max(EXTRACT(epoch FROM ("Start" - "End")/86400)) / 4.5) as tradeEveryNdays

FROM "tb_allParamsStats"

-- GROUP BY


-- ORDER BY
--     -- "sn_stratToUse" DESC ,
--     -- "Profit Factor" DESC
--     -- vc_coin,
--     -- -- absWinrate DESC,
--     -- -- wtt DESC,
--     -- tt DESC,
--     return DESC
-- SELECT mode() WITHIN GROUP (ORDER BY "Total Trades") AS modal_value
-- FROM "tb_allParamsStats"