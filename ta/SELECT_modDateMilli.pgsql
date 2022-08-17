SELECT 
    in_spacetime as gees,
    in_spacetime/100000 as wft,
    CASE
        WHEN 
            MOD(in_spacetime/100000,2) =  0
        THEN
            in_spacetime + 456
        ELSE    
            in_spacetime + 000
    END as in_spacetime,

    to_timestamp(in_spacetime/1000) timestamped
FROM
    tb_ohlcv 
WHERE
    vc_coin = 'BTC'
AND 
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-08-08T00:00:00.000') * 1000
AND 
	in_spacetime < EXTRACT(EPOCH FROM TIMESTAMP '2022-09-08T00:00:00.000') * 1000
-- ORDER BY
--     in_spacetime ASC
LIMIT 50  
;
