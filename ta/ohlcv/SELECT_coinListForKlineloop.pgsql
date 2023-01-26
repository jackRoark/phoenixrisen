-- from groupDate_numBars.pgsql
-- coin list for klineloop -----------------------------------------------------
SELECT  DISTINCT
    vc_coin
FROM
    tb_ohlcv 
WHERE
	-- in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
    --     '2022-11-09 00:00:00.00-00') * 1000
    -- -- AND 
	-- -- in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
    -- --     '2022-12-28 09:55:00.00-00') * 1000
    -- AND 
	-- vc_coin NOT IN ('100TRYB',
    --     'CVC',
    --     'BAND')
-- GROUP BY
--     vc_coin    
-- HAVING
--     60/5*24*50 <> COUNT(*) 
-- ORDER BY
--     vc_coin DESC
vc_coin IN ('BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV','ADA','100000SHIB','TRX','AUDIO','ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA','SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE','AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW','FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN','1000DENT','QTUM','ENS','AR','BAL','ALGO', 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE')
AND --list_volatility_GT3p6  3333333333
    vc_coin IN ('KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX')

-- ORDER BY
--     vc_coin DESC