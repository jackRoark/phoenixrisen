WITH cte_lag21 AS(
    SELECT
        "time", high, low, close, 
        -- lag("qqqqqqqqqqqqqqqq", 3) OVER  (ORDER BY "time" ASC)             as triangleS_2, -- Q  -3
        lag("maFanBull_spread", 2) OVER  (ORDER BY "time" ASC)             as triangleS_2, -- up -2 
        lag("maFanBull_spread", 1) OVER  (ORDER BY "time" ASC)             as triangleS_1, -- up -1
            "maFanBull_spread"                                             as triangleS_0, -- up  0, 
            
        lag("bigFan_S", 3)         OVER  (ORDER BY "time" ASC)             as tic_3, --red -3 
        lag("bigFan_S", 2)         OVER  (ORDER BY "time" ASC)             as tic_2, --red -2 
        lag("bigFan_S", 1)         OVER  (ORDER BY "time" ASC)             as tic_1, --red -1
            "bigFan_S"                                                     as tic_0, --red  0
            
        lag("current55_LT_historicalMinus", 3) OVER  (ORDER BY "time" ASC) as dot_3, --red -3 
        lag("current55_LT_historicalMinus", 2) OVER  (ORDER BY "time" ASC) as dot_2, --red -2 
        lag("current55_LT_historicalMinus", 1) OVER  (ORDER BY "time" ASC) as dot_1, --red -1
            "current55_LT_historicalMinus"                                 as dot_0, --red  0
        
        lag("ma fan bear", 3) OVER  (ORDER BY "time" ASC)                  as triangleO_3, --triangleO red    -2 
        lag("ma fan both", 2) OVER  (ORDER BY "time" ASC)                  as triangleO_2, --triangleO yellow -1
        lag("ma fan both", 1) OVER  (ORDER BY "time" ASC)                  as triangleO_1, --triangleO yellow -1
            "ma fan bull"                                                  as triangleO_0  --triangleO green   0
    FROM
        "tb_PHEMEX_SUSHIUSDPERP_10_221110_221211"
)

SELECT 
    LEFT("time", 10), SUBSTRING("time", 12, 5),
    high, low, close
FROM 
    cte_lag21
WHERE   
    -- triangleS_2 = 1 ANDE
    -- triangleS_1 = 1 AND
    -- triangleS_0 = 1 AND

    tic_3 = 1 AND
    tic_2 = 1 AND
    tic_1 = 1 AND
    tic_0 = 1 AND

    dot_3 = 1 AND
    dot_2 = 1 AND
    dot_1 = 1 AND
    dot_0 = 1 AND

    triangleO_3 = 1 AND
    triangleO_2 = 1 AND
    triangleO_1 = 1 AND
    triangleO_0 = 1

-- LIMIT 1000    