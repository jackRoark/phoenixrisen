-- I was gonna use to use lag to compare current row's date with previous row's 
-- date and confirm it is indeed 5 min later
WITH cte_lag21 AS(
    SELECT
        -- triangles above------------------------------------------------------
        "time", high, low, close, 
        lag("maFanBull_spread", 1) OVER  (ORDER BY "time" ASC)             as triangleS_1, -- down -1
            "maFanBear_spread"                                             as triangleS_0, -- down  0, 
            
        -- tics-----------------------------------------------------------------
        lag("bigFan_S", 1)         OVER  (ORDER BY "time" ASC)             as tic_1, --red -1
            "bigFan_S"                                                     as tic_0, --red  0

        -- dots-----------------------------------------------------------------    
        lag("current55_LT_historicalMinus", 1) OVER  (ORDER BY "time" ASC) as dot_1, --red -1
            "current55_LT_historicalMinus"                                 as dot_0, --red  0
        
        -- triangles below------------------------------------------------------
        lag("ma fan bear", 1) OVER  (ORDER BY "time" ASC)                  as triangleO_1, --triangleO yellow -1
            "ma fan bull"                                                  as triangleO_0  --triangleO green   0
    FROM
        "tb_PHEMEX_SUSHIUSDPERP_10_221110_221211"
)

SELECT 
    LEFT("time", 10) thisDate, SUBSTRING("time", 12, 5) thisTime,
    high, low, close
FROM 
    cte_lag21
WHERE   
    -- triangleS_1 = 1 AND
    -- triangleS_0 = 1 AND

    tic_1 = 1 AND
    tic_0 = 1 AND

    dot_1 = 1 AND
    dot_0 = 1 AND

    -- triangleO_2 = 1 AND
    triangleO_1 = 1 AND
    triangleO_0 = 1

LIMIT 1000    

-- this is a bull/xmas tree
