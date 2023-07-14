WITH cte_lag_4_1 AS(
    SELECT 
        index,
        "Column"         AS strat,
        LAG("Column", 5) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat5,
        LAG("Column", 7) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat7,
        "Entry Timestamp"                                                         AS date0,
        LAG("Entry Timestamp", 3) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date3,
        LAG("Entry Timestamp", 7) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date7,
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
    strat, strat7, date7, date3, date0, pnl7, pnl6, pnl5, pnl4, pnl3, pnl2, pnl1, pnl0
FROM
    cte_lag_4_1
-- WHERE
--     pnl4 < 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     pnl0 > 0     --17328 had 4 in a row
WHERE
    pnl5 < 0 AND --4+1 (5 w in a row)
    pnl4 > 0 AND
    pnl3 > 0 AND 
    pnl2 > 0 AND
    pnl1 > 0 AND
    pnl0 > 0     --10042 had a win right after= 58%
    -- AND strat = strat5
-- WHERE
--     pnl6 < 0 AND --6 w in a row
--     pnl5 > 0 AND
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     pnl0 > 0     --5+1 6092 wins
--     -- pnl0 < 0     --5+1 3950 losses    (total 10042 like above) = 61%
-- WHERE
--     pnl7 < 0 AND --7 w in a row
--     pnl6 > 0 AND 
--     pnl5 > 0 AND
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     pnl0 > 0     --6+1 3966   wins
--     -- pnl0 < 0     --6+1 2126 losses    (total 6092 like above) = xxx% = 65%
--     -- AND date0 > date7
--     AND strat = strat7
ORDER BY
    strat, date0