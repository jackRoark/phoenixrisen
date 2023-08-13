ABORT    SEE strat_9_w,strat_10_w.pgsql.sql

WITH tb716 AS( select 1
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
        LAG("Column", 14) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat14,
        LAG("Column", 15) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat15,
        LAG("Column", 16) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS strat16,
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
        LAG("Entry Timestamp", 14) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date14,
        LAG("Entry Timestamp", 15) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date15,
        LAG("Entry Timestamp", 16) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS date16,
        LAG("PnL", 16) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_16,
        LAG("PnL", 15) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_15,
        LAG("PnL", 14) OVER (ORDER BY "Column", "Entry Timestamp" ASC) AS pnl_14,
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
        tb_ta_230519_230716_usdt 
)
SELECT 
    tb628.strat, substring(tb716.strat from ' ''(.+)USDT') AS coin,
    -- tb716.date16,      
    -- tb716.date15,      
    -- tb716.date14,      
    -- tb716.date13,      
    -- tb716.date12,       
    -- tb716.date11,       
    -- tb716.date10,       
    -- tb716.date9,       
    -- tb716.date8,       
    -- tb716.date7,       
    -- tb716.date6,       
    -- tb716.date5,       
    -- tb716.date4,       
    tb716.date3 AS "tb716.date3",       
    tb716.date2 AS "tb716.date2",       
    tb716.date1 AS "tb716.date1",       
    tb716.date0 AS "tb716.date0"   
    -- tb716.pnl_13,       
    -- tb716.pnl_12,       
    -- tb716.pnl_11,       
    -- tb716.pnl_10,       
    -- tb716.pnl_9,       
    -- tb716.pnl_8,       
    -- tb716.pnl_7,       
    -- tb716.pnl_6,       
    -- tb716.pnl_5,       
    -- tb716.pnl_4,       
    -- tb716.pnl_3,       
    -- tb716.pnl_2,       
    -- tb716.pnl_1,       
    -- tb716.pnl_0,      
    
    -- CASE 
        
    --     WHEN tb716.date16 = tb628.date0 THEN 'tb716.date16 = tb628.date0'--tb716.date13
    --     WHEN tb716.date15 = tb628.date0 THEN 'tb716.date15 = tb628.date0'--tb716.date13
    --     WHEN tb716.date14 = tb628.date0 THEN 'tb716.date14 = tb628.date0'--tb716.date13
    --     WHEN tb716.date13 = tb628.date0 THEN 'tb716.date13 = tb628.date0'--tb716.date13
    --     WHEN tb716.date12 = tb628.date0 THEN 'tb716.date12 = tb628.date0'--tb716.date12
    --     WHEN tb716.date11 = tb628.date0 THEN 'tb716.date11 = tb628.date0'--tb716.date11
    --     WHEN tb716.date10 = tb628.date0 THEN 'tb716.date10 = tb628.date0'--tb716.date10
    --     WHEN tb716.date9  = tb628.date0 THEN 'tb716.date9  = tb628.date0'--tb716.date9 
    --     WHEN tb716.date8  = tb628.date0 THEN 'tb716.date8  = tb628.date0'--tb716.date8 
    --     WHEN tb716.date7  = tb628.date0 THEN 'tb716.date7  = tb628.date0'--tb716.date7 
    --     WHEN tb716.date6  = tb628.date0 THEN 'tb716.date6  = tb628.date0'--tb716.date6 
    --     WHEN tb716.date5  = tb628.date0 THEN 'tb716.date5  = tb628.date0'--tb716.date5 
    --     WHEN tb716.date4  = tb628.date0 THEN 'tb716.date4  = tb628.date0'--tb716.date4 
    --     WHEN tb716.date3  = tb628.date0 THEN 'tb716.date3  = tb628.date0'--tb716.date3 
    --     WHEN tb716.date2  = tb628.date0 THEN 'tb716.date2  = tb628.date0'--tb716.date2 
    --     WHEN tb716.date1  = tb628.date0 THEN 'tb716.date1  = tb628.date0'--tb716.date1 
    --     WHEN tb716.date0  = tb628.date0 
    --      AND tb716.date1  = tb628.date1 THEN 'tb716.date0  = tb628.date0'--tb716.date0 
    -- END
-- drop, insert into, select==================================================== `````````zwei
-- INTO TABLE --SELECT * FROM --DROP TABLE
--     tb_temp_10_1_716_maxlast_wins
-- now goto vbt_resultsAnalysis\oneStratPerCoin.pgsql
-- =============================================================================
FROM
    tb_temp_9_1_628_maxlast_either_wins tb628
LEFT JOIN 
    tb716
ON
    tb628.strat = tb716.strat
-- AND
--     cte4.date0 = tbta.max_date

-- -- AND
-- --     cte4.pnl_0 = tbta."PnL"
-- -- AND
-- --     cte4.date0 = max(tbta."Entry Timestamp")
WHERE --10*1
tb716.date16 = tb628.date0 OR
tb716.date15 = tb628.date0 OR
tb716.date14 = tb628.date0 OR
tb716.date13 = tb628.date0 OR
tb716.date12 = tb628.date0 OR
tb716.date11 = tb628.date0 OR
tb716.date10 = tb628.date0 OR
tb716.date9  = tb628.date0 OR
tb716.date8  = tb628.date0 OR
tb716.date7  = tb628.date0 OR
tb716.date6  = tb628.date0 OR
tb716.date5  = tb628.date0 OR
tb716.date4  = tb628.date0 OR
tb716.date3  = tb628.date0 OR
tb716.date2  = tb628.date0 OR
tb716.date1  = tb628.date0 OR
tb716.date0  = tb628.date0 OR
tb716.date1  = tb628.date1

ORDER BY
    coin


 