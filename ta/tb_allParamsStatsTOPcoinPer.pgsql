SELECT 
       "sn_rsiWindow",
       "sn_rsiBoundary",
       "sn_atrMultiplier",
       
       "vc_coin" 
,ROUND("Total Return [%]"::DECIMAL, 2) as "Total Return [%]"
,ROUND("Win Rate [%]"::DECIMAL, 2) as "Win Rate [%]",  
       "Start Value", 
 TRUNC("End Value"::numeric, 2) as "End Value", 
 TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "Max Drawdown [%]",
       "Max Drawdown Duration", 
       "Total Trades"
, TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"

FROM 
    "tb_allParamsStats"

WHERE 
    ("vc_coin", "Total Return [%]") IN
        (
            SELECT 
                        "vc_coin" 
                -- ,ROUND(max("Total Return [%]")::DECIMAL, 2) as "Total Return [%]" -->don't format in clauses!
               ,max("Total Return [%]")
            FROM 
                "tb_allParamsStats"
            GROUP BY
                "vc_coin"
        )

ORDER BY
    -- "Total Return [%]" DESC ,

       "sn_atrMultiplier",
       "sn_rsiBoundary",
       "sn_rsiWindow",
       
       "vc_coin" 
-- 2, 20, 2