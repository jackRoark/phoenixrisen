-- use this along side mean_max_min_TT.pgsql for the graph
SELECT 
    -- ROUND(      AVG(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_avg,
    -- ROUND(      MAX(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_max,
    -- ROUND(      MIN(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_min,
    ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as tt_min,
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as tt_mode,
    ROUND(      MAX("Total Trades")/2::DECIMAL, 1)                      as "tt_maxDividedByTwo",
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 1)  as tt_avg,
    ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 1)  as "tt_maxMinusMean",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 1) as "tt_avgAvgMax",
    ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 1) as "tt_maxMinusMode", 
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 1) as tt_max 
    -- median = middle value in list-->no function exists
FROM 
    "tb_aps_230509_230628_usdt"
;
SELECT 
    -- ROUND(      AVG(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_avg,
    -- ROUND(      MAX(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_max,
    -- ROUND(      MIN(       GREATEST("Win Rate [%]", abs("Win Rate [%]"-100))      )::DECIMAL, 1) as absWinrate_min,
    ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as tt_min,
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as tt_mode,
    ROUND(      MAX("Total Trades")/2::DECIMAL, 1)                      as "tt_maxDividedByTwo",
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 1)  as tt_avg,
    ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 1)  as "tt_maxMinusMean",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 1) as "tt_avgAvgMax",
    ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 1) as "tt_maxMinusMode", 
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 1) as tt_max
    -- median = middle value in list-->no function exists
FROM "tb_aps_230509_230628_usdt"
WHERE
    Left("sn_stratToUse", 5) = 'quad_'
    