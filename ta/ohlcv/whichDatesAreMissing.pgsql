SELECT * 
FROM 
    generate_series('2022-12-29 12:05'::timestamp,
                    '2023-04-28 23:55', '5 minutes'
    ) as dates 
WHERE
    dates NOT IN (
                    SELECT 
                        to_timestamp(in_spacetime)
                    FROM
                        tb_ohlcv_phemex_usdt
                    WHERE
                        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2022-12-29 12:05:00.00-00')
                        AND 
                        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2023-04-28 23:55:00.00-00')
                        AND 
                        vc_symbol = 'SOLUSDT'
                )
ORDER BY 
    dates asc
        ;
        
-- /230430_143049


-- SELECT COUNT (*) from tb_ohlcv_phemex_usdt;
230516_034615.txt
230516_034724.txt