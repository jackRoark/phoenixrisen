-- see list_coins_liveDataAvailTurnovVolat.py
SELECT 
    -- to_timestamp(in_spacetime/1000) as thisTimeStamp,
    vc_symbol ,
    COUNT(*) as numBars, 
    60/5*24*105 as supposedToBe, 
    -- to_timestamp(max(in_spacetime)/1000) as maxTS,
    to_timestamp(min(in_spacetime)) as minTS,
    to_timestamp(max(in_spacetime)) as maxTS--,

FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-02-01 00:00:00.00-00') 
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2023-05-16 23:55:00.00-00') 

AND --list_24hTurnover_GT1M 22222222
    vc_symbol IN ('BTCUSDT','ETHUSDT','XRPUSDT','ADAUSDT','UNIUSDT','DOTUSDT','LINKUSDT','ATOMUSDT','LTCUSDT','DOGEUSDT','HOOKUSDT','TWTUSDT','SOLUSDT','MAGICUSDT','BNBUSDT','AUDIOUSDT','MANAUSDT','APEUSDT','LEVERUSDT','LUNCUSDT','FLOWUSDT','NEOUSDT','WAVESUSDT','REEFUSDT','ACHUSDT','BANDUSDT','RENUSDT','VETUSDT','API3USDT','SUSHIUSDT','ENJUSDT','XTZUSDT','FTMUSDT','CHZUSDT','JASMYUSDT','THETAUSDT','TRXUSDT','ONEUSDT','RUNEUSDT','AXSUSDT','ETCUSDT','BALUSDT','RSRUSDT','FILUSDT','AVAXUSDT','MATICUSDT','GMTUSDT','ZRXUSDT','MTLUSDT','LUNA2USDT','HOTUSDT','CRVUSDT','APTUSDT','XEMUSDT','MASKUSDT','CELOUSDT','ZECUSDT','EGLDUSDT','GALAUSDT','ALICEUSDT','LRCUSDT','BNXOLDUSDT','u1000SHIBUSDT','EOSUSDT','STORJUSDT','DENTUSDT','GRTUSDT','CVXUSDT','ARUSDT','IMXUSDT','QTUMUSDT','CELRUSDT','BAKEUSDT','OGNUSDT','ALPHAUSDT','OCEANUSDT','QNTUSDT','KLAYUSDT','RVNUSDT','MKRUSDT','LDOUSDT','ZILUSDT','ALGOUSDT','GALUSDT','GMXUSDT','XMRUSDT','C98USDT','CHRUSDT','BCHUSDT','KAVAUSDT','FLUXUSDT','SNXUSDT','BATUSDT','NEARUSDT','TOMOUSDT','YFIUSDT','ROSEUSDT','ENSUSDT','SPELLUSDT','FOOTBALLUSDT','SANDUSDT','PAXGUSDT','GTCUSDT','XLMUSDT','SKLUSDT','YFIIUSDT','HNTUSDT','DYDXUSDT','INJUSDT','ARPAUSDT','AAVEUSDT','AGLDUSDT','DASHUSDT','ONTUSDT','CTKUSDT','SFPUSDT','FLMUSDT','LITUSDT','OPUSDT','1INCHUSDT','LINAUSDT','DODOUSDT','STGUSDT','ICPUSDT','COTIUSDT','LPTUSDT','KNCUSDT','HFTUSDT','KSMUSDT','GOLDUSDT','IOTXUSDT','GLMRUSDT','COMPUSDT','MINAUSDT','ANKRUSDT','ZENUSDT','SXPUSDT','SLPUSDT','PROSUSDT','MOVRUSDT','OMGUSDT','WOOUSDT','YGGUSDT','PEOPLEUSDT','IOSTUSDT')
GROUP BY
    vc_symbol    
HAVING
    60/5*24*105 <> COUNT(*)
ORDER BY
    -- mints asc,
    maxts DESC,
    numbars DESC
      -- vc_symbol asc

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
