SELECT * FROM generate_series('2022-12-01 00:00'::timestamp,
                              '2022-12-29 23:55', '5 minutes')
                              
                              
        as dates 
WHERE
    dates NOT IN (
                    SELECT 
                        to_timestamp(in_spacetime/1000)
                    FROM
                        tb_ohlcv 
                    WHERE
                        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2022-12-01 00:00:00.00-00') * 1000
                        AND 
                        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2022-12-29 23:55:00.00-00') * 1000
                        AND 
                        vc_coin = 'HFT'
                )   
ORDER BY 
    dates asc
        ;