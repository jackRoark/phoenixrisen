WITH cte_lag21 AS(
    SELECT
        "time", high, low, close, 
        lag("maFanBull_spread", 2) OVER  (ORDER BY "time" ASC)             as triangleS_2l,
        lag("maFanBear_spread", 2) OVER  (ORDER BY "time" ASC)             as triangleS_2s,
        lag("maFanBear_spread", 1) OVER  (ORDER BY "time" ASC)             as triangleS_1, 
            "maFanBear_spread"                                             as triangleS_0, 
            
        lag("bigFan_L", 2)         OVER  (ORDER BY "time" ASC)             as tic_2, --red -2 
        lag("bigFan_L", 1)         OVER  (ORDER BY "time" ASC)             as tic_1, --red -1
            "bigFan_L"                                                     as tic_0, --red  0
            
        lag("current55_GT_historicalPlus", 2) OVER  (ORDER BY "time" ASC) as dot_2, --red -2 
        lag("current55_GT_historicalPlus", 1) OVER  (ORDER BY "time" ASC) as dot_1, --red -1
            "current55_GT_historicalPlus"                                 as dot_0, --red  0
        
        lag("ma fan bull", 2) OVER  (ORDER BY "time" ASC)                  as triangleO_2, --triangleO red    -2 
        lag("ma fan both", 1) OVER  (ORDER BY "time" ASC)                  as triangleO_1, --triangleO yellow -1
            "ma fan bear"                                                  as triangleO_0  --triangleO green   0
    FROM
        "tb_PHEMEX_100PEOPLEUSDPERP_10_221110_221213"
)

SELECT 
    LEFT("time", 10) thisDate, SUBSTRING("time", 12, 5) thisTime,
    high, low, close
FROM 
    cte_lag21
WHERE   
    -- triangleS_2l = 0 AND
    -- triangleS_2s = 0 AND
    -- triangleS_1 = 1 AND
    -- triangleS_0 = 1 AND

    tic_2 = 1 AND
    tic_1 = 1 AND
    tic_0 = 1 AND

    dot_2 = 1 AND
    dot_1 = 1 AND
    dot_0 = 1 AND

    triangleO_2 = 1 AND
    triangleO_1 = 1 AND
    triangleO_0 = 1

LIMIT 1000    