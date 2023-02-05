SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_coin ,
    COUNT(*) as numBars, 
    60/5*24*144 as supposedToBe, 
    -- to_timestamp(max(in_spacetime)/1000) as maxTS,
    to_timestamp(min(in_spacetime)/1000) as minTS,
    to_timestamp(max(in_spacetime)/1000) as maxTS--,

FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-09-13 00:00:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-02-03 23:55:00.00-00') * 1000
-- AND --list_24hTurnover_GT1M 22222222
--     vc_coin IN ('BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV','ADA','100000SHIB','TRX','AUDIO','ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA','SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE','AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW','FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN','1000DENT','QTUM','ENS','AR','BAL','ALGO', 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE')
-- AND --list_volatility_GT3p6  3333333333
--     vc_coin IN ('KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX')
-- aND vc_coin IN (        '1000LEVER',
--         '1000SPELL',
--         '100ROSE',
--         'ALPHA',
--         'FLM',
--         'HNT',
--         'LDO',
--         'OP',
--         'STG',
--         'YFII',
--         'FOOTBALL'
--         )
GROUP BY
    vc_coin    
-- HAVING
--     60/5*24*144 <> COUNT(*)
ORDER BY
    mints asc,
    maxts DESC,
    numbars DESC,
    vc_coin asc

-- start date for klineloop ----------------------------------------------------

-- coin list for klineloop -----------------------------------------------------
-- see SELECT_coinListForKlineloop.pgsql
;
/*
--vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
SELECT 
    vc_coin 
    ,
    -- COUNT(*) as numBars, 
    60/5*24*1 as supposedToBe
    ,
    to_timestamp(in_spacetime/1000)
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-24 00:00:00.00-00') * 1000
    AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-01-24 23:55:00.00-00') * 1000
    AND
        vc_coin LIKE '%KSM%'
ORDER BY
    in_spacetime
    -- see whichDatesAreMissing.pgsql
--^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
*/
