-- use this along side mean_max_min_TT.pgsql for the graph
-- since quads occur less frequently than trios, do them separately
-- then again for oos 
SELECT 
    ROUND(      MIN("Total Return [%]"::DECIMAL                                    ), 2) as r_min,
    -- ROUND(mode()WITHIN GROUP (ORDER BY "Total Return [%]"::DECIMAL                 ), 2) as r_mode,
    ROUND(      MAX("Total Return [%]"::DECIMAL)/2                                  , 2) as "r_maxDividedByTwo",
    -- ROUND(      AVG("Total Return [%]"::DECIMAL                                    ), 2) as r_avg,
    -- ROUND(      MAX("Total Return [%]"::DECIMAL)-AVG("Total Return [%]"::DECIMAL   ), 2) as "r_maxMinusMean",
    -- ROUND(     (AVG("Total Return [%]"::DECIMAL)+MAX("Total Return [%]"::DECIMAL))/2, 2) as "r_avgAvgMax",
    -- ROUND(      MAX("Total Return [%]"::DECIMAL) - mode() WITHIN GROUP (ORDER BY "Total Return [%]"::DECIMAL), 2) as "r_maxMinusMode", 
    ROUND(      MAX("Total Return [%]"::DECIMAL                                    ), 2) as r_max, 
    ROUND(      MAX("Total Return [%]"::DECIMAL/2                                  ), 2) as "r_maxHalf"
    -- median = middle value in list-->no function exists
FROM 
    "tb_aps_220531_221022_inSample"
WHERE
    vc_coin <> 'AR'
    /*
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv  OOS vvvvvvvvvvvv    
;SELECT 
    ROUND(      MIN("Total Return [%]"                       )::DECIMAL, 2) as r_min,
    mode()      WITHIN GROUP (ORDER BY "Total Return [%]")                  as r_mode,
    ROUND(      MAX("Total Return [%]")/2::DECIMAL, 2)                      as "r_maxDividedByTwo",
    ROUND(      AVG("Total Return [%]"                      )::DECIMAL, 2)  as r_avg,
    ROUND(      MAX("Total Return [%]") - AVG("Total Return [%]")::DECIMAL, 2)  as "r_maxMinusMean",
    ROUND(     (AVG("Total Return [%]")+MAX("Total Return [%]"))/2::DECIMAL, 2) as "r_avgAvgMax",
    ROUND(      MAX("Total Return [%]") - mode()   WITHIN GROUP (ORDER BY "Total Return [%]")::DECIMAL, 2) as "r_maxMinusMode", 
    ROUND(      MAX("Total Return [%]"                       )::DECIMAL, 2) as r_max
FROM "tb_aps_221022_221127_oos"
WHERE


abort

*/