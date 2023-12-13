SELECT  vc_symbol 
    ,SUM("Total Return [%]") returnsum
    ,SUM("Total Trades") ttsum
    ,SUM("Total Return [%]")/SUM("Total Trades") AS avgt
FROM 
    "tb_aps_231023_231212_aroonHTs"
WHERE 
    (
        "sn_stratToUse" = 'revs_long'
        AND
        vc_symbol IN (
            '1INCHUSDT',
            'CELOUSDT',
            'GALUSDT',
            'GMXUSDT',
            'LQTYUSDT',
            'MKRUSDT',
            'QTUMUSDT',
            'SXPUSDT',
            'YFIUSDT',
            'ZECUSDT'
        )
    )
    OR
    (
        "sn_stratToUse" = 'revs_short' 
        AND
        vc_symbol IN (
            'APTUSDT',
            'FILUSDT',
            'MANAUSDT',
            'MAVUSDT',
            'SXPUSDT',
            'TUSDT',
            'YFIUSDT',
            'ZECUSDT',
            'u1000XECUSDT'
        )
    )
GROUP BY vc_symbol
ORDER BY vc_symbol
;

-- after:
-- selectCoinsCommonAllAroonTables.pgsql
-- selectCoinsCommonAllAroonTables2.pgsql
-- selectCoinsCommonAllAroonTables3.pgsql

  vc_symbol   |     returnsum      | ttsum |         avgt
--------------+--------------------+-------+----------------------
 1INCHUSDT    | 10.430647221876242 |    40 |  0.26076618054690603
 APTUSDT      |  69.51426148283257 |    40 |   1.7378565370708141
 CELOUSDT     |  33.47365866050137 |    28 |   1.1954878093036203
 FILUSDT      |  44.08371621676034 |    46 |   0.9583416568860943
 GALUSDT      |  39.24477937274486 |    28 |   1.4015992633123164
 GMXUSDT      |  31.74006992034242 |    40 |   0.7935017480085605
 LQTYUSDT     | -15.66512071461409 |    72 | -0.21757112103630682
 MANAUSDT     |   77.0566471701503 |    30 |   2.5685549056716765
 MAVUSDT      |   79.7202836658242 |    34 |   2.3447142254654176
 MKRUSDT      |  13.85909129116584 |    46 |   0.3012845932862139
 QTUMUSDT     | 16.005921824694767 |    42 |  0.38109337677844685
 SXPUSDT      |  65.73536699846382 |    82 |   0.8016508170544367
 TUSDT        |  44.02557740559918 |    33 |   1.3341084062302782
 YFIUSDT      |  90.54017495584391 |    48 |   1.8862536449134149
 ZECUSDT      | 18.958045360154074 |    78 |   0.2430518635917189
 u1000XECUSDT | -9.479169349203232 |    22 | -0.43087133405469236