SELECT 
"sn_rsiWindow" wind, 
"sn_rsiBoundary" bound,
"sn_atrMultiplier" atr,
"vc_coin" 
,ROUND("Total Return [%]"::DECIMAL, 2) as return
,  ROUND("Win Rate [%]"::DECIMAL, 2) as winrate,  
TRUNC("Max Drawdown [%]"::DECIMAL, 2) as drawdown, 
--"Max Drawdown Duration", "Total Trades" drawdownTime,
 TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
FROM "tb_allParamsStats"-- 'SOL',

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
     "Total Return [%]" DESC 
--
--       "sn_rsiWindow",
--       "sn_rsiBoundary",
--       "sn_atrMultiplier",
--     "Profit Factor" DESC
-- 2, 20, 2
     