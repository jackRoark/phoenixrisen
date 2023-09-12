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
        tbaps."sn_stratToUse"                         AS stratToUse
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
        -- AND "Win Rate [%]" > 80
        -- AND "Total Return [%]" > 30 AND
        -- AND "Profit Factor" > 2 AND
        -- AND  tbaps."sn_atrMultiplierTP" = 2
        -- AND  tbaps."sn_atrMultiplierSL" <= 7
        -- AND  tbaps."sn_atrMultiplierTP" > tbaps."sn_atrMultiplierSL"
        -- AND  tbaps."sn_atrMultiplierTP" - tbaps."sn_atrMultiplierSL" > -2
        -- AND "Total Trades" >= 9 --mode
        -- AND "Total Trades" >= 11 --median
        -- AND "Total Trades" >= 13 --mean
        -- AND "Total Trades" = 9  
        -- AND substring(tb_628.strat from ' ''(.+)USDT') = 'INJ'
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 6, 5) = 'short' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 6, 4) = 'long' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 4) = 'quad' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 9) = 'quad_long' 
        -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 10) = 'quad_short' 
    )
    SELECT 
        stratToUse,
        SUM(pnl_716) AS sum_pnl, 
        COUNT(stratToUse) AS numOccs
    FROM
        cte_strat_9
    GROUP BY
        stratToUse
    ORDER BY    
        -- pnl_716 DESC
        stratToUse ASC
"""
