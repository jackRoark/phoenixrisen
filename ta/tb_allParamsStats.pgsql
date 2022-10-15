-- DROP TABLE "tb_allParamsStats"
SELECT --"index", 
-- "sn_stochCrossee",-- "sn_rsiCrossee", 
-- "sn_macdOption",
-- "sn_fanXfromY", "sn_deltaMa",
"sn_rsiWindow" wind, 
"sn_rsiBoundary" bound,
"sn_atrMultiplier" atr,

"vc_coin" 
,ROUND("Total Return [%]"::DECIMAL, 2) as return
,  ROUND("Win Rate [%]"::DECIMAL, 2) as winrate,   
--"Start", "End", "Period", 
--"Start Value", 
--TRUNC("End Value"::numeric, 2) as "End Value", 
--TRUNC("Max Drawdown [%]"::DECIMAL, 2) as drawdown, 
--"Max Drawdown Duration" drawdown, 
"Total Trades" totalTrades
, TRUNC("Profit Factor"::DECIMAL, 2)"Profit Factor"
-- ,"Best Trade [%]", "Worst Trade [%]", "Avg Winning Trade [%]", "Avg Losing Trade [%]" 
-- ,"Avg Winning Trade Duration", "Avg Losing Trade Duration"
FROM "tb_allParamsStats"-- 'SOL',
-- WHERE 
--     -- vc_coin NOT IN('100RVN', '100JASMY', 'AR', 'XLM', 'DAO', 'APE' )
--     vc_coin IN ('BTC','ETH','XRP','UNI','1000LUNC','ADA','STORJ','ATOM','LINK','1000RSR','SUSHI','DOT','1000REEF','ENS','100LINA','OCEAN','CHZ','LTC','100RVN','SOL','ALGO','GMT','DYDX','MKR','MTL','OGN','SFP','XLM','ETC','BNB','AVAX','TRX','API3','COTI','CHR','KAVA','AR')
--     -- "Total Trades" > 300 AND
--     "Total Return [%]" > 0
--where
--"Total Return [%]" >30
--	"sn_rsiWindow" =2 
--	 and 
--	 "sn_rsiBoundary" = 5
--	 and 
--	 "sn_atrMultiplier" = 3
ORDER by
--"sn_atrMultiplier"
    -- "sn_fanXfromY", "sn_deltaMa", "vc_coin"
--     "vc_coin"
    -- "Total Return [%]" DESC, "sn_stochCrossee"-- , "sn_rsiCrossee"
    -- "Max Drawdown Duration" DESC
     "Win Rate [%]" DESC
--    "Total Return [%]" DESC 
    -- "Profit Factor" DESC
-- LIMIT 140
/*
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_allParamsStats'
; 
*/
--     select --sum() 
     