-- view averages of mean_max_min.pgsql
-- while viewing this graph
gotta finish
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv trio only inSample vvvvvvvvvvvv   

SELECT
    "Total Trades" tt, 
    COUNT("Total Trades") as "numOcc"
FROM 
    "tb_aps_220811_230102_inSample"
WHERE
    Left("sn_stratToUse", 5) = 'trio_'
GROUP BY 
    "Total Trades"
ORDER BY
    -- "numOcc" DESC
    "tt" asc

-- chart type: bar
-- data direction: vertical
-- use column names as labels: checked 
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv quad only inSample vvvvvvvvvvvv  
;
SELECT
    "Total Trades" tt, 
    COUNT("Total Trades") as "nunOcc"
FROM 
    "tb_aps_220811_230102_inSample"
WHERE
    Left("sn_stratToUse", 5) = 'quad_'
GROUP BY 
    "Total Trades"
ORDER BY
    -- "nunOcc" DESC
    "tt" asc
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv trio only OOS vvvvvvvvvvvv
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv quad only OOS vvvvvvvvvvvv    
;
SELECT
    "Total Trades" tt, 
    COUNT("Total Trades") as "nunOcc"
FROM 
    "tb_aps_221022_221127_oos"
WHERE
    Left("sn_stratToUse", 5) = 'quad_'
GROUP BY 
    "Total Trades"
ORDER BY
    -- "nunOcc" DESC
    "tt" asc