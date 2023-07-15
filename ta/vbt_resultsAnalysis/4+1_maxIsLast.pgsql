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
        LAG("Entry Timestamp", 1) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date1,
        LAG("Entry Timestamp", 2) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date2,
        LAG("Entry Timestamp", 3) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date3,
        LAG("Entry Timestamp", 4) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date4,
        LAG("Entry Timestamp", 5) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date5,
        LAG("Entry Timestamp", 6) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date6,
        LAG("Entry Timestamp", 7) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date7,
        LAG("Entry Timestamp", 8) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date8,
        LAG("Entry Timestamp", 9) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date9,
        LAG("Entry Timestamp", 10) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date10,
        LAG("PnL", 10) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_10,
        LAG("PnL", 9)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_9,
        LAG("PnL", 8)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_8,
        LAG("PnL", 7)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_7,
        LAG("PnL", 6)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_6,
        LAG("PnL", 5)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_5,
        LAG("PnL", 4)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_4,
        LAG("PnL", 3)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_3,
        LAG("PnL", 2)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_2,
        LAG("PnL", 1)  OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_1,
            "PnL"                                                      AS pnl_0
    FROM
        tb_ta_230509_230628_usdt
    -- WHERE
    --     "Column" = '(''quad_long_rggg'', 8, 8, ''ETCUSDT'')'
    ORDER BY
        strat, date0
    -- LIMIT 20
    
)
SELECT 
    strat, 
    date5, date4, date3, date2, date1, date0, 
    pnl_5, pnl_4, pnl_3, pnl_2, pnl_1, pnl_0,
    cte4.strat, tbta."Column"--,
    -- cte4.pnl_0, tbta."PnL", 
    -- cte4.date0, tbta."Entry Timestamp"
FROM
    cte_lag_4_1 cte4
INNER JOIN 
    (
        SELECT 
            MAX("Entry Timestamp") as max_date, "Column"
        FROM 
            "tb_ta_230509_230628_usdt"
        GROUP BY
            "Column" ORDER BY "Column"
    ) tbta
ON
    cte4.strat = tbta."Column"
AND
    cte4.date0 = tbta.max_date

-- AND
--     cte4.pnl_0 = tbta."PnL"
-- AND
--     cte4.date0 = max(tbta."Entry Timestamp")
WHERE
    cte4.pnl_5 < 0 AND --4+1 (5 w in a row)
    cte4.pnl_4 > 0 AND
    cte4.pnl_3 > 0 AND 
    cte4.pnl_2 > 0 AND
    cte4.pnl_1 > 0 AND
    cte4.pnl_0 > 0     --4473 had a win right after the 4 --------------4473/(4473+3207)=7680 == 58%
    -- pnl_0 < 0     --4+1 3207 lo
    AND cte4.strat = cte4.strat5
    
ORDER BY
    strat, date0

