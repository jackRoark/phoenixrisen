-- from strat_9_w,strat_10_w.pgsql.sql
-- not sure if I'm going to use this
-- see also tb_aps_TT_count.pgsql.sql

--==============================================================================
--                                                                            tt
/*
SELECT 
    -- 628----------------------------------------------------------------------
    -- tb_628.strat AS strat628, 

    -- 716 next date after 628's pnl_0------------------------------------------
    -- right wins```````````````````````````````````````````````````````````````***
    -- (
    --     SELECT
    --         "PnL"
    --     FROM 
    --         -- tb_ta_RIGHT
    --         tb_ta_230519_230716_usdt --original
    --         -- tb_ta_230524_23624_usdt 
    --         -- tb_ta_230301_230524_usdt 
    --     WHERE 
    --         "Entry Timestamp" > tb_628.date0 --'2023-06-26 14:50:00'
    --     AND 
    --         "Column" = tb_628.strat --'(''trio_short_rrr'', 2, 8, ''ACHUSDT'')'
    --     ORDER BY 
    --         "Entry Timestamp" asc
    --     LIMIT
    --         1
    -- ) AS pnl_716, 

    -- 628 params
    -- DISTINCT substring(tb_628.strat from ' ''(.+)USDT')    AS coin
    -- tbaps."sn_stratToUse"                         AS stratToUse,
    -- tbaps."sn_atrMultiplierTP"                    AS TP,
    -- tbaps."sn_atrMultiplierSL"                    AS SL,
    -- ,ROUND(tbaps."Win Rate [%]"::DECIMAL , 1)     as "%" 
    -- ,ROUND(tbaps."Total Return [%]"::DECIMAL , 2) as return
    -- ,TRUNC(tbaps."Profit Factor"::DECIMAL , 2)    as pf,
    "Total Trades"                                as tt,
    COUNT("Total Trades") as numocc
-- tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" AS "TP-SL" 
FROM
    -- left wins````````````````````````````````````````````````````````````````***
    -- tb_temp_9_1_628_maxlast_EITHER_wins tb_628

    tb_temp_8_1_628_maxlast_either_wins tb_628
    -- tb_temp_8_1_511_maxlast_wins        tb_628
    -- tb_temp_8_1_501_maxlast_wins        tb_628
    -- tb_temp_8_1_610_maxlast_wins        tb_628

    -- tb_temp_7_1_628_maxlast_wins        tb_628
    -- tb_temp_7_1_511_maxlast_wins        tb_628
    -- tb_temp_7_1_501_maxlast_wins        tb_628

    -- tb_temp_6_1_628_maxlast_wins        tb_628
    -- tb_temp_6_1_511_maxlast_wins        tb_628
    -- tb_temp_6_1_501_maxlast_wins        tb_628

    -- tb_temp_5_1_628_maxlast_wins        tb_628
    -- tb_temp_4_1_628_maxlast_wins        tb_628
LEFT JOIN
    -- left strats``````````````````````````````````````````````````````````````***
    -- tb_aps_LEFT
    tb_aps_230509_230628_usdt tbaps--original
    -- tb_aps_230509_230628_usdt tbaps
    -- tb_aps_230201_230501_usdt tbaps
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
    -- AND  tbaps."sn_atrMultiplierTP" >= 3 
    -- AND  tbaps."sn_atrMultiplierSL" <= 6
    -- AND  tbaps."sn_atrMultiplierTP" = t4aps."sn_atrMultiplierSL"
    -- AND  tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" > -2
    -- AND "Total Trades" >= 15 --mode
    -- AND "Total Trades" >= 13 --median
    -- AND "Total Trades" >= 11 --mean
    -- AND substring(tb_628.strat from ' ''(.+)USDT') != 'KAVA'
GROUP BY
    "Total Trades"
ORDER BY
--     -- substring(tb_628.strat from ' ''(.+)USDT') 
--     pnl_716 DESC
    TT
*//*
--==============================================================================
--                                                                           coins
SELECT 
    -- 628----------------------------------------------------------------------
    -- tb_628.strat AS strat628, 

    -- 716 next date after 628's pnl_0------------------------------------------
    -- right wins```````````````````````````````````````````````````````````````***
    -- (
    --     SELECT
    --         "PnL"
    --     FROM 
    --         -- tb_ta_RIGHT
    --         tb_ta_230519_230716_usdt --original
    --         -- tb_ta_230524_23624_usdt 
    --         -- tb_ta_230301_230524_usdt 
    --     WHERE 
    --         "Entry Timestamp" > tb_628.date0 --'2023-06-26 14:50:00'
    --     AND 
    --         "Column" = tb_628.strat --'(''trio_short_rrr'', 2, 8, ''ACHUSDT'')'
    --     ORDER BY 
    --         "Entry Timestamp" asc
    --     LIMIT
    --         1
    -- ) AS pnl_716, 

    -- 628 params
    substring(tb_628.strat from ' ''(.+)USDT')    AS coin,
    -- tbaps."sn_stratToUse"                         AS stratToUse,
    -- tbaps."sn_atrMultiplierTP"                    AS TP,
    -- tbaps."sn_atrMultiplierSL"                    AS SL,
    -- ,ROUND(tbaps."Win Rate [%]"::DECIMAL , 1)     as "%" 
    -- ,ROUND(tbaps."Total Return [%]"::DECIMAL , 2) as return
    -- ,TRUNC(tbaps."Profit Factor"::DECIMAL , 2)    as pf,
    -- "Total Trades"                                as tt,
    COUNT(substring(tb_628.strat from ' ''(.+)USDT')) as numocc
-- tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" AS "TP-SL" 
FROM
    -- left wins````````````````````````````````````````````````````````````````***
    -- tb_temp_9_1_628_maxlast_EITHER_wins tb_628

    -- tb_temp_8_1_628_maxlast_either_wins tb_628
    -- tb_temp_8_1_511_maxlast_wins        tb_628
    -- tb_temp_8_1_501_maxlast_wins        tb_628
    -- tb_temp_8_1_610_maxlast_wins        tb_628

    -- tb_temp_7_1_628_maxlast_wins        tb_628
    -- tb_temp_7_1_511_maxlast_wins        tb_628
    -- tb_temp_7_1_501_maxlast_wins        tb_628
    tb_temp_7_1_610_maxlast_wins        tb_628

    -- tb_temp_6_1_628_maxlast_wins        tb_628
    -- tb_temp_6_1_511_maxlast_wins        tb_628
    -- tb_temp_6_1_501_maxlast_wins        tb_628

    -- tb_temp_5_1_628_maxlast_wins        tb_628
    -- tb_temp_4_1_628_maxlast_wins        tb_628
LEFT JOIN
    -- left strats``````````````````````````````````````````````````````````````***
    -- tb_aps_LEFT
    -- tb_aps_230509_230628_usdt tbaps--original
    -- tb_aps_230509_230628_usdt tbaps
    -- tb_aps_230201_230501_usdt tbaps
    tb_aps_230411_23610_usdt tbaps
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
    -- AND "Total Trades" >= 15 --mode
    AND "Total Trades" >= 10 --median
    -- AND "Total Trades" >= 11 --mean
    -- AND substring(tb_628.strat from ' ''(.+)USDT') != 'KAVA'
GROUP BY
    substring(tb_628.strat from ' ''(.+)USDT')
ORDER BY
    substring(tb_628.strat from ' ''(.+)USDT') 
--     pnl_716 DESC*/
--==============================================================================
--                                                                          pnl-->can't without a temp table first
--==============================================================================
SELECT 
    -- 628----------------------------------------------------------------------
    -- tb_628.strat AS strat628, 

    -- 716 next date after 628's pnl_0------------------------------------------
    -- right wins```````````````````````````````````````````````````````````````***
    -- (
    --     SELECT
    --         "PnL"
    --     FROM 
    --         -- tb_ta_RIGHT
    --         tb_ta_230519_230716_usdt --original
    --         -- tb_ta_230524_23624_usdt 
    --         -- tb_ta_230301_230524_usdt 
    --     WHERE 
    --         "Entry Timestamp" > tb_628.date0 --'2023-06-26 14:50:00'
    --     AND 
    --         "Column" = tb_628.strat --'(''trio_short_rrr'', 2, 8, ''ACHUSDT'')'
    --     ORDER BY 
    --         "Entry Timestamp" asc
    --     LIMIT
    --         1
    -- ) AS pnl_716, 

    -- 628 params
    substring(tb_628.strat from ' ''(.+)USDT')    AS coin,
    -- tbaps."sn_stratToUse"                         AS stratToUse,
    -- tbaps."sn_atrMultiplierTP"                    AS TP,
    -- tbaps."sn_atrMultiplierSL"                    AS SL,
    -- ,ROUND(tbaps."Win Rate [%]"::DECIMAL , 1)     as "%" 
    -- ,ROUND(tbaps."Total Return [%]"::DECIMAL , 2) as return
    -- ,TRUNC(tbaps."Profit Factor"::DECIMAL , 2)    as pf,
    -- "Total Trades"                                as tt,
    COUNT(substring(tb_628.strat from ' ''(.+)USDT')) as numocc
-- tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" AS "TP-SL" 
FROM
    -- left wins````````````````````````````````````````````````````````````````***
    -- tb_temp_9_1_628_maxlast_EITHER_wins tb_628

    -- tb_temp_8_1_628_maxlast_either_wins tb_628
    -- tb_temp_8_1_511_maxlast_wins        tb_628
    -- tb_temp_8_1_501_maxlast_wins        tb_628
    -- tb_temp_8_1_610_maxlast_wins        tb_628

    -- tb_temp_7_1_628_maxlast_wins        tb_628
    -- tb_temp_7_1_511_maxlast_wins        tb_628
    -- tb_temp_7_1_501_maxlast_wins        tb_628
    tb_temp_7_1_610_maxlast_wins        tb_628

    -- tb_temp_6_1_628_maxlast_wins        tb_628
    -- tb_temp_6_1_511_maxlast_wins        tb_628
    -- tb_temp_6_1_501_maxlast_wins        tb_628

    -- tb_temp_5_1_628_maxlast_wins        tb_628
    -- tb_temp_4_1_628_maxlast_wins        tb_628
LEFT JOIN
    -- left strats``````````````````````````````````````````````````````````````***
    -- tb_aps_LEFT
    -- tb_aps_230509_230628_usdt tbaps--original
    -- tb_aps_230509_230628_usdt tbaps
    -- tb_aps_230201_230501_usdt tbaps
    tb_aps_230411_23610_usdt tbaps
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
    -- AND "Total Trades" >= 15 --mode
    AND "Total Trades" >= 10 --median
    -- AND "Total Trades" >= 11 --mean
    -- AND substring(tb_628.strat from ' ''(.+)USDT') != 'KAVA'
GROUP BY
    substring(tb_628.strat from ' ''(.+)USDT')
ORDER BY
    substring(tb_628.strat from ' ''(.+)USDT') 
--     pnl_716 DESC