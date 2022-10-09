SELECT 
       "sn_rsiWindow",
       "sn_rsiBoundary",
       "sn_atrMultiplier",
       
       tb_a."vc_coin" 
,ROUND(tb_a."Total Return [%]"::DECIMAL, 2) as "Total Return [%]"
,ROUND("Win Rate [%]"::DECIMAL, 2) as "Win Rate [%]",  
       "Start Value", 
 TRUNC("End Value"::numeric, 2) as "End Value", 
 TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "Max Drawdown [%]",
       "Max Drawdown Duration", 
       "Total Trades"
, TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"

FROM 
    "tb_allParamsStats" tb_a


INNER JOIN 
        (
            SELECT 
                        "vc_coin" 
                ,ROUND(max("Total Return [%]")::DECIMAL, 2) as "Total Return [%]"
            FROM 
                "tb_allParamsStats"
            GROUP BY
                "vc_coin"
        ) tb_b
ON 
    
    tb_a."vc_coin"          = tb_b."vc_coin" AND
    tb_a."Total Return [%]" = tb_b."Total Return [%]"

ORDER BY
    "Total Return [%]" DESC 

