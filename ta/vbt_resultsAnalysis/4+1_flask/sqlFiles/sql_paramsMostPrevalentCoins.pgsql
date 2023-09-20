global sql_paramsWinnersVsLosers
sql_paramsWinnersVsLosers = """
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
                """ + tb_ta_right + """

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
        """ + tb_temp + """        tb_628

    LEFT JOIN 
        -- left strats``````````````````````````````````````````````````````````````***
        -- tb_aps_LEFT
        -- tb_aps_230509_230628_usdt tbaps--original
        """ + tb_aps + """ tbaps
        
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
        AND "Win Rate [%]"              >  """ + str_winrate_GTE + """
        AND "Total Return [%]"          >  """ + str_return_GTE  + """
        AND "Profit Factor"             >  """ + str_pf_GTE      + """
        AND  tbaps."sn_atrMultiplierTP" >= """ + str_TP_GTE      + """--default=3 (when on)DEP
        AND  tbaps."sn_atrMultiplierSL" <= """ + str_SL_LTE      + """--default=7 (when on)DEP
        AND "Total Trades"              >= """ + str_tt_GTE      + """
        AND tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" >= """ + str_tl_GTE + """
        AND tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" >= """ + str_tl_GTE + """
        """ + str_tt_E + """ 
        """ + str_stratGroup + """ 
    )
    -- ,
    -- cte_strat_9_b AS(
        SELECT 
            coin,
            SUM(pnl_716) AS sum_pnl,
            COUNT(coin) as count_strat_each
        FROM
            cte_strat_9
        GROUP BY
            coin
        HAVING
            COUNT(coin) > """ + str_coinCount_GTE + """
        ORDER BY   
            count_strat_each DESC
    -- )
    
    -- ,
    -- cte_strat_9_c AS(
    -- SELECT
    --     SUM(sum_pnl) AS sumsum_pnl
    -- FROM
    --     cte_strat_9_b
    -- )

    -- SELECT * FROM 
    --     cte_strat_9_b, 
    --     cte_strat_9_c
    
"""
