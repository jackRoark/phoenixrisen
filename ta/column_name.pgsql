SELECT column_name
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_ta_230519_230708_usdt'
; 
SELECT column_name
FROM information_schema.columns 
WHERE table_schema = 'public'
AND table_name   = 'tb_aps_230519_230708_usdt'
; 
-- SELECT * FROM tb_temp_6_1_628_maxlast   WHERE substring(tb_temp_6_1_628_maxlast.strat       from ' ''(.+)USDT') = 'WOO' LIMIT 200;
-- SELECT * FROM tb_temp_7_1               WHERE substring(tb_temp_7_1.strat                   from ' ''(.+)USDT') = 'WOO' LIMIT 200;
-- SELECT * FROM tb_aps_230509_230628_usdt WHERE substring(tb_aps_230509_230628_usdt.vc_symbol from '(.+)USDT')    = 'WOO'  ORDER BY "sn_stratToUse" LIMIT 400;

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
                tb_ta_230725_230814_usdt_right

            WHERE
                "Entry Timestamp" > tb_628.date0
            AND
                "Column" = tb_628.strat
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
    -- tb_temp_7_1_715_maxlast_wins        tb_628
        tb_temp_5_1_804_maxlast_wins        tb_628

    LEFT JOIN
        -- left strats``````````````````````````````````````````````````````````````***
        -- tb_aps_LEFT
        -- tb_aps_230509_230628_usdt tbaps--original
        tb_aps_230615_230804_usdt tbaps

    ON
        substring(tb_628.strat from ''',\s([0-9])')  = tbaps."sn_atrMultiplierTP"::text
    AND
        substring(tb_628.strat from '([0-9]), ''')   = tbaps."sn_atrMultiplierSL"::text
    AND
        substring(tb_628.strat from '''(.*)'','    ) = tbaps."sn_stratToUse"
    AND
        substring(tb_628.strat from ' ''(.+USDT)')   = tbaps."vc_symbol"
    WHERE
        1=1
        AND "Total Return [%]"          >  -50
        AND "Profit Factor"             >  0
        -- AND  tbaps."sn_atrMultiplierTP" >= str_TP_GTE --had to wrap in quotes because
        -- AND  tbaps."sn_atrMultiplierSL" <= str_SL_LTE --they don't exist anymore
        AND "Total Trades"              >= 0
        AND tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" >= -6
        AND tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" >= -6
        --above are GT, GTE, LTE
        --below are E (equals)
        --tt is any or see tt_GTE
        --tp is any
        --sl is any
        AND ( ROUND(tbaps."Win Rate [%]"::DECIMAL , 1) = 60.0 )
        --stratGroup is any (empty list)

    -- LIMIT 10 this is sql_paramsWinnersVsLosers.pgsql

    )
    SELECT
        strat628, pnl_716, coin, stratToUse, TP, SL, "%", return, pf, tt, "TP-SL"
    FROM
        cte_strat_9
    --wl is both
    ORDER BY return