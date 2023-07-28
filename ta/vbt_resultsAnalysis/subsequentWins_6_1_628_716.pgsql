SELECT
tbaps."sn_stratToUse"      AS stratToUse,
tbaps."sn_atrMultiplierTP" AS TP,
tbaps."sn_atrMultiplierSL" AS SL

    ,ROUND(tbaps."Win Rate [%]"::DECIMAL , 1) as "%" 
    ,ROUND(tbaps."Total Return [%]"::DECIMAL , 2) as return--"$$.$$"
    ,TRUNC(tbaps."Profit Factor"::DECIMAL , 2) as pf,
    "Total Trades"                               as tt,
    
    tb61.strat, 
    tb61.coin, 
    tb61.date7 AS "6+1 startDate(date7)", tb71.date8 AS "7+1 startDate(date8)"--,  

    -- tb61.pnl_7, tb71.pnl8,  

    -- tb61.pnl_0, 
    -- tb71.pnl1, tb71.pnl0
-- tb_max.max_return,
-- tb_max.vc_symbol
FROM
    tb_temp_6_1_628_maxlast tb61 --this one has a loser boundary (base is EITHER loss or win)
LEFT JOIN
    tb_temp_7_1_716 tb71 --this one has a loser boundary (base is EITHER loss or win)
ON
    tb61.strat = tb71.strat

LEFT JOIN
    tb_aps_230509_230628_usdt tbaps
ON --match the 4 parts of the strat
    substring(tb61.strat from ''',\s([0-9])')  = tbaps."sn_atrMultiplierTP"::text
AND
    substring(tb61.strat from '([0-9]), ''')   = tbaps."sn_atrMultiplierSL"::text
AND
    substring(tb61.strat from '''(.*)'','    ) = tbaps."sn_stratToUse"
AND
    substring(tb61.strat from ' ''(.+USDT)')   = tbaps."vc_symbol"

-- when pnl max better? --> no
-- WHERE
--     tb61.pnl_0 IN (
--                     SELECT
--                         MAX(pnl_0)--, substring(strat from ' ''(.+)USDT')
--                     FROM
--                         tb_temp_6_1_628_maxlast
--                     WHERE
--                         substring(strat from ' ''(.+)USDT') = tb61.coin
--                     GROUP BY
--                         substring(strat from ' ''(.+)USDT')
--                     )
-- WHERE 
--     tb61.date7 != tb71.date8
-- max xxxxx for each coin from tb_aps -----------------------------------------
---------LEFT JOIN(
---------    SELECT 
---------        vc_symbol,
---------        -- "Win Rate [%]"::DE
---------        -- "Total Return [%]"
---------        -- "Profit Factor"::D
---------        MAX("Total Return [%]") AS max_return
---------    FROM
---------        tb_aps_230509_230628_usdt
---------    GROUP BY
---------        vc_symbol
---------    ) AS tb_max
---------ON
---------    substring(tb61.strat from ' ''(.+USDT)') = tb_max.vc_symbol
--------------------------------------------------------------------------------

-- WHERE
--     "Win Rate [%]" > 67 AND
-- "Total Return [%]" > 30 --AND
--    "Profit Factor" > 2
ORDER BY
    -- coin, tb61.pnl_0 DESC
    -- tb71.date8
    -- coin, "Win Rate [%]" DESC
    -- coin, 
    -- "$$.$$" DESC
    -- "%" DESC
    -- coin, pf DESC
    tt DESC, coin, return


-- this one has a loser boundary (base is EITHER loss or win)