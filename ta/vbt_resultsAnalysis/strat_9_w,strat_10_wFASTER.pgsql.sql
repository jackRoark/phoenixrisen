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
        tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" AS "TP-SL",

        -- 716 next date after 628's pnl_0------------------------------------------
        -- right wins```````````````````````````````````````````````````````````````***
        tb_right."PnL"
    FROM
        -- left wins````````````````````````````````````````````````````````````````***
        -- tb_temp_7_1_715_maxlast_wins        tb_628 

    -- tb_temp_5_1_804_maxlast_wins        tb_628                   
    -- tb_temp_6_1_804_maxlast_wins        tb_628
    -- tb_temp_7_1_804_maxlast_wins        tb_628
    -- tb_temp_8_1_804_maxlast_wins        tb_628

    tb_temp_5_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628 
    -- tb_temp_8_1_814_maxlast_wins        tb_628

    LEFT JOIN
        -- left strats``````````````````````````````````````````````````````````````***
        -- tb_aps_LEFT
        -- tb_aps_230509_230628_usdt tbaps--original

        -- tb_aps_230526_230715_usdt tbaps
        -- tb_aps_230615_230804_usdt tbaps
        tb_aps_230625_230814_usdt tbaps

    ON --match the 4 parts of the strat
        substring(tb_628.strat from ''',\s([0-9])')  = tbaps."sn_atrMultiplierTP"::text
    AND
        substring(tb_628.strat from '([0-9]), ''')   = tbaps."sn_atrMultiplierSL"::text
    AND
        substring(tb_628.strat from '''(.*)'','    ) = tbaps."sn_stratToUse"
    AND
        substring(tb_628.strat from ' ''(.+USDT)')   = tbaps."vc_symbol" --85-11, 117-11 =74/106

    LEFT JOIN
        tb_ta_230804_230824_usdt_right tb_right
    ON
        tb_628.strat = tb_right."Column"

        got stuck here, need min date that's greater than tb_628.date0 FOR EACH
        or do a new join where tb_right first

            WHERE 
                "Entry Timestamp" > tb_628.date0 --'2023-06-26 14:50:00'
            AND 
                "Column" = tb_628.strat --'(''trio_short_rrr'', 2, 8, ''ACHUSDT'')'
            ORDER BY                   -- this is
                "Entry Timestamp" asc  -- what gets you     
            LIMIT                      -- the NEXT trade's
                1                      -- pnl
        ) AS pnl_716, 
    WHERE
        1=1 
        AND "Win Rate [%]" > 0
        AND "Total Return [%]" > 0
        AND "Profit Factor" > 0
        AND  tbaps."sn_atrMultiplierTP" = 2
        AND  tbaps."sn_atrMultiplierSL" <= 7
        -- AND  tbaps."sn_atrMultiplierTP" > tbaps."sn_atrMultiplierSL"
        -- AND  tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" > -2
        AND "Total Trades" >= 9 --mode