    -- fuck this shit, use fn_get4tableNames() over at phoenixRisen_pqSQL_flask.code-workspace

WITH cte_strat_9 AS MATERIALIZED (--16 sec
-- WITH cte_strat_9 AS NOT MATERIALIZED (--I disconnected after 4:15
    -- left (628) right (716) -->nominal...just keep using this nomenclature
    SELECT 
        -- 628----------------------------------------------------------------------
        tb_628.strat AS strat628, 

        -- 716 next date after 628's pnl_0------------------------------------------
        -- right wins```````````````````````````````````````````````````````````````***
        (
            SELECT
                "PnL"
            FROM 
                -- tb_ta_RIGHT
                -- tb_ta_230519_230716_usdt --original
                
                -- tb_ta_230705_230725_usdt_right
                -- tb_ta_230725_230814_usdt_right
                -- tb_ta_230804_230824_usdt_right
                tb_ta_230913_231003_usdt_right
                
            WHERE 
                "Entry Timestamp" > tb_628.date0 --'2023-06-26 14:50:00'
            AND 
                "Column" = tb_628.strat --'(''trio_short_rrr'', 2, 8, ''ACHUSDT'')'
            ORDER BY                   -- this is
                "Entry Timestamp" asc  -- what gets you     
            LIMIT                      -- the NEXT trade's
                1                      -- pnl
        ) AS pnl_716, 

        -- 628 params
        substring(tb_628.strat from ' ''(.+)USDT')    AS coin,
        tbaps."sn_stratToUse"                         AS stratToUse,
        tbaps."sn_atrMultiplierTP"                    AS TP,
        tbaps."sn_atrMultiplierSL"                    AS SL
        ,ROUND(tbaps."Win Rate [%]"::DECIMAL , 1)     as "%"    
        ,ROUND(tbaps."Total Return [%]"::DECIMAL , 2) as return
        ,TRUNC(tbaps."Profit Factor"::DECIMAL , 2)    as pf,
        "Total Trades"                                as tt,
        tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" AS "TP-SL" 
    FROM
        -- left wins````````````````````````````````````````````````````````````````***
        -- tb_temp_7_1_715_maxlast_wins        tb_628 

    -- tb_temp_5_1_804_maxlast_wins        tb_628                   
    -- tb_temp_6_1_804_maxlast_wins        tb_628
    -- tb_temp_7_1_804_maxlast_wins        tb_628
    -- tb_temp_8_1_804_maxlast_wins        tb_628

    tb_temp_5_1_923_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628 
    -- tb_temp_8_1_814_maxlast_wins        tb_628

    LEFT JOIN
        -- left strats``````````````````````````````````````````````````````````````***
        -- tb_aps_LEFT
        -- tb_aps_230509_230628_usdt tbaps--original

        -- tb_aps_230526_230715_usdt tbaps
        -- tb_aps_230615_230804_usdt tbaps
        -- tb_aps_230625_230814_usdt tbaps
        tb_aps_230804_230923_usdt tbaps

    ON --match the 4 parts of the strat
        substring(tb_628.strat from ''',\s([0-9])')  = tbaps."sn_atrMultiplierTP"::text
    AND
        substring(tb_628.strat from '([0-9]), ''')   = tbaps."sn_atrMultiplierSL"::text
    AND
        substring(tb_628.strat from '''(.*)'','    ) = tbaps."sn_stratToUse"
    AND
        substring(tb_628.strat from ' ''(.+USDT)')   = tbaps."vc_symbol" --85-11, 117-11 =74/106

    WHERE
        1=1 
        -- AND "Win Rate [%]" > 0
        -- AND "Total Return [%]" > 0
        -- AND "Profit Factor" > 0
        -- AND  tbaps."sn_atrMultiplierTP" = 2
        -- AND  tbaps."sn_atrMultiplierSL" <= 7
        -- AND  tbaps."sn_atrMultiplierTP" > tbaps."sn_atrMultiplierSL"
        -- AND  tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" > -2
        -- AND "Total Trades" >= 9 --mode
        -- AND "Total Trades" >= 11 --median
        -- AND "Total Trades" >= 13 --mean
        -- AND "Total Trades" = 7 
        -- AND substring(tb_628.strat from ' ''(.+)USDT') = 'INJ'
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 6, 5) = 'short' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 6, 4) = 'long' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 4) = 'quad' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 9) = 'quad_long' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 10) = 'quad_short' 
        -- AND tbaps."sn_stratToUse" = 'quad_long_gggg'
    -- ORDER BY
    --     -- substring(tb_628.strat from ' ''(.+)USDT') 
    --     pnl_716 DESC
    --     -- coin, strattouse,	tp,	sl
)
-- ,

-- cte_strat_9_b AS(
    SELECT 
        coin, stratToUse, TP, SL, pnl_716, "%", strat628,   return, pf, tt, "TP-SL" 
    FROM
        cte_strat_9
    WHERE
        1=1 
        -- AND pnl_716 IS NOT NULL
        -- AND TP >= 3 
        -- AND SL <= 6
        -- AND tt >=11
        -- AND "%" = 81.8
        -- AND coin = 'AR'
    ORDER BY    
        -- pnl_716 DESC
        coin, stratToUse
        ,TP asc, SL desc
-- )
-- ,

-- cte_strat_9_c AS (
--     SELECT 
--         SUM(pnl_716) as sum_pnl, COUNT(*) as wins_und_losses
--     FROM
--         cte_strat_9_b
--     -- WHERE
--     --     1=1 
--     --     AND pnl_716 IS NOT NULL
--         -- much faster if put into master query:
--     --     AND TP >= 3 
--     --     AND SL <= 6
-- )
-- , 

-- cte_strat_9_d AS(
--     SELECT 
--         COUNT(*) AS wins 
--     FROM 
--         cte_strat_9 
--     WHERE pnl_716 > 0 
-- )
-- , 

-- cte_strat_9_e AS(
--     SELECT 
--         COUNT(*) AS including_nulls 
--     FROM 
--         cte_strat_9 
-- )

-- SELECT * FROM 
--     cte_strat_9_b, 
--     cte_strat_9_c
--     ,
--     cte_strat_9_d
--     ,
--     cte_strat_9_e


    -- fuck this shit, use fn_get4tableNames() over at phoenixRisen_pqSQL_flask.code-workspace


    -- SELECT 
    --     -- coin,    
    --     stratToUse
    --     ,
    --     -- SUM(pnl_716) AS sum_pnl,
    --     COUNT(*)
    --     -- pnl_716
    --     -- , 
    --     -- COUNT(coin) AS numOcc,
    --     -- COUNT(stratToUse) AS numOccs
    --     -- , 
    --     -- SUM(pnl_716) / COUNT(TP) AS pnl_per
    --     -- ,pnl_716
    -- FROM
    --     cte_strat_9
    -- -- WHERE
    -- --     pnl_716 < 0
    --     -- AND TP >= 3 
    --     -- AND SL <= 6
    --     -- AND tt >=11
    -- GROUP BY
    --     -- coin, 
    --     stratToUse    