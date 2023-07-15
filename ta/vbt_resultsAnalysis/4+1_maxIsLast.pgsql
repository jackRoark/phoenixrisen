WITH cte_lag_4_1 AS(
    SELECT 
        index,
        "Column"         AS strat,
        LAG("Column", 4) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat4,
        LAG("Column", 5) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat5,
        LAG("Column", 6) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat6,
        LAG("Column", 7) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat7,
        LAG("Column", 8) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat8,
        LAG("Column", 9) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat9,
        LAG("Column", 10) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat10,
        "Entry Timestamp"                                                         AS date0,
        LAG("Entry Timestamp", 3) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date3,
        LAG("Entry Timestamp", 4) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date4,
        LAG("Entry Timestamp", 5) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date5,
        LAG("Entry Timestamp", 6) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date6,
        LAG("Entry Timestamp", 7) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date7,
        LAG("Entry Timestamp", 8) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date8,
        LAG("Entry Timestamp", 9) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date9,
        LAG("Entry Timestamp", 10) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date10,
        LAG("PnL", 10) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl10,
        LAG("PnL", 9) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl9,
        LAG("PnL", 8) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl8,
        LAG("PnL", 7) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl7,
        LAG("PnL", 6) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl6,
        LAG("PnL", 5) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl5,
        LAG("PnL", 4) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl4,
        LAG("PnL", 3) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl3,
        LAG("PnL", 2) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl2,
        LAG("PnL", 1) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl1,
            "PnL"                                                     AS pnl0
    FROM
        tb_ta_230509_230628_usdt
    -- WHERE
    --     "Column" = '(''quad_long_rggg'', 8, 8, ''ETCUSDT'')'
    ORDER BY
        strat, date0
    -- LIMIT 20
    
)
SELECT 
    strat, date10, date3, date0, pnl10, pnl9, pnl8, pnl7, pnl6, pnl5, pnl4, pnl3, pnl2, pnl1, pnl0
FROM
    cte_lag_4_1

WHERE
    pnl5 < 0 AND --4+1 (5 w in a row)
    pnl4 > 0 AND
    pnl3 > 0 AND 
    pnl2 > 0 AND
    pnl1 > 0 AND
    pnl0 > 0     --4473 had a win right after the 4 --------------4473/(4473+3207)=7680 == 58%
    -- pnl0 < 0     --4+1 3207 lo
    AND strat = strat5
    AND pnl0 IN (
        SELECT 
            "PnL"
        FROM 
            "tb_ta_230509_230628_usdt"
        WHERE   
            "Column" = strat
        ORDER BY 
            index DESC
        LIMIT 1 --Total execution time: 00:04:28.624

    )
ORDER BY
    strat, date0














    