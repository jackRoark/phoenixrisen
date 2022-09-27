-- DROP TABLE "tb_allParamsStats"
SELECT --"index", 
-- "sn_stochCrossee",-- "sn_rsiCrossee", 
-- "sn_macdOption",
"vc_coin", 
ROUND("Total Return [%]"::DECIMAL, 2) as "Total Return [%]", 
ROUND("Win Rate [%]"::DECIMAL, 2) as "Win Rate [%]",  
--"Start", "End", "Period", 
"Start Value", 
TRUNC("End Value"::numeric, 2) as "End Value", 
TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "Max Drawdown [%]",
"Max Drawdown Duration", "Total Trades"
, TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"
FROM "tb_allParamsStats"-- 'SOL',
-- WHERE vc_coin IN('100RVN', 'DYDX', 'BAKE', '100PEOPLE', 'ZIL', '100CELR', 'OCEAN', 'YFI', 'APE', 'ZRX', 'RUNE', 'ALGO', 'STORJ', 'IMX', '100IOTX', 'EOS', 'KAVA', 'GTC', 'ETC', 'AAVE', 'MATIC', 'KLAY', 'CVC', 'BTC', 'GALA', 'GAL', 'LIT', 'DAO', 'DASH', 'LRC', 'SFP', '100IOST')
    -- "Total Trades" > 300 AND
    -- "Total Return [%]" > 100
ORDER BY
    -- "sn_deltaPercent",	"sn_emaFastLen",	"vc_coin"
    -- "vc_coin", "sn_stochCrossee", "sn_rsiCrossee"
    -- "Total Return [%]" DESC, "sn_stochCrossee"-- , "sn_rsiCrossee"
    -- "Max Drawdown Duration" DESC
    -- "Win Rate [%]" DESC
    "Total Return [%]" DESC 
    -- "Profit Factor" DESC
-- LIMIT 140
/*
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/