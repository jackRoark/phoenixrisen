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
        LAG("PnL", 13) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl13,
        LAG("PnL", 12) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl12,
        LAG("PnL", 11) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl11,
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
        -- tb_ta_230519_230716_usdt
    -- WHERE
    --     "Column" = '(''quad_long_rggg'', 8, 8, ''ETCUSDT'')'
    ORDER BY
        strat, date0
    -- LIMIT 20
    
)
SELECT --8+1
    strat, 
    -- date11, date10, date9, 
    date8 as basedate, 
    date7, 
    date6, 
    date5, date4, date3, date2, date1, 
    date0,
    -- pnl11, pnl10, pnl9, 
    pnl8 AS pnl8_first, 
    pnl7, 
    pnl6, 
    pnl5, pnl4, pnl3, pnl2, pnl1, 
    pnl0 AS win_loss
-- SELECT --9+1
--     strat, date9 as basedate, date8, date7, date6, date5, date4, date3, date2, date1, date0,     
--            pnl9  as base    ,  pnl8,  pnl7,  pnl6,  pnl5,  pnl4,  pnl3,  pnl2,  pnl1,  pnl0 AS win
-- SELECT --10+1
--     strat, date10 as basedate, date9, date8, date7, date6, date5, date4, date3, date2, date1, date0,     
--            pnl10  as base    ,  pnl9,  pnl8,  pnl7,  pnl6,  pnl5,  pnl4,  pnl3,  pnl2,  pnl1,  pnl0 AS win

-- drop, insert into, select====================================================
-- INTO TABLE --SELECT * FROM --DROP TABLE
--     tb_temp_8_1_628_losses
-- now goto vbt_resultsAnalysis\oneStratPerCoin.pgsql
-- =============================================================================

FROM
    cte_lag_4_1
-- WHERE
--     -- pnl4 < 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     pnl0 > 0     --9536 had 4 in a row'
--     -- to make sure the whole "OVER (ORDER BY..." is for the same coin
--     -- should match the n of the highest one you're considering
--     AND strat = strat4
-- WHERE -- 1 red, 4+1 wins (5 in a row), plus 1 loss; total: 6
--     (pnl5 < 0 OR pnl5 > 0) AND --4+1 (5 w in a row)
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     -- pnl0 > 0     --4473 had a win right after the 4 --------------4473/(4473+3207)=7680 == 58%
--     pnl0 < 0     --4+1 3207 losses    (total 7680 NOT like above) WHYyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyYYYYYYYYYYYYYYYYYYYYYYYYY not?-->because it might now have a before and after? yeah, prolly
--     AND strat = strat5
-- WHERE
--     -- (pnl6 < 0 OR pnl6 > 0) AND --6 w in a row
--     pnl5 > 0 AND
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     -- pnl0 > 0     --5+1 2222 wins
--     pnl0 < 0     --5+1 1332  losses-----------------------------2222/(2222+1332)=3554 == 63%
--     AND strat = strat6
-- WHERE -- 6+1
--     pnl7 < 0 AND --7 w in a row     6+1
--     pnl6 > 0 AND 
--     pnl5 > 0 AND
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     -- pnl0 > 0     --6+1 1196   wins
--     pnl0 < 0     --6+1 516 losses-----------------------------------1196/(1196+516)=1712 == 70%
--     -- AND date0 > date7
--     AND strat = strat7
-- WHERE -- 7+1
--     -- (pnl8 < 0 OR pnl8 > 0) AND --8 w in a row-->you don't need this! even if it's not in the series (I'm pretty sure)
--     pnl7 > 0 AND 
--     pnl6 > 0 AND 
--     pnl5 > 0 AND
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     pnl0 > 0     --7+1 595   wins
--     -- pnl0 < 0     --7+1 315 losses-----------------------------------595/(595+315)=910 == 65%
--     AND strat = strat8
WHERE -- 8+1
    -- pnl9 < 0 AND --9 w in a row
    pnl8 > 0 AND 
    pnl7 > 0 AND 
    pnl6 > 0 AND 
    pnl5 > 0 AND
    pnl4 > 0 AND
    pnl3 > 0 AND 
    pnl2 > 0 AND
    pnl1 > 0 AND
    pnl0 > 0     --8+1 272   wins
    -- pnl0 < 0     --8+1 123 losses-----------------------------------272/(272+123)=395 == 69%
    AND strat = strat8
-- WHERE --9+1
--     -- pnl10 < 0 AND --10 w in a row
--     pnl9 > 0 AND 
--     pnl8 > 0 AND 
--     pnl7 > 0 AND 
--     pnl6 > 0 AND 
--     pnl5 > 0 AND
--     pnl4 > 0 AND
--     pnl3 > 0 AND 
--     pnl2 > 0 AND
--     pnl1 > 0 AND
--     -- pnl0 > 0     --9+1 149    wins
--     pnl0 < 0     --9+1 37 losses-----------------------------------149 /(149 +37)=ttt == 80%
--     AND strat = strat10
-- WHERE --10+1
--     -- pnl11 > 0 AND --11 w in a row
--     pnl10 > 0 AND  
--     pnl9  > 0 AND 
--     pnl8  > 0 AND 
--     pnl7  > 0 AND 
--     pnl6  > 0 AND 
--     pnl5  > 0 AND
--     pnl4  > 0 AND
--     pnl3  > 0 AND 
--     pnl2  > 0 AND
--     pnl1  > 0 AND
--     -- pnl0  > 0     --10+1 www    wins
--     pnl0 < 0     --10+1 lll losses-----------------------------------www /(www +lll)=ttt == pp%
--     AND strat = strat11
-- WHERE
--     pnl12 > 0 AND --12 w in a row
--     pnl11 > 0 AND 
--     pnl10 > 0 AND  
--     pnl9  > 0 AND 
--     pnl8  > 0 AND 
--     pnl7  > 0 AND 
--     pnl6  > 0 AND 
--     pnl5  > 0 AND
--     pnl4  > 0 AND
--     pnl3  > 0 AND 
--     pnl2  > 0 AND
--     pnl1  > 0 AND
--     pnl0  > 0     --11+1 www    wins
--     -- pnl0 < 0     --11+1 lll losses-----------------------------------www /(www +lll)=ttt == pp%
--     AND strat = strat12
-- WHERE
--     pnl13 < 0 AND --13 w in a row
--     pnl12 > 0 AND 
--     pnl11 > 0 AND 
--     pnl10 > 0 AND  
--     pnl9  > 0 AND 
--     pnl8  > 0 AND 
--     pnl7  > 0 AND 
--     pnl6  > 0 AND 
--     pnl5  > 0 AND
--     pnl4  > 0 AND
--     pnl3  > 0 AND 
--     pnl2  > 0 AND
--     pnl1  > 0 AND
--     pnl0  > 0     --12+1 www    wins
--     -- pnl0 < 0     --12+1 lll losses-----------------------------------www /(www +lll)=ttt == pp%
--     AND strat = strat13

-- ORDER BY
--     substring(strat from ' ''(.+)USDT')
