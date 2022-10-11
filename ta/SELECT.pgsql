SELECT 
-- to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE 
    -- vc_coin NOT IN('100RVN', '100JASMY', 'AR', 'XLM', 'DAO', 'APE' )
        vc_coin IN ('BTC','ETH','XRP','UNI','1000LUNC','ADA','STORJ','ATOM','LINK','1000RSR','SUSHI','DOT','1000REEF','ENS','100LINA','OCEAN','CHZ','LTC','100RVN','SOL','ALGO','GMT','DYDX','MKR','MTL','OGN','SFP','XLM','ETC','BNB','AVAX','TRX','API3','COTI','CHR','KAVA','AR')
        AND
        vc_coin NOT IN ('100RVN')
AND 
    -- oldest date common to all coins (coinsStartDates.pgsql)
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-05-30 09:15:00.00-00') * 1000
        '2022-09-28 00:00:00.00-00') * 1000
AND 
    -- most recent date common to all coins (groupDate.pgsql)
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-10-09 18:10:00.00-00') * 1000
        -- '2022-09-18 07:20:00.00-00') * 1000--check groupDate.pgsql 2022-10-09T18:10:00.000Z	
ORDER BY
    in_spacetime 

-- don't forget to turn this fucker off:
-- LIMIT 10000
-- and also extra date in SELECT
;