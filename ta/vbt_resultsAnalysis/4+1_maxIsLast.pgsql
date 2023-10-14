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
        LAG("Column", 11) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat11,
        LAG("Column", 12) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat12,
        LAG("Column", 13) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat13,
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
        LAG("Entry Timestamp", 11) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date11,
        LAG("Entry Timestamp", 12) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date12,
        LAG("Entry Timestamp", 13) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date13,
        LAG("PnL", 13) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_13,
        LAG("PnL", 12) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_12,
        LAG("PnL", 11) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_11,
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
        -- tb_ta_230615_230804_usdt --change also in INNER JOIN below              -- if new
        tb_ta_230804_230923_usdt --change also in INNER JOIN below              -- if new
    -- WHERE
    --     "Column" = '(''quad_long_rggg'', 8, 8, ''ETCUSDT'')'
    ORDER BY
        strat, date0
)
SELECT --`````````````````````````````````````````````````````````````````````````````````eins
    -- strat, substring(substring(strat from ' ''.+USDT') from 3)  AS coin,
    strat, substring(strat from ' ''(.+)USDT') AS coin,
    -- date13,
    -- date12, 
    -- date11, 
    -- date10, 
    -- date9, 
    -- date8, 
    -- date7, 
    -- date6, 
    date5,       
    date4, 
    -- date3, 
    date2, 
    date1, 
    date0, 
    -- pnl_13, 
    -- pnl_12, 
    -- pnl_11, 
    -- pnl_10, 
    -- pnl_9, 
    -- pnl_8, 
    -- pnl_7, 
    -- pnl_6, 
    pnl_5, 
    pnl_4, 
    -- pnl_3, 
    pnl_2, 
    pnl_1, 
    pnl_0--,
    -- cte4.strat, tbta."Column"--,
    -- cte4.pnl_0, tbta."PnL", 
    -- cte4.date0, tbta."Entry Timestamp"

-- drop, insert into, select==================================================== `````````zwei
INTO TABLE --SELECT * FROM --DROP TABLE
    -- tb_temp_5_1_804_maxlast_wins
    -- tb_temp_5_1_814_maxlast_wins
    -- tb_temp_8_1_913_maxlast_wins
    -- tb_temp_8_1_923_maxlast_wins
    -- tb_temp_7_1_923_maxlast_wins
    -- tb_temp_6_1_923_maxlast_wins
    tb_temp_5_1_923_maxlast_wins
    
-- =============================================================================
FROM
    cte_lag_4_1 cte4
INNER JOIN 
    (
        SELECT 
            MAX("Entry Timestamp") as max_date, "Column"
        FROM 
            -- "tb_ta_230615_230804_usdt"
            "tb_ta_230804_230923_usdt"
        GROUP BY
            "Column" ORDER BY "Column"
    ) tbta
ON
    cte4.strat = tbta."Column"
AND
    -- make the max date first date of this series (the most recent date) 
    cte4.date0 = tbta.max_date

-- AND
--     cte4.pnl_0 = tbta."PnL"
-- AND
--     cte4.date0 = max(tbta."Entry Timestamp")
-- WHERE --4*1
--     cte4.pnl_4 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     -- cte4.pnl_0 > 0      --wins
--     cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat4 -- match the 4 in the 4+1 ````````````````````````````fier
WHERE --5*1
    cte4.pnl_5 > 0 AND --````````````````````````````````````````````````````````````````drei
    cte4.pnl_4 > 0 AND --````````````````````````````````````````````````````````````````drei
    cte4.pnl_3 > 0 AND 
    cte4.pnl_2 > 0 AND
    cte4.pnl_1 > 0 AND
    cte4.pnl_0 > 0      --wins
    -- cte4.pnl_0 < 0 --losses
    AND cte4.strat = cte4.strat5 -- match the 5 in the 5+1 ````````````````````````````fier
-- WHERE --6+1
--     cte4.pnl_6 > 0 AND  
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     cte4.pnl_0 > 0 
--     -- cte4.pnl_0 < 0 
--     AND cte4.strat = cte4.strat6
-- WHERE --7+1
--     cte4.pnl_7 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_6 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     cte4.pnl_0 > 0      --wins
--     -- cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat7
-- WHERE --8*1 
--     cte4.pnl_8 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_7 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_6 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     cte4.pnl_0 > 0      --wins
--     -- cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat8
-- WHERE --8*1   **** 9 in a row to try the 9+1 LIVE ****
-- --     -- cte4.pnl_9 < 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_8 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_7 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_6 > 0 AND --1 red, w+1 wins (w in a row, plus 1 loss = t)
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     cte4.pnl_0 > 0      --wins
-- --     -- cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat8 -- match the 8 in the 8+1
    -- AND cte4.strat LIKE '%DASH%' 
-- WHERE --9*1
--     cte4.pnl_9 > 0 AND 
--     cte4.pnl_8 > 0 AND 
--     cte4.pnl_7 > 0 AND 
--     cte4.pnl_6 > 0 AND 
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     (
--     cte4.pnl_0 > 0      --wins
--     -- OR
--     -- cte4.pnl_0 < 0 --losses
--     )
--     AND cte4.strat = cte4.strat9 -- match the 9 in the 9+1
-- WHERE --10*1
--     cte4.pnl_10 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_9 > 0 AND 
--     cte4.pnl_8 > 0 AND 
--     cte4.pnl_7 > 0 AND 
--     cte4.pnl_6 > 0 AND 
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     cte4.pnl_0 > 0      --wins
--     -- cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat10 -- match the 10 in the 10+1 ````````````````````````````fier
-- WHERE --11*1
--     cte4.pnl_11 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_10 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_9 > 0 AND 
--     cte4.pnl_8 > 0 AND 
--     cte4.pnl_7 > 0 AND 
--     cte4.pnl_6 > 0 AND 
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     -- cte4.pnl_0 > 0      --wins
--     cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat11 -- match the 11 in the 11+1 ````````````````````````````fier
-- WHERE --12*1
--     cte4.pnl_12 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_11 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_10 > 0 AND --````````````````````````````````````````````````````````````````drei
--     cte4.pnl_9 > 0 AND 
--     cte4.pnl_8 > 0 AND 
--     cte4.pnl_7 > 0 AND 
--     cte4.pnl_6 > 0 AND 
--     cte4.pnl_5 > 0 AND 
--     cte4.pnl_4 > 0 AND
--     cte4.pnl_3 > 0 AND 
--     cte4.pnl_2 > 0 AND
--     cte4.pnl_1 > 0 AND
--     cte4.pnl_0 > 0      --wins
--     -- cte4.pnl_0 < 0 --losses
--     AND cte4.strat = cte4.strat12 -- match the 12 in the 12+1 ````````````````````````````fier
ORDER BY
    coin, pnl_0 DESC
