-- from strat_9_w,strat_10_w.pgsql.sql==========================================
-- excludes zukunft
-- just change EINS: tb_temp_
--             ZWEI: tb_aps_
-- use for getting MODULE=======================================================
WITH cte_strat_9 AS(
-- left (628) right (716) -->nominal...just keep using this nomenclature
SELECT 
    -- 628----------------------------------------------------------------------
    tb_628.strat AS strat628, 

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
    -- left wins```````````````````````````````````````````````EINS``````````***
    -- tb_temp_5_1_804_maxlast_wins        tb_628
    tb_temp_6_1_804_maxlast_wins        tb_628
    -- tb_temp_7_1_804_maxlast_wins        tb_628
    -- tb_temp_8_1_804_maxlast_wins        tb_628

    -- tb_temp_5_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628
    -- tb_temp_7_1_814_maxlast_wins        tb_628
    -- tb_temp_8_1_814_maxlast_wins        tb_628



LEFT JOIN
    -- left strats`````````````````````````````````````````````ZWEI``````````***
    -- tb_aps_LEFT
    -- tb_aps_230509_230628_usdt tbaps--original
    tb_aps_230615_230804_usdt tbaps
    -- tb_aps_230625_230814_usdt tbaps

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
--     -- AND  tbaps."sn_atrMultiplierTP" >= 3 
--     -- AND  tbaps."sn_atrMultiplierSL" <= 6
--     AND SUBSTRING(tbaps."sn_stratToUse" , 1, 10) = 'quad_short' 
        -- AND "Total Trades" = 7 
        AND tbaps."sn_stratToUse" = 'quad_long_gggg'
ORDER BY
    tt ASC


)
    SELECT 
        -- coin,    
        stratToUse
        ,
        COUNT(*)
        -- pnl_716
        -- , 
        -- COUNT(coin) AS numOcc,
        -- COUNT(stratToUse) AS numOccs
        -- , 
        -- SUM(pnl_716) / COUNT(TP) AS pnl_per
    FROM
        cte_strat_9
    -- WHERE
    --     pnl_716 < 0
        -- AND TP >= 3 
        -- AND SL <= 6
        -- AND tt >=11
    GROUP BY
        -- coin, 
        stratToUse

        -- try excluding nulls just to confirm