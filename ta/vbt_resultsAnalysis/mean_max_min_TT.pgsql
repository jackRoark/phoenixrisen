-- use this along side mean_max_min_TT.pgsql for the graph
-- since quads occur less frequently than trios, do them separately
-- then again for oos
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv trio only inSample vvvvvvvvvvvv    
SELECT 'trio inSample' as "trio inSample",
    -- ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as tt_min,
    -- ROUND(      MAX("Total Trades")/2::DECIMAL, 1)                      as "tt_maxDividedByTwo",
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as tt_mode,
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 0)  as tt_avg,
    -- ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 0)  as "tt_maxMinusMean",
    -- ROUND(     (AVG(mode()      WITHIN GROUP (ORDER BY "Total Trades"))+MAX("Total Trades"))/2::DECIMAL, 0) as "tt_avgModeMax",
    ROUND(     (( mode()      WITHIN GROUP (ORDER BY "Total Trades")+MAX("Total Trades"))/2)::DECIMAL, 0) as "tt_avgModeMax",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 0) as "tt_avgAvgMax",
    -- ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 0) as "tt_maxMinusMode", 
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 0) as tt_max
    -- median = middle value in list-->no function exists
FROM 
    "tb_aps_220811_230102_inSample"
WHERE
    Left("sn_stratToUse", 5) = 'trio_'
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv quad only inSample vvvvvvvvvvvv    
;SELECT 'quad inSample' as "quad inSample",
    -- ROUND(      MIN("Total Trades"                       )::DECIMAL, 0) as tt_min,
    -- ROUND(      MAX("Total Trades")/2::DECIMAL, 0)                      as "tt_maxDividedByTwo",
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as tt_mode,
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 0)  as tt_avg,
    -- ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 0)  as "tt_maxMinusMean",
    -- ROUND(     (AVG(mode()      WITHIN GROUP (ORDER BY "Total Trades"))+MAX("Total Trades"))/2::DECIMAL, 0) as "tt_avgModeMax",
    ROUND(     (( mode()      WITHIN GROUP (ORDER BY "Total Trades")+MAX("Total Trades"))/2)::DECIMAL, 0) as "tt_avgModeMax",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 0) as "tt_avgAvgMax",
    -- ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 0) as "tt_maxMinusMode", 
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 0) as tt_max
FROM "tb_aps_220811_230102_inSample"
WHERE
    Left("sn_stratToUse", 5) = 'quad_'
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv trio only OOS vvvvvvvvvvvv   
;SELECT 'trio oos' as "trio oos",
    ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as tt_min,
    ROUND(      MAX("Total Trades")/2::DECIMAL, 1)                      as "tt_maxDividedByTwo",
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as tt_mode,
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 1)  as tt_avg,
    ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 1)  as "tt_maxMinusMean",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 1) as "tt_avgAvgMax",
    ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 1) as "tt_maxMinusMode", 
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 1) as tt_max
FROM "tb_aps_221022_221127_oos"
WHERE
    Left("sn_stratToUse", 5) = 'trio_'
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv quad only OOS vvvvvvvvvvvv    
;SELECT 'quad oos' as "quad oos",
    ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as tt_min,
    ROUND(      MAX("Total Trades")/2::DECIMAL, 1)                      as "tt_maxDividedByTwo",
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as tt_mode,
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 1)  as tt_avg,
    ROUND(      MAX("Total Trades") - AVG("Total Trades")::DECIMAL, 1)  as "tt_maxMinusMean",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 1) as "tt_avgAvgMax",
    ROUND(      MAX("Total Trades") - mode()   WITHIN GROUP (ORDER BY "Total Trades")::DECIMAL, 1) as "tt_maxMinusMode", 
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 1) as tt_max
FROM "tb_aps_221022_221127_oos"
WHERE
    Left("sn_stratToUse", 5) = 'quad_'
    