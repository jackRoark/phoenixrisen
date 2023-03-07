see list_coins_liveDataAvailTurnovVolat.py
-- coin list for klineloop in klineLoop__execute_values.py 

-- from:
-- groupDate_numBars.pgsql
-- 24hrTurnover_volatility.py
-- klineExistsForDateRange.pgsql

-- comment out "volatility and volume are good" for all possible coins for date
-- range



SELECT 
    vc_coin
FROM
    tb_ohlcv 


-- volatility and volume are good ----------------------------------------------
WHERE
    -- list_24hTurnover_GT1M
    vc_coin IN ( 'BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV', 'ADA','100000SHIB','TRX', 'AUDIO', 'ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA', 'SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE', 'AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW', 'FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN', '1000DENT' ,'QTUM','ENS', 'AR','BAL', 'ALGO' , 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE')
AND 
    --list_volatility_GT3p6  
    vc_coin IN ('KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX'
)

-- klineExistsForDateRange -----------------------------------------------------
GROUP BY
    vc_coin
HAVING
    to_timestamp(min(in_spacetime)/1000) <= '2022-05-31'
    AND
    to_timestamp(max(in_spacetime)/1000) >= '2023-02-02'




-- ORDER BY
--     vc_coin DESC