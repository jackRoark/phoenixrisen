SELECT "index", 
"sn_deltaPercent", "sn_emaFastLen",
"vc_coin", "Total Return [%]", "Win Rate [%]",  
"Start", "End", "Period", 
"Start Value", "End Value", 
"Max Drawdown [%]", "Max Drawdown Duration", "Total Trades"
-- , 
-- "Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]", "Avg Winning Trade Duration", "Avg Losing Trade Duration", "Profit Factor"
FROM "tb_allParamsStats"
ORDER BY
    "sn_deltaPercent",	"sn_emaFastLen",	"vc_coin"

--     SELECT column_name, data_type
--   FROM information_schema.columns
--  WHERE table_schema = 'public'
--    AND table_name   = 'tb_allParamsStats'
--      ;

