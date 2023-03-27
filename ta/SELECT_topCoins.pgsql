-- see list_coins_liveDataAvailTurnovVolat.py
-- 3 criteria

--111111111111111111111111111111111111111111111111111111111111111111111111111111
-- these coins are have complete data from my window
-- from groupDate_numBars.pgsql
SELECT 
    -- vc_coin
    -- ,
    -- COUNT(*) as numBars, 
    -- 60/5*24*3 as supposedToBe
    to_timestamp(in_spacetime/1000),
        *
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-11-09 00:00:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-03-23 23:55:00.00-00') * 1000
AND --list_24hTurnover_GT1M 22222222
    vc_coin IN ('BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV','ADA','100000SHIB','TRX','AUDIO','ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA','SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE','AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW','FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN','1000DENT','QTUM','ENS','AR','BAL','ALGO', 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE')
AND --list_volatility_GT3p6  3333333333
    vc_coin IN ('KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX')
-- GROUP BY
--     vc_coin    
-- HAVING
--     60/5*24*3 = COUNT(*)
-- ORDER BY
-- --     numbars DESC
--     vc_coin
--^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-- 22222222222222222222222222222222222222222222222222222222222222222222222222222
-- from h-ttps://phemex.com/markets?tabType=Contract, USD-M Perpetual
-- from 
-- GT 1,000,000 24h Turnover 
