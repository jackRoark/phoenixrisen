WITH cte_strat_9 AS(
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
                tb_ta_230705_230725_usdt_right
                
            WHERE 
                "Entry Timestamp" > tb_628.date0 --'2023-06-26 14:50:00'
            AND 
                "Column" = tb_628.strat --'(''trio_short_rrr'', 2, 8, ''ACHUSDT'')'
            ORDER BY 
                "Entry Timestamp" asc
            LIMIT
                1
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
        -- tb_temp_9_1_628_maxlast_EITHER_wins tb_628
        -- tb_temp_9_1_705_maxlast_wins        tb_628

        -- tb_temp_8_1_628_maxlast_either_wins tb_628
        -- tb_temp_8_1_511_maxlast_wins        tb_628
        -- tb_temp_8_1_501_maxlast_wins        tb_628
        -- tb_temp_8_1_610_maxlast_wins        tb_628
        -- tb_temp_8_1_705_maxlast_wins        tb_628
        -- tb_temp_8_1_715_maxlast_wins        tb_628
        -- tb_temp_8_1_725_maxlast_wins        tb_628
        -- tb_temp_8_1_804_maxlast_wins        tb_628

        -- tb_temp_7_1_628_maxlast_wins        tb_628
        -- tb_temp_7_1_511_maxlast_wins        tb_628
        -- tb_temp_7_1_501_maxlast_wins        tb_628
        -- tb_temp_7_1_610_maxlast_wins        tb_628
        -- tb_temp_7_1_705_maxlast_wins        tb_628
        tb_temp_7_1_715_maxlast_wins        tb_628
        -- tb_temp_7_1_725_maxlast_wins        tb_628
        
        -- tb_temp_6_1_628_maxlast_wins        tb_628
        -- tb_temp_6_1_511_maxlast_wins        tb_628
        -- tb_temp_6_1_501_maxlast_wins        tb_628
        -- tb_temp_6_1_610_maxlast_wins        tb_628
        -- tb_temp_6_1_705_maxlast_wins        tb_628
        -- tb_temp_6_1_715_maxlast_wins        tb_628
        -- tb_temp_6_1_804_maxlast_wins        tb_628

        -- tb_temp_5_1_628_maxlast_wins        tb_628
        -- tb_temp_4_1_628_maxlast_wins        tb_628
    LEFT JOIN
        -- left strats``````````````````````````````````````````````````````````````***
        -- tb_aps_LEFT
        -- tb_aps_230509_230628_usdt tbaps--original
        tb_aps_230526_230715_usdt tbaps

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
        -- AND "Win Rate [%]" > 99 AND 
        -- AND "Total Return [%]" > 30 AND
        -- AND "Profit Factor" > 2 AND
        AND  tbaps."sn_atrMultiplierTP" >= 3 
        AND  tbaps."sn_atrMultiplierSL" <= 6
        -- AND  tbaps."sn_atrMultiplierTP" = t4aps."sn_atrMultiplierSL"
        -- AND  tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" > -2
        -- AND "Total Trades" >= 7 --mode
        -- AND "Total Trades" >= 11 --median
        -- AND "Total Trades" >= 13 --mean
        -- AND "Total Trades" = 9  
        -- AND substring(tb_628.strat from ' ''(.+)USDT') != 'KAVA'
    -- ORDER BY
    --     -- substring(tb_628.strat from ' ''(.+)USDT') 
    --     pnl_716 DESC
    --     -- coin, strattouse,	tp,	sl
)
-- ,
-- cte_strat_9_b AS(
    SELECT 
        strat628, pnl_716, coin, stratToUse, TP, SL "%", return, pf, tt, "TP-SL" , 
        (SELECT COUNT(*)     FROM cte_strat_9 WHERE pnl_716 > 0        ) AS wins, 
        (SELECT COUNT(*)     FROM cte_strat_9 WHERE pnl_716 IS NOT NULL) AS wins_losses, 
        (SELECT SUM(pnl_716) FROM cte_strat_9                          ) AS pnl_sum
    FROM
        cte_strat_9
    WHERE
        1=1 
        AND pnl_716 IS NOT NULL
        -- AND TP >= 3 
        -- AND SL <= 6
        -- AND tt >=11
    ORDER BY    
        pnl_716 DESC

-- ,
-- cte_strat_9_c AS (

--     SELECT 
--         SUM(pnl_716) as sum_pnl
--     FROM
--         cte_strat_9
-- )--, 
-- -- cte_strat_9_d AS(
-- --     SELECT COUNT(*) AS wins 
-- --     FROM cte_strat_9 WHERE pnl_716 > 0 
-- -- )

-- SELECT * FROM 
--     cte_strat_9_b, 
--     cte_strat_9_c
--     -- ,
--     -- cte_strat_9_d